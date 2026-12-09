
| 2026-12-02 | modulos/modulo3.html, assets/css/style.css, assets/images/m3_procedimiento_recepcion_vehiculo.webp, assets/images/m3_identificacion_vehiculo.webp, Auditoría.md, Tareas_activas_6.md, checkpoint.md | MAN-UX-RECEPTION-IMG-009C | Se incorporan las infografías originales Parte II image14 e image15 en M3 §4 y §6; los collages preexistentes _14/_15 se conservan. WebP optimizados y revisión estática registrada. |
# Lista de pruebas Beta — Manual Técnico GPS

**Propósito:** validar el manual desplegado en su entorno real. Esta lista es seguimiento posterior al despliegue y no bloquea la implementación, Code Review ni QA automatizado en Chromium.

## Antes de iniciar
- [ ] Confirmar URL y versión/commit desplegado.
- [ ] Registrar navegador, sistema operativo y dispositivo.
- [ ] Guardar fecha, responsable y evidencia de cada incidencia.

## Presentación y responsive
- [ ] Portada y navegación en móvil (360 y 390 px).
- [ ] Portada y navegación en tablet (768 px).
- [ ] M1–M12 en escritorio (1366 px).
- [ ] Comprobar que no exista desplazamiento horizontal inesperado.
- [ ] Revisar alineación de títulos, párrafos, tarjetas, tablas, avisos e imágenes.
- [ ] Confirmar que diagramas, formularios e infografías se puedan leer y ampliar cuando corresponda.
- [ ] Confirmar que no haya imágenes rotas, recortes ni superposiciones.
- [ ] M11: abrir el manual desplegado en un navegador real y confirmar que las dos imágenes estáticas (unidad/arnés y orden de trabajo) cargan en móvil y escritorio; comprobar zoom, proporción y ausencia de overflow horizontal.

## Navegación y operación
- [ ] Abrir cada módulo desde la portada.
- [ ] Probar índice, enlaces internos, enlaces profundos y retorno al inicio.
- [ ] Abrir/cerrar acordeones en móvil y escritorio.
- [ ] Verificar botones, enlaces y estados activos.
- [ ] Recorrer controles con teclado y comprobar foco visible.
- [ ] Revisar que el contenido no quede oculto tras el panel móvil.

## Contenido y medios
- [ ] M7: confirmar que los cuatro videos externos (Sleep Mode, bomba de combustible — método tradicional y tipo ignición, y motocicletas) cargan y reproducen el contenido esperado; registrar pantallas negras, errores o restricciones de acceso.
- [ ] Confirmar que cada imagen corresponde al paso o explicación junto a la que aparece.
- [ ] M11: confirmar que no hay visor PDF, iframe, embed, object ni enlace al PDF fuente en la interfaz.
- [ ] Revisar que los avisos críticos e importantes estén presentes y sean legibles.
- [ ] Comprobar títulos, numeración, tablas y pies de figura.
- [ ] Registrar cualquier discrepancia con módulo, sección y captura.

## Registro de resultados
- [ ] Clasificar cada hallazgo como bloqueante, importante o menor.
- [ ] Adjuntar captura y pasos para reproducir.
- [ ] No ejecutar procedimientos eléctricos del manual como parte de la prueba visual.
- [ ] Registrar resultados y crear tareas correctivas independientes.

**Criterio:** la ausencia de ejecución Beta no detiene el desarrollo. Las correcciones de seguridad que requieran fuente OEM/aprobación técnica conservan su propio estado y no bloquean tareas independientes.


## Accesibilidad manual post-despliegue
- [ ] M3: comprobar con lector de pantalla el orden de lectura de los datos de recepción, la advertencia ante discrepancias y las indicaciones Neutral/P; verificar foco y lectura de encabezados.
- [ ] M8 y M10: recorrer las tablas con teclado y lector de pantalla; comprobar asociación de encabezados, lectura de celdas y desplazamiento horizontal sin pérdida de foco.
- [ ] M7: revisar manualmente los reproductores externos que axe marca como incomplete y confirmar carga/reproducción de los cuatro videos.


## M11 — referencias visuales ST-907 sin visor PDF
- [ ] Confirmar que aparecen las dos imágenes estáticas (unidad/arnés y orden de trabajo) en móvil y escritorio.
- [ ] Ampliar las imágenes y comprobar legibilidad, proporción y ausencia de recorte.
- [ ] Confirmar que M11 no contiene visor PDF ni enlaces de apertura del PDF fuente.


## M12 — Dashcam JC371
- [ ] Revisar texto, tablas e imágenes frente al DOCX y PDF fuente.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor PDF.
- [ ] Validar ubicación de montaje antes de presentarla como definitiva.


## M12 — Dashcam JC371
- [ ] Comparar las 18 secciones HTML con el DOCX y el PDF de 15 páginas.
- [ ] Revisar las 29 figuras y sus 28 imágenes WebP únicas en el contexto correcto.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor/enlace PDF.
- [ ] Confirmar que la ubicación controvertida no se presenta como definitiva.


## MAN-SOURCE-EXTRACT-SEPARATION-001 — extracción PDF/Word
- [ ] Confirmar que ninguna página PDF completa se publique como imagen.
- [ ] Comprobar extracción textual de PDF nativo y PDF escaneado mediante OCR.
- [ ] Comprobar que diagramas, iconos y señalizaciones se extraen como figuras independientes y conservan su texto integrado.
- [ ] Verificar orden de párrafos, tablas e imágenes en DOCX frente al documento original.
- [ ] Confirmar que cada imagen aparece junto a su explicación y que no existen notas de procedencia/editoriales en el contenido visible.
- [ ] Revisar carga, proporción, nitidez y ampliación a 360/390/768/1366 px.


## Resultados automatizados — MAN-SOURCE-EXTRACT-SEPARATION-001 (2026-12-03)

| Verificación | Resultado |
|---|---|
| Extracción PDF/Word y self-test | PASS |
| Cero páginas completas en artefactos | PASS |
| Orden DOCX párrafo/tabla/imagen | PASS |
| Responsive, 71 ejecuciones | PASS, 0 fallos |
| Overflow horizontal | 0 |
| Imágenes rotas | 0 |
| Imágenes sin alt | 0 |
| Navegación y teclado | PASS |
| Axe-core WCAG | Job SUCCESS; 1 violación moderada landmark-unique en M12, corrección en curso |
| Revisión manual en dispositivos físicos | Pendiente; no simulada |

M11 ST-907: dos imágenes WebP canónicas, sin duplicados; capturas revisadas a 390 y 1366 px. M12 JC371: 29 referencias y 28 WebP únicos; diagramas con rótulos conservados y capturas revisadas a 390 y 1366 px.


## M5 — herramientas, lote 2D
- [ ] Confirmar que la indicación del cúter orienta la hoja en dirección opuesta al cuerpo y al cableado interno.
- [ ] Verificar lectura y presentación de la sección en móvil y escritorio.

- [ ] M5: verificar que las precauciones de la remachadora describen las fallas por crimpeado incorrecto y la protección frente a humedad, vibración y corrosión.

- [ ] M2: comprobar en la versión física del GV300 la numeración, colores y funciones de los pines 4, 5, 7, 12, 15 y 16 contra la etiqueta/ficha de la revisión instalada.
- [ ] M2: confirmar que la nota aclara que las entradas/salidas programables no se conectan sin validar su configuración y que los cables no utilizados quedan aislados.

- [ ] M12: comprobar con lector de pantalla que las regiones de identificación, estados LED, accesorios y especificaciones se distinguen por sus nombres accesibles.


## Resultados automatizados — extracción y QA (2026-12-04, commit b92c3dd)
| Verificación | Resultado |
|---|---|
| Extracción PDF/DOCX, mapa e integradores M3/M5/M7/M11/M12/M4 | PASS — run 47254852055 |
| Auditoría de paridad Word→HTML | PASS — run 47254852055 |
| Navegación y teclado M1–M12 | PASS — run 47254852071 |
| Responsive Chromium | PASS — run 47254852071 |
| Axe-core WCAG M1–M12 | Job SUCCESS — run 47254852071; revisar informe y resultados incomplete, no equivale a cero hallazgos |
| Beta en dispositivos físicos y lector de pantalla | Pendiente; no simulada |

Artefactos publicados: fuentes-extraidas, fuentes-texto-trazabilidad, qa-visual-manual-137, qa-navigation-manual-137 y qa-accessibility-manual-137.


## M5 — coherencia de herramientas de desmontaje
- [ ] Confirmar en móvil y escritorio que la indicación de desarmadores reserva la herramienta plana a tapas/puntos de fijación compatibles y recomienda herramientas plásticas para clips de presión.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 11, auditoría Parte II)
- Archivos documentales: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE11-PARTEII.md, Plan_MAN-ELECTRICAL-CONTENT-102-LOTE11.md, Tareas_activas_33.md, auditoría/plan global, Auditoría.md y checkpoint.md.
- Hallazgo M3: falta el criterio explícito de comunicación y registro en OT de anomalías de funciones eléctricas. Backup exacto M3 creado antes de cualquier cambio de producción.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (lote 11: implementación M3)
- Archivo modificado: modulos/modulo3.html, bloque «VI. Aspectos y funcionalidades».
- Cambio: un párrafo para revisar las funciones disponibles y comunicar/registrar anomalías en la OT.
- Imágenes, otras secciones y scripts permanecen sin cambios. Comparación/QA pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 12, auditoría Parte III)
- Archivos: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE12-PARTEIII.md, Plan_MAN-ELECTRICAL-CONTENT-102-LOTE12.md, tareas, checkpoint y registros globales.
- Hallazgo M4: falta recomendación de distribución de componentes del arnés; backup exacto de M4 creado antes de cualquier cambio de producción.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre lote 11)
- Cierre de M3 §VI «Aspectos y funcionalidades»: una inserción, cero eliminaciones; imágenes preservadas.
- QA en fc28b98: HTML5 154 informativos/0 errores/0 warnings; CSS 0 errores; responsive 136/136 PASS; navegación/teclado 200/200 PASS; axe 26 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages build/deploy SUCCESS.
- Code Review favorable.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (lote 12: implementación M4)
- Archivo modificado: modulos/modulo4.html, bloque «Distribución, tendido y protección del cableado».
- Cambio: un párrafo para evitar concentrar unidad GPS, alimentación, conexiones, relé y botón de pánico en una sola zona o detrás de un panel.
- Sin ubicaciones concretas, instrucciones de ocultamiento ni cambios de cableado. Comparación/QA pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre lote 12)
- Archivo modificado: `modulos/modulo4.html`, bloque «Distribución, tendido y protección del cableado».
- Cambio: una inserción, cero eliminaciones; respaldo M4 `384074acaf23c57fd5f9e322203ec141c1005c9f`.
- Code Review favorable. QA: HTML5 0 errores/0 warnings; CSS 0 errores; responsive 136/136; navegación/teclado 200/200; axe 0 violaciones/0 críticas-serias (REVIEW por incomplete). Jobs de Actions SUCCESS.
- No se declara despliegue Pages nuevo. main sin cambios.

## 2026-12-05 — MAN-DEV-RESOURCE-EFFICIENCY-001
- Se incorpora a `Normas_repositorio.md` un procedimiento para reducir consumo de memoria durante consultas, descargas y análisis de QA, sin omitir verificaciones ni degradar criterios de aceptación.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 13)
- Fuente: Parte IV §5.5; destino: M2 §2.3.1 «Botón de pánico».
- Hallazgo: faltan tres ubicaciones orientativas presentes en la fuente. Auditoría y plan registrados; sin cambios productivos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre auditoría lote 13)
- M2 §2.3.1 ya contiene las cuatro ubicaciones del botón de pánico de Parte IV §5.5. El hallazgo inicial se corrigió tras leer el bloque completo; no hubo cambios productivos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 14)
- Fuente: Parte III §2.5; destino: M4 4.1. Se registra la brecha del criterio general de selección de calibre/aislamiento. Valores específicos 16/22 y color café quedan sujetos a validación técnica; no hay cambios productivos en este commit.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (implementación lote 14)
- Archivo: `modulos/modulo4.html`, panel 4.1. Dos líneas añadidas, cero eliminadas. Backup M4: `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`.
- Cambio: criterio general de calibre según corriente/especificaciones, aislamiento adecuado y no sustitución por conductor de menor capacidad. Calibres 16/22 y color café no migrados sin validación específica. QA pendiente.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre auditoría lote 15)
- Parte IV §5.3 y §6.2–6.5 revisados. Se excluyen asignaciones de cables/pines y procedimientos de corte no validados para modelo/arnés/vehículo; M7 conserva validación OEM y métodos no invasivos. Sin cambios productivos.


## 2026-12-05 — cierre lote 14 M4
- QA HTML5, CSS, JS, responsive 136/136, navegación 200/200 y axe finalizados; responsive y navegación PASS, axe 0 violaciones/0 críticas-serias (REVIEW por incomplete). Code Review favorable.
- Backup M4 `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`; diff dos inserciones, cero eliminaciones. Pages no ejecutado.


## 2026-12-05 — hito MAN-ELECTRICAL-CONTENT-102 Partes I–IV
- Bloques cotejados de Partes I–IV: cubiertos o con exclusiones técnicas documentadas. Lotes 1–15 registrados.
- Próxima fase: Partes V–VII y medios, sin repetir auditorías cerradas.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001
- Auditoría de `main.js`, `navigation.js`, CSS y estructura de acordeones completada. Se registra la ausencia de avance automático y el diseño de preservación de navegación/ARIA. Implementación pendiente.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001
- Preparada lógica de avance automático en main.js y ampliación de navigation-manual.cjs. Backups exactos registrados. Code Review y QA pendientes.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001 (corrección de hash)
- QA detectó un caso límite de hash directo por IDs dinámicos. main.js re-sincroniza tras DOMContentLoaded mediante requestAnimationFrame; navigation.js no se modifica. QA rerun pendiente.


## 2026-12-05 — cierre MAN-UX-ACCORDION-AUTONEXT-001
- Autoavance de acordeones implementado y QA completo: navegación 213/213, responsive 136/136, axe 0 violaciones/0 críticas-serias (REVIEW por incomplete), HTML5/JS/CSS correctos. Code Review favorable. Fix de hash directo incorporado; no se modificó navigation.js ni CSS. Pages no ejecutado.


## 2026-12-05 — compactación de checkpoint
- checkpoint.md reducido de 254 a 30 registros; 224 archivados. checkpoint_historico.md queda con 938 registros. Se eliminaron solo 3 bloques exactamente duplicados; todo contenido único preservado. Backups íntegros registrados en Auditoria_checkpoint.md.


## 2026-12-05 — delimitación del archivo checkpoint
- Se añadió un marcador MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 para separar el histórico previo de los 224 registros trasladados; checkpoint activo permanece en 30.


## 2026-12-05 — inicio MAN-UX-EDITORIAL-MOCKUPS-001
- Auditoría estructural y visual inicial de M1–M12; inventario editorial y plan de prototipo registrados. Sin cambios en módulos de producción.


## 2026-12-05 — prototipo editorial M1–M12
- Creado Mockup_Editorial_M1-M12.html independiente; QA HTML5, accesibilidad y responsive/navegación ampliado. Sin cambios en módulos de producción.


## 2026-12-05 — ajuste de prueba del mockup editorial
- El escenario de autoavance ahora activa explícitamente el primer acordeón mediante cierre/reapertura antes del scroll. Sin cambios a main.js ni a módulos de producción.


## 2026-12-05 — cierre MAN-UX-EDITORIAL-MOCKUPS-001
- Prototipo editorial validado: navegación 230/230, responsive 136/136, axe 28 escaneos sin violaciones; HTML5 0 errores. Sin cambios en módulos de producción.


## 2026-12-05 — MAN-UX-CONSOLE-101
- Ampliada la trazabilidad de errores de consola en todas las rutas del harness responsive; reporte JSON/Markdown incluye ubicación y origen cuando está disponible. Sin cambios productivos.


## 2026-12-05 — fix de instrumentación M7
- Corregida la inicialización de los arreglos de errores de consola en la verificación especial de embeds M7. QA completo pendiente de repetición.


## 2026-12-05 — reejecución MAN-UX-CONSOLE-101
- Responsive Chromium 136/136 PASS, 0 incidencias; navegación 230/230; axe 28 escaneos, 0 violaciones. Se corrige el fallo de inicialización del bloque M7.
- Se añade una salida compacta de diagnósticos de consola al log CI para validar la procedencia sin descargar el artefacto visual de gran tamaño.


## 2026-12-05 — norma visual-first y cierre MAN-UX-CONSOLE-101
- Se incorpora a `Normas_repositorio.md` el flujo de implementación visual-first: inspección directa de código/contenido, mockups basados en estilos reales, revisión de proporciones/alineación/responsive y QA automatizado proporcional al riesgo, sin repetir suites completas innecesariamente ni reducir calidad.
- MAN-UX-CONSOLE-101 cerrada con run 47520500769: responsive 136/136, navegación 230/230, axe 28 escaneos/0 violaciones. El único error de consola observado en M7/768 se atribuye con evidencia al reproductor externo YouTube (línea 5163, columna 0), no al manual.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 16
- Cotejo final de Partes V–VII contra M2–M9, sin duplicar lotes 4, 6, 8 y 9 ni auditorías previas de periféricos/medios.
- M4 §4.4.2 incorpora verificación de indicadores del GPS según documentación del modelo/servicio, sin universalizar secuencias LED. Sin cambios visuales ni de estilos.
- Se documenta como pendiente operativo el detalle de fotografías Tracklink/ControlCar hasta cotejar formularios vigentes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, adenda de evidencias por servicio
- Parte VII §8.3 cotejada con la fuente primaria; M4 §4.4.7 incorpora requisitos fotográficos resumidos y diferenciados para Tracklink y ControlCar.
- Se agrega tratamiento de evidencia restringida: IMEI/SIM, formularios, ubicación precisa del GPS y del botón de pánico solo por canales internos autorizados; no se publican fotos sensibles ni plantillas no verificadas en el repositorio público.
- Inspección estática focalizada; sin cambios de CSS/JS ni suite completa innecesaria.


## Cierre de adenda fotográfica — validación puntual (2026-12-05)
- Run HTML5 `47522222484`, commit `53c1195183bddbd61fa5a035e60410cc669365e4`: Nu HTML Checker exit 0; 154 mensajes informativos, 0 errores y 0 warnings. CSS tinycss2: 0 errores.
- El job `html5-conformance` terminó SUCCESS. El alcance del validador incluyó index, M1–M12 y el mockup editorial.
- No se ejecutó una suite responsive/axe adicional para esta modificación exclusivamente textual. El workflow visual iniciado por el push no se usa como criterio de aceptación de esta adenda.
- Lote 16 queda COMPLETADO en su alcance documental y de validación HTML5; quedan aparte las pruebas físicas/Beta y las validaciones OEM de medios excluidos.
- Integridad del árbol: el commit intermedio `429b5b6` se creó con una base de árbol incorrecta y generó una instantánea incompleta. Se restauró inmediatamente con `53c1195`, usando el árbol completo de su padre. La comparación entre `7dc4b80` y `53c1195` confirma únicamente seis archivos modificados; todos los demás archivos del repositorio están presentes. La rama `main` no fue modificada.


## 2026-12-05 — MAN-SOURCE-EXTRACT-IDEMPOTENCE-004
- Se corrige el integrador ST-907 para reconocer la figura de arnés vigente en M11 y se hace consistente el modo `[parity-only]` para omitir también los integradores ST-907, Dashcam y motocicletas.
- El fallo anterior ocurrió después de extraer/inventariar fuentes sin errores y antes de cualquier commit automático; no se modificó producción.


## 2026-12-05 — cierre MAN-ELECTRICAL-CONTENT-102
- Se cierra el cotejo y migración documental general segura de Partes I–VII (lotes 1–16). Contenido general integrado sin duplicar bloques existentes; exclusiones OEM, licencias y evidencia sensible documentadas.
- Último cambio M4 §4.4.7 validado con HTML5: 154 info, 0 errores, 0 warnings; CSS 0 errores. Beta física/lector de pantalla y validaciones OEM quedan separadas.


## 2026-12-05 — cierre MAN-SOURCE-EXTRACT-IDEMPOTENCE-004
- Run 47522657129 SUCCESS: compilación Python/self-test PASS, extracción y mapeo SUCCESS, inventario 645 filas/0 errores y paridad Word→HTML de 35 bloques.
- Los integradores productivos M3/M5/M7, ST-907, Dashcam y motocicletas fueron omitidos por el modo `[parity-only]`; sin escrituras ni commits automáticos.


### QA final del cambio M4 §4.4.7 — run 47522222483
- Responsive Chromium: SUCCESS, `QA PASS: 136 ejecuciones; 0 incidencias`.
- Navegación/teclado: SUCCESS, `230/230`.
- axe-core: SUCCESS, 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios. El informe mantiene estado REVIEW por comprobaciones incomplete; no se declara certificación WCAG global.
- HTML5 run 47522222484: SUCCESS, 154 informativos, 0 errores, 0 warnings; CSS tinycss2 0 errores.
- Pages build/deploy run 47522221647: SUCCESS.
- Artefacto visual de 244,980,691 bytes no descargado; se conservaron logs compactos y resultados resumidos.


## 2026-12-05 — Beta manual M4, indicadores y evidencia fotográfica
- Se añadieron puntos de revisión física/editorial para M4 §4.4.2, §4.4.6 y §4.4.7, incluida la protección de IMEI/SIM, formularios y ubicaciones sensibles. Las pruebas permanecen pendientes; no se marcan como ejecutadas.


## 2026-12-05 — inicio MAN-UX-DASHCAM-ALT-016
- Auditoría visual individual de siete imágenes de M12 con alt genérico; se prepara corrección exclusivamente de atributos alt. No se modificarán assets ni contenido técnico.
- Se registra aparte la necesidad de confirmar si los datos visibles en el formulario de ejemplo son sintéticos; no se reproducen valores ni se alteran bytes en esta tarea.


## 2026-12-05 — MAN-UX-DASHCAM-ALT-016 (implementación)
- Se actualizan siete atributos `alt` en `modulos/modulo12.html` para describir los elementos visibles de las figuras de accesorios, cámaras, esquema de habitáculo, caja de fusibles, vehículo pesado y formulario.
- No se modifican imágenes, rutas, estructura, estilos, orden ni contenido técnico. Comparación normalizada contra el blob previo confirma que solo cambiaron atributos `alt`.
- Code Review y QA HTML5 puntual pendientes. La confirmación/anonimización del formulario queda fuera de alcance.


## 2026-12-05 — MAN-UX-DASHCAM-ALT-016, QA parcial
- HTML5 run 47523880589 SUCCESS: 154 info, 0 errores/0 warnings; JS syntax PASS; CSS 0 errores. Navegación/teclado 230/230 PASS; axe 28 escaneos, 0 violaciones/0 críticos-serios (REVIEW por incomplete); Pages run 47523880259 SUCCESS.
- Responsive run 47523880703 permanece en ejecución; no se declara PASS hasta su conclusión. Diff M12 limitado a siete atributos alt; siete assets preservados.

## 2026-12-05 — MAN-IMG-GROUPS-AUDIT-003, reauditoría M3
- Inspección visual de las imágenes 21/22 de M3 confirma que representan vistas complementarias del vehículo y deben permanecer en pareja horizontal. CSS actual conserva proporción, altura 260 px, foco, scroll interno y ayuda móvil. Sin cambios productivos.
- El inventario de secuencias del informe anterior no coincide con las clases actuales; se inicia re-inventario de bloques consecutivos en M2/M4/M5/M7.


## 2026-12-05 — inicio MAN-IMG-GROUP-ORDER-004
- Auditoría de M2 confirma que la figura marcada IMAGEN 3 aparece antes de la composición IMAGEN 1/2. El DOCX fuente y su texto extraído establecen el orden 1/2→3.
- Se autoriza únicamente mover los dos bloques de imagen en `modulos/modulo2.html`; sin cambios de contenido técnico ni assets.


## 2026-12-05 — MAN-IMG-GROUP-ORDER-004 (implementación)
- Se corrige el orden de las figuras del conector GV300 en M2 para respetar la fuente: IMAGEN 1/2 antes de IMAGEN 3. El diff se limita al movimiento de dos contenedores; sin cambios en assets ni contenido técnico.
- Code Review y QA HTML5/Chromium/Pages pendientes.


## 2026-12-05 — cierre MAN-UX-DASHCAM-ALT-016
- HTML5 SUCCESS (154 info/0 errores/0 warnings), JS PASS, CSS 0 errores; navegación 230/230; responsive 136/136 sin incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages build/deploy SUCCESS.
- Seguimientos externos: Beta físico/lector de pantalla y confirmación de que los datos visibles en el formulario son ficticios o deben anonimizarse.

## 2026-12-05 — MAN-IMG-GROUP-ORDER-004, QA inicial
- HTML5 run 47524748899 SUCCESS; Chromium responsive/navegación/axe run 47524748894 en ejecución.


## 2026-12-05 — MAN-IMG-GROUP-ORDER-004 y MAN-IMG-GROUPS-AUDIT-003
- M2 GV300: orden 1/2→3 corregido; HTML5 SUCCESS; responsive 136/136 sin incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- Revisión manual de secuencias M2/M3/M4/M5/M7 completada; grupos coherentes, sin otros cambios de CSS/JS. M3 grupo 14/15 conserva 10 px de scroll interno para preservar legibilidad.

## 2026-12-05 — MAN-UX-009 y MAN-UX-RESP-098
- TOC de portada validado en navegador: 230/230 pruebas de navegación/teclado; 12 grupos del índice y enlaces profundos verificados; Pages SUCCESS.
- Harness responsive ampliado: 136/136, 0 incidencias. Artifact de 245 MB no descargado; logs revisados y limitación documentada.


## 2026-12-05 — inicio MAN-UX-011
- Captura de portada a 360 px revela que el título ocupa tres líneas; 768 y 1366 px cumplen dos líneas centradas. Se autoriza ajuste tipográfico móvil mínimo, sin tocar HTML.


## 2026-12-05 — MAN-UX-011 implementación
- Se reduce el tamaño del H1 solo en la media query móvil para mantener «Manual de capacitación» en una línea y «Técnica» en la segunda. Diff limitado a un valor CSS; QA visual pendiente.


## 2026-12-05 — MAN-UX-011, segunda iteración
- La primera reducción de fuente no evitó que el título se dividiera en tres líneas a 360 px. Se amplió el ancho del H1 móvil 32 px, con márgenes laterales simétricos y `white-space:nowrap`; QA visual pendiente.


## 2026-12-05 — cierre visual MAN-UX-010/011
- Capturas index 360/768/1366 del artifact qa-navigation-manual-207 confirman el título en dos líneas centradas y la portada compacta; navegación/teclado 230/230 PASS.
- CSS/HTML5 SUCCESS; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS. Responsive suite global run 47526513791 sigue en curso.


## 2026-12-05 — cierre MAN-UX-011
- La segunda iteración del H1 móvil mantiene «Manual de capacitación» en una línea y «Técnica» en la segunda; capturas 360/768/1366 revisadas.
- HTML5/CSS SUCCESS; navegación 230/230; responsive 136/136, 0 incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.


## 2026-12-05 — transferencia a Beta MAN-UX-010/011 y M2
- Actualizada `Pruebas_Beta_Manual.md` con verificación de título de portada en 360/390/768/1366 y orden de figuras 1/2→3 de M2. QA automatizado de commit 3db59: HTML5/CSS/Pages SUCCESS; navegación 230/230; responsive 136/136 sin incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete). Pruebas físicas/lector de pantalla pendientes.


## 2026-12-05 — inicio ajuste de matriz MAN-UX-012
- El baseline responsive de 136 ejecuciones usa siete anchos y no cubre exactamente la matriz solicitada. Se autoriza sustituirlos por 320/360/390/430/768/850/1024/1440, total previsto 148.


## 2026-12-05 — MAN-UX-012 implementación de matriz
- `scripts/qa/visual-manual.cjs` actualizado a ocho anchos productivos 320/360/390/430/768/850/1024/1440; checks desktop ahora verifican 1440. Total esperado 148 ejecuciones; QA pendiente.


## 2026-12-05 — cierre MAN-UX-012 matriz responsive
- Harness M1–M12 actualizado a 320/360/390/430/768/850/1024/1440; run 47527518399 SUCCESS: 149 ejecuciones, 0 incidencias. Navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete).
- Artifact visual de 251,658,240 bytes no descargado; logs y resumen revisados. Beta físico/orientación/zoom/lector de pantalla pendiente.


## 2026-12-05 — inicio MAN-UX-CSS-103
- Auditoría de UX013-B detecta que tinycss2 solo valida sintaxis; falta lint semántico objetivo para la única hoja `assets/css/style.css`. Se registra integración Stylelint temporal de CI, sin reglas de formato ni cambios productivos especulativos.


## 2026-12-05 — MAN-UX-CSS-103, incidencia del primer CI
- Stylelint se ejecutó, pero emitió JSON por stderr; el parser leyó stdout vacío y falló. El workflow ocultó el fallo al salir con el código 0 del linter. Se registra como incidencia de instrumentación; el QA no se considera aprobado. Se corrige captura de ambos canales y propagación de errores.


## 2026-12-05 — cierre MAN-UX-CSS-103
- Stylelint 16 agregado a `qa-html5-manual.yml` con nueve reglas semánticas; el informe JSON se captura desde stdout/stderr y los fallos de parseo/lint detienen el job. Run 47540902420 SUCCESS: 1 CSS, 0 warnings, 0 opciones inválidas, 0 parse errors.
- Nu HTML Checker 154 info/0 errores/0 warnings; tinycss2 0 errores; JS 3/3 PASS. CSS productivo sin cambios.


## 2026-12-05 — inicio MAN-UX-JS-104
- Auditoría de UX013-B detecta que `node --check` valida sintaxis de los tres scripts, pero no lint estático. Se registra integración ESLint temporal en CI con reglas objetivas, sin autofix ni cambios de producción.


## 2026-12-05 — MAN-UX-JS-104, primer lint
- ESLint run 47541219512 detectó únicamente dos globals estándar de navegador no declaradas en config: CSS y DOMParser en navigation.js. Inspección confirma usos legítimos; sin cambios productivos. Se ajusta configuración y se repite.


## 2026-12-05 — cierre MAN-UX-JS-104
- ESLint 9 integrado en `qa-html5-manual.yml` con reglas objetivas y globals explícitas. Run 47541337201 SUCCESS: 3 archivos, 0 errores/0 warnings/0 fatales. No se modificaron scripts productivos.
- Se mantienen node --check, Stylelint, tinycss2 y Nu HTML Checker; todos PASS. CSS/JS productivos intactos.


## 2026-12-05 — inicio MAN-UX-A11Y-105
- Auditoría del harness axe detecta que el log imprime el array de escaneos como `[object Object]` y el Markdown no agrega reglas incomplete. Se registra corrección de observabilidad, sin modificar criterios ni resultados de accesibilidad.


## 2026-12-05 — MAN-UX-A11Y-105, incidencia de sintaxis
- El primer workflow run 47541663899 no llegó a ejecutar axe: SyntaxError en accessibility-manual.cjs por secuencia literal `\\n` insertada entre sentencias console.log. Se registra como defecto del harness; corregir y repetir.


## 2026-12-05 — cierre MAN-UX-A11Y-105
- El resumen axe usa `report.scans.length` y agrega reglas incomplete por ID/páginas/anchos/nodos, sin descargar artifact grande. Run 47541808858 axe SUCCESS: 28 escaneos, 0 violaciones/0 críticas-serias; color-contrast 36 nodos en M10/M12/M2/M8/editorial-mockup; frame-tested 8 nodos en M7. REVIEW conservado.
- Primer SyntaxError del harness corregido; no hay cambios productivos. Navegación SUCCESS; responsive del run aún en ejecución.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 19 / Parte V
- Archivo: `modulos/modulo7.html`, panel 7.5.
- Cambio: se amplían los criterios de lectura de alimentación de bomba (tradicional, tipo ignición y temporizada) y localización de fusibles/relés de ignición; se documenta el ejemplo Ford Territory 2025 (RY02 y F29 10 A) con alcance específico.
- No se modificaron CSS, JavaScript, otros módulos ni diagramas. No se agregaron pinouts, colores ni instrucciones de corte exploratorio.
- Medios originales inspeccionados; image5/image6 excluidas por marca de agua. La integración de image15–17 permanece pendiente.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 20 / Parte V
- M7 §7.5 amplía bloqueo de arranque y motocicletas: START frente a alimentación del switch, localización orientativa de fusilera, Kill Switch, señal Shock, EFI y precauciones de acceso.
- Se documenta Honda Africa Twin 2022 FUEL PUMP 10 A como ejemplo exclusivo del modelo/año.
- Sin pinouts, colores, procedimientos de corte ni cambios en CSS/JS/otros módulos. Imágenes pendientes de validación e integración.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 21 / Parte VII
- M9 incorpora §9.4 Desinstalación del dispositivo GPS y §9.5 Reactivación del servicio GPS.
- Se añadieron localización, identificación de accesorios, restauración de circuitos, pruebas, OT, evidencia, notificación a Monitoreo, evaluación de unidad, REC, reprogramación autorizada y cierre.
- Se actualiza la matriz de trazabilidad. IMEI/SIM y evidencia fotográfica sensible quedan restringidos a sistemas corporativos internos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 22 / Parte VII
- M4 §4.4.1 amplía las pruebas manuales con comunicación y posicionamiento GNSS, y registro por función instalada/no aplicable.
- Se aclara que los LEDs no acreditan ubicación y que la prueba manual no sustituye la validación remota de Monitoreo.
- Sin pruebas invasivas, cortes, puentes, cambios CSS/JS ni otros módulos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 23 / Parte VII
- M8 §8.4.5 añade una nota de autodescarga de 24–48 h condicionada a procedimiento de banco y autorización OEM.
- Se advierte que desconectar la batería del vehículo puede afectar módulos y memorias; la caída de tensión no es diagnóstico definitivo.
- Las tablas y comparaciones ya presentes no se duplicaron.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 24 / Parte VII
- M4 §§4.4.2–4.4.4 amplía tendido y protección del arnés, seguridad de conectores, reinstalación de paneles y comprobación de mecanismos.
- Sin cambios CSS/JS, imágenes ni diagramas; validación física pendiente.


## 2026-12-05 — reconciliación de trazabilidad Parte VII (lotes 21–24)
- Se agrega una sección de estado vigente en la matriz para pruebas manuales, documentación, Monitoreo, ocultamiento, reinstalación, desinstalación, reactivación y diagnóstico de batería.
- Se conservan los registros históricos; se separan los elementos implementados de los bloqueados por OEM y de las pruebas Beta pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 25 / Parte VII
- M4 §4.4.8 incorpora criterios de aceptación de instalación en norma; §4.4.6 aclara que una prueba obligatoria pendiente impide declarar la instalación aprobada.
- Sin cambios CSS/JS ni diagramas.


## 2026-12-05 — cierre documental lote 25
- Matriz de trazabilidad Parte VII 305–366 actualizada a implementado en M4 §§4.4.1–4.4.8.
- Lista Beta incorpora revisión del criterio de aceptación; sigue pendiente de ejecución manual.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 26 / Parte VII
- M8 §8.3 añade flujo seguro para vehículo que no arranca después de una prueba de bloqueo: detener, registrar, identificar fusible OEM, verificar de forma adecuada y escalar.
- Se excluyen pinout 87a e inversión genérica de terminales; no se permiten puentes ni fusibles de mayor capacidad.


## 2026-12-05 — reconciliación de trazabilidad lotes 25–26
- Parte VII 305–366 pasa a implementado en M4 §4.4.8.
- Parte VII 515–592 refleja el nuevo flujo seguro de no-arranque en M8 §8.3; pinout 87a e inversión genérica permanecen excluidos.
- Lista Beta actualizada; pruebas físicas pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 27 / PDF páginas 63–68
- M7 §7.5 añade flujo de localización documental del fusible/relé de bomba y relación con la caja/arnés.
- Se restringe continuidad a circuito desenergizado y procedimiento OEM; se excluyen pruebas exploratorias, colores y cortes genéricos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 28 / PDF páginas 74–76
- M9 §9.1 concreta la restricción de GPS convencional para motocross 2T sin alimentación DC/batería adecuada y orienta al servicio GPS Móvil.
- Sin pinouts ni instrucciones de corte.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 29 / PDF páginas 97–98
- M4 §4.4.6 incorpora mensaje modelo para solicitar pruebas a Monitoreo y la referencia de ubicación/puntos cercanos para validar GNSS.
- Se mantiene la restricción de datos sensibles a canales autorizados.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 30 / PDF páginas 109–115
- M8 §§8.2–8.3 incorpora reemplazo preferente por REC, diagnóstico de señal IGN/movimiento falso, botón de pánico y causas externas al GPS.
- Se mantiene la derivación de fallas externas y la restricción de intervenir solo bajo procedimientos autorizados.


## 2026-12-05 — reconciliación de cobertura PDF páginas 63–115
- Se agrega mapa de cobertura para M7, M9, M4 y M8, con bloqueos OEM y medios pendientes identificados.
- Se actualiza el registro de tareas y Beta; pruebas físicas no ejecutadas.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-I-001 / precisión GNSS y glosario
- M1 §1.1.2 corrige la explicación de triangulación por trilateración y aclara el papel de las señales satelitales y constelaciones GNSS.
- Se precisa que A-GPS aporta datos de asistencia, sin sustituir el cálculo satelital, y se agregan términos técnicos al glosario.
- Se refuerza el manejo autorizado de IMEI e ICCID. Sin cambios CSS/JS ni cableados.

## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-001 / capacidades y seguridad de conectores
- M2 detalla cuatro grupos de capacidades de los equipos GPS y aclara que dependen de modelo, accesorios, configuración y servicio.
- Se elimina la recomendación general de suprimir el conector GV75W para empalmar directamente y se sustituye por escalamiento y repuesto/procedimiento aprobado.
- Se elimina la secuencia universal de conexión basada en color para GV58LAU; se remite a la ficha técnica de la revisión exacta.

## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-001 / multímetro digital
- M5 diferencia correctamente las condiciones para medir resistencia/continuidad y corriente.
- Se incorpora procedimiento seguro de medición de consumo en serie, límites del instrumento y advertencia contra conectar el amperímetro en paralelo con la batería.

## 2026-12-05 — MAN-MEDIA-FUEL-IGNITION-001 / trazabilidad visual
- Se identifican en los medios originales de Parte V las figuras Ford Territory 2025 (RY02 y F29 10 A) y Honda Africa Twin 2022 (FUEL PUMP 10 A).
- M7 incorpora contexto textual restringido a esos modelos/años; se mantiene pendiente la publicación de los binarios.
- La fotografía image17 queda retenida hasta confirmar su correspondencia con el esquema. No se usan recreaciones.


| 2026-12-03 | scripts/integrar_st907_sin_pdf.py, modulos/modulo11.html, assets/images/st907_referencia_arnes.webp, assets/images/st907_orden_trabajo.webp, checkpoint.md | MAN-SOURCE-MIGRATION-NO-PDF-003 | Se reemplazan figuras de página completa por medios DOCX independientes y se conserva el texto operativo en HTML. QA pendiente. |


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |


| 2026-12-03 | modulos/modulo4.html, assets/images/moto_*.webp, Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md | MAN-WORD-MIGRATION-002-PARTE-IV-MOTO | Se incorpora la configuración de relé para motocicletas con pulso negativo y dos figuras originales; aplicación condicionada al modelo. QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-05 — M7: explicación de lectura de referencias de fusibles
- Se amplía el ejemplo Ford Territory 2025 con una secuencia de lectura de RY02 y F29 (10 A), distinguiendo tabla de relés y esquema de fusibles y remitiendo a la verificación física OEM.
- Se amplía el ejemplo Honda Africa Twin 2022 para explicar la lectura de la etiqueta FUEL PUMP y el cotejo de posición/valor en documentación de la variante exacta.
- No se añaden conexiones, pinouts ni instrucciones de corte.


## 2026-12-05 — reconciliación documental MAN-MEDIA-FUEL-IGNITION-001
- Se corrigen los estados históricos de la integración de image15/image16/image31: los tres WebP ya existen en `assets/images/` y están referenciados en M7 §7.5 con alt y pie.
- Se actualizan la matriz de trazabilidad y la auditoría global. image17 permanece retenida; image5/image6 excluidas.
- La revisión fue estática; la aceptación visual Beta en navegador móvil/escritorio y dispositivos reales sigue pendiente.


## 2026-12-05 — reconciliación de verificación estática Beta M1/M2/M5/M7/M11
- Se actualizaron las listas Beta para separar verificaciones de contenido/markup observables en el repositorio de pruebas visuales o prácticas que requieren navegador y dispositivos reales.
- M1: GNSS/trilateración, GSM/LTE, A-GPS e identificadores IMEI/ICCID/canales autorizados verificados estáticamente.
- M2: capacidades dependientes de configuración, tratamiento del conector GV75W dañado y remisión del GV58LAU a ficha técnica exacta verificados estáticamente.
- M5: condiciones de resistencia/continuidad, medición de corriente en serie, límites del multímetro y devolución de punta al borne de voltaje/resistencia verificados estáticamente.
- M7/M11: se mantienen separados los checks estáticos de los de navegador real. Responsive visual, legibilidad y práctica supervisada siguen pendientes.


## 2026-12-05 — reconciliación de trazabilidad MAN-ELECTRICAL-CONTENT-102, lotes 27–30
- Se actualiza la matriz para reflejar la integración de las figuras originales image15/image16/image31 en M7 §7.5 y corregir estados históricos de binarios pendientes.
- Se registra la implementación textual ya documentada en M9 §9.1 (lote 28), M4 §4.4.6 (lote 29) y M8 §§8.2–8.3 (lote 30), sin declarar pruebas físicas.
- Se mantienen pendientes la aceptación visual real, validación OEM de pinouts/diagramas y estados LED por modelo/firmware; image17 sigue retenida y image5/image6 excluidas.


## 2026-12-05 — auditoría estática M3 §3.1.3 / aseguramiento del área
- Se localiza en el HTML el bloque de preparación del área, cinco verificaciones previas y la infografía asociada; la matriz deja de clasificar V.3 como no localizado.
- Se actualiza la lista Beta para separar presencia estática de cotejo DOCX, validación de figura, presentación responsive y práctica real, que siguen pendientes.
- No se modifica contenido productivo ni se declara paridad con la fuente sin cotejo.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-002 / unidades descontinuadas
- M2 amplía la definición de unidad descontinuada para incluir la obsolescencia de tecnología de comunicación, con el ejemplo contextual de redes 2G en zonas con apagón tecnológico.
- Se conserva el criterio de reemplazo por modelo vigente y el reporte a Central de Monitoreo y a un superior; el cambio productivo se limita a un párrafo.
- Auditoría, plan, respaldo y checks estáticos Beta registrados.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-003 / guía rápida GV300
- M2 indica cotejar el arnés con la infografía lateral de la unidad antes de energizar y confirmar cada asignación con etiqueta/ficha técnica de la variante y revisión exactas.
- No se modifican tablas, pinouts, colores, imágenes ni especificaciones; se mantiene el aislamiento individual de conductores no utilizados.
- Auditoría, plan, respaldo y checks estáticos Beta registrados; validación eléctrica OEM sigue pendiente.


## 2026-12-05 — reconciliación de herramientas Parte I, III / M5
- La matriz se actualiza para reflejar la cobertura existente de multímetro digital y probador de línea en M5, incluidas sus funciones y precauciones.
- Se documenta la diferencia técnica frente a la redacción imprecisa de la fuente sobre medición de corriente/resistencia: continuidad/resistencia con circuito desenergizado y corriente en serie.
- La práctica supervisada con instrumentos reales permanece pendiente; no se declara aceptación física.


## 2026-12-05 — reconciliación M3 §3.1.4 / aproximación inicial
- Se actualiza la matriz para reflejar la cobertura textual ya presente de atención en taller/domicilio, saludo, presentación, solicitud de llaves y documentos del vehículo.
- La lista Beta distingue el contenido HTML verificado del cotejo visual de la infografía y la recepción práctica, que siguen pendientes.


## 2026-12-05 — reconciliación M3 / procedimiento de encendido
- Se documenta la cobertura existente del arranque con llave mecánica, el procedimiento Smart Key dependiente del fabricante, la aplicación de freno/embrague cuando corresponda y el registro de testigos persistentes.
- Se evita generalizar una secuencia fija de pulsaciones Smart Key. La inspección del resto de V.4–V.8 y la práctica real siguen pendientes.


## 2026-12-05 — M3 / advertencia de no desconectar batería
- M3 incorpora la regla de no desconectar la batería durante la instalación, conforme a la fuente Parte III y a `Normas_repositorio.md`.
- Se documenta el riesgo condicional de testigos en determinados modelos y el caso de algunos vehículos Honda, sin generalizar ni indicar que el técnico conduzca para apagarlos.
- Se actualizan matriz, tareas y Beta; práctica con vehículo real sigue pendiente.


## 2026-12-05 — reconciliación M4 §4.4.5 / higiene y limpieza
- Se actualiza la matriz para reflejar que M4 §4.4.5 cubre los requisitos textuales de limpieza durante y después de la instalación de Parte III, párrafos 136–161.
- La lista Beta incorpora verificaciones estáticas de contenido y mantiene pendiente la inspección de entrega en un vehículo real.


## 2026-12-05 — reconciliación M5 / identificación de conductores
- Se actualiza la matriz para reflejar la cobertura existente de coaxial, fibra óptica y conductores comunes en M5, con advertencias para líneas sensibles, sensores trenzados y SRS/airbag.
- Se mantiene pendiente la inspección visual de la figura y la práctica supervisada; no se declara aceptación física.


## 2026-12-05 — reconciliación M6 / desmontaje de paneles
- Se actualiza la matriz para reflejar la cobertura de herramientas plásticas, fijaciones ocultas, fuerza gradual, desconexión segura de periféricos, almacenamiento y reporte de daños en M6 §§6.1–6.5.
- No se incorpora la sugerencia de lubricante en aerosol de la fuente sin validación de compatibilidad. Prueba práctica y revisión visual siguen pendientes.


## 2026-12-05 — auditoría M3 §3.1.3 / figura de aseguramiento del área
- Se confirmó que M3 contiene las cinco verificaciones textuales de preparación del área.
- Se documentó la referencia de la figura fuente image16.png (SHA-256 y tamaño) y la figura WebP actualmente publicada; no se afirmó equivalencia visual porque el PNG original no estaba disponible en el artefacto ligero.
- No se descargó el artefacto completo de 181 MB y no se modificó HTML ni assets de producción. Comparación visual pendiente de extracción selectiva.


## 2026-12-05 — auditoría Parte III §2.6–2.8 / configuración de relé
- Se cotejó la configuración de relé de la fuente y se identificó que la topología genérica cambia en el ejemplo Mitsubishi L200 2025.
- Se documentó la exclusión de pines, puentes y colores sin identificación de GPS/arnés, relé, variante y diagrama OEM. M7 §7.5 conserva el criterio seguro vigente.
- No se modificó código ni contenido productivo; no se ejecutaron pruebas de código.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 / extracción selectiva M3 image16
- Se instrumenta el workflow existente para extraer únicamente `word/media/image16.png` del DOCX Parte II, comprobar SHA-256/tamaño y publicar un artifact independiente.
- Se evita descargar el artifact general de 181 MB; se usa `[parity-only]` para omitir integradores productivos. Sin cambios de producción.
- Comparación visual fuente→WebP pendiente de ejecución y revisión del artifact selectivo.


## 2026-12-05 — cierre de validación visual M3 image16
- Se extrajo únicamente `word/media/image16.png` mediante CI; run `47561905399` SUCCESS, artifact `15950236500`.
- SHA-256/tamaño del PNG coinciden con la fuente. El cotejo visual con el WebP de M3 confirma cinco bloques, textos, iconos, fotografías, marca y secuencia coincidentes.
- No se modificaron HTML, CSS ni assets productivos. La figura queda validada; aceptación responsive y práctica real permanecen en Beta.


## 2026-12-05 — MAN-MEDIA-FUEL-IGNITION-001 / extracción selectiva image17
- Se añade al workflow la extracción aislada de `word/media/image17.png` de Parte V DOCX, con verificación de SHA-256/tamaño y artifact dedicado.
- Se mantiene la fotografía excluida hasta comprobar la correspondencia exacta de variante con las figuras Ford Territory image15/image16. No hay cambios de producción.


## 2026-12-05 — cierre de cotejo visual image17 Parte V
- Extracción selectiva completada en run `47562251079` SUCCESS; artifact `15951310143`; integridad del PNG verificada.
- La fotografía muestra una caja de fusibles/relés y una flecha, pero no identifica de forma legible vehículo/variante o referencia de caja. El contexto textual Ford Territory 2025 no prueba correspondencia exacta con image15/image16.
- Decisión: mantener excluida. Sin cambios productivos; reabrir solo con evidencia OEM verificable.


## 2026-12-05 — inicio MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001
- Auditoría y plan para cotejar la figura original Parte II §V.4 image17.png contra el WebP de M3 §3.1.5.
- Fuente inventariada: 9,103,894 bytes; SHA-256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`.
- No se modifica producción; extracción visual pendiente.


## 2026-12-05 — instrumentación de extracción selectiva Parte II image17
- Archivo: `.github/workflows/extraccion-fuentes.yml`; se añade extracción del PNG original V.4 con verificación de SHA-256/tamaño y artifact independiente `parte-ii-image17-selectiva`.
- Respaldo: blob `4d7d188958280e90aff49ff7b6dcfdcab0fb7952`. Sin cambios productivos.


## 2026-12-05 — cierre de cotejo Parte II V.4 / M3 §3.1.5
- Workflow `47562891291` SUCCESS; artifact selectivo `15951076975`; PNG original verificado por SHA-256/tamaño.
- Comparación visual directa con el WebP publicado confirma título, objetivo, ilustración, ocho componentes, pertenencias y registro fotográfico en el mismo orden. Sin omisiones ni añadidos observables.
- El OCR TSV contenía texto de pasos de encendido de párrafos adyacentes; la imagen V.4 no contiene esa secuencia. Se conserva el procedimiento separado en §3.1.6/V.5.
- Sin cambios productivos. Cotejo de figura completado; Beta responsive/práctica pendiente.


## 2026-12-05 — inicio cotejo Parte II V.2 / identidad del vehículo
- Auditoría y plan para comparar image15.png original con la infografía M3 publicada.
- Tamaño/hash fuente inventariados; no se modifica producción antes de cotejo visual.


## 2026-12-05 — instrumentación selectiva Parte II image15
- Workflow `.github/workflows/extraccion-fuentes.yml`: extracción aislada de la figura de identidad del vehículo con validación estricta de SHA-256/tamaño y artifact dedicado.
- Sin cambios productivos; el commit de activación utiliza `[parity-only]`.


## 2026-12-05 — resultado parcial Parte II V.2 / identidad del vehículo
- Workflow `47563230602` SUCCESS; artifact `15950883092` extraído y PNG verificado por tamaño/SHA-256.
- Confirmada cobertura semántica de seis campos y regla de contraste/reportar discrepancias en M3. La comparación gráfica del WebP no pudo ejecutarse al no recuperarse su binario.
- No se modifica producción; cotejo visual permanece abierto.


### M3 §3.1.6 — procedimiento de encendido (Parte II V.5)
- [ ] Ejecutar extracción selectiva de image18–image24 y verificar tamaño/SHA-256 de cada original.
- [ ] Inspeccionar las cinco figuras del párrafo 239 y las dos del párrafo 245; convertir copias WMF/EMF solo para visualización.
- [ ] Comparar secuencia de llave mecánica, Smart Key, pedales y registro de testigos con M3.
- [ ] Revisar procedencia, marcas de agua y atribución de recursos.
- [ ] Confirmar que M3 no fija pulsaciones Smart Key ni aplica embrague a todos los vehículos.
- [ ] Revisar responsive y legibilidad en Beta real.


## 2026-12-05 — inicio Parte II V.5 / procedimiento de encendido
- Se registra auditoría/plan para cotejar siete figuras originales (image18–image24) con M3 §3.1.6.
- Se añade extracción selectiva con validación estricta de bytes/SHA-256 y artifact dedicado. Sin cambios productivos.


## 2026-12-05 — reversión de instrumentación V.5
- El workflow modificado falló antes de crear jobs; no hay artifact V.5 disponible.
- Se restaura `.github/workflows/extraccion-fuentes.yml` al blob conocido como válido `a1f2f882bcf9099e5faa67d750a9edc2c26be015`.
- Auditoría/plan V.5 permanecen abiertos; no hay cambios productivos.


## 2026-12-05 — MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001
- Archivo: `modulos/modulo2.html`, bloque GV58LAU, lista de código de colores.
- Se añade al conductor rojo el rango 8–32 V registrado en la tabla 4 de Parte I, con confirmación de etiqueta y ficha técnica de la revisión exacta.
- Diff: una frase. Respaldo previo blob `0273c2f491102fe0b8b45c172f0004f8bc6d76e1`. Se documenta discrepancia de fuente «GV50Lau»/«GV58LAU» sin corregirla por inferencia.


## 2026-12-05 — MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001
- Reconciliación de Parte II V.6–V.8 con M3: las instrucciones de inspección de testigos, revisión de funciones eléctricas y registro de anomalías ya están presentes. Sin cambios productivos.
- Se registraron hashes de medios y duplicados para evitar migración repetida. Paridad visual pendiente.



## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102-PARTEII-V5 / revisión estática
- Se inspeccionó M3 §3.1.6 y se confirmó cobertura textual de freno de estacionamiento, posición P/neutral, llave mecánica START, Smart Key según fabricante y registro de testigos persistentes.
- Una presentación derivada muestra una secuencia Smart Key concreta que difiere de la redacción conservadora de M3. No se cambia producción; resolver contra el DOCX primario y las siete figuras image18–image24.
- Se abandona la dependencia de GitHub Actions para la extracción; las ejecuciones anteriores fallaron antes de crear jobs. El cotejo visual primario sigue abierto.


## 2026-12-05 — MAN-WORD-MIGRATION-002-PARTEII-V6-V8 / revisión visual secundaria
- Se inspeccionaron las diapositivas 9–10 de la presentación derivada: panel de testigos, diagrama interior y grupos de funciones del vehículo.
- Los grupos temáticos se corresponden con el texto y referencias de M3; se mantiene pendiente el cotejo directo de los originales DOCX image25–image30. Sin cambios productivos.



## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102-PARTEII-V2 / referencia secundaria
- Se inspeccionó la diapositiva 4 de la presentación derivada: marca, modelo, color, año, placa y VIN, con regla de comparación y reporte de discrepancias.
- M3 §3.1.6.1 contiene los seis campos y exige detener recepción, registrar/reportar y confirmar antes de intervenir.
- Se mantiene pendiente el cotejo primario image15 del DOCX contra el WebP M3; no se copian datos de ejemplo ni se sustituye el recurso.



## 2026-12-05 — cierre visual Parte II V.2 / M3 §3.1.6.1
- Se recuperó el artifact selectivo `15950883092` (run `47563230602`) y se verificó el PNG image15: 1,386,998 bytes, 1047 × 1203 px, SHA-256 exacto.
- Comparación visual directa con `m3_identificacion_vehiculo.webp`: seis campos, textos, iconos, vehículo, marca, regla y distribución coincidentes. Datos de ejemplo preservados como ilustrativos.
- Sin cambios de HTML ni assets; cotejo visual cerrado. Beta responsive/práctica continúa pendiente.



## 2026-12-05 — revisión visual secundaria M3 Parte II V.6–V.8
- Se inspeccionaron los recursos M3 `m1_inspeccion_de_vehiculo_12.png`, `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png`.
- Coinciden visualmente con las láminas de tablero/mandos y funciones de la presentación derivada (diapositivas 9–10). La comparación no sustituye los originales DOCX image25–image30.
- `m3_testigos_tablero_compacto.webp` no pudo visualizarse por truncamiento de la respuesta base64; se mantiene pendiente.
- Sin cambios productivos; cotejo primario y responsive siguen abiertos.



## 2026-12-05 — revisión visual secundaria M3 Parte II V.5
- Se visualizaron los siete recursos actuales de M3 §3.1.6: freno, selector, cambio manual, llave/testigos, posiciones de llave, pedal y botón Start/Stop.
- Correspondencia temática confirmada con la diapositiva 8 de la presentación derivada. La diferencia Smart Key se mantiene pendiente de resolución contra el DOCX primario; no se adopta una secuencia de pulsaciones fija.
- No se inspeccionaron los originales image18–image24 del DOCX. Sin cambios productivos; cotejo primario pendiente.



## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / incidencia confirmada
- Se auditó `assets/images/m3_testigos_tablero_compacto.webp`: GitHub reporta 5,817 bytes; la cabecera RIFF/WebP declara 9,044 bytes y el decodificador rechaza el archivo.
- M3 §3.1.6 referencia el recurso en el bloque de verificación de testigos. El texto alternativo enumera siete categorías, pero la imagen puede no mostrarse.
- Fuente de recuperación: Parte II DOCX image25.png, 148,181 bytes, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- Sin reemplazo ni cambios productivos hasta recuperar y validar la fuente original.



## 2026-12-05 — GV58LAU / inspección visual de etiqueta
- Se inspeccionó `m1_modelos_de_gps_y_sus_funciones_8.png`: la etiqueta identifica rojo/VIN y los demás conductores, pero no muestra rango numérico de alimentación.
- El rango 8–32 V procede de la tabla textual; el encabezado GV58LAU contrasta con la mención «GV50Lau» del párrafo introductorio.
- Se conserva la advertencia de confirmar ficha técnica/etiqueta de la revisión exacta. Sin cambio productivo; validación OEM pendiente.


## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación local
- Se extrajo xref125 de `Modulo 1.pdf` (página física 8 / impresa 28), JPEG 889×377, 36,320 B, SHA-256 `d2638c1b65e617ce9131689da65145745265692b3f38394ec0cca10c33ca931c`.
- Se generó WebP local 20,056 B, SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`. Siete testigos/rótulos confirmados; decodificación y RIFF PASS.
- El binario aún no se publica; el asset de rama permanece dañado. No se modificó HTML. DOCX image25 y Beta responsive pendientes.


## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación de fuente primaria
- Recuperado image25 del artifact `15933803623`: 148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- Candidato WebP local desde el PNG primario: 33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`. Validación de decodificación/RIFF PASS.
- Se recuperaron image26–image30; image27=image29 e image28=image30 son duplicados exactos. No se publicó binario; la reparación productiva y Beta siguen pendientes.


## 2026-12-05 — M3 §3.1.6 / cotejo visual primario V.5
- Se cotejaron image18–image24 del DOCX Parte II con los siete recursos visuales ya utilizados por M3.
- Se verificaron tamaños/SHA-256 y se inspeccionaron copias de WMF/EMF sin modificar originales.
- No se detectaron omisiones visuales relevantes ni se justifican duplicaciones/reemplazos. No se modificó HTML/CSS/assets.
- Se mantiene Smart Key sujeto al procedimiento OEM. Beta responsive y práctica supervisada continúan pendientes.


## 2026-12-05 — cierre de cotejo visual primario Parte II V.6–V.8
- Se recuperaron image25–image30 del DOCX original y se verificaron hashes/tamaños.
- image25 se comparó con un WebP candidato reconstruido desde el PNG primario; siete testigos y precaución preservados. image26 y los grupos duplicados image27–30 coinciden con los recursos existentes.
- No se duplican figuras ni se modifica HTML/CSS. La publicación del WebP corregido y Beta responsive siguen pendientes; no se declara reparación productiva.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-INSPECTION-001
- Cotejados los párrafos 1–49 de Parte III (§§9–12) contra M3 §3.1.7–3.1.10.
- Se confirmó cobertura de inspección interior/exterior, registro en orden de trabajo, comunicación al cliente, teléfono, firma y condición de inicio.
- Sin cambios HTML/CSS/assets; Beta responsive y práctica siguen pendientes.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-PREINSTALL-001
- M3: unificado el criterio de desconexión de batería bajo procedimiento OEM; no se aplica como regla automática y se mantienen precauciones para Honda, SRS/airbag y líneas sensibles.
- M5: añadida precaución para no identificar CAN/coaxial/fibra óptica solo por apariencia y confirmar con documentación del fabricante antes de intervenir.
- Respaldos por blob registrados en auditoría. Diff limitado a un párrafo de M3 y un elemento de lista de M5. Code Review y HTMLParser PASS; Beta física pendiente.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-INSTALL-001
- Se cotejaron instrucciones de desmontaje de Parte III con M5 y ensamble/tendido del arnés con M4.
- M5: sustituido consejo de aerosol genérico para clips rígidos por instrucción de no forzar y confirmar compatibilidad OEM del método/producto.
- Sin cambios en diagramas, imágenes, colores, calibres o pinouts. Code Review y HTMLParser PASS; Beta práctica pendiente.


## 2026-12-06 — MAN-ELECTRICAL-CONTENT-102-LOTE31 / coherencia de relés M7
- Auditoría complementaria detectó que M7 §7.1 aún publicaba un esquema genérico de puente 30–85/activación por señal negativa en 86 y una variante Mitsubishi L200 2025 no validada, en contradicción con el criterio de §7.5 y la exclusión OEM documentada.
- M7 §7.1 sustituye las instrucciones de conexión por explicación funcional no operativa y remisión a §7.5. Se retiran las figuras de cableado no validadas asociadas a esa configuración; se conservan la descripción general de terminales y el bloque independiente de motocicletas.
- Respaldo exacto previo: blob `fe0d8b4822591b8debeb35f95d15a429a4d8b935`. Commits productivos: `a5c148f29a07292711a4c9a4cc9cfae78373017b` y `7151e761d6c3638423726c67a487f14c15828f8f`.
- Verificación estática: 32/32 etiquetas div, 63/63 párrafos y 6/6 encabezados h2; no quedan menciones L200, puentes genéricos ni referencias a las tres figuras retiradas; todas las anclas internas verificadas tienen destino.
- M4 §4.2–4.3 ya cubre empalmes y terminales por calibre/especificación. No se generalizan calibre 16/color café ni calibre 22 de la fuente.
- No se ejecutó prueba OEM, conexión física, vehículo ni Beta visual desplegada. Estas validaciones siguen pendientes.


## 2026-12-06 — MAN-SRC-007A / precisión de seguridad M7
- M7 §7.1: se sustituyó «El más seguro en carretera» por una descripción precisa: el bloqueo de arranque impide un nuevo arranque después de apagar el motor y no detiene el vehículo en marcha.
- M7 §7.3: se sustituyó «Puntee el cable sospechoso» por medición en punto de prueba autorizado mediante método no invasivo, sin perforar aislamiento ni dañar el conductor.
- Respaldo M7: blob `8ac8fe0ca9f78870658c39dcb9a04c676f84359b`; commit productivo `cf2a767fac2106e3f84c4ecfc9d7cf5e65b9d567`.
- Se mantienen sin cambios los valores ON/START y demás procedimientos pendientes de validación OEM. No se realizaron pruebas eléctricas ni Beta física.


## 2026-12-06 — conservación de contenido y depuración editorial M7
- Se añadió a NORMAS_DESARROLLO.md la regla de conservación: no eliminar contenido ni imágenes originales salvo duplicado u obsoleto demostrado y registrado.
- Se separó la trazabilidad interna de la presentación pública: M7 no debe mencionar documentos Word/PDF, nombres de archivos ni identificadores de párrafos o imágenes.
- Se depuró M7 para retirar notas editoriales internas.
- Se identificó image17.png como fotografía física de la fusilera del Ford Territory 2025. Su archivo binario original aún no está incorporado en assets/images; la integración permanece pendiente y no se presenta como completada.
- Continúa abierta la migración visual de M7.


## 2026-12-06 — corrección visual parcial Ford Territory 2025
- Se ajustó el recorte de presentación de la tabla RY02 para ocultar el margen negro sin modificar ni eliminar el recurso original.
- Se inspeccionó la fotografía física de la fusilera: está legible y no presenta el defecto. Su archivo binario aún no se ha incorporado a los assets publicados; la integración permanece pendiente.


## 2026-12-06 — migración textual M7
- Se ampliaron las consideraciones sobre relé frente a fusible y la bobina de ignición.
- Se incorporaron las variantes Push Start de señal única, doble y positiva, incluyendo el ejemplo ZNA Rich 6/Rich 7.
- Se precisaron los ejemplos de salida GPS para GV310LAU y GV58LAU.
- Se corrigió el criterio de conservación de figuras con marcas de agua: permanecen en el inventario y no se excluyen por esa sola condición.


## 2026-12-06 — migración textual BCM y bloqueo de arranque
- Se amplió la explicación sobre señales de ignición gestionadas por BCM y se restituyeron las configuraciones descritas para START y alimentación positiva del switch, con condiciones de aplicación al diagrama exacto.


## 2026-12-06 — migración textual de procedimientos de motocicletas
- Se amplió el procedimiento de identificación del Kill Switch y su cableado hacia CDI/ECU.
- Se amplió la explicación de señal de ahogador/CDI y el uso de relé de interfaz, con condiciones de comprobación segura.
- Se reforzaron los criterios de acceso y selección de circuito en motocicletas.


## 2026-12-06 — norma de fidelidad visual de imágenes fuente
- Se amplió `documentos/gestion/Normas_repositorio.md` con criterios obligatorios para conservar dimensiones de referencia, proporciones, orientación, alineación, orden y ubicación contextual de las imágenes originales.
- Se prohíbe agrupar figuras independientes en galerías/carruseles/filas horizontales cuando la fuente las presenta separadas; se exige presentación responsive sin desplazamiento horizontal ni recortes arbitrarios.
- Se registra la tarea MAN-M7-IMG-LAYOUT-002 para auditar y corregir la disposición visual de las imágenes ya migradas. La incorporación de la norma no implica que la revisión visual esté completada.


## 2026-12-06 — continuidad de migración M7: L200 y bomba de combustible
- `modulos/modulo7.html`: se restableció el orden de las dos figuras del caso Mitsubishi L200 GL 2025 para que coincida con la secuencia original (diagrama y luego fotografía). Commit 9017762629b967b446b6b2fbd0515fbd2fe8e857.
- `modulos/modulo7.html`: se ajustó el intervalo orientativo de apagado por corte de bomba de 30 segundos–4 minutos a 30 segundos–3 minutos, conforme al rango documentado. Commit 4860b9bd4ff00c0a2879ed1758abaaabb4299eaa.
- Cambios puntuales; no se eliminaron textos ni recursos gráficos. Inspección visual responsive y migración de las figuras restantes siguen pendientes.


## 2026-12-06 — migración adicional M7: alimentación temporizada de bomba
- Se conservaron diferenciados los dos intervalos originales: 30 s–3 min en la descripción del corte mediante relé y 30 s–4 min en las consideraciones generales.
- Se añadió el paso de espera de 2–3 min para permitir el reposo de módulos, volver a medir y confirmar la reactivación tras desbloquear el vehículo.
- M7 commits 34c629e73c75561661fac1fb78c03593b14808d3 y fc5790ee919747ebd1d3c559790f0b9edf1bc3e0. Revisión estática focalizada: etiquetas div/p/figure/ol/ul/li/h2–h5 balanceadas; sin contenedor de lista vacío. Revisión visual en navegador pendiente.


## 2026-12-06 — migración adicional M7: comportamientos de alimentación de bomba
- Se detalló el ciclo de la bomba tradicional: activación breve al seleccionar IGN, desactivación automática y condición de no reactivación hasta volver a arrancar.
- Se precisó el comportamiento tipo ignición: caída leve durante el arranque sin interrupción/parpadeo y ausencia de voltaje al seleccionar IGN sin arrancar.
- Se recuperó el paso de simulación de cierre del pestillo para permitir el reposo de módulos con puerta abierta, incluyendo precaución de no forzarlo y restablecerlo antes de cerrar.
- M7 commit bea0178c6391ea071c2e14595aeaa4cdce5647dd. Estructura HTML balanceada; revisión visual en navegador pendiente.


## 2026-12-06 — migración adicional M7: ejemplos BCM e ignición
- Se incorporaron las referencias de Toyota Tacoma y Buick Envision como ejemplos de intervención BCM, y Ford Territory híbrido como ejemplo de intervención en el terminal negativo de la bobina del relé de ignición.
- Se añadió aclaración de que son casos particulares y no asignaciones universales; se exige confirmar año, versión, motorización y diagrama.
- M7 commit 1deb23a7c035fe126ab6c733a18c847c4c85ec2f. Las figuras originales de BCM continúan pendientes de incorporación binaria.


## 2026-12-06 — MAN-M7-IMG-SOURCE-001 / ejemplos BCM e ignición
- Archivo: `modulos/modulo7.html`.
- Se incorporaron referencias nominales de Toyota Tacoma y Buick Envision para los casos BCM, y Ford Territory híbrido para el caso del terminal negativo de la bobina del relé de ignición.
- Se condicionan a la identificación exacta de marca, modelo, año, variante y diagrama; no se presentan como conexiones universales.
- Commit productivo: `1deb23a7c035fe126ab6c733a18c847c4c85ec2f`.
- Pendiente: integrar las figuras originales asociadas y revisar su presentación conforme a MAN-M7-IMG-LAYOUT-002. No se declara Beta visual ni validación OEM.


## 2026-12-06 — MAN-M7-IMG-LAYOUT-002 / presentación completa de RY02
- Archivo: `modulos/modulo7.html`.
- Se retiró el escalado al 132%, el desplazamiento negativo y el recorte `overflow:hidden` de la figura RY02 Ford Territory 2025.
- La figura vuelve a mostrar el recurso completo, dentro de un contenedor independiente y con proporción natural.
- Respaldo previo: blob `e93a153508d801d67eafd0d5a0418a404bf59aef`. Inspección visual real móvil/escritorio pendiente.
- La fotografía física de la fusilera continúa pendiente de integración binaria; no se añadió una referencia inexistente.


## 2026-12-06 — MAN-MIGRACION-INTEGRAL-PDF-DOCX-001
- Se formaliza la prioridad de completar primero la migración de todas las fuentes PDF/DOCX del repositorio y verificar integridad; la auditoría/editoría comparativa de contenido, imágenes y aspecto visual se ejecutará después.
- Se inventariaron 14 archivos fuente en `documentos/fuentes/` y se registraron sus SHA Git y tamaños en `Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md`.
- Se amplió el alcance para incluir PDF consolidado, PDF históricos, GPS Tracker ST y Dashcam JC371, además de las siete partes DOCX.
- No se declara terminada ninguna migración global ni se descartan fuentes históricas sin cotejo.


## 2026-12-06 — M7: integrar fotografía física Ford Territory
- Se actualizó `scripts/integrar_medios_bomba_ignicion_m7.py` para validar y convertir el medio original image17 de Parte V y agregarlo de forma idempotente después de la figura F29.
- Se incorporó la figura en `modulos/modulo7.html` junto al contexto que la anuncia, con alt y pie descriptivo.
- Respaldo previo del integrador: blob `57a140ad19ad761e1f7e8e960f9c62906eba0012`. Publicación binaria y commit automático pendientes de confirmar por el workflow.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de publicación de image17
- El workflow generó el WebP de la fotografía física Ford Territory, pero la lista explícita de `git add` omitía ese nombre; el recurso no quedó en el commit automático.
- Se corrigió `.github/workflows/extraccion-fuentes.yml` para incluir el archivo nuevo en la publicación M7. Confirmación final pendiente de la siguiente ejecución.


## 2026-12-06 — extracción selectiva de imágenes Parte V
- Se añadió al workflow la publicación de los medios originales de Parte V en el artefacto `parte-v-m7-media-selective`, separado del artefacto completo para evitar transferencias voluminosas innecesarias.
- Los binarios se copian sin transformación; la inspección y migración contextual quedan pendientes.


## 2026-12-06 — corrección de concurrencia al publicar M12
- Se identificó que `scripts/integrar_dashcam_jc371.py` hacía push directo y fallaba si la rama avanzaba durante el workflow.
- Se añadió sincronización pull --rebase y hasta tres intentos acotados de publicación. Respaldo previo del integrador: `1c1da3d559de30c356b7c03c417547aca9ce50ce`.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — M7: lote de figuras originales Parte V
- Se preparó la incorporación de 26 medios originales adicionales (image1–13 e image18–30) en M7, con hash SHA-256 verificado y copia binaria sin transformación.
- Se añadieron figuras contextuales para Push Start, bomba, ignición, Ford Territory híbrido, BCM, bloqueo de arranque y motocicletas.
- Se preservan repeticiones de image4/image13/image24, la imagen compuesta original image13 y los cuatro QR con sus enlaces decodificados.
- Publicación binaria y validación de rutas pendientes del workflow.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cierre de medios Parte V en M7
- Se publicaron 26 imágenes originales adicionales de Parte V en M7 y se verificó la cobertura de 31/31 medios fuente.
- Verificación estática: 48 referencias de imagen, 44 nombres únicos, cero referencias requeridas ausentes; repeticiones de origen y QR conservados.
- HTML5 conformance SUCCESS; extracción de fuentes SUCCESS. La paridad textual y auditoría visual global siguen abiertas.


## 2026-12-06 — corrección de extracción integral PDF/Word
- Se corrigieron los recorridos de extracción para incluir subcarpetas, incluidos los PDF históricos.
- Se corrigió el comparador para retirar marcadores `[PARRAFO N]` y analizar todos los archivos TXT PDF/DOCX, no solo bloques de Partes I y VII.
- Workflow de verificación pendiente; el reporte anterior no se considera evidencia de integridad.


## 2026-12-06 — armonización de recomendación sobre batería
- Se corrigieron M3 y M5 para alinearlos con M4 y `Normas_repositorio.md`: no recomendar desconexión general de batería durante la instalación ni como alternativa para identificar líneas.
- La excepción queda limitada a procedimientos OEM específicos que exijan aislar un circuito. Se mantienen las precauciones SRS/airbag, CAN/LIN y el caso Honda sin conducir el vehículo.
- Respaldos M3/M5: `31a1530b2c68670fc5b420b7687b8fa7fd1432db` / `d8e01bf6fb5d5a3eb582b9a4c6216fb832903d71`.


## 2026-12-06 — cierre de cobertura textual M2 Parte I
- Se verificó que M2 ya contiene los dos puntos de Parte I documentados en MAN-CONTENT-PARITY-PART-II-002 y -003: criterio de obsolescencia por red 2G y cotejo del arnés con la infografía GV300 exacta antes de energizar.
- Se cerraron ambas auditorías sin cambios productivos adicionales.


## 2026-12-06 — M12 estructura fuente y revisión PDF Dashcam
- Se preparó la restitución de encabezados fuente 01–06 y subsecciones 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento en M12.
- Se identificó un medio PDF único en página 15 (`p015_img002_xref146.png`, 7,885 bytes) que aún debe inspeccionarse. El bloque genérico `Consideraciones finales` del integrador no es una extracción comprobada del PDF.
- Se añadió al workflow un artefacto selectivo de medios PDF únicos de GPS Tracker ST y Dashcam para evitar descargar el paquete completo.


## 2026-12-06 — extracción de medios y corrección de artefacto selectivo
- La extracción recursiva y el inventario de medios completaron: 752 filas, 330 medios PDF únicos, 261 medios DOCX auditados, 156 duplicados reutilizados y cero errores.
- El artefacto selectivo de imágenes PDF ST/Dashcam falló por un delimitador TSV incorrecto; workflow corregido con `delimiter=chr(9)`.
- M8 recibió detalles textuales de PDF pp.110–115; M9 ya cubría reactivación de p.109. Verificación de publicación pendiente.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — revisión de medios PDF de dispositivos
- Se corrigió el inventario: 43 medios PDF únicos (38 Dashcam, 5 ST-907), no 14.
- M11 integra la fotografía interna del ST-907 desde un medio PDF incrustado independiente, con hash verificado; no se usan capturas de página completa.
- Se clasifican como no técnicos el logotipo y la imagen negra sin información; el formulario manuscrito se considera representado por el formulario de trabajo sin datos manuscritos.
- Los 38 medios únicos Dashcam siguen pendientes de comparación contra DOCX/M12.
- Se corrigió el integrador M12 para conservar los encabezados fuente en cada generación; publicación pendiente.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cierre de migración de fuentes de dispositivo
- Run de extracción `47674695819`: SUCCESS; publicó artefactos selectivos PDF/DOCX y trazabilidad. Integración M11 y M12 SUCCESS.
- M11 integra fotografía interna ST-907 desde PDF p.1 image1 con hash verificado; diagrama de arnés, tabla de pines, registro R2 y prueba de ubicación están presentes.
- M12: 28 imágenes técnicas únicas del PDF representadas; 29 referencias HTML. Dos logos y ocho elementos negros/transparentes se excluyen como decorativos/sin información. El texto de Consideraciones finales PDF p.15 está integrado.
- Commits de integración: M11 `0472e663a16711a89f550e21023afbfdd470a45d`; M12 `e492fe9ab3497bdeefd7510997113395890f898f`. Pages deploy run `47674857613` SUCCESS.


## 2026-12-06 — apertura cotejo de medios PDF M4/M7
- Se añadió artefacto selectivo `main-pdf-m4-m7-media` para recursos PDF únicos de páginas 41–42, 67–68 y 72–73.
- Objetivo: cotejar medios no duplicados en DOCX, conservar contexto Ford Territory 2025/Yamaha WR155 y completar M4/M7 sin universalizar diagramas o métodos de corte.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cotejo de medios PDF M4/M7
- Se revisaron 14 medios de páginas 41–42 y 67–73. Se identificaron dos posibles omisiones (diagrama de ubicaciones p.41 y fotografía de ruta p.42); los demás recursos útiles coinciden con assets actuales o son iconos duplicados.
- Cuatro imágenes aparecen negras al extraerlas. Se añadieron renders de página completa al workflow para verificar el PDF original antes de descartarlas.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — M8 diagnóstico externo PDF p.115
- Se completó la brecha textual de diagnóstico externo: batería descargada, terminales defectuosas, batería dañada, compresión y sincronización.
- La medición inicial de batería se describe en reposo sin recomendar desconexión. Revisión automatizada pendiente del commit de integración.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — migración PDF M4/M7 páginas 41–73
- modulos/modulo4.html: añadido el bloque de extensión del arnés, puntos de localización y dos figuras originales PDF.
- modulos/modulo7.html: añadidos contextos Yamaha WR155 e Italika DM150; QR recuperado y enlazado.
- Assets: m4_puntos_conexion_arnes.jpg, m4_ruta_cableado_puerta_estribo.jpg, m7_yamaha_wr155_video_qr.png. SHA-256 QR: ca644a5e30dbea1508bb4d292ba5ab089e89266ad2318d4ed554086b46edc5ce.
- Script de integración reproducible: scripts/integrar_medios_pdf_m4_m7.py.


## 2026-12-06 — corrección QR y siguiente lote histórico
- Se detectó que el primer recorte QR Yamaha tomó la fotografía en lugar del código; integrador corregido para recortar la región del QR desde el render completo de PDF p.72.
- Se añadió al workflow la publicación selectiva de 37 medios PDF únicos de los dos PDF históricos.
- QA base run 47680583399: navegación PASS; axe-core FAIL (4 violaciones); responsive FAIL (24 incidencias). Pendiente repetir tras la corrección.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección del integrador QR
- Run 47681791751: la extracción y los integradores previos completaron; el nuevo script falló al imprimir dimensiones del QR por una referencia residual a pix.width/pix.height. Corregido a qr.width/qr.height.
- El artefacto histórico quedó omitido por el fallo; se repetirá con el siguiente run.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — corrección del QR Yamaha WR155
- Se corrigió el recorte del QR de p.72; la primera ejecución había seleccionado la fotografía por un rectángulo de XObject incorrecto.
- El asset actual se obtiene del render completo de la página PDF y se conserva escaneable. SHA-256: 04bddb72e6c61806dd1e1aa7257e63a15b98662a2bc1cf116d8ab3cc7e079d84.


## 2026-12-06 — rótulo PDF Ford Territory
- M7: se añadió a la figura F29 la procedencia del manual de usuario del vehículo Ford Territory 2025.
- Se registró para auditoría la diferencia de orden de figuras PDF/Word (PDF F29→RY02; Word/M7 RY02→F29).


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — comparación cruzada de medios históricos
- Workflow ampliado para publicar 221 medios DOCX verificados, 10 medios no estándar (8 WDP y 2 WMF/EMF) y todas las imágenes referenciadas por los módulos M1–M12.
- Próximo cotejo: comparar esos recursos con los 37 medios PDF históricos para clasificar duplicados, omisiones y recursos obsoletos.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — inspección de medios PDF M4/M7
- Run extracción `47678069602` SUCCESS; artefacto selectivo de 14 medios inspeccionado.
- Se confirmaron equivalentes actuales en M4 para p.41/p.42 y en M7 para advertencia, Ford Territory, Yamaha WR155 e Italika DM150. QR Yamaha recuperado del render, decodificado y coincidente con el enlace M7.
- Pendiente: resolver posible figura exclusiva p.73 img003, contrastar cuatro recursos oscuros contra páginas completas y documentar discrepancia de orden Ford PDF/Word para la fase auditor/editor.
- Pages build/deploy run `47683786933` SUCCESS.


## 2026-12-06 — primera inspección visual de PDF históricos
- Artefacto corregido `historical-pdf-media` del run `47682674969`: 37 imágenes únicas + índice, sin colisión de nombres. Hoja de contacto revisada.
- Mapeo preliminar de figuras a M2–M7 documentado en `Auditoria_MAN-HISTORICAL-PDF-MIGRATION-001.md`.
- Sigue pendiente el cotejo exacto contra 221 medios Word y assets M1–M12, además de 8 WDP y 2 WMF/EMF. No declarar migración visual histórica cerrada.


## 2026-12-06 — preparación de comparación cruzada histórica
- Se confirmó que el workflow actual incluye publicación de 221 medios DOCX verificados, 10 medios no estándar y assets actuales M1–M12. El run anterior no ejecutó esos pasos; se añadió un marcador documental no funcional al workflow para disparar la extracción actualizada.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — hallazgo adicional PDF M7 p.73
- Se identificó una figura de relé p.73 img003 con leyenda «No es necesario cortar ningún cable» cuya equivalencia exacta no está demostrada por los diagramas M7 actuales.
- Se registró como posible omisión y se preparó su integración en M7 con validación SHA-256 y contexto específico.


## 2026-12-06 — corrección de extracción de assets con espacios
- Workflow `.github/workflows/extraccion-fuentes.yml`: decodificar URL-encoding del atributo `src` antes de resolver el nombre del asset local. Corrige el fallo `imagen%20st907_referencia_arnes2.png` sin alterar el recurso.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — hallazgos de medios PDF históricos y p.73
- Comparación SHA-256: 36/37 medios PDF históricos coinciden exactamente con assets web actuales; el único no coincidente es la foto del interruptor de encendido histórico II p.25 img001, que se integrará en M7 como referencia contextual.
- Se decidió migrar también el diagrama de relé PDF consolidado p.73 img003 por sus leyendas adicionales; no sustituye los diagramas existentes.
- Pendiente revisar 10 medios DOCX no estándar WDP/WMF/EMF y validar Beta visual.


## 2026-12-06 — implementación de dos figuras PDF exclusivas en M7
- scripts/integrar_medios_pdf_m4_m7.py: añade validación por bytes/SHA para la fotografía histórica del interruptor (p.25) y el diagrama de relé «No es necesario cortar ningún cable» (p.73).
- El integrador agrega las figuras de forma idempotente, en los apartados de identificación 12V+/ACC/IGN/START y señal Shock, respectivamente.
- modulos/modulo7.html y assets/images se actualizarán automáticamente al ejecutar el integrador.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de staging de figuras PDF M7
- Workflow: añadir validación de existencia/referencia de los dos PNG generados y agregarlos explícitamente a `git add` antes del commit de integración.
- Corrige fallo de publicación por archivos no rastreados; no altera el contenido de las figuras.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — evitar rebase sobre extracción temporal
- Workflow de extracción: eliminar `git pull --rebase` en el paso de integración, ya que el directorio `extraccion/` contiene archivos generados no rastreados y bloquea el rebase.
- El grupo de concurrencia serializa los runs; el push directo fast-forward evita sobrescrituras y fallará de forma segura si HEAD remoto cambió.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — retirar rebase en pasos de integración
- Se eliminaron ambas llamadas `git pull --rebase` de los pasos automáticos de integración; se mantiene push directo fast-forward bajo concurrencia serializada.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integración de figuras PDF adicionales en M7
- modulos/modulo7.html: añadidas fotografía del conector del interruptor de encendido (histórico II p.25) y figura de relé «No es necesario cortar ningún cable» (PDF consolidado p.73).
- assets/images: m7_interruptor_ignicion_conectores.png y m7_moto_rele_sin_corte.png; ambos recursos se validan por tamaño y SHA-256 desde el integrador.
- scripts/integrar_medios_pdf_m4_m7.py: copia e inserción idempotente de ambos recursos.


## 2026-12-06 — cierre de medios PDF y revisión de formatos Word no estándar
- M4/M7: integración de fotografía del interruptor histórico II p.25 y diagrama de relé PDF p.73 completada; hashes validados. Pages deploy SUCCESS.
- PDF históricos: 36/37 medios ya coincidían exactamente con assets web; el recurso único p.25 fue integrado. Los cuatro XObjects oscuros no aparecen en páginas completas.
- DOCX no estándar: 10 medios inspeccionados; nueve resueltos como duplicados/elementos de marca/formulario llenado; un WDP de relé gris en Parte II requiere confirmar relación OOXML.


## 2026-12-06 — auditoría de referencias OOXML para medios no estándar
- Se añade verificación por relaciones OOXML de los 10 medios WDP/WMF/EMF; se publicará artefacto pequeño con el estado real de cada archivo, incluyendo referencias en headers/footers.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de extracción OOXML no estándar
- La auditoría de relaciones detectó 11 medios WDP/WMF/EMF referenciados, pero el ZIP de inspección contenía solo 10.
- Se actualiza el workflow para copiar directamente desde los paquetes DOCX cada medio no estándar, registrar relaciones y hashes y evitar conteos fijos derivados de un inventario incompleto.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cotejo cruzado de medios PDF históricos y DOCX
- Se documenta `Auditoria_MAN-HISTORICAL-PDF-CROSSCHECK-002.md`: los 37 medios históricos se cotejaron contra 166 assets actuales; 36 coincidencias SHA-256 y el recurso restante ya estaba integrado en M7.
- Se corrigió la lectura de estado: el lote histórico tiene cobertura gráfica completa, sin duplicados pendientes.
- Extracción DOCX no estándar confirmada en 11/11 recursos y 11/11 relaciones REFERENCED; se identificó que Parte II hdphoto2 es duplicado binario exacto de Parte I hdphoto1.
- Se mantienen pendientes cuatro relaciones con imágenes de relés/prueba eléctrica para recuperar contexto OOXML antes de decidir integración. No se declaran cerradas por mera equivalencia temática.


## 2026-12-06 — trazabilidad contextual de medios OOXML
- El workflow de extracción ahora captura el índice de párrafo y texto adyacente para cada relación WDP/WMF/EMF, además de rId, parte XML, cantidad de usos y estado.
- El TSV ampliado permitirá resolver la ubicación real de las imágenes pendientes sin asumir equivalencias por tema.


## 2026-12-06 — publicación segura del integrador Dashcam
- `scripts/integrar_dashcam_jc371.py`: se elimina `git pull --rebase` interno, que había causado conflicto con CHANGESLOG.md durante el run 47695257183.
- Se mantiene push fast-forward directo; ante avance concurrente, el integrador detiene el paso de forma segura y permite repetir el workflow desde el HEAD actual.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — instrumentar integración contextual WDP en M7
- Se crea `scripts/integrar_medios_wdp_m7.py` para integrar tres imágenes únicas de relés y comprobación eléctrica desde los DOCX, validando SHA-256 de los originales y convirtiendo con ImageMagick.
- El workflow instala la dependencia, compila el script y ejecuta el paso al finalizar las integraciones M4/M7.


## 2026-12-06 — corregir trigger YAML del integrador WDP
- Se corrige una secuencia `\\n` literal que impedía interpretar el workflow; se añade el script WDP a la validación `py_compile`.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — reforzar verificación del integrador WDP
- El integrador WDP ahora registra por separado referencias HTML y assets faltantes; evita considerar completa la integración si existe una referencia sin archivo o un archivo sin referencia.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — diagnóstico de staging de medios WDP
- El integrador WDP añade staging forzado y reportes de referencias HTML, tamaño de assets, estado Git y diff staged; no permite terminar en éxito si los medios siguen ausentes y no hay cambios registrados.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.


## 2026-12-06 — integración WDP de relés y prueba eléctrica
- M7 recibe tres figuras exclusivas recuperadas de los DOCX: relé de carcasa sellada, probador de línea con brillo alto y dos relés ProLink con marcados.
- Integración reproducible con validación SHA-256 de los WDP fuente; commit `132b79470bdb1d3b5b3c5785f6e8a31a8eee472a`.
- Workflow `47697403455` SUCCESS; referencias y assets confirmados en el HEAD remoto.


## 2026-12-06 — completar término de glosario de Parte I
- M10 incorpora «19. Datos de instalación», omitido en la versión web y diferenciado de «Datos de Orden de Trabajo».
- Se documenta el triage dirigido de candidatos de Parte I y se dejan pendientes las discrepancias de identificación GV50Lau/GV58LAU y la descripción del probador digital LED.


## 2026-12-06 — instrumentar integración de calibres y empalmes de Parte III
- Se incorpora `scripts/integrar_medios_parte_iii_m4.py` al workflow para verificar SHA-256, migrar dos imágenes originales y registrar el contenido de calibres en M4.


## 2026-12-06 — corrección preventiva de YAML para integrador M4
- Se corrige el salto de línea de la ruta `scripts/integrar_medios_parte_iii_m4.py` en el trigger para mantener YAML válido.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.


## 2026-12-06 — corregir publicación del integrador de cables
- Se corrige el import `os` faltante en `integrar_medios_parte_iii_m4.py` y se asegura que el commit final añada una actualización nueva al checkpoint y registros de Beta.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.

## 2026-12-06 — migrar calibres de cable y empalmes escalonados
- M4 incorpora los calibres y advertencias documentados en Parte III, además de dos imágenes originales con hashes verificados.


## 2026-12-06 — cierre de lote de medios DOCX no estándar y contenido M4/M7/M12
- Extracción OOXML corregida y verificada: 11/11 recursos no estándar, con contexto de párrafo y relación.
- M7 recibe tres imágenes WDP seleccionadas por contexto; se documentan las exclusiones por duplicidad, equivalencia o datos manuscritos.
- M4 recibe contenido y figuras de calibres/empalmes de Parte III; M12 recibe el módulo de Dashcam JC371.
- La validación final de Pages y Beta queda pendiente de los commits más recientes; la paridad textual de las 14 fuentes continúa abierta.


## 2026-12-06 — migrar criterios de viabilidad del bloqueo remoto a M4
- Se añade una sección que distingue la instalación de ubicación GPS de la función de bloqueo, con criterios de exclusión para vehículos eléctricos, arquitecturas avanzadas y modelos sin método validado.
- Se evita recomendar conexiones directas a batería como regla general.


## 2026-12-06 — triage de periféricos de Parte VII
- Se verificó cobertura equivalente de micrófono, parlante, buzzer y sensor de temperatura en M2, y de criterios generales de instalación en M4.
- La recomendación fuente de empalme tipo «cola de rata» queda pendiente de validación por discrepancia con el estándar mecánico automotriz vigente del manual.


## 2026-12-06 — robustecer prueba de teclado para paneles largos
- La prueba PageDown deja de asumir que un panel M4 cabe en ocho páginas; recorre hasta 24 y verifica el avance del scroll sin modificar el comportamiento de la interfaz.


## 2026-12-06 — correcciones de accesibilidad semántica M7/M12
- Se reubican figuras dentro de sus elementos de lista en M7 para cumplir estructura HTML válida.
- Se corrige la jerarquía de encabezados de M12, evitando saltos de h1 a h3.


## 2026-12-06 — completar preparación y aislamiento del micrófono en M2
- M2 §2.3.3 incorpora la preparación previa del micrófono unido al arnés y el aislamiento individual de las uniones.
- Se preservan las técnicas mencionadas en la fuente como referencias condicionadas; no se convierten en métodos universales ni sustituyen el estándar mecánico automotriz vigente de M4.
- Cambio limitado a un párrafo; sin modificaciones de imágenes, estructura externa, CSS o JavaScript.


## 2026-12-06 — completar ubicación y fijación del parlante en M2
- M2 §2.3.4 especifica el bastidor o soporte metálico fijo del tablero como estructura de fijación cuando el diseño del vehículo lo permita.
- Se conserva la propagación del sonido y se excluyen paneles plásticos móviles/desmontables.
- Cambio limitado a un párrafo; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar ejemplo funcional del buzzer en M2
- M2 §2.3.5 incorpora alerta audible por superar una velocidad máxima previamente configurada, condicionada a disponibilidad y habilitación del equipo/servicio.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar finalidad del sensor de temperatura en M2
- M2 §2.3.6 especifica registro en tiempo real y supervisión de variaciones de temperatura que puedan afectar la conservación de la carga.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar verificación y aislamiento de conexiones del parlante
- M2 §2.3.4 exige comprobar la correspondencia conductor-pin con el diagrama exacto y aislar cada unión para evitar contactos entre circuitos/falsos contactos.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar alcance del sensor de nivel de combustible en M2
- M2 §2.3.6 precisa compatibilidad documentada para GV300W/GV310LAU, condicionada a revisión exacta, uso poco frecuente y variabilidad de instalación/calibración.
- No se añaden pinouts ni parámetros genéricos.


## 2026-12-06 — preparación previa del arnés del parlante
- M2 §2.3.4 incorpora la preparación previa de los conductores de señal para trabajos fuera del taller, condicionada al método de unión aprobado.
- No se universaliza la soldadura; se mantienen pinouts y contenido existente.


## 2026-12-06 — completar el primer paso de recepción del vehículo en M3
- M3 §3.1.3 incorpora saludo cordial y presentación profesional antes de la inspección y el registro.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar precaución de desmontaje en M5
- M5 prohíbe explícitamente el uso de cinceles y herramientas de impacto al desmontar paneles o clips, además de evitar el uso excesivo del desarmador como palanca.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar distribución y sujeción del arnés en M4
- M4 especifica el uso de fajillas o sujetadores adecuados y completa la condición de que la unidad GPS, alimentación, conexiones, relé y botón de pánico no queden visibles ni fácilmente accesibles.
- Cambio textual acotado a una viñeta y un párrafo; sin modificaciones de imágenes, estilos ni scripts.


## 2026-12-06 — completar planificación de funciones del arnés en M4
- M4 explicita la selección previa del modelo GPS, las funciones de bloqueo/apertura y los accesorios requeridos antes de integrar físicamente el arnés.
- Cambio limitado a un párrafo; sin cambios de imágenes, estilos o scripts.


## 2026-12-06 — completar identificación del conductor del relé en M7
- M7 incorpora el marcado de un único conductor, preferentemente pin 30, después de retirar parcialmente el aislante para distinguir líneas switch/arranque en la configuración específica documentada.
- Cambio limitado a una frase; sin cambios de diagramas, imágenes, estilos o scripts.


## 2026-12-06 — acceso al conector Push Start en M7
- Se añadió advertencia de que acceder al conector puede requerir desmontar paneles interiores y referencia a las técnicas de M5.
- Cambio de una oración; sin cambios de imágenes, estilos, scripts ni configuraciones eléctricas.


## 2026-12-06 — conservar hebras al remachar terminales en M4
- Se añadió que no deben cortarse hebras para forzar dos conductores en un terminal y que debe utilizarse uno dimensionado para cantidad/calibre.
- Cambio de una oración; sin cambios de imágenes, estilos o scripts.


## 2026-12-06 — señal CDI AC/pulsante en M7
- Se añadió advertencia de que algunas señales CDI–bobina de alta son AC pulsantes y varían con RPM; no deben tratarse como DC constante ni conectarse con interfaces genéricas sin validar compatibilidad.
- Cambio de un párrafo; sin modificaciones de diagramas, estilos o scripts.


## 2026-12-06 — checklist de reinstalación de paneles en M6
- Se añadió una lista para reinstalar paneles y fijaciones, proteger el arnés, reconectar periféricos y revisar daños visibles.
- La limpieza remite a 6.4; no se renumeraron acordeones.


## 2026-12-06 — diagnóstico de zumbido/vibración del relé en M7
- Se añadió en §7.1 la explicación del ciclo repetitivo cuando la bobina depende del circuito que el relé conmuta, junto con pasos de revisión y criterios de verificación.
- La corrección de conexiones quedó condicionada al diagrama del vehículo y a la configuración real; no se estableció inversión universal de terminales.
- Archivo: `modulos/modulo7.html`; comparación contra respaldo PASS; sin cambios en diagramas, imágenes, estilos o scripts.


## 2026-12-06 — diagnóstico de no arranque y fusibles en M7
- Se añadió un procedimiento para revisar el circuito intervenido, identificar fusibles y comprobarlos con instrumento adecuado.
- Se incorporaron criterios de interpretación de tensión, reemplazo por mismo tipo/amperaje y suspensión si el fusible vuelve a abrirse.
- Se mantienen las precauciones de no medir continuidad en circuito energizado, no puentear fusibles y no recomendar desconexión de batería.
- Archivo: `modulos/modulo7.html`; comparación contra respaldo PASS; M8 sin cambios.


## 2026-12-06 — prueba temporal de alimentación por ignición en M8
- Se añadió en §8.4.4 una prueba temporal y opcional para evaluar el comportamiento del GPS durante el estacionamiento.
- Se condicionó al modelo/firmware y autorización, con coordinación de Monitoreo, advertencia de funciones que pueden dejar de operar y restauración/verificación al finalizar.
- Archivo: `modulos/modulo8.html`; comparación contra respaldo PASS; sin cambios de cableado, pines, imágenes, estilos o scripts.


## 2026-12-06 — MAN-PARTE-VII-PARKING-AREA-CLEANUP-001
- Se abre una migración acotada desde Parte VII, párrafos 536–539, para explicitar la limpieza del área donde estuvo estacionado el vehículo y retirar restos de cable.
- Auditoría y plan creados; implementación pendiente en M4 §4.4.5. No se modifica ningún procedimiento eléctrico.


## 2026-12-06 — implementación MAN-PARTE-VII-PARKING-AREA-CLEANUP-001
- M4 §4.4.5 ahora incluye la revisión del área donde estuvo estacionado el vehículo y el retiro de recortes/restos de cable.
- Cambio aditivo de una línea, sin eliminaciones; backup exacto y Code Review focalizado PASS.
- Beta visual/operativa pendiente.


## 2026-12-06 — trazabilidad y apertura MAN-PARTE-VII-GPS-STARTUP-001
- Se registra el commit `03a4fd57398948f9e80a6e35375fdfddea5ebb83` de limpieza del área de estacionamiento en M4.
- Se abre la migración de la secuencia de puesta en marcha del GPS desde Parte VII, párrafos 264–279, hacia M4 §4.4.2. Auditoría y plan creados; implementación pendiente.


## 2026-12-06 — implementación MAN-PARTE-VII-GPS-STARTUP-001
- M4 §4.4.2 ahora documenta la secuencia de puesta en marcha después de conectar el arnés, con indicadores condicionados al modelo y servicio.
- Se excluye la secuencia de colores como regla universal y no se recomienda desconectar la batería.
- Diff aditivo de un párrafo; backup exacto y Code Review focalizado PASS.
- Beta visual pendiente.


## 2026-12-06 — trazabilidad y apertura MAN-PDF-BLOCK-ACTIVE-LOCK-001
- Se registra el commit `967e12dcde21b4acd4ab3d4726b74efcef181ae0` de puesta en marcha del GPS en M4; HTML5 conformance PASS y QA responsive en ejecución.
- Se abre la migración del contexto de bloqueo activo del PDF consolidado, bloque 627, hacia M8 §8.1.2. Auditoría y plan creados; implementación pendiente.


## 2026-12-06 — implementación MAN-PDF-BLOCK-ACTIVE-LOCK-001
- M8 §8.1.2 conserva el contexto de solicitudes de bloqueo vigentes de usuarios/terceros autorizados, con entidad financiera condicionada al contrato.
- Se mantiene la verificación con Monitoreo y no se añaden instrucciones para eludir el bloqueo o intervenir relés/fusibles.
- Cambio limitado a una celda; backup exacto y Code Review focalizado PASS.
- Beta de tabla móvil/escritorio pendiente.


## 2026-12-06 — apertura MAN-PARTE-VII-FUSE-FORMATS-001 y auditoría de medios
- Se abre la migración de los formatos físicos de fusibles desde Parte VII, imagen 23, hacia M7. La tabla de colores/amperajes de la imagen 22 queda excluida como regla universal.
- Se registra el cotejo inicial de 221 imágenes Word frente a 170 recursos actuales: 18 coincidencias exactas, 133 perceptuales preliminares y 88 candidatos pendientes de revisión contextual.
- El commit `6d99740d90377e58338dde17261284bbb8ca301b` implementa el contexto de bloqueo activo en M8; HTML5 conformance PASS y QA responsive en ejecución.


## 2026-12-06 — implementación MAN-PARTE-VII-FUSE-FORMATS-001
- M7 incorpora la lista de formatos físicos comunes de fusibles y la advertencia de verificar formato, amperaje y especificación OEM.
- Se excluye la tabla de colores/amperajes como regla universal.
- Cambio aditivo, backup exacto y Code Review focalizado PASS.
- Beta de lectura móvil/escritorio pendiente.


## 2026-12-06 — apertura MAN-PARTE-VII-FUSE-TEST-001
- Se abre la migración del procedimiento de inspección visual y comprobación de fusibles desde las imágenes 20–21 de Parte VII hacia M7.
- La implementación condicionará posición de llave, tierra de referencia y uso de instrumentos al procedimiento OEM; continuidad solo con circuito desenergizado.
- Se registra el commit `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220` de formatos físicos de fusibles (HTML5 PASS; QA responsive en ejecución).


## 2026-12-06 — implementación MAN-PARTE-VII-FUSE-TEST-001
- M7 incorpora la inspección visual y comprobación de fusibles con instrumentos adecuados según OEM.
- La continuidad solo se verifica con el circuito desenergizado; la sustitución exige el mismo formato y capacidad.
- No se permiten puentes, adaptaciones ni fusibles de mayor amperaje.
- Cambio aditivo, backup exacto y Code Review focalizado PASS; Beta pendiente.


## 2026-12-06 — precisión de seguridad MAN-PARTE-VII-FUSE-TEST-001
- M7 ahora indica apagar el vehículo antes de retirar/sustituir el fusible, revisar conexiones antes de reiniciar y suspender pruebas si el fusible vuelve a fundirse.
- Se conserva la instrucción de no desconectar la batería como paso general.

## 2026-12-06 — cierre técnico MAN-PARTE-VII-FUSE-TEST-001
- Commits `f1374f98d475370a39e2f7f198b66e2e134fc611` y `bfa45b632714221fcd2bbb4db4f44107542c41bf` incorporan comprobación de fusibles y verificaciones antes de reiniciar el vehículo.


## 2026-12-06 — cotejo de medios Parte VII (lote A1)
- Se revisaron y clasificaron 20 imágenes fuente; 3 contenidos se migraron en texto a M7, una tabla de colores se excluyó como universal y varios recursos quedaron sujetos a validación de modelo o privacidad.
- El siguiente lote del cotejo visual es Parte VI.


## 2026-12-06 — hallazgo pendiente GV50LAU
- Se detecta contenido fuente específico del GV50LAU (bloques 54–56) ausente de M2.
- No se migra todavía: requiere confirmar vigencia operativa, variante exacta y pinout OEM.


## 2026-12-06 — triage textual Parte VII, lote 1
- Se revisaron los primeros 60/231 candidatos; 59 tienen cobertura equivalente o migración previa y 1 queda retenido por privacidad (instrucción de ocultamiento del micrófono).
- El siguiente lote comprende los candidatos 61–120.


## 2026-12-06 — triage textual Parte VII, lote 2
- Se revisaron los candidatos 61–120; todos tienen cobertura equivalente o están integrados en M1–M9.
- Acumulado: 120/231 revisados, 119 cubiertos/migrados y 1 retenido por privacidad; 111 pendientes.


## 2026-12-06 — triage textual Parte VII, lote 3
- Se revisaron los candidatos 121–180; todos tienen cobertura equivalente en los módulos actuales.
- Acumulado: 180/231 revisados, 179 cubiertos/migrados y 1 retenido por privacidad; 51 pendientes.


## 2026-12-06 — cierre de triage textual Parte VII
- Se revisaron y clasificaron los 231 candidatos automáticos de Parte VII: 230 cubiertos/migrados o condicionados por modelo; 1 retenido por privacidad/aviso.
- No se migra la instrucción de ocultamiento del micrófono.


## 2026-12-06 — cierre de triage Parte I
- Se revisaron los 52 candidatos vigentes de Parte I; una omisión ya migrada a M10, 48 cubiertos/no técnicos y dos validaciones técnicas abiertas (GV50LAU y diodo LED de probador).
- Se corrige el conteo anterior de 53, que provenía de una extracción previa.


## 2026-12-06 — validación pendiente de probador digital LED
- Se abre revisión de la afirmación de Parte I sobre la función interna del diodo LED en probadores digitales. No se incorporará como característica universal sin identificar el modelo exacto y su ficha técnica.
- La discrepancia GV50Lau/GV50LAU se agrupa con la validación de modelo ya abierta.


## 2026-12-06 — MAN-PARTE-III-M6-DISASSEMBLY-001 (auditoría)
- Se identifican omisiones puntuales en M6: localización de fijaciones alrededor de manijas/portavasos y registro de orientación/posición/fotografías de piezas durante el desmontaje.
- Se registra la discrepancia sobre lubricante en aerosol para clips rígidos; se mantiene la precaución actual de no usar lubricantes genéricos.


## 2026-12-06 — MAN-PARTE-III-M6-DISASSEMBLY-001 (implementación)
- Archivo: `modulos/modulo6.html`, §§6.2 y 6.5.
- Se precisó la localización de fijaciones alrededor de manijas/portavasos y el registro de orientación/posición/fotografías para el reensamble.
- Comparación contra backup: dos reemplazos de texto; sin cambios estructurales, visuales ni funcionales.
- Code Review focalizado PASS; Beta visual pendiente.


## 2026-12-06 — MAN-PARTE-III-M3-TACHOMETER-001 (auditoría)
- Se detecta que M3 no menciona expresamente el tacómetro como posible ubicación del indicador de voltaje; se registra una ampliación puntual, manteniendo la confirmación con multímetro.


## 2026-12-06 — MAN-PARTE-III-M3-TACHOMETER-001 (implementación)
- M3 conserva la referencia al indicador de voltaje en el tacómetro cuando el vehículo dispone de esa función.
- Se mantiene la lectura como referencia y la confirmación con multímetro; no se usa el brillo del probador como medición.
- Una sustitución de frase; Code Review focalizado PASS; Beta visual pendiente.


## 2026-12-06 — cierre de triage textual Parte III
- Se revisaron los 91 candidatos del cotejo Word→HTML: 85 cubiertos/sin contenido independiente, cuatro migrados y dos retenidos por conflicto técnico.
- Queda pendiente el cotejo visual de 13 medios originales de Parte III.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (preparación)
- Se añade extracción selectiva de los medios originales de Parte III, con verificación de SHA-256 y contexto de párrafos, evitando descargar el artefacto completo de 255 MB.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (corrección de workflow)
- Se corrige el orden del paso selectivo: ahora se ejecuta después de crear `inventario_medios_fuentes.tsv`.
- El run previo falló por secuenciación; no se detectó corrupción de medios ni discrepancia del hash del DOCX.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (clasificación visual)
- Se inspeccionaron los 13 candidatos de Parte III sin coincidencia perceptual cercana: 11 figuras independientes para integrar y 2 equivalentes visuales ya representados (coaxial/fibra y guantes).
- Se preparó un script idempotente con validación SHA-256 para integrar las 11 imágenes originales en M2, M3 y M7.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (ejecución preparada)
- Se preparó un integrador idempotente que valida el DOCX y los 11 medios, añade figuras a M2/M3/M7 y actualiza registros.
- La ejecución se aislará mediante las etiquetas `[parity-only][part-iii-media-only]`.


## 2026-12-06 — corrección de sintaxis del workflow de medios Parte III
- Se corrige la ruta de script concatenada y se incluye el integrador visual en py_compile.


## 2026-12-06 — integración visual Parte III
- Se integraron 11 imágenes originales en M2, M3 y M7 con SHA-256 verificado.
- Dos figuras se clasificaron como equivalentes visuales existentes y no se duplicaron.
- Se mantiene pendiente la validación Beta visual.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (integración verificada)
- Commit `6c3e22b9a7f8c396059b6075209b9791570941b0`; workflow run `47740334163` success.
- 11 imágenes originales integradas en M2/M3/M7; 2 equivalentes visuales no duplicadas.
- Referencias de imágenes verificadas automáticamente; Beta visual pendiente.


## 2026-12-07 — MAN-DOCX-NONSTANDARD-OOXML-003
- Se actualiza `Tareas_activas.md` para resolver la referencia WDP pendiente de Parte II mediante el contexto OOXML recuperado.
- Se confirma la integración de tres medios WDP únicos en M7 y la exclusión justificada de duplicados/formularios; Beta visual continúa pendiente.


## 2026-12-07 — MAN-PARTE-IV-IGNITION-CUT-001 (auditoría inicial)
- Se registran dos brechas textuales en M7: distancia de 20 cm desde el conector y ejemplo Ford Escape 2013–2019.
- Se identifican dos figuras originales de Parte IV por tamaño y SHA-256; su inspección visual queda pendiente.
- No se modifica M4 ni M7 durante esta fase.


## 2026-12-07 — extracción selectiva de figuras Parte IV
- Workflow actualizado para extraer solo image34.png e image36.png, con validación del DOCX, bytes, SHA-256 y contexto de párrafo.
- El artefacto de revisión es independiente del ZIP completo de fuentes.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.

## 2026-12-06 — migrar calibres de cable y empalmes escalonados
- M4 incorpora los calibres y advertencias documentados en Parte III, además de dos imágenes originales con hashes verificados.


## 2026-12-07 — MAN-PARTE-IV-IGNITION-CUT-001 (integración)
- Commit `ad25f49796738d7ad1d10f79ad5502b66960cb71`; workflow run `47813044576` SUCCESS.
- M7 incorpora la distancia mínima de 20 cm, las ubicaciones alternativas y el caso específico Ford Escape 2013–2019.
- Se integran los dos PNG originales image34/image36, sin recorte ni transformación; SHA-256 y referencias verificados.
- Beta visual móvil/escritorio permanece pendiente.


## 2026-12-07 — MAN-PARTE-IV-MOTO-RELAY-001
- M7 completa la configuración específica de pulso negativo en motocicletas: terminal 87a sin uso, sin corte del conductor original y referencia negativa recomendada.
- Se mantiene validación obligatoria del esquema exacto; no se generaliza la configuración.


## 2026-12-07 — MAN-PARIDAD-PARTE-IV-001
- Triage 20/20 de candidatos POSIBLE_OMISION de Parte IV: 11 cubiertos, cinco migrados, una referencia obsoleta y tres excluidos/bloqueados.
- Se mantienen pendientes los candidatos REVISAR_PARAFRASIS y PROBABLEMENTE_PRESENTE.


## 2026-12-07 — MAN-PARTE-IV-CUT-SAFETY-001
- M7 incorpora la precaución de separar y aislar los extremos cuando un procedimiento autorizado requiera interrumpir un conductor, y restaurar la continuidad con un conector/terminal aprobado si la identificación es incorrecta.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (auditoría inicial)
- Se identifica image35.png como figura original adicional de Parte IV relacionada con identificación de extremos; extracción/inspección pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (preparación)
- Inspeccionada image35: fotografía de probador de línea sobre conductor del arnés (1280 × 572 px); bytes y SHA-256 coinciden con el DOCX.
- Preparada integración contextual en M7, excluyendo el mapeo universal +12 V/30/87a.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (integrador preparado)
- Se incorpora integrador idempotente para publicar el PNG original image35 en M7, con controles de blob fuente/M7 y SHA-256.
- El workflow incluye compilación del script y ejecución selectiva, sin activar otros integradores.

## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (integración)
- M7 incorpora la fotografía original image35 de un probador de línea aplicado al arnés, con alt y pie que condicionan su interpretación al diagrama OEM y al procedimiento autorizado.
- PNG conservado sin transformación; tamaño y SHA-256 verificados.
- No se publica el mapeo genérico +12 V/30/87a de la fuente.
- Beta visual móvil/escritorio pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (cierre técnico)
- Commit de integración `5b92e5cd2633f968f70fc9daf2266583ef69dcb2`; workflow run `47826251466` SUCCESS.
- Diff y referencia única de M7 revisados; CSS existente conserva proporción y adaptación responsive.
- Code Review focalizado PASS; Beta visual móvil/escritorio pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (paso textual de identificación)
- M7 añade la identificación de cada extremo con diagrama OEM e instrumento compatible después de la separación/aislamiento.
- Se excluyen asignaciones genéricas de terminales y criterios por color/posición.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (corrección de HTML)
- Se corrige un salto de línea literal introducido en M7 durante la adición del paso de identificación; no cambia el texto ni la estructura de figuras.


## 2026-12-07 — MAN-PARIDAD-PARTE-IV-001 (cierre textual)
- Se revisan los 36 candidatos REVISAR_PARAFRASIS y 26 PROBABLEMENTE_PRESENTE restantes.
- Se confirma cobertura en M1/M2/M4/M7; se mantienen las exclusiones técnicas registradas.
- La paridad textual de Parte IV queda cerrada; revisión visual global sigue aplazada hasta completar las 14 fuentes.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (inicio de auditoría)
- Se registra el triage de Parte V: 124 bloques, con 24 candidatos POSIBLE_OMISION para revisión prioritaria.
- Se documentan destinos M1/M2/M3/M4/M7 y riesgos de procedimientos de bomba, Push Start, BCM y motocicletas.


## 2026-12-07 — QA responsive M7 (run 47827519079)
- HTML5 conformance, axe-core WCAG y navegación/teclado finalizaron correctamente.
- Chromium responsive falló: 149 ejecuciones, 32 incidencias; el log resumido no incluye detalle individual.
- Se registra el resultado sin atribuirlo a image35; revisar reporte de forma selectiva antes de proponer correcciones.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (image28)
- Se inspecciona image28 de Yamaha WR155 y se confirma equivalencia visual con `m7_moto_kill_switch_arnes.png` existente en M7.
- Se evita duplicar el recurso; se mantiene la referencia contextual vigente.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (contraste HTML/image28)
- Se registró cobertura existente para varios candidatos POSIBLE_OMISION.
- image28 se confirmó equivalente a la fotografía Yamaha WR155 ya publicada; no se añadió un duplicado.
- No se modificó código, contenido de módulos ni assets.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (cierre POSIBLE_OMISION)
- Se clasificaron 24/24 candidatos frente a M1/M2/M3/M4/M7.
- No se confirmó omisión textual que requiera cambio HTML; image28 se clasificó como equivalente visual a la imagen Yamaha WR155 existente.
- Se documentaron restricciones para no generalizar cortes, selección de fusibles/relés ni fuentes informales.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (REVISAR_PARAFRASIS lote 1)
- Contraste de bloques Push Start, bomba, patrones de alimentación, tiempo de apagado y selección de fuentes.
- Confirmada cobertura funcional existente en M7/M4; se mantienen excluidas pruebas activas y conexiones universales por color/pin.
- Sin cambios productivos.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (REVISAR_PARAFRASIS, lote 2)
- Se contrastaron los 35 candidatos restantes de Parte V sobre fusibles/relés, BCM, bloqueo de arranque y motocicletas.
- Se confirmó cobertura condicionada al modelo y se mantuvieron fuera instrucciones de intervención genéricas o pruebas de apagado exploratorias.
- Resultado acumulado: 70/70 candidatos REVISAR_PARAFRASIS revisados; sin cambios HTML por este lote.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (cierre de triage textual)
- Se revisaron 28 candidatos PROBABLEMENTE_PRESENTE y 2 EXACTO.
- Resultado acumulado: 124/124 bloques clasificados; no se detectó omisión textual adicional.
- Próximo: revisar medios visuales retenidos de Parte V conforme a la matriz, sin integrar imágenes sin procedencia/contexto técnico suficiente.




## 2026-12-07 — MAN-PARTE-VI-MEDIA-001 (inicio de auditoría)
- Se registra el inventario de 30 referencias visuales de Parte VI, con 25 medios propios únicos y reutilizaciones entre fuentes.
- Se respalda el workflow de extracción y se prepara la extracción selectiva con verificación de integridad y contexto.



## 2026-12-07 — MAN-PARTE-VI-MEDIA-001 (extractor selectivo)
- Se añade un extractor de medios originales de Parte VI con validación de SHA Git, tamaño y SHA-256.
- Se actualiza el workflow para publicar un artefacto de 25 medios únicos y su contexto bajo etiqueta aislada; no se modifican módulos ni assets.


## 2026-12-07 — MAN-PARTE-V-MEDIA-RECONCILE-001
- Revisión de 31 medios originales Parte V contra inventario, assets y M7.
- image29 QR decodificado al video de motocicletas ya enlazado; image28 duplicado visual confirmado.
- Detectada discrepancia entre matriz y HTML para image5 (marca de agua ManualsLib); queda pendiente de procedencia/derechos.
- CSS M7 revisado estáticamente; Beta real pendiente.


## 2026-12-07 — corrección de auditoría de image6 Parte V
- Confirmado que image6 ya estaba integrada en M7 entre image5 e image7; no se añade duplicado ni se modifica el HTML.
- Se corrige el estado anterior de la matriz y auditoría.



## 2026-12-07 — MAN-PARTE-V-MEDIA-RECONCILE-001 (resolución de derechos)
- Se identificaron marcas de agua ManualsLib y RustyAutos en dos figuras de M7.
- Se decide retirar ambas referencias y archivos publicados; image7 permanece con alcance Kia explícito.


## 2026-12-07 — cierre corregido de medios Parte V
- Reconciliados 31/31 medios con contexto OOXML y HTML M7.
- Corregidos estados provisionales: image6 e image17 ya estaban integradas; image20/21/30 tienen SHA-256 exacto; image13 aparece en dos contextos fuente; image29 QR enlaza al video ya integrado.
- Sin cambios productivos; Beta visual pendiente.


## 2026-12-07 — MAN-HISTORICAL-PDF-MIGRATION-001
- Comparados por SHA-256 los 37 medios raster de los PDF históricos contra inventario DOCX y assets vigentes.
- 37/37 coincidencias exactas; sin recursos históricos exclusivos ni cambios productivos.
- Se mantiene pendiente el análisis de formatos Word no estándar y páginas vectoriales.


## 2026-12-07 — MAN-PARTE-VI-MEDIA-001
- Extractor selectivo reforzado con detección de colisiones de nombres de archivo antes de escribir medios OOXML.
- Respaldo exacto del script previo: blob `b7126644a9b33c36d882c1a191365ded8b9b4f7d`.
- Pendiente ejecutar extracción aislada y comparar 25 medios/30 referencias.


## 2026-12-07 — MAN-PARTE-VI-MEDIA-001
- Se corrigió el extractor selectivo de Parte VI para aplicar el workaround CRC ya utilizado por el extractor general; se mantuvieron las verificaciones de tamaño y SHA-256.
- Workflow 47840500125 SUCCESS: 25 medios únicos y 30 referencias contextuales en el artefacto 16068333613.
- Triage visual preliminar: image2/image3/image9 coinciden por SHA-256 con assets M7; image24 es pixel-idéntica a un asset M1. Los otros 21 medios quedan pendientes de cotejo individual.
- Sin cambios de HTML, CSS ni assets productivos.


## 2026-12-07 — MAN-M7-QR-VIDEO-EMBED-001
- `modulos/modulo7.html`: cinco apariciones QR sustituidas por reproductores en su contexto; los reproductores de bomba tradicional/ignición se reubicaron junto a sus explicaciones y se añadieron los contextos de alimentación temporizada y Yamaha WR155.
- Se mantienen seis reproductores en M7 para cuatro IDs únicos, con enlaces alternativos de YouTube. Se eliminaron las referencias HTML a QR; los archivos fuente permanecen en assets.
- Se reutiliza el CSS responsive existente; no se modifican estilos.
- Verificación estática: seis iframes, cuatro IDs únicos, seis bloques y cero referencias QR. Reproducción manual y revisión Beta responsive pendientes.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-001 y reorganización documental
- Se creó una única auditoría activa para comparar el PDF y las siete partes DOCX: `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`. Incluye hallazgos, evidencia, correcciones propuestas y plan de continuación; no se modificó código productivo.
- Se consolidó el backlog en `Tareas_activas_38.md`; el registro raíz anterior se preservó íntegro como `Tareas_activas_historico_2026-12-07.md` y `Tareas_activas.md` pasó a ser índice.
- Se compactó `checkpoint.md`: 240 registros antiguos trasladados a `checkpoint_historico.md`; se conservan 29 recientes y se añade el checkpoint de esta etapa (30 entradas activas).
- Inventario de auditorías: 173 archivos `Auditoria*.md` más el registro acumulado `Auditoría.md`; los históricos se conservan. Esta revisión tiene un único archivo activo.
- QA responsive run 47846422017: 149 ejecuciones, 34 incidencias; axe-core y navegación/teclado SUCCESS; responsive FAILURE.
- No se realizaron cambios en HTML, CSS, JavaScript ni assets. La auditoría y validación manual siguen abiertas.

- Addendum MAN-QA-VISUAL-FUNCIONAL-001: se registró la diferencia de orden de las figuras Ford Territory 2025 (PDF F29→RY02; M7 RY02→F29); la secuencia DOCX debe confirmarse antes de corregir.

- Addendum de auditoría: Parte II image15 coincide visualmente con la infografía M3 de identificación del vehículo; Parte IV image34/image36 coinciden con los recursos web de M7 y conservan composición/contexto. La escala renderizada continúa pendiente.

- Addendum de auditoría Parte V: image24 es un icono de advertencia amarillo que M7 presenta en dos figuras de ancho completo; image14 coincide con Check Engine pero hereda 260 px; image13 es una cuadrícula de iconos recortados en Word y M7 conserva dos iconos individuales Lock/Unlock. Se registraron F-017 a F-019; sin cambios de código.

- Addendum de clasificación de medios Parte V/VI: QR de Parte V sustituidos por players; imagen13/image9 de candados tratada como recorte de iconos; image14 Check Engine; image24/image3 triángulo amarillo; tablas/fusilera Ford Territory presentes; imágenes con marca de agua excluidas y diagramas/pinouts Parte VI retenidos por validación OEM/derechos.

- Addendum de auditoría: inventario actual de 66 acordeones en M1–M12, cero activos al cargar; el avance automático previo no cubre la apertura inicial. Se registró F-020. README.txt mantiene 18 secciones con todas las casillas [x] pese a tareas abiertas; se registró F-021.

- Se formalizó el plan de fase `Plan_MAN-QA-VISUAL-FUNCIONAL-001.md`; el único archivo de auditoría continúa siendo `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`. No se modifica código.

- Addendum de estado heredado: se incorporó a la auditoría y al registro maestro el resumen de triage textual de Partes I–VII. Se distingue expresamente el cierre textual de la paridad visual, que continúa abierta.


## 2026-12-07 — MAN-CP-DOCS-CLEANUP-TASKS-001
- Se contrastó el estado remoto de la rama `redesign/manual-ux-2026-11-30` con el registro maestro y el checkpoint.
- Auditorías: 174 archivos identificados en la raíz de gestión; la revisión visual/funcional actual usa un único informe activo. Los informes anteriores se mantienen como históricos para preservar trazabilidad y referencias.
- Tareas: `Tareas_activas_38.md` ya centraliza las tareas vigentes; `Tareas_activas.md` es el índice y los registros previos se conservan como históricos. Se detectó que falta el archivo numerado `Tareas_activas_30.md` dentro de la secuencia descrita por el índice; queda pendiente verificar su destino histórico.
- No se eliminó ningún archivo ni se modificó código productivo. Esta actividad confirma el trabajo de limpieza/consolidación que ya estaba aplicado en HEAD.


## 2026-12-07 — MAN-CP-DOCS-AUDIT-RESET-002
- Por orden directa del responsable se eliminaron 175 archivos de auditoría antiguos, incluidas copias en respaldos y el mockup de auditoría.
- Se creó `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md` como único registro de la nueva auditoría visual/funcional. Comienza desde cero; no se copiaron hallazgos ni conclusiones previas.
- Se actualizaron el registro maestro de tareas, su índice y checkpoint. Los registros históricos de tareas se conservaron.
- No se modificó código productivo ni la rama protegida `main`.

- Corrección documental posterior al reset: se actualizaron referencias residuales en `Tareas_activas_38.md` para que apunten exclusivamente al nuevo archivo de auditoría; los antecedentes de tareas quedaron expresamente sujetos a revalidación.


## 2026-12-07 — MAN-CP-CLEANUP-AUDIT-COPIES-003
- Eliminadas 13 copias residuales de informes `Auditoría.md` ubicadas dentro de respaldos históricos.
- Conservados los respaldos de código, planes de implementación, scripts auxiliares y registros históricos de tareas.
- Normalizados saltos de línea y referencia de auditoría vigente en `Tareas_activas_38.md`.
- No se modificó código productivo.

## 2026-12-07 — MAN-CP-TASK-HISTORY-RECONCILE-004
- Corregido el índice de tareas para no afirmar que existe `Tareas_activas_30.md`; se verificó su ausencia en el árbol actual y en el árbol histórico consultado.
- Se conserva todo el historial de tareas disponible sin reconstrucciones especulativas.
- Cierre de limpieza documental: informes antiguos eliminados, un único archivo de auditoría nuevo y referencias vigentes actualizadas.

## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo textual M1
- Se cotejó M1 con PDF pp. 5–8 y DOCX Parte I, párrafos 109–182, usando el extracto textual de fuentes y el contexto de medios disponible; el blob DOCX de Parte I se mantiene identificado en la rama.
- La introducción coincide con la fuente; el bloque de presaberes conserva el contenido principal. No se identificaron imágenes fuente en los pasajes de M1 cotejados.
- Se registraron QA-VIS-002 (condensación de competencias), QA-VIS-003 (definiciones del glosario abreviadas y cambio de «Ubicación (Pooling)») y QA-VIS-004 (diferencia «Triangulación/Trilateración» pendiente de validación técnica).
- Se confirma que el glosario al final de M1 es la ubicación editorial correcta. No se modificó código ni recursos productivos; Beta responsive sigue pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo textual M2
- Cotejados PDF pp. 9–13 y DOCX Parte I, párrafos 199–395: clasificación de unidades, modelos GV300, GV58LAU, GV75W y tablas de pines.
- Se registran QA-VIS-005 a QA-VIS-009: precauciones GV58LAU incompletas; contradicción fuente/web en conexión GV75W; afirmaciones IP67/maquinaria pesada sin respaldo en el pasaje; punto de tierra pin 6 incompleto; diferencia de versiones GV58LAU omitida.
- Se mantiene como conforme la advertencia que distingue 8–36 V en texto fuente de 8–32 V en etiquetas GV300, condicionada a la revisión exacta.
- Figuras y etiquetas requieren cotejo visual individual; periféricos y CAN/LIN deben cotejarse con sus fuentes respectivas. No se modificó código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M3
- Cotejados PDF pp. 20–35 y DOCX Parte II, párrafos 154–245: preparación, OT, recepción, inspección y comienzo de preinstalación.
- Se registran QA-VIS-010 (orden de recepción reordenado y saludo duplicado), QA-VIS-011 (fuente inconsistente en secuencia Smart Key; web remite al OEM) y QA-VIS-012 (diferencia sobre usar brillo del probador de línea para estimar voltaje).
- Verificación visual de tres figuras fuente: image15, image16 e image17 coinciden con las imágenes web de identificación del vehículo, aseguramiento del área e inspección visual interior.
- Resto de imágenes, formulario OT, responsive y navegación quedan pendientes. Sin cambios de código ni assets productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M4
- Cotejados DOCX Parte III/IV: arnés, conexiones, calibres 16/22, tendido, empalmes, encintado y terminales. La correspondencia textual se conserva en los puntos revisados.
- Verificadas visualmente cuatro figuras fuente (image39–42): puntos de conexión, recorrido del arnés, calibres de cable y empalmes escalonados; coinciden con los recursos web.
- Se registran QA-VIS-013 (contradicción de soldadura en micrófono), QA-VIS-014 (detalles de conexión/ubicación de micrófono omitidos) y QA-VIS-015 («Norma Técnica» sin referencia identificada).
- Quedan pendientes imágenes de empalmes/terminales/relés/periféricos, pruebas, aceptación y responsive. Sin cambios de código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M5
- Cotejados PDF pp. 14–20 y DOCX Parte II, párrafos 1–165: multímetro, probador de línea, desarmadores, cúter, pelacables, remachadora, otras herramientas y materiales.
- Se registran QA-VIS-016 (medidas de desarmadores/cubos añadidas sin respaldo en el pasaje), QA-VIS-017 (criterios contradictorios M3/M5 sobre brillo del probador) y QA-VIS-018 (duplicación coaxial/fibra entre M4/M5 y desmontaje entre M5/M6).
- Imágenes fuente de herramientas y seguridad pendientes de cotejo visual individual; responsive pendiente. Sin cambios de código ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M6
- Cotejados PDF pp. 100–108 y DOCX Parte VII: reinstalación, limpieza, desinstalación y reactivación.
- Se registran QA-VIS-019 (falta método/figura de localización por botón de pánico), QA-VIS-020 (falta umbral de un mes y condiciones de reemplazo con unidad REC) y QA-VIS-021 (contenido adicional de desmontaje/almacenamiento sin fuente directa identificada en los pasajes).
- Figuras y responsive pendientes. Sin cambios de código ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / inspección preliminar M7
- Inventario estático de `modulos/modulo7.html`: cinco acordeones principales, seis instancias de video con cuatro IDs únicos y recursos de relés, señales, Push Start, bomba, BCM y motocicletas.
- QA-VIS-022: el mismo recurso compuesto `m7_bloqueo_seguros_iconos.png` aparece dos veces en 7.2.2; la pertinencia de la repetición queda pendiente de cotejo con la fuente.
- Check Engine requiere confirmar escala en navegador; no se declara defecto sin evidencia.
- No se completó aún el cotejo PDF/DOCX de M7, ni las pruebas responsive o de reproducción real. No se modificó código ni assets.
- Se registró la aclaración estructural del responsable: glosario al final; introducción breve en panel lateral y completa al inicio de M1; navegación lateral propia en sustitución de la tabla de contenido del PDF.

## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA estático complementario M7
- Verificadas 53 referencias de imagen: todas las rutas locales existen en el árbol del repositorio.
- Verificados seis iframes y cuatro IDs únicos; cero anclas locales rotas y cero IDs HTML duplicados.
- Se identificaron cuatro recursos gráficos referenciados dos veces; las repeticiones quedan pendientes de cotejo contextual y no se consideran errores automáticos.
- Sin workflows push asociados al commit documental. La comprobación no sustituye pruebas en navegador ni reproducción audiovisual real.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / control secuencial M1–M12
- Se revisó el estado real del informe: los cotejos textuales M1–M6 existen en orden, pero no representan cierres integrales; M7 cuenta únicamente con inventario estructural y QA estático, sin cotejo completo PDF/DOCX.
- Se agregó a la auditoría una matriz explícita M1–M12 y una regla de avance por puertas: terminar todas las secciones, medios, estructura, interacción y responsive del módulo actual antes de pasar al siguiente.
- La reanudación vuelve a M1 para completar su cobertura visual/funcional pendiente; no se repiten ni eliminan los hallazgos textuales QA-VIS-002 a QA-VIS-021. M7 se mantiene preliminar y M8–M10 no iniciados.
- No se modificó código, CSS, JavaScript ni recursos productivos. No se declara ningún módulo cerrado ni prueba visual/Beta aprobada por esta actualización documental.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / M1, cobertura de sección 1.2
- La inspección completa del HTML de M1 identificó diez subsecciones de fundamentos eléctricos sin trazabilidad PDF/DOCX en el cotejo M1 registrado (PDF pp.5–8; DOCX Parte I párrs.109–182). Se registra QA-VIS-023 como pendiente de evidencia, no como omisión confirmada.
- Inventario estático: cuatro acordeones, dos tablas en 1.2, tabla de glosario, dos iconos de advertencia; sin formularios ni reproductores. La presentación responsive y la correspondencia visual de iconos/tablas siguen pendientes.
- M1 permanece abierto y bloquea el avance a M2. Sin cambios en código, estilos ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / trazabilidad de M1 1.2 con las siete fuentes
- Se inspeccionó el artefacto textual del run 47842603679 (artifact 16070121595; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19) y se verificaron los blobs actuales del PDF y siete DOCX.
- La sección web M1 1.2 agrupa temas distribuidos entre Partes III, VI y VII, no una sección equivalente de Parte I. QA-VIS-023 detalla correspondencias por subapartado y contenido que no se localizó en las fuentes principales.
- No se localizaron Ley de Ohm, P=V×I, PWM ni clasificación analógica/digital en las siete partes principales/PDF. Se excluyen manuales complementarios como evidencia para el manual principal.
- Se documenta una diferencia PDF/DOCX en alternador: DOCX Parte VII párrs.1266–1291 desarrolla diagnóstico del sistema de carga; el PDF extraído no contiene el término.
- M1 sigue abierto; sin cambios productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-024 y QA-VIS-025
- QA-VIS-024 registra conceptos de M1 1.2.1–1.2.3 (Ley de Ohm, P=V×I, PWM, clasificación analógica/digital y sentido de electrones) sin correspondencia directa localizada en las siete fuentes principales/PDF; queda pendiente aprobación técnica.
- QA-VIS-025 registra diferencia entre fuentes: DOCX Parte VII párrs.1266–1291 contiene diagnóstico del sistema de carga/alternador, mientras que el PDF consolidado no contiene ese bloque en su extracción textual.
- M1 sigue abierto; no se modificó código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / inventario visual M1
- DOCX Parte I párrs.109–182 y PDF pp.5–8 no contienen figuras didácticas en los bloques M1 cotejados.
- Los dos usos web de warning_icon.png se inspeccionaron como iconos de advertencia (triángulo amarillo/exclamación), no como figuras; CSS 34×34 px.
- Las tablas M1 están envueltas en .table-scroll; se mantiene pendiente prueba visual responsive y teclado. Sin cambios productivos.


## 2026-12-07 — mantenimiento del checkpoint
- Se trasladaron los siete registros más antiguos de checkpoint.md a checkpoint_historico.md, conservando el contenido íntegro y manteniendo exactamente 30 registros recientes en checkpoint.md.
- Histórico commit b066d343d3698c54d03ff16be8204652d649347a; checkpoint actualizado commit bc895f66d5ff490d587a1f0c607479ff3e2ed7fb.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-026
- Se registró el requisito de evaluar la cobertura introductoria de electrónica vehicular y sistemas modernos de encendido en M1 1.2. La diferencia respecto del PDF/DOCX no se considera defecto por sí sola cuando se trata de ampliaciones didácticas correctas incorporadas después de la migración.
- Se incluyeron como criterios DC/AC, magnitudes eléctricas, polaridad, sistemas nominales de 12/24 V, batería, alternador, regulación, distribución/protección y una explicación breve de encendido por llave, botón/Smart Key, tarjeta y arranque sin botón mediante autorización electrónica y pedal de freno.
- La solicitud queda registrada para evaluación; no se modificó contenido productivo ni se implementaron todavía estas ampliaciones.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / matriz individual de M1 1.2
- Se amplió QA-VIS-023 con trazabilidad individual de los diez subapartados: PDF p.7 y pp.32–33; DOCX Partes III, VI y VII con párrafos específicos para voltaje/baterías, ignición, fusibles, relés, masa y ubicaciones.
- Se clasificaron correspondencias parciales, ampliaciones didácticas y diferencia documental del alternador. No se trató la ausencia en PDF/DOCX como defecto automático.
- QA-VIS-024 incluye validaciones técnicas pendientes sobre corriente convencional/electrones, referencia 12/24 V, rango analógico 0–12 V, afirmación PWM y regla universal Add-a-Fuse.
- QA-VIS-025 mantiene la diferencia PDF/DOCX sobre alternador; QA-VIS-026 conserva el requisito de electrónica básica y tipos modernos de encendido sin implementar cambios de contenido.
- Sin cambios productivos ni pruebas visuales de navegador; M1 continúa abierto y bloquea M2.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M1 1.3 y glosario
- Cotejados 1.3 contra PDF p.7 y DOCX Parte I párrs.140–163; se registran diferencias en detalles de competencias que QA-VIS-002 ya identificaba.
- Cotejado glosario contra PDF p.8 y DOCX Parte I párrs.166–182; QA-VIS-003 mantiene omisiones de precisión y diferencia terminológica «Ubicación (Pooling)».
- Se confirma que las entradas complementarias de telemática no desplazan el glosario fuente y que su ubicación al final de M1 es correcta.
- No hubo cambios productivos. No se ejecutó navegador ni investigación externa; se registra como limitación, no como prueba aprobada.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA estructural estático M1
- Inspeccionados modulos/modulo1.html, assets/css/style.css, assets/js/main.js, assets/js/navigation.js y referencias locales.
- Sin IDs duplicados ni enlaces internos rotos en M1; dos tablas están contenidas en wrappers de scroll horizontal; dos iconos de advertencia usan escala CSS 34×34 px.
- Los breakpoints y reglas focus-visible existen, pero no prueban el renderizado real. No se ejecutó navegador; QA visual móvil/escritorio permanece pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-027
- **Archivos:** `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambios:** registro de cotejo de introducción y presaberes M1 (PDF pp.5–6; DOCX Parte I párrs.109–138), correspondencias y ampliaciones que requieren validación de alcance.
- **Resultado:** sin cambios en HTML, CSS, JavaScript ni recursos. M1 permanece abierto; QA visual y consulta técnica externa no ejecutados por falta de herramientas disponibles.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-028
- **Archivos:** auditoría única, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambios:** cotejo de tablas/avisos M1 y revisión estática de acordeones, navegación, búsqueda, accesibilidad y CSS responsive.
- **Resultado:** sin cambios productivos. No se ejecutó prueba visual real: Chromium headless agotó el tiempo de espera al cargar el sitio remoto. M1 permanece abierto.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-029
- **Archivos:** auditoría única, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambio:** registro de excepción local de alineación izquierda en `#m1-introduccion` frente a norma de texto justificado.
- **Resultado:** hallazgo pendiente; no se modificó CSS ni contenido productivo.


## 2026-12-07 — Aclaración de alcance MAN-QA-VISUAL-FUNCIONAL-002
- Se formaliza que la fase actual es exclusivamente auditoría visual comparativa web vs PDF/Word.
- Se prohíbe modificar código, estilos, recursos, imágenes, estructura o contenido del manual y aplicar correcciones durante la auditoría.
- Los hallazgos se registran en el archivo único. La inspección estática no se contabiliza como comparación visual; sin renderizado real, el control visual queda pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / norma de auditoría y QA-VIS-030
- **Norma:** añadida a `documentos/gestion/Normas_repositorio.md` la regla de auditoría exclusivamente visual/comparativa, prohibiendo modificaciones del manual durante la fase.
- **Auditoría:** registrado QA-VIS-030 para PDF pp.5–8, Word Parte I párrs.109–182 y M1 web.
- **Resultado:** el cotejo visual lado a lado queda pendiente por falta de vistas renderizadas. No se modificó el manual productivo.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-031 — evidencia CI M1
- Se recuperó el artefacto Chromium/Playwright del run 47858867300 con capturas reales de M1 en ocho anchos de 320 a 1440 px.
- Las ocho pruebas de M1 reportan HTTP 200, sin overflow horizontal, dos imágenes cargadas, cero rotas/sin alt y cero errores JS/consola.
- Se actualizó la auditoría única para reemplazar la limitación anterior de falta de captura web: ahora queda pendiente únicamente conseguir renders de las páginas PDF/Word correspondientes para la comparación lado a lado.
- Se confirmó que los commits posteriores al render solo cambiaron documentación de gestión/históricos; no hubo cambios en código o assets productivos. Sin modificaciones al manual.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-032 y recuperación de fuente M1
- Se registró que los avisos «REGLA DE FUSIBLES» e «Importante: la ubicación no es universal» comparten el mismo icono de advertencia; queda pendiente confirmar su clasificación frente a la convención general del manual.
- Se inspeccionaron los artefactos Pages y de extracción, además de la biblioteca de archivos: no se recuperaron los renders fuente PDF pp.5–8 ni páginas Word Parte I 109–182.
- Se mantiene la comparación visual fuente-web pendiente sin sustituir las fuentes por presentaciones. No se modificó el manual ni los documentos fuente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-033 — tabla M1 móvil
- Se confirmó que la tabla 1.2.10 se comprime en 320/390 px, con fragmentación excesiva de palabras y filas altas. El hint de scroll aparece sin overflow horizontal real.
- Causa observada en la estructura actual: el wrapper no usa la variante `.table-scroll--wide` a la que CSS aplica ancho mínimo de 520 px.
- Se registra el hallazgo sin corregir código. La tabla es complemento web; no existe en los pasajes fuente M1 cotejados.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / confirmación visual QA-VIS-029
- Las capturas Chromium M1 confirman alineación izquierda del bloque «Propósito del manual» a 390 y 1440 px, frente a la norma de texto justificado.
- La tabla de glosario se revisó en 320/390 px sin recorte lateral aparente; se mantiene observación de legibilidad sin nuevo hallazgo independiente.
- No se modificó CSS ni contenido productivo.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / requisitos ampliados y QA-VIS-034
- Se ampliaron en la norma los controles de imágenes, iconos funcionales en línea, dimensiones, relaciones de aspecto, ajuste de texto, alineación, navegación, economía del lenguaje y metatexto editorial.
- Se registró el título extenso de M1 1.3 y dos frases metatextuales al cierre de 1.3/1.4 para revisión editorial futura.
- Se distinguieron las referencias internas concretas útiles de las frases que describen la estructura del manual. No se modificó contenido productivo.


## 2026-12-07 — corrección de trazabilidad de fuentes M1
- Confirmado que el PDF consolidado y Word Parte I sí están versionados en el repositorio. Se corrigió el registro para distinguir la búsqueda fallida en Library de la disponibilidad real en GitHub.
- Sigue pendiente obtener render de las páginas fuente M1 para cotejo visual; no se modificaron fuentes ni manual.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / criterios editoriales e iconográficos adicionales
- Se precisó que rótulos como «Imágenes para referencia visual» no deben aparecer en el manual web; todas las imágenes ya cumplen esa función. Se deben registrar las apariciones y retirarlas únicamente en una fase de corrección autorizada, sin retirar imágenes ni pies técnicos útiles.
- Se incorporó la semántica de triángulos: amarillo para nota importante que requiere atención; rojo para advertencia cuyo incumplimiento puede dañar el sistema eléctrico del vehículo.
- Se identificaron los recursos `warning_icon.png` (amarillo) y `warning_icon1.png` (segundo triángulo, categoría roja según el criterio del responsable), además de iconos independientes `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png` para Lock y Unlock.
- Se actualizaron normas, auditoría única, tareas, plan y checkpoint. Solo cambios de gestión documental; no se modificaron módulos, código, estilos ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-036
- Se hizo un inventario estático preliminar de rótulos de referencia visual, triángulos de advertencia y Lock/Unlock en M1–M12.
- No se encontró el rótulo literal «Imágenes para referencia visual»; se separaron pies descriptivos útiles de metatexto genérico que deberá revisarse.
- Se identificó uso de triángulo amarillo en M1/M3 y rojo en M2–M9; la clasificación final requiere leer cada aviso por su consecuencia técnica.
- Se confirmó en M7 el uso de recursos distintos para Lock y Unlock. No se modificaron archivos productivos.

 
## 2026-12-07 — prioridad de comparación visual / workflow de renders M1
- Se estableció la comparación visual directa PDF/Word contra el manual web como prioridad general obligatoria de auditoría.
- Se documentó la obligación de resolver impedimentos técnicos en la misma sesión y dejar un procedimiento reproducible en auditoría/checkpoint.
- Se agregó el workflow auxiliar `.github/workflows/qa-source-visual-m1.yml` para renderizar PDF pp.5–8 y páginas Word asociadas a párrafos 109–182. Ejecución #47890510692 en curso.
- No se modificaron módulos, estilos, imágenes ni contenido fuente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / diagnóstico QA-VIS-038
- Se inspeccionó el log del run 47890510692: la etapa DOCX falló por CRC defectuoso en `word/media/image5.png` al validar el paquete completo con python-docx; no se publicó artefacto.
- Se confirmó que HEAD c63ba8b ya contiene lectura XML directa de `word/document.xml` con zipfile/lxml para evitar validar medios ajenos al texto. Se ajustó el disparador del workflow para ejecutar esta versión al actualizar checkpoint.
- Sin cambios al manual productivo ni a las fuentes. La comparación visual queda pendiente del nuevo artefacto.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-039, primer cotejo visual M1 completado
- Se resolvió el renderizado de Word mediante lectura XML directa y conversión LibreOffice; run 47893102337 SUCCESS, artifact 16091319603.
- Se compararon PDF pp.5–8, Word Parte I páginas 6–9 y capturas web M1 desktop 1440/móvil 390. No hay figuras didácticas fuente en el tramo; introducción, presaberes, competencias y glosario están presentes. Se mantienen diferencias de texto/definiciones ya registradas en QA-VIS-002/003/004/034.
- Próxima etapa: cotejo visual de M1 1.2.1–1.2.10 con PDF pp.7,32–33 y DOCX Partes III/VI/VII. M1 abierto; M2 bloqueado. Sin cambios productivos.


## 2026-12-07 — consolidación del workflow de renders M1
- El flujo independiente de fuentes eléctricas no generó ejecución en su primer push; se integró como segundo job del workflow M1 ya registrado para asegurar ejecución y trazabilidad.
- Se añadieron los DOCX Partes III/VI/VII a los filtros y se preparó el render PDF pp.32–33 y párrafos mapeados de 1.2. Se eliminará el workflow duplicado no ejecutado.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-040, render de fuentes M1 1.2
- Run 47894752310 SUCCESS; artifact 16094590575 con PDF pp.32–33 y páginas relevantes de DOCX Partes III/VI/VII.
- Se clasificaron figuras de baterías, arneses, empalmes, ignición, fusibles, relés y alternador por su contexto operativo; no son imágenes que deban duplicarse en el bloque introductorio M1 1.2.
- La tabla de ubicaciones 1.2.10 confirma compresión excesiva a 390 px (QA-VIS-033); el glosario móvil queda como observación de legibilidad. M1 sigue abierto; M2 bloqueado.


## 2026-12-07 — ajuste de disparadores QA visual M1
- Se limitaron los eventos push a cambios en los PDF/DOCX fuente que afectan la evidencia; los commits de gestión documental ya no repiten la conversión y render. Se conserva ejecución manual por workflow_dispatch.


## 2026-12-07 — verificación final de estado del repositorio
- GitHub API confirma rama de trabajo HEAD 6f663e3753f88c700d8604d3a40f6f6f4aa3742b y main HEAD 9371492ebe968f9b4f6913d1d6f5e319c5e063e9; main no fue modificada.
- La API reporta `protected=false` para ambas ramas; se deja constancia sin alterar configuración. El README de raíz disponible es `README.txt`, no `README.md`.


## 2026-12-07 — MAN-DEV-BLOCKER-LOG-001 y continuidad M1
- Se creó Registro_bloqueos_y_metodos_resolucion.md con procedimientos reproducibles e incidentes BLK-001 a BLK-004.
- Se incorporó a Normas_repositorio.md la regla de continuidad ante fallas de conexión, comunicación, herramientas y permisos. NORMAS_DESARROLLO.md no se modificó por su prohibición expresa.
- Se continuó M1 inspeccionando los dos avisos triangulares de modulo1.html; QA-VIS-041 registra clasificación contextual pendiente. Sin cambios productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / continuidad M1 tras registro de bloqueos
- Se inspeccionaron los dos avisos triangulares de modulo1.html; ambos usan warning_icon.png amarillo. QA-VIS-041 mantiene pendiente la clasificación contextual; Add-a-Fuse sigue cuestionado en QA-VIS-024.
- Sin cambios productivos. M1 abierto; M2 bloqueado.


## 2026-12-07 — QA-VIS-041, avisos triangulares M1
- Se registró que los dos avisos de M1 1.2 utilizan el triángulo amarillo. La clasificación final queda pendiente según consecuencia técnica; Add-a-Fuse sigue cuestionado por QA-VIS-024. No se modificó código productivo.


## 2026-12-07 — ampliación de pruebas Beta M1
- Se añadieron verificaciones específicas de tabla 1.2.10, glosario, acordeones, navegación por hash, sincronización del panel y triángulos. Permanecen pendientes de ejecución en navegador real.
- Inspección estática de main.js/navigation.js/CSS confirma estructura y lógica declarada, pero no sustituye la prueba interactiva. QA-VIS-033 sigue abierto.


## 2026-12-07 — actualización del plan MAN-QA-VISUAL-FUNCIONAL-002
- Se incorporó el nuevo registro de bloqueos y el procedimiento de continuidad; QA-VIS-041 y los controles Beta M1 quedan reflejados en el plan. Sin cambios productivos.


## 2026-12-07 — continuación M1 QA-VIS-042 a QA-VIS-044
- Se inspeccionaron renders fuente PDF p.33, Word Parte III p.4 y Word Parte VII p.56 desde el artefacto 16094590575. Se documentó la composición de las figuras de batería, el alcance de diagnóstico de alternador y la clasificación contextual del aviso de ubicación.
- QA-VIS-042/043/044 agregados a la auditoría única; pruebas Beta y plan actualizados. Sin cambios a código, recursos o fuentes.


## 2026-12-07 — QA-VIS-045, automatización de navegación M1
- Se descargó y revisó el artefacto 16076068382 del run 47858867300. report.md confirma 230/230 PASS, incluidos deep links, acordeón, retorno al índice, teclado y autoavance contextual M1.
- QA-VIS-045 agregado al informe único; Pruebas Beta y plan separan los controles automatizados de los pendientes manuales. QA-VIS-001 sigue abierto. Sin cambios productivos.


## 2026-12-07 — QA-VIS-046 y actualización responsive M1
- Se descargó y analizó el artefacto responsive 16077667877. El reporte marca FAIL (149 ejecuciones, 34 incidencias), sin errores de consola. M1 no tiene fallos de carga ni overflow global en ocho viewports; QA-VIS-033 sigue confirmado por compresión visual de tabla y mensaje de scroll sin scroll interno.
- Se separaron señales automatizadas de defectos confirmados en M4/M7/M11; todos requieren cotejo directo con las fuentes antes de cambios.


## 2026-12-07 — QA-VIS-047, accesibilidad automatizada M1
- Se descargó y revisó artifact 16077167032 del run 47858867300. M1 obtuvo cero violaciones axe-core e incomplete en 390/1366 px. El job general queda REVIEW por hallazgos en otros módulos; no se atribuyen a M1.
- QA-VIS-047, Beta y checkpoint actualizados. Sin cambios productivos.


## 2026-12-07 — QA-VIS-048, cotejo visual de competencias y glosario M1
- Comparados los renders PDF pp.7–8 y Word Parte I pp.8–9 con capturas web M1 390/1440. Se documentó la estructura visual de 1.3 y 1.4 y se confirmó visualmente el contexto de QA-VIS-002/003.
- Se reutilizaron artefactos existentes; no se modificaron fuentes ni código productivo.


## 2026-12-07 — QA-VIS-049, cotejo visual de presaberes M1
- Comparados PDF p.6, Word Parte I p.7 y capturas web 390/1440. Se confirma visualmente la ampliación y diferencia terminológica de 1.1.2 ya registrada en QA-VIS-004.
- No se modificó código ni fuentes.


## 2026-12-07 — QA-VIS-050, cotejo visual M1 1.2.1–1.2.10
- Se inspeccionaron directamente los renders PNG de PDF pp.32–33 y Word Partes III, VI y VII, además de la captura Chromium móvil 390 px completa por tramos y referencia de escritorio 1440 px.
- Se documentó qué material fuente pertenece a preinstalación, arnés, fusibles, relés y diagnóstico, evitando clasificar como omisiones de M1 figuras de otros contextos.
- Se confirmó visualmente la deficiencia responsive de la tabla 1.2.10 ya registrada en QA-VIS-033. Add-a-Fuse queda pendiente de validación técnica.
- Se actualizaron informe único, tareas, Beta, plan y checkpoint. Sin cambios productivos ni modificaciones a main.


## 2026-12-07 — QA-VIS-051, cotejo visual de la introducción general M1
- Comparados PDF p.5, Word Parte I p.6 y capturas web M1 390/1440 px.
- Se confirma conservación de los cuatro párrafos y su orden, junto con fragmentación de palabras mediante guiones en cortes de línea en la web, especialmente móvil.
- Hallazgo incorporado al informe único, checkpoint, tareas, Beta y plan. No se realizaron cambios productivos.


- Se amplió QA-VIS-051 mediante inspección de las capturas M1 a 320/360/390/430/768/1024/1440 px; el patrón de fragmentación aparece en los siete anchos, más evidente en 320/360 px. Sin cambios productivos.


## 2026-12-07 — QA-VIS-052, incorporación de fuente HTML original del PDF
- Localizado `documentos/fuentes/manual/manual.html` en `documentos/fuentes/manual/`, con 115 páginas y PNG asociados. Verificada la combinación de imagen de página y texto HTML posicionado.
- Se inspeccionaron visualmente portada y páginas 9–10; se comprobó que páginas 5–8 tienen contenido textual en HTML aunque su PNG sea blanco. Se documentó método alternativo para consultar páginas/imágenes ante fallas de render.
- La fuente se utilizará solo como referencia visual/contenido; no se copiará su diseño ni se sustituirá el manual web actual. Sin cambios productivos.


## 2026-12-07 — QA-VIS-053, diferencia de jerarquía y numeración de M1
- El HTML fuente convertido presenta presaberes 1.1–1.4 en p.6, competencias bajo 2.1 en p.7 y glosario como capítulo 3 en p.8; la web reorganiza estos contenidos como 1.1.1–1.1.4, 1.3 y 1.4.
- Se registró diferencia de jerarquía/numeración y se dejó pendiente determinar prevalencia con PDF/Word vigentes. Se comprobó que p.5–8 no contienen imágenes de contenido y que p.9 sí contiene cuatro GPS rotulados (Parte II).
- Sin cambios productivos; auditoría observacional.


## 2026-12-07 — QA-VIS-053, control cruzado de rutas del PDF
- Se verificó que `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` apuntan al mismo blob SHA; no son versiones distintas.
- QA-VIS-049 confirma que PDF p.6 y Word Parte I p.7 contienen los cuatro temas en el mismo orden, pero su registro no explicita la numeración individual. Se mantiene abierta la diferencia observada entre HTML convertido y web sin atribuir prevalencia ni afirmar divergencia PDF/Word.
- Auditoría observacional; sin cambios productivos. M1 sigue abierto y M2 bloqueado.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-054
- Se amplió el cotejo de M1 1.2.8–1.2.10 con las páginas 5–9 del HTML fuente convertido y el marcado/CSS vigente.
- Se clasificaron las tres subsecciones como ampliaciones web sin figuras equivalentes en páginas fuente 5–8; la p.9 inicia Parte II y sus imágenes no deben trasladarse a M1.
- Se mantuvieron abiertos QA-VIS-033 (tabla sin scroll interno real), QA-VIS-024 (Add-a-Fuse) y QA-VIS-044 (clasificación roja del aviso de ubicación). Sin cambios productivos ni pruebas de navegador nuevas.


## 2026-12-07 — QA-VIS-055 / QA-VIS-056: cierre visual M1 e inicio M2
- Se registró QA-VIS-055: M1 cerrado como auditoría visual tras completar cotejos de introducción, presaberes, competencias, glosario, fundamentos eléctricos y referencia HTML. Las incidencias existentes permanecen abiertas para una fase independiente de corrección.
- Se registró QA-VIS-056: comparación visual inicial de páginas fuente 9–13 y recursos de imagen de M2. Se anotaron agrupación/orden de unidades descontinuadas, diferencia de acercamiento de etiquetas GV300 y correspondencias de conectores, mapa de pines, GV58 B1 y GV75W.
- Las imágenes fuente manual011.png–manual013.png ya están disponibles y fueron inspeccionadas. No se dispone de captura Chromium M2; posición web y responsive siguen pendientes. Sin cambios productivos.


## 2026-12-07 — QA-VIS-057: auditoría visual de periféricos M2
- Se compararon las imágenes fuente manual055/056 y manual084–090 con el inventario visual de M2.
- Se confirmó que los cuatro sujetos del botón de pánico están presentes, pero el orden DOM de los tres primeros difiere de la secuencia fuente.
- Se registraron omisiones de imágenes/diagramas en antena externa, micrófono, parlante, buzzer y sensores de temperatura/combustible. No se modificó el HTML ni se incorporaron recursos.
- La posición responsive de M2 queda pendiente por falta de captura Chromium renderizada.


## 2026-12-07 — QA-VIS-058: refinamiento de recursos GV300/GV58 en M2
- Se confirmó que las dos vistas de etiquetas GV300W/GV300LAU están presentes como recursos web separados; se corrige la sospecha provisional de QA-VIS-056.
- Se identificó que las imágenes de arnés GV300/GV58 corresponden a la sección fuente de ensamble de arnés (p.40), aunque aparecen dentro del bloque de modelos M2.
- Se registró la ambigüedad visual del arnés GV58 con portafusible 5A junto al texto fuente de ausencia de fusible aéreo. Sin cambios productivos.


## 2026-12-07 — QA-VIS-059: jerarquía y tablas de M2
- Se registró la diferencia entre la jerarquía de fuente p.9 y la distribución web en acordeones 2.1/2.2.
- Se compararon las tablas fuente de p.11–13 con listas/diagramas web; se verificó que los pines 1–16 GV300 aparecen enumerados, por lo que el hallazgo se limita a cambio de formato/jerarquía.
- Sin captura Chromium M2; no se evaluó maquetación responsive. Sin cambios productivos.


## 2026-12-07 — QA-VIS-060: cotejo detallado de periféricos M2
- Se inspeccionaron visualmente las páginas fuente manual084–manual090 y se compararon con M2 2.3.2–2.3.6.
- Se registraron diferencias textuales de antena, micrófono (asignación rojo→pin 1 MICP y dorado→pin 2 AGND), parlante y sensor de temperatura, además de contenido CAN/BCM añadido en el apartado de sensor de combustible sin correspondencia en ese pasaje fuente.
- Se documentaron las fotografías, diagramas y triángulos amarillos ausentes de los bloques web. Sin cambios productivos ni captura Chromium.


## 2026-12-07 — QA-VIS-061/062: botón de pánico y modelos/pines M2
- Se cotejó el texto de botón de pánico con páginas 55–57 y se registraron condensaciones y referencia de color naranja añadida.
- Se confirmó diferencia de color en pin 10 GV300 (fuente morado/línea blanca; web morado/línea negra) y omisión de los puntos de conexión del pin 6.
- Se registraron omisiones de precauciones GV58 y discrepancia entre fuente y web sobre empalmes del conector GV75W. Pendiente validación técnica independiente; sin cambios productivos.


## 2026-12-07 — QA-VIS-063: escala de triángulos amarillos M2
- Se cotejaron los marcadores de precaución de las páginas fuente 12–13 con los avisos GV58/GV75W de M2.
- El CSS web fija `.warning-icon` en 34×34 px; los triángulos fuente ocupan aproximadamente 75–80 px sobre página de 918 px y aparecen junto a marcos horizontales. Se registró diferencia estática de escala/tratamiento; sin captura Chromium ni cambios de CSS.


## 2026-12-07 — QA-VIS-064: trazabilidad del bloque de configuración estándar M2
- Se buscó el contenido de «Configuración de instalación estándar» en todo el HTML fuente convertido; no se encontraron coincidencias de las indicaciones de medidas, corte diagonal o longitud de reserva.
- Se registró como contenido añadido sin trazabilidad localizada, pendiente de cotejo DOCX. No se modificó el bloque.


## 2026-12-07 — QA-VIS-065: cotejo de micrófono y parlante M2
- Se compararon las páginas fuente 10–14 con M2 2.3.3–2.3.4. Se registró omisión de la asignación de micrófono rojo→MICP pin 1 y dorado→AGND pin 2, diferencia en el requisito de ocultamiento y ampliación de la redacción de autorización/confidencialidad.
- Se confirmó que M2 conserva las asignaciones fuente del parlante (rojo/positivo, negro/GND, blanco/pin 9, azul/pin 10) y los criterios principales de ubicación.
- No se modificó código ni recursos.


## 2026-12-07 — QA-VIS-066: figuras de periféricos M2
- Comparadas páginas fuente 14–15 con M2 2.3.4–2.3.6. Se identificaron cuatro figuras sin referencia web: ubicación del parlante, buzzer, conjunto de sensor de temperatura y sensor de nivel de combustible.
- Se precisó la diferencia entre ilustración didáctica y fotografías de componentes. No se modificaron recursos ni HTML.


## 2026-12-07 — QA-VIS-067: buzzer y sensores M2
- Se cotejaron las secciones 2.3.5–2.3.6 con fuente p.15. Se confirmó conservación del pinout de buzzer, módulo/configuración de temperatura y compatibilidad/variabilidad del sensor de combustible.
- No se detectaron omisiones textuales sustantivas en estos apartados; las figuras ausentes siguen registradas en QA-VIS-066. Sin cambios productivos.


## 2026-12-07 — QA-VIS-068: secuencia de figuras de modelos GPS M2
- Se compararon las figuras fuente p.9–10 con los recursos web de identificación de modelos. Se registró inversión del orden visual CalAmp/GMT100 en p.9; los cuatro modelos de p.10 están representados.
- Sin cambios de HTML ni recursos.


## 2026-12-07 — QA-VIS-069: cotejo DOCX de configuración estándar M2
- Revisadas las extracciones textuales de las siete partes DOCX originales (artefacto run 47842603679; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19).
- No se localizaron las instrucciones generales de medir antes de cortar, cortar en diagonal conductores no utilizados ni conservar longitud de reserva.
- La coincidencia de Parte IV, párrafo 155, se limita al cable del botón de pánico y no respalda el bloque general.
- Sin cambios productivos.


## 2026-12-07 — QA-VIS-070: cierre de inspección visual renderizada M2
- Se renderizaron 15 páginas del HTML convertido del PDF (índices 9–13, 55–57 y 84–90) con Chromium a 918×1188 px, y Word Parte I páginas 10–15 a 1102×1426 px mediante LibreOffice/PyMuPDF.
- Se capturó M2 web a 390×844, 768×1024 y 1366×900. Los cuatro acordeones quedaron expandidos; 21 imágenes cargaron; no hubo imágenes rotas, alt ausentes, overflow horizontal ni errores JS/consola.
- Se confirmó solapamiento del botón sticky «Contenido» con el encabezado 2.3.6 en móvil y tablet. Se mantienen los hallazgos de orden CalAmp/GMT100, tablas de pines, botón de pánico y ausencia de figuras periféricas ya trazados.
- Se registró que 2.4 CAN/LIN no tiene sección fuente equivalente identificada; la fuente solo contiene menciones aisladas de CAN/BCM en otros contextos.
- Artefactos: run 47936007594; web ID 16112901093 (SHA-256 b6ea22f2a0f6e6485bb699a22c8eb6e645f7756ed009159613704b49e46ccfed); Word ID 16111492718 (SHA-256 7d69d53b6188fc4ce9fb08e245c7d6a4945586aec7daef0e778e5f03510f6a84).
- M2 queda cerrado en fase observacional. No se modificó código, contenido ni recursos productivos; las correcciones quedan para fase posterior autorizada.


## 2026-12-07 — QA-VIS-071: evidencia renderizada inicial de M3
- Se renderizaron 16 páginas del HTML convertido del PDF (pp.20–35) y Word Parte II (párrafos 155–259, páginas Word 6–15).
- Se capturó M3 web a 360, 390, 768 y 1366 px. Los 38 recursos de imagen cargaron, sin errores JS/consola ni overflow; tres alt vacíos son iconos decorativos de advertencia.
- Se confirmó que las fotografías reales de baterías están presentes en una imagen compuesta; se cierra la ausencia reportada en QA-VIS-013. Se mantiene QA-VIS-042 por el orden distinto de fotografías y diagramas.
- Se registraron el solapamiento sticky con 3.1.6.1, las tarjetas de procedimiento estrechas en móvil y diferencias de secuencia/voltaje/Smart Key.
- Workflow run 47937089125; web ID 16111408977, SHA-256 bcd047a033bfba4dae30569e7733071d1d2855d9ef2528695ab0b99923b9f5c5; Word ID 16112502131, SHA-256 159541c9bc6ddbe3c2aa2724d7784dbbcfbd70e8dce6f6440e4162277642dda6.
- M3 permanece en curso; no se modificó código, contenido ni recursos productivos.


## 2026-12-07 — QA-VIS-072: cierre visual M3 y continuidad M4
- M3 queda cerrado en la fase observacional tras renderizar PDF/HTML pp.20–35, Word Parte II párrs.155–259 y web a 360/390/768/1366 px.
- Se confirmó que las fotos reales de baterías están presentes en la imagen compuesta; QA-VIS-013 se cierra. QA-VIS-042 permanece por el orden distinto de fotos/diagramas.
- Se verificó que las imágenes de ratchet/llaves métricas/palanca y cable coaxial/fibra óptica están representadas en M5; no son omisiones globales. La imagen del relé general 12/24 V no se localizó en M3/M4/M5 y queda pendiente.
- Se mantienen diferencias técnicas de Smart Key/voltaje y de secuencia de procedimiento, documentadas en QA-VIS-010/011/012.
- Siguiente etapa: M4, arnés, conexiones, empalmes, terminales y periféricos. No se modificó el manual web.


## 2026-12-07 — QA-VIS-073: cierre visual M4 y continuidad M5
- Se renderizaron 26 páginas HTML/PDF (índices 10–12, 35–50 y 84–90), 14 páginas Word (Parte III párrs.194–236 y Parte IV párrs.21–138) y M4 web a 360/390/768/1366 px.
- Resultados web: cinco acordeones expandidos, 24 imágenes cargadas, cero rotas, cero alt ausentes, cuatro alt vacíos decorativos, cero overflow y cero errores JS/consola.
- Se confirma solapamiento sticky en el encabezado de distribución/tendido en móvil/tablet.
- QA-VIS-014/015/016 se revalidan: contradicción de soldadura para micrófono, sección 4.5 sin imágenes/pinouts/ubicación de periféricos y afirmación «Norma Técnica» Western Union sin referencia.
- M4 queda cerrado en fase observacional; no se modificó el manual web.
- Siguiente etapa: M5, seguridad y herramientas; revalidar QA-VIS-016/017/018.


## 2026-12-07 — QA-VIS-074: cierre visual M5 y continuidad M6
- Se renderizaron PDF/HTML pp.14–20 (7 páginas), Word Parte II párrs.1–151 (páginas 1–5) y M5 web a 360/390/768/1366 px.
- Resultados: cuatro acordeones, 33 imágenes cargadas, cero rotas, cero alt ausentes, cinco alt vacíos decorativos, cero overflow y cero errores JS/consola.
- QA-VIS-016 se confirma: medidas Torx/hex/sockets y ejemplo Ford Escape 2008–2012 no aparecen en las fuentes.
- QA-VIS-017 se confirma como discrepancia intermodular: M5 sigue la fuente p.15 sobre brillo aproximado; M3 presenta una restricción distinta.
- QA-VIS-018 se cierra como no duplicación sustantiva: M4/M5/M6 presentan contenidos complementarios.
- M5 queda cerrado en fase observacional; siguiente módulo M6, desmontaje, desinstalación y reactivación.


## 2026-12-07 — QA-VIS-075: cierre visual M6 y continuidad M7
- Renderizados PDF/HTML pp.100–108, Word Parte VII párrs.555–721 (páginas principales 22–28) y web M6 a 360/390/768/1366 px.
- Resultados: siete acordeones, dos imágenes, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow y cero errores JS/consola.
- QA-VIS-019/020 confirmados: falta método/figura del botón de pánico y umbral de un mes/condición REC. QA-VIS-021 se cierra por respaldo en PDF pp.25–28.
- M6 cerrado en fase observacional; siguiente etapa M7, señales y relés.


## 2026-12-07 — QA-VIS-076: cierre visual M7 y continuidad M8
- Se renderizaron 33 páginas HTML/PDF, 39 páginas Word (Partes III/IV/V/VI) y M7 web a 360/390/768/1366 px.
- Resultados: cinco acordeones, 53 imágenes cargadas, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow/errores, seis iframes (cuatro IDs únicos).
- Los reproductores se ven negros en las capturas automatizadas, aunque existen enlaces alternativos a YouTube; reproducción real pendiente de verificación.
- Sticky se solapa en móvil/tablet y las galerías dejan espacios verticales excesivos. Se confirma trazabilidad de modelos/relés y se cierra la brecha del relé general 12/24 V (QA-VIS-072) por imágenes en M7.
- M7 queda cerrado en fase observacional; siguiente etapa M8, configuración y diagnóstico.


## 2026-12-07 — QA-VIS-077: cierre visual M8 y continuidad M9
- Se renderizaron PDF/HTML índices109–115 (7 páginas) y M8 web a 360/390/768/1366 px.
- Resultados: cuatro acordeones, tres tablas, tres iconos de advertencia, cero imágenes rotas, cero alt ausentes, cero overflow y cero errores JS/consola.
- La tabla principal usa scroll horizontal con aviso visible; el sticky se solapa con el encabezado inicial en móvil/tablet.
- M8 coincide con el capítulo fuente X «Revisión por falla»; no se identificó DOCX específico.
- M8 queda cerrado en fase observacional; siguiente etapa M9, casos especiales.


## 2026-12-07 — QA-VIS-078: M9 cerrado y M10 iniciado
- Renderizados Word Parte VI párrs.23–75 y Parte VII párrs.555–721; PDF/HTML índices100–108 como contexto M6; web M9 a 360/390/768/1366.
- Cinco acordeones, tres iconos cargados, cero imágenes rotas, cero overflow y cero errores JS/consola. Sticky se superpone en móvil/tablet.
- 9.2 solo contiene un enunciado de caso de parabrisas térmico, sin desarrollo ni fuente Word localizada. Se registra como sección incompleta.
- 9.3 coincide sustancialmente con la lista de modelos restringidos en Word Parte VI. 9.4 y 9.5 amplían contenidos resumidos en M6; no son duplicaciones completas.
- Word Parte VII p.22–23 explica seguir el cable del botón de pánico hasta el arnés GPS; la web solo indica que puede ayudar a localizarlo. Omisión parcial registrada.
- M9 queda cerrado observacionalmente. M10 inicia con investigación de fabricantes, glosario y control documental.
- Artefactos: web 16114372972 (SHA-256 59ad863d2f36a16ad3581dc92bdf8fdd61a969d183bc4e6421729555cf5d40f3); Word 16116056979 (SHA-256 c90f361c7db155ea5e214e0ff015e7c366eb8aa1e122d3741c1fc34e73363dc6).


## 2026-12-07 — QA-VIS-079: M10 cerrado y M11 iniciado
- Renderizados índices PDF/HTML 66–73 y 94–98 como contexto (13 páginas) y web M10 en cuatro viewports.
- Cinco acordeones, cero imágenes, cero overflow y cero errores JS/consola. Sticky se superpone en móvil/tablet; el glosario ocupa 4466 px a 360 px.
- Los índices PDF renderizados corresponden a contenido M7 y no respaldan directamente M10. No se identificó DOCX/PDF específico para fabricantes, glosario o control documental.
- M10 queda cerrado con alcance limitado por ausencia de fuente directa. M11 inicia con las fuentes dedicadas GPS Tracker ST.pdf y GPS Tracker ST.docx.
- Artefacto M10 16114089500, SHA-256 69522a2e7f3aabc748fd3f2f9ef3c0dc86ead98189583f7004d837f64f519144.


## 2026-12-07 — QA-VIS-080: M11 cerrado y M12 iniciado
- Renderizados GPS Tracker ST.pdf (2 páginas) y GPS Tracker ST.docx (3 páginas, página 2 en blanco); M11 web en cuatro viewports.
- Tres acordeones, tres imágenes cargadas, cero rotas, cero overflow y cero errores JS/consola. Sticky se solapa en móvil/tablet.
- Confirmado pinout: 86 rojo +12 V constante, 85 negro GND, 30 verde y 87a azul no se utilizan. La tabla web coincide, pero el diagrama web no muestra la referencia al pin 87a azul que sí aparece en PDF.
- Coinciden prefijo R2 en IMEI/SIM, campos Serie 1/2 y pruebas con monitoreo limitadas a ubicación.
- Defecto HTML: aparece «\\n» literal antes de la primera figura. M11 queda cerrado observacionalmente; M12 inicia con Dashcam JC371.
- Artefacto 16116104021, SHA-256 91026bdfda8f54b2bcf1bed03733af82ff76abb54b24368303391958a79edf63.

## 2026-12-07 — QA-VIS-088: cierre de auditoría visual M12 y corrección del identificador de capturas
- Se renderizaron Dashcam_JC371_Manual_v2.pdf (15 páginas), Dashcam_JC371_Manual_v2.docx (16 páginas convertidas) y M12 web en 360/390/768/1366 px.
- Se expandieron 19 acordeones; 29 referencias de imagen (28 WebP únicos), 0 rotas, 0 alt ausentes/vacíos, 0 overflow horizontal, 0 errores JS/consola y 0 solicitudes fallidas.
- Se registraron QA-VIS-081–087: tabla de operación agrupada bajo accesorios, colores LED incorrectos, marcadores de paso duplicados, pares de imágenes fuente apilados, figura de comunicación celular duplicada/pixelada con texto alt repetido, encabezado 4.7 desplazado y solapamiento sticky.
- M12 queda cerrado en fase observacional. No se modificó HTML, CSS, contenido ni imágenes productivas.
- Se corrigió únicamente el auxiliar `scripts/qa/visual-m12.cjs`: nombres de captura `m11-*` pasan a `m12-*`. La lógica de navegación/captura y las rutas no cambian. Respaldo exacto previo conservado fuera del repositorio durante el cambio.
- Evidencia inicial: run 47946450268, artifact 16116716375, SHA-256 8cf1462c565f5428f786b152caf6ab5869191cb1670870ce635a00a93c400f46. Se ejecutará nuevamente el workflow tras el cambio del auxiliar.

## 2026-12-07 — QA auxiliar M12 revalidado y continuidad de backlog
- `scripts/qa/visual-m12.cjs`: dos prefijos de salida `m11-` cambiados a `m12-`; diff revisado contra respaldo temporal exacto y `node --check` PASS.
- GitHub Actions run 47948110709 SUCCESS; cuatro capturas M12, cero fallos; artifact 16116703377, SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1.
- QA-VIS-089 registra colisiones históricas de IDs 016, 023, 024 y 031 y establece alias de desambiguación sin reescribir registros previos.
- Próxima fase: consolidar/priorizar backlog correctivo sin tocar producción hasta autorización expresa.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: matriz inicial del backlog M1–M12
- Se creó `Matriz_backlog_correctivo_M1-M12.md` con grupos P1–P4, referencias QA, dependencias técnicas, fuentes no localizadas y controles Beta.
- Se mantuvo la fase en análisis/planificación: no se modificó HTML, CSS, JavaScript, contenido ni recursos productivos.
- Se registró que las decisiones técnicas de pines, alimentación, soldadura, medición de voltaje y prevalencia PDF/DOCX requieren validación autorizada antes de proponer cambios.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: lista de cambios atómicos por archivo
- Se creó `Lista_cambios_atomicos_MAN-QA-CORRECTIVO-001.md`, que desglosa los hallazgos por archivo, referencias QA, dependencias técnicas y orden sugerido de lotes.
- No se editó ningún archivo productivo. La fase permanece en análisis y planificación, pendiente de validación del responsable y autorización expresa.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: lotes y dependencias definidos
- Se documentaron lotes 0–4: decisiones técnicas; modelos/conexiones; contenido/medios; UX compartida; aceptación Beta.
- Se actualizó Tareas_activas_51.md: matriz, lista atómica y lotes propuestos completados como planificación. La ejecución de cualquier lote sigue bloqueada hasta autorización expresa.

## 2026-12-07 — QA-VIS-090 y reconciliación de tareas heredadas
- Se documentó la contradicción de ubicación de montaje JC371 (QA-VIS-090) y se incorporó a matriz, lista atómica, plan y Beta.
- Se reconciliaron planes previos: UX013/lector de pantalla, revisión manual de grupos de imágenes, privacidad de image11, estado de MAN-UX-EDT-141 y recursos OEM M10 pendientes.
- Se confirmó como cerrada la corrección MAN-UX-SAFETY-011 mediante MAN-UX-IGN-SAFE-012 y la migración segura MAN-ELECTRICAL-CONTENT-102; no reabrir tareas completadas.
- No se modificó producción.

## 2026-12-07 — MAN-QA-CORRECTIVO-002: backlog ejecutable y plan por fases
- Se creó `Backlog_ejecutable_QA_VIS_001-090.md` con paquetes de tareas atómicas, acciones, archivos, dependencias y criterios de aceptación.
- Se creó `Plan_MAN-QA-CORRECTIVO-002.md` con fases 0–7, orden de ejecución, gates y próxima tarea.
- Se creó `Tareas_activas_52.md` y se actualizó el registro maestro para apuntar a la nueva tarea vigente.
- Se distinguieron hallazgos accionables de registros de evidencia/cierre; se conservaron alias históricos de QA-VIS-016/023/024/031.
- No se modificaron archivos productivos ni fuentes Word/PDF. Próxima tarea: MAN-CORR-A02, corrección sticky/encabezados tras inspección y respaldo.

## 2026-12-07 — Ajuste de trazabilidad individual QA-VIS-001–090
- Se reemplazó la tabla de rangos por una asignación individual para cada identificador QA-VIS-001–090.
- Se preservaron alias de identificadores históricos duplicados y se separaron defectos accionables de registros de evidencia/proceso/cierre.
- Próxima tarea: MAN-CORR-A02 — inspección y corrección focalizada del sticky/encabezados en móvil/tablet.

## 2026-12-07 — Inicio MAN-CORR-A02: auditoría focalizada sticky/encabezados
- Archivos auditados: `assets/css/style.css` (línea 1, 17, 108), `assets/js/navigation.js` (navegación por hash y scrollIntoView, líneas 145–180) y estructura común de módulos 1–12.
- Causa identificada: el control sticky móvil/tablet ocupa la franja superior; los destinos internos se alinean al inicio del viewport y no reservan margen suficiente.
- Se creó `Auditoria_MAN-CORR-A02.md`, `Plan_MAN-CORR-A02.md` y `Tareas_activas_53.md`.
- No se modificó código productivo en el commit de inicio. Próximo: respaldo exacto de style.css y aplicación del offset CSS focalizado.

## 2026-12-07 — MAN-CORR-A02: offset de navegación sticky en móvil/tablet
- Archivo: `assets/css/style.css`, dentro de `@media(max-width:850px)`; añadido `scroll-margin-top:4.5rem` para encabezado del módulo, destinos con ID dentro de main y acordeones.
- Respaldo exacto SHA: `1f0e46677acdb6e7dc0b67785c6d57c8e278d8d7`. Comparación PASS: única regla añadida, 376→377 líneas.
- Code Review estático PASS. No se alteró JavaScript, HTML ni comportamiento desktop.
- Inspección visual de navegador pendiente por falta de previsualizador en el entorno; no se declara aceptación visual.
- Próxima tarea: MAN-CORR-A01 después de completar la verificación visual pendiente de A02.

## 2026-12-07 — Ajuste de offset y previsualización MAN-CORR-A02
- `assets/css/style.css`: `scroll-margin-top` ajustado a 3.5rem; combinado con el `scroll-padding-top:1rem` existente, el offset total es 4.5rem (72 px).
- Respaldo exacto de la versión previa al ajuste: SHA `2510eada9bc11e611aa96cc702240232b2c661c9`; el ajuste modifica un único valor.
- Mockup local focalizado probado con Playwright 1.57.0/Chromium 144.0.7559.96. Targets accordion/panel/heading en 360, 390, 768 y 1366 px: cero intersecciones; capturas 390 y 768 inspeccionadas.
- El mockup no representa el sitio completo. La validación integrada queda pendiente porque el navegador no pudo acceder a GitHub por falta de resolución de red.
- Próxima tarea: MAN-CORR-A01.

## 2026-12-07 — Inicio MAN-CORR-A01: sincronización de navegación activa
- Auditoría de `assets/js/navigation.js`: el estado `aria-current` depende solo del hash; no hay sincronización con scroll manual.
- Se confirmó que el índice contiene enlaces a doce módulos y subenlaces M3; la futura lógica debe filtrar pathname actual y mantener IDs dinámicos.
- Se crearon `Auditoria_MAN-CORR-A01.md`, `Plan_MAN-CORR-A01.md`, `Tareas_activas_54.md`; maestro actualizado.
- Se corrigió la documentación A02 para reflejar `scroll-margin-top:3.5rem` más `scroll-padding-top:1rem`; mockup PASS en cuatro viewports, validación integrada pendiente.
- No se modificó `navigation.js` en el checkpoint de inicio. Siguiente paso: respaldo exacto e implementación del observador.

## 2026-12-07 — MAN-CORR-A01: sincronizar enlace activo con desplazamiento
- Archivo: `assets/js/navigation.js`; se añadió observación de destinos del módulo actual con IntersectionObserver y fallback pasivo con requestAnimationFrame.
- `updateActiveLink()` ahora filtra por pathname y hash; `setActiveLink()` centraliza aria-current. No se altera hash/history durante scroll manual.
- Respaldo exacto SHA `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`; diff revisado y Code Review estático PASS.
- Mockup Playwright/Chromium: scroll a acordeones y subencabezado M3 en 390/768/1366; enlace correcto activo, otros módulos excluidos, hash intacto. Fallback probado en 390/1366. Capturas inspeccionadas.
- Integración del sitio completo pendiente por falta de red en navegador local.
- Próxima tarea: MAN-CORR-A03 — tabla eléctrica M1.

## 2026-12-07 — Inicio MAN-CORR-A03: tabla eléctrica M1 y hints
- Se auditó M1 §1.2.10 y el glosario, reglas de tabla/hint y el script común main.js.
- Se confirmó que M1 no aplica table-scroll--wide, aunque CSS ya define min-width 520 px para ese modificador; el hint actual se muestra por breakpoint, no por overflow.
- Se inspeccionaron los hints de M8, M10 y M11 y se confirmó que los doce módulos cargan main.js; el helper común debe medir el overflow real.
- Se crearon Auditoria_MAN-CORR-A03.md, Plan_MAN-CORR-A03.md, Tareas_activas_55.md; se actualizó el backlog y maestro.
- No se modificó código productivo en este commit. Próximo: respaldos exactos y corrección acotada.

## 2026-12-07 — MAN-CORR-A03: tabla eléctrica M1 y hints por overflow
- modulos/modulo1.html: agregado table-scroll--wide al wrapper de §1.2.10; no se alteró el contenido.
- assets/css/style.css: el hint queda oculto por defecto y se muestra mediante .is-visible.
- assets/js/main.js: medición scrollWidth > clientWidth con ResizeObserver, fallback MutationObserver, resize y eventos de apertura/hash.
- Respaldos exactos: modulo1.html 3bc55e4f56c87630307653dba927d1b0a593c3c5; style.css c43d771820e375175d7332d7499e9215747cc9bc; main.js e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55.
- Mockup Playwright/Chromium PASS en 320/390/575/576/700/768/851/915/1366: hint visible solo con overflow real; glosario sin hint; página sin overflow. Fallback MutationObserver PASS.
- Validación integrada del sitio completo pendiente por falta de red en navegador local.
- Próxima tarea: MAN-CORR-A04.

## 2026-12-07 — Inicio MAN-CORR-A04: propósito y economía editorial M1
- Se confirmó que la excepción de alineación izquierda fue registrada como hallazgo pendiente, no como aprobación; se aplicará la norma de texto justificado.
- Se delimitaron cambios editoriales: título 1.3 más breve, conservar referencia a módulos concretos, retirar segunda oración metatextual de 1.3 y frase final genérica de 1.4; conservar contenido técnico y cuatro párrafos del propósito.
- Se crearon Auditoria_MAN-CORR-A04.md, Plan_MAN-CORR-A04.md y Tareas_activas_56.md; se actualizó el backlog y registro maestro.
- No se modificó código productivo en este commit. Próximo: respaldos exactos e implementación focalizada.

## 2026-12-07 — MAN-CORR-A04: alineación y economía editorial M1
- modulos/modulo1.html: título 1.3 acortado; referencia concreta a módulos conservada; metatexto redundante de 1.3 y frase final genérica de 1.4 retirados.
- assets/css/style.css: #m1-introduccion ahora usa text-align:justify, según la norma y sin excepción local no aprobada.
- Respaldos exactos: modulo1.html 7fc4a477d16c1226cf6201041f414b2a82ab8208; style.css 280911fcd324d01654477f3e0ff58c43c55da2fe.
- Cuatro párrafos de propósito y siete competencias permanecen intactos; Code Review PASS.
- Mockup Playwright/Chromium en 390×844 y 1440×1000: justificación correcta y sin overflow; sitio completo no disponible por red.
- Próxima tarea: MAN-CORR-A05.

## 2026-12-07 — Inicio MAN-CORR-A05: clasificación de avisos M1/M2
- Se clasificaron por consecuencia cinco avisos: M1 ubicación no universal (rojo); M1 Add-a-Fuse (pendiente de validación); M2 rango GV300, secuencia GV58LAU y conector GV75W (rojos).
- Se identificó diferencia dimensional de M2: icono fijo 34 px frente a 75–80 px en página fuente; se definió modifier exclusivo M2 de 34–80 px.
- Se crearon Auditoria_MAN-CORR-A05.md, Plan_MAN-CORR-A05.md, Tareas_activas_57.md; maestro y backlog actualizados.
- No se modificaron archivos productivos en este commit. Próximo: respaldos exactos y cambios puntuales.

## 2026-12-07 — MAN-CORR-A05: clasificación y escala de avisos M1/M2
- M1: el aviso «Importante: la ubicación no es universal» cambia al icono rojo warning_icon1.png. Add-a-Fuse queda amarillo y sin decisión final hasta validar QA-VIS-024.
- M2: los avisos GV300, GV58LAU y GV75W permanecen rojos y reciben modifier warning-icon--m2; CSS escala de 34 a 80 px según viewport.
- Respaldos exactos: modulo1.html 524820ae2892b78d71907f0699289ae87252eb54; modulo2.html 1a394d6806492ef0d2af3e1de8a9593eabf4a647; style.css 7187a219134437cd6afdc7ff4a1f1eb8d37e9bec.
- Code Review PASS. Mockup 390/768/1366: iconos 34/61.44/80 px, sin overflow, textos legibles.
- Integración visual del sitio completo pendiente por falta de red.
- Próxima tarea: MAN-CORR-A06.

## 2026-12-07 — Inicio MAN-CORR-A06: galerías y medios M7
- Se descargaron y revisaron artefactos QA web (16113249254) y Word (16114323798), incluidos PDF/Word renderizados.
- Se confirmó duplicación de m7_bloqueo_seguros_iconos.png; se mantendrá una sola figura suplementaria y los iconos individuales Lock/Unlock.
- Se identificaron grupos dinámicos de figuras M7 con relaciones de aspecto muy distintas; se definió apilado responsive en móvil/tablet y galería horizontal en escritorio.
- Se verificaron seis iframes, cuatro IDs únicos y cinco fallbacks reconocidos por URL youtube.com; el primer iframe carece de fallback. Se añadirá el sexto. Reproducción real no validada por captura.
- Se actualizó A02 para registrar el solapamiento sticky adicional observado en M7.
- Se crearon Auditoria_MAN-CORR-A06.md, Plan_MAN-CORR-A06.md y Tareas_activas_58.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldos exactos e implementación.

## 2026-12-07 — MAN-CORR-A06: galerías y videos M7
- modulos/modulo7.html: figura compuesta Lock/Unlock duplicada reducida a una; fallback añadido al primer iframe. Se conservan iconos individuales y seis videos.
- assets/js/image-layout.js: grupos formados solo por m7-source-figure reciben image-sequence--m7.
- assets/css/style.css: M7 apila secuencias en ≤850 px, imágenes con max-height40vh y object-fit:contain; escritorio horizontal con límite 40vh.
- Respaldos exactos: modulo7.html 337fb01e4a7752602aed660ff2178c0f8ba6f0e1; style.css 756bc8018217b265f1bde4e6722e504e0f0f0331; image-layout.js e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca.
- Mockup Playwright/Chromium con relaciones de aspecto fuente a 390/768/1366: sin overflow; galerías responsive; capturas revisadas.
- Seis iframes, cuatro IDs únicos y seis fallbacks; reproducción real pendiente de validación externa.
- Sticky M7 permanece bajo MAN-CORR-A02.
- Próxima tarea: MAN-CORR-B01.

## 2026-12-07 — Inicio MAN-CORR-B01: competencias de instalación M1
- Se descargaron y cotejaron el texto extraído y las páginas renderizadas de PDF p.7 y DOCX Parte I p.8; se confirmaron las omisiones/reemplazos en las siete competencias.
- Se definió restaurar títulos y detalles fuente y mantener las aclaraciones web únicamente como complemento.
- Se crearon Auditoria_MAN-CORR-B01.md, Plan_MAN-CORR-B01.md y Tareas_activas_59.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldo exacto y edición del acordeón 1.3.

## 2026-12-07 — MAN-CORR-B01: restituir competencias de instalación M1
- modulos/modulo1.html, acordeón 1.3: restaurados los siete títulos y detalles de PDF p.7/DOCX Parte I p.8.
- Se conservaron complementos actuales de seguridad y referencia al M5; no se agregaron procedimientos, valores ni pinouts.
- Respaldo: 53991a019d890830a71643bf825087b4d9dbe52f; archivo actualizado: 445240b1d1557297855a0a066de01fd8778be8c5.
- Code Review PASS; comparación fuente PASS; mockup 390/1366 PASS sin overflow.
- Próxima tarea: MAN-CORR-B02 — glosario y terminología M1.

## 2026-12-07 — Inicio MAN-CORR-B02: glosario y terminología M1
- Se cotejaron PDF p.8 y DOCX Parte I p.9 (párrafos 166–182); se confirmaron atributos omitidos en nueve definiciones y el cambio de «Ubicación (Pooling)» a «Consulta de ubicación».
- Se definió restaurar las 14 entradas fuente y conservar GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID como complementarias.
- Se crearon Auditoria_MAN-CORR-B02.md, Plan_MAN-CORR-B02.md y Tareas_activas_60.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldo exacto y edición de la tabla.

## 2026-12-07 — MAN-CORR-B02: restaurar glosario M1
- modulos/modulo1.html: restituidos los atributos fuente de las 14 definiciones y «Ubicación (Pooling)»; siete términos GNSS/telemática complementarios conservados al final.
- Se añadió table-scroll--wide al wrapper existente para activar el desplazamiento interno en móvil; no se modificó CSS/JS.
- Respaldo 445240b1d1557297855a0a066de01fd8778be8c5; archivo actualizado 4960333488d81084d8ddc3d23bafcb2032ca8fb8.
- Code Review PASS; mockup 390/768/1366 PASS, sin overflow de página; hint visible solo cuando hay scroll.
- Próxima tarea: MAN-CORR-B03 — resolver «Triangulación»/«Trilateración».

## 2026-12-07 — MAN-CORR-B03: decisión terminológica GNSS pendiente
- QA-VIS-004/049: fuente PDF/DOCX usa «Triangulación» y coordenadas latitud/longitud/altitud; web usa «Trilateración» y omite altitud en la frase.
- Se documentó que trilateración es el término técnico preciso para el cálculo basado en distancias; se propone conservar la precisión técnica y mencionar la terminología fuente.
- La tarea queda BLOQUEADA hasta aprobación del responsable; no se modifica HTML.
- Siguiente tarea ejecutable: MAN-CORR-B04, matriz de trazabilidad de ampliaciones eléctricas M1.

## 2026-12-07 — MAN-CORR-B04: matriz de trazabilidad de M1 1.2
- Se cotejaron las diez subsecciones con PDF y DOCX I–VII, usando extracción verificable artifact 16070121595.
- Se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación respaldado/parcial/ampliación no localizada.
- Se documentó como riesgo prioritario «Use siempre Add-a-Fuse», además de PWM, 0–12V, Ley de Ohm y P=V×I sin respaldo directo.
- Se aclaró que el panel 1.2 contiene una tabla y dos avisos; la segunda tabla de M1 es el glosario 1.4.
- No se modificó código productivo. Próximo: MAN-CORR-B05, cobertura de alternador PDF/DOCX.

## 2026-12-07 — MAN-CORR-B05: cobertura del alternador PDF/DOCX
- Se verificó que el PDF consolidado no contiene alternador/regulador/sistema de carga y que DOCX Parte VII ¶1266–1291 sí desarrolla el tema.
- La web M1 1.2.5 es una síntesis conceptual compatible con DOCX VII; las normas no definen precedencia entre PDF y DOCX cuando difieren.
- Se creó Decision_Alternador_B05.md y la tarea queda BLOQUEADA hasta decisión del responsable. No se modificó código ni fuentes.
- Siguiente tarea independiente: MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.

## 2026-12-07 — Inicio MAN-CORR-C04: orden y jerarquía M2
- Se cotejó DOCX Parte I p.9–13 y artifact visual QA 16112901093.
- Se confirmó que el PNG compuesto coloca CalAmp antes de GMT100; la fuente ordena GV55/GV100 → GV300 → GMT100 → CalAmp.
- Se definió reutilizar el PNG original con dos recortes CSS, mover las cuatro capacidades al inicio de 2.2 y ordenar las galerías según la fuente.
- Se verificó que los pinouts GV300 (16), GV58LAU (6) y GV75W (4) están completos en listas; se conservan por legibilidad móvil.
- Se crearon Auditoria_MAN-CORR-C04.md y Plan_MAN-CORR-C04.md; próximo: respaldo e implementación.

## 2026-12-07 — MAN-CORR-C04: reordenar jerarquía y figuras M2
- modulos/modulo2.html: clasificación/capacidades movidas al inicio; unidades descontinuadas, galería, protocolo, unidades actuales, figuras y funcionalidades en orden fuente.
- La galería obsoleta ahora muestra GV55/GV100 + GV300, GMT100 y CalAmp. El PNG compuesto original se reutiliza mediante dos recortes CSS; no se modificó el recurso.
- assets/css/style.css: estilos scoped de recorte proporcionales al alto editorial de 260px.
- Se conservaron listas/diagramas de pinout completos: 16 pines GV300, 6 GV58LAU y 4 GV75W.
- Mockup Playwright/Chromium 390/768/1366 PASS; sin overflow de página y con scroll interno de galerías.
- Próxima tarea: MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.

## 2026-12-07 — Inicio MAN-CORR-C05: botón de pánico y periféricos M2
- Se cotejaron QA-VIS-057/060/061/066/067 y páginas fuente manual055–056 y manual084–090.
- Botón de pánico: los cuatro recursos existen; orden DOM actual difiere de fuente. Se autoriza reordenar a redondo, rectangular, empalme e instalado.
- Antena, micrófono, parlante, buzzer y sensores: figuras fuente confirmadas ausentes en M2; no hay recursos individuales equivalentes en assets/images. Los PNG disponibles son páginas completas, por lo que la extracción fiel debe resolverse antes de publicar.
- Se crearon Auditoria_MAN-CORR-C05.md, Plan_MAN-CORR-C05.md y Tareas_activas_65.md; maestro y backlog actualizados.
- No se modificó código ni recursos productivos en este commit. Próximo: respaldo exacto y corrección acotada del orden del botón de pánico.

## 2026-12-07 — MAN-CORR-C05: orden de imágenes del botón de pánico M2
- modulos/modulo2.html respaldado (SHA 47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde).
- Secuencia corregida a pulsador redondo (_2), rectangular (_1), empalme (_3) e instalado (_4), conforme a manual055–056.
- Verificación estática PASS: imágenes/alt conservados; solo reordenamiento DOM, sin cambios técnicos.
- Figuras individuales faltantes de antena, micrófono, parlante, buzzer y sensores continúan pendientes de extracción fiel desde DOCX/PDF; C05 permanece abierta.

## 2026-12-07 — MAN-CORR-C05: habilitar extracción verificable de medios fuente
- Se localizó el extractor existente scripts/extraer_medios_fuentes.py y el workflow que publica docx-media-verified (221 medios verificados por tamaño/hash) con inventario/contexto.
- .github/workflows/extraccion-fuentes.yml ahora incluye modulos/modulo2.html como ruta de disparo; el siguiente commit usa [parity-only] para evitar integradores productivos.
- No se añaden imágenes en esta fase. Próximo: inspeccionar el artefacto y mapear los medios originales de periféricos M2.

## 2026-12-08 — MAN-CORR-C05: extracción verificada de figuras originales
- Se descargaron los artefactos docx-media-verified y fuentes-texto-trazabilidad del workflow 47840500125.
- Hojas de contacto e índice contextual permitieron identificar 14 medios originales únicos de Parte I/VI/VII para antena, micrófono, parlante, buzzer y sensores.
- Parte VI image24 es duplicado exacto de Parte I image8; se reutiliza una sola copia. Parte VII image6 no aparece como medio único verificado y se mantiene fuera hasta validar su diferencia.
- Se preparó scripts/integrar_perifericos_m2.py para validar hash Git de fuentes, SHA-256, dimensiones y formato, incorporar medios y actualizar registros en un commit.
- Workflow ahora valida e invoca el integrador con marcador dedicado y [parity-only].

## 2026-12-08 — MAN-CORR-C05: corrección del integrador de medios M2
- Se ajustó el localizador del cierre de los bloques HTML 2.3.2–2.3.6 a la indentación real, evitando inserciones fuera de sección.
- Se verificó que las variables CSS utilizadas existen y que el workflow ejecuta py_compile antes de la integración.
- Próximo: ejecutar/revisar workflow dedicado y QA visual responsive.

## 2026-12-08 — MAN-CORR-C05: corrección del integrador tras QA
- El primer run extrajo y verificó los medios sin errores; la integración se detuvo en git diff --check por una línea en blanco extra al final del changelog. No se publicó ningún archivo.
- Se corrigió la terminación del changelog y se ajustó el orden de figuras de micrófono para seguir la fuente.
- Próximo: reejecutar el integrador y revisar QA visual.


## 2026-12-08 — MAN-CORR-C05: incorporación de figuras originales M2
- 14 medios originales extraídos de DOCX Partes I, VI y VII con validación de hashes y dimensiones.
- Se incorporaron figuras de antena, micrófono, pinout MICP/AGND, ubicaciones, parlante, cableado, ubicación, buzzer y sensores.
- Se añadió galería responsive en 2.3.2–2.3.6; no se modificaron textos ni datos técnicos.
- Manifiesto de trazabilidad: Manifest_medios_MAN-CORR-C05.tsv.
- QA visual integrado pendiente antes del cierre final.

## 2026-12-08 — MAN-CORR-C05: 14 figuras originales incorporadas a M2
- Commit automático verificado: 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- Workflow extracción 47971849430 finalizó SUCCESS.
- Se integraron 14 recursos fuente originales en seis galerías para antena, micrófono, parlante, buzzer y sensores; manifiesto con SHA-256 y dimensiones.
- El orden de las cuatro figuras del botón de pánico coincide con la fuente.
- Sin cambios en textos técnicos, pinouts ni documentos fuente.
- Pendiente QA visual integrado en 390/768/1366 px; C05 sigue abierta.

## 2026-12-08 — MAN-CORR-C05: triggers QA para recursos gráficos
- qa-visual-manual.yml y qa-html5-manual.yml ahora ejecutan sus verificaciones también cuando cambian assets/images/**.
- Se evita que nuevas figuras o reemplazos de recursos queden sin validación automatizada.
- Próximo: revisar el run responsive/HTML5 sobre la integración de M2.

## 2026-12-08 — MAN-CORR-C05: ajuste de configuración ESLint
- Se registró ResizeObserver como global readonly en eslint-manual.config.cjs para reconocer la API nativa usada por main.js.
- No se modificó JavaScript productivo; se corrige un falso positivo del linter para poder evaluar HTML5/JS.
- Próximo: revisar el run HTML5 y QA visual responsive.

## 2026-12-08 — MAN-CORR-C05: calibrar QA de iconos M2
- QA visual 315 confirma M2 sin overflow, imágenes rotas ni alt ausentes en ocho viewports.
- Se corrigió la aserción obsoleta 34×34 para validar triángulos 34×37 y escala responsive clamp(34px,8vw,80px).
- Incidencias restantes de M4/M7/M11 se separan de C05.
- Próximo: repetir QA visual y cerrar C05 si M2 permanece sin incidencias.

## 2026-12-08 — Cierre MAN-CORR-C05 y comienzo MAN-CORR-C06
- C05: 14 figuras originales en seis galerías M2, orden de botón de pánico correcto; QA visual de M2 PASS en 8 viewports (320–1440 px), sin overflow, imágenes rotas ni alt ausentes. Accesibilidad/navegación 230/230 PASS.
- El run global 47973710823 terminó FAIL por incidencias de otros módulos; no hay fallos M2. C05 se cierra dentro de su alcance.
- C06: cotejo Parte VI ¶236–286, Parte VII ¶4–133, Parte I ¶222–320/474–475 y Parte V ¶164–169. Auditoría y plan creados.
- Cambios a implementar: detalles fuente de antena, micrófono MICP/AGND y aislamiento, alimentación/soldadura del parlante y módulo adicional del sensor de temperatura. Buzzer y sensor de nivel conformes.
- Afirmaciones CAN/LIN/BCM no trazadas directamente quedan pendientes de aprobación; no se editarán por inferencia.
- Próximo: respaldo exacto y edición acotada de modulo2.html.

## 2026-12-08 — MAN-CORR-C06: fidelidad textual de periféricos M2
- modulos/modulo2.html: restituida información fuente de antena (GV310LAU/GV300W, 2G, conector tipo F y cuidado del cable); micrófono (rojo MICP/pin 1, dorado AGND/pin 2, soldadura y aislamiento); parlante (rojo/negro alimentación, señales 9/10 y soldadura recomendada); temperatura (módulo adicional requerido).
- Se retiró lenguaje no respaldado de representante formalmente autorizado y normativa aplicable en el bloque de micrófono.
- Respaldo exacto: 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Se conservaron seis galerías, 14 figuras, buzzer, sensor de nivel y CAN/LIN/BCM sin cambios.
- Verificación estática PASS; QA HTML5/responsive/accesibilidad pendiente.


## 2026-12-08 — MAN-CORR-C06: consistencia de leyenda de temperatura y QA focalizado
- modulos/modulo2.html: el pie de m2_sensor_temperatura.jpeg ahora indica que la integración requiere el módulo adicional, en concordancia con el párrafo principal y Parte VII ¶118–120.
- Se conservan imagen, alt, posición, galería y los demás textos.
- Se añadió scripts/qa/m2-peripherals.cjs y un job específico al workflow QA visual para revisar M2 en ocho anchos, con cuatro acordeones, seis galerías y 14 figuras.
- Resultado del job Chromium: pendiente de ejecución tras el commit.

## 2026-12-08 — MAN-CORR-C07: auditoría de trazabilidad de configuración estándar
- Se documentaron tres instrucciones y sus coincidencias parciales en Parte IV ¶155, Parte I ¶318 y Parte III ¶213/220.
- El bloque se conserva sin cambios; la implementación queda bloqueada hasta fuente técnica o aprobación escrita.


## 2026-12-08 — Cierre MAN-CORR-C06 y corrección responsive MAN-CORR-C08
- C06: QA focalizado M2 PASS en ocho anchos, seis galerías/14 figuras, 14 imágenes cargadas con alt, cero overflow y errores JS/consola. HTML5 PASS; navegación 230/230; axe M2 0 violaciones; contraste incomplete revisado manualmente.
- C08: añadido ID al encabezado 2.3.6 y scroll-margin-top específico de 4.5rem en móvil para evitar que el botón sticky «Contenido» lo cubra.
- scripts/qa/m2-peripherals.cjs ahora comprueba separación geométrica ≥8 px en móvil/tablet además de los criterios visuales previos. QA posterior al commit pendiente.


## 2026-12-08 — Cierre MAN-CORR-C08 y auditoría MAN-CORR-C09
- C08: encabezado M2 2.3.6 protegido frente al botón sticky; QA PASS 8/8, gap 31–32 px en seis anchos móviles/tablet, control oculto en escritorio.
- C09: auditoría detecta causa común de sticky en M3/M4/M7/M8/M9/M11: h2/h3/h4 sin ID no reciben scroll-margin-top. Plan de selector responsive común y QA geométrico en preparación.


## 2026-12-08 — MAN-CORR-C09: offset sticky compartido
- assets/css/style.css: scroll-margin-top de 4.5rem aplicado a h2/h3/h4 dentro de main en móvil/tablet, además de IDs y acordeones.
- El offset M2 específico queda integrado en la regla común; se conserva su ID estable.
- scripts/qa/sticky-heading-offset.cjs y job Chromium añadido para M3/M4/M7/M8/M9/M11 en 390/768 px. Resultado pendiente.


## 2026-12-08 — MAN-CORR-C09: clasificación acotada de avisos externos
- Primer QA recorrió 284 encabezados y midió gaps ≥31 px; falló por dos avisos compute-pressure de reproductores YouTube en M7.
- El test registra esos avisos como externos solo si existe iframe YouTube; no se suprimen otros errores. Repetición pendiente.


## 2026-12-08 — MAN-CORR-C10: trazabilidad gráfica ST-907
- M11: alt y pie del diagrama identifican pin 87a como cable azul, conforme a GPS Tracker ST.pdf p.1.
- Eliminado el literal `\n` entre el párrafo introductorio y la figura.
- No se cambió la advertencia de uso del pin 87a; la fuente revisada no confirma que deba permanecer sin uso. Validación técnica pendiente.


## 2026-12-08 — MAN-CORR-C09: protección de títulos h1
- Se amplió scroll-margin-top a h1 de encabezado y main, además de h2/h3/h4.
- La prueba sticky ahora recorre M1–M12 en 390/768 px y mide todos los encabezados.
- QA visual M11 ahora trata la superposición del h1 como fallo y se dispara también por cambios en CSS. Resultado pendiente.


## 2026-12-08 — cierre MAN-CORR-C09 y C10 descriptivo
- C09: offset sticky común para h1–h4; QA M1–M12 PASS en 24 páginas y 448 encabezados, gap mínimo 31 px.
- M11 render PASS en 360/390/768/1366, focus.overlap=false; tres imágenes cargadas y cero errores.
- C10: alt/caption del pin 87a y literal `\n` corregidos; estado de uso del pin 87a queda pendiente de validación técnica (BLK-006).


## 2026-12-08 — MAN-CORR-C11: estructura y figuras M12
- Reordenados encabezados 01–06 y tabla de parámetros bajo sección 03.
- Tabla LED reconstruida con patrones de color por grupo; numeración duplicada de pasos 1–3 retirada.
- Pares de imágenes de pasos 1 y 3 en grid responsive; figura celular agrupada con una sola captura sin ampliación y texto OCR retirado.
- Encabezado 4.7 colocado después de 4.6. QA Chromium pendiente.


## 2026-12-08 — MAN-CORR-C11: ajuste de selector QA
- La primera ejecución validó estructura, orden, responsive, figuras, imágenes y overflow en los tres viewports.
- Se corrigió el selector de test para leer los grupos LED desde el contenedor accesible; repetición pendiente.
# Lista de pruebas Beta — Manual Técnico GPS

**Propósito:** validar el manual desplegado en su entorno real. Esta lista es seguimiento posterior al despliegue y no bloquea la implementación, Code Review ni QA automatizado en Chromium.

## Antes de iniciar
- [ ] Confirmar URL y versión/commit desplegado.
- [ ] Registrar navegador, sistema operativo y dispositivo.
- [ ] Guardar fecha, responsable y evidencia de cada incidencia.

## Presentación y responsive
- [ ] Portada y navegación en móvil (360 y 390 px).
- [ ] Portada y navegación en tablet (768 px).
- [ ] M1–M12 en escritorio (1366 px).
- [ ] Comprobar que no exista desplazamiento horizontal inesperado.
- [ ] Revisar alineación de títulos, párrafos, tarjetas, tablas, avisos e imágenes.
- [ ] Confirmar que diagramas, formularios e infografías se puedan leer y ampliar cuando corresponda.
- [ ] Confirmar que no haya imágenes rotas, recortes ni superposiciones.
- [ ] M11: abrir el manual desplegado en un navegador real y confirmar que las dos imágenes estáticas (unidad/arnés y orden de trabajo) cargan en móvil y escritorio; comprobar zoom, proporción y ausencia de overflow horizontal.

## Navegación y operación
- [ ] Abrir cada módulo desde la portada.
- [ ] Probar índice, enlaces internos, enlaces profundos y retorno al inicio.
- [ ] Abrir/cerrar acordeones en móvil y escritorio.
- [ ] Verificar botones, enlaces y estados activos.
- [ ] Recorrer controles con teclado y comprobar foco visible.
- [ ] Revisar que el contenido no quede oculto tras el panel móvil.

## Contenido y medios
- [ ] M7: confirmar que los cuatro videos externos (Sleep Mode, bomba de combustible — método tradicional y tipo ignición, y motocicletas) cargan y reproducen el contenido esperado; registrar pantallas negras, errores o restricciones de acceso.
- [ ] Confirmar que cada imagen corresponde al paso o explicación junto a la que aparece.
- [ ] M11: confirmar que no hay visor PDF, iframe, embed, object ni enlace al PDF fuente en la interfaz.
- [ ] Revisar que los avisos críticos e importantes estén presentes y sean legibles.
- [ ] Comprobar títulos, numeración, tablas y pies de figura.
- [ ] Registrar cualquier discrepancia con módulo, sección y captura.

## Registro de resultados
- [ ] Clasificar cada hallazgo como bloqueante, importante o menor.
- [ ] Adjuntar captura y pasos para reproducir.
- [ ] No ejecutar procedimientos eléctricos del manual como parte de la prueba visual.
- [ ] Registrar resultados y crear tareas correctivas independientes.

**Criterio:** la ausencia de ejecución Beta no detiene el desarrollo. Las correcciones de seguridad que requieran fuente OEM/aprobación técnica conservan su propio estado y no bloquean tareas independientes.


## Accesibilidad manual post-despliegue
- [ ] M3: comprobar con lector de pantalla el orden de lectura de los datos de recepción, la advertencia ante discrepancias y las indicaciones Neutral/P; verificar foco y lectura de encabezados.
- [ ] M8 y M10: recorrer las tablas con teclado y lector de pantalla; comprobar asociación de encabezados, lectura de celdas y desplazamiento horizontal sin pérdida de foco.
- [ ] M7: revisar manualmente los reproductores externos que axe marca como incomplete y confirmar carga/reproducción de los cuatro videos.


## M11 — referencias visuales ST-907 sin visor PDF
- [ ] Confirmar que aparecen las dos imágenes estáticas (unidad/arnés y orden de trabajo) en móvil y escritorio.
- [ ] Ampliar las imágenes y comprobar legibilidad, proporción y ausencia de recorte.
- [ ] Confirmar que M11 no contiene visor PDF ni enlaces de apertura del PDF fuente.


## M12 — Dashcam JC371
- [ ] Revisar texto, tablas e imágenes frente al DOCX y PDF fuente.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor PDF.
- [ ] Validar ubicación de montaje antes de presentarla como definitiva.


## M12 — Dashcam JC371
- [ ] Comparar las 18 secciones HTML con el DOCX y el PDF de 15 páginas.
- [ ] Revisar las 29 figuras y sus 28 imágenes WebP únicas en el contexto correcto.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor/enlace PDF.
- [ ] Confirmar que la ubicación controvertida no se presenta como definitiva.


## MAN-SOURCE-EXTRACT-SEPARATION-001 — extracción PDF/Word
- [ ] Confirmar que ninguna página PDF completa se publique como imagen.
- [ ] Comprobar extracción textual de PDF nativo y PDF escaneado mediante OCR.
- [ ] Comprobar que diagramas, iconos y señalizaciones se extraen como figuras independientes y conservan su texto integrado.
- [ ] Verificar orden de párrafos, tablas e imágenes en DOCX frente al documento original.
- [ ] Confirmar que cada imagen aparece junto a su explicación y que no existen notas de procedencia/editoriales en el contenido visible.
- [ ] Revisar carga, proporción, nitidez y ampliación a 360/390/768/1366 px.


## Resultados automatizados — MAN-SOURCE-EXTRACT-SEPARATION-001 (2026-12-03)

| Verificación | Resultado |
|---|---|
| Extracción PDF/Word y self-test | PASS |
| Cero páginas completas en artefactos | PASS |
| Orden DOCX párrafo/tabla/imagen | PASS |
| Responsive, 71 ejecuciones | PASS, 0 fallos |
| Overflow horizontal | 0 |
| Imágenes rotas | 0 |
| Imágenes sin alt | 0 |
| Navegación y teclado | PASS |
| Axe-core WCAG | Job SUCCESS; 1 violación moderada landmark-unique en M12, corrección en curso |
| Revisión manual en dispositivos físicos | Pendiente; no simulada |

M11 ST-907: dos imágenes WebP canónicas, sin duplicados; capturas revisadas a 390 y 1366 px. M12 JC371: 29 referencias y 28 WebP únicos; diagramas con rótulos conservados y capturas revisadas a 390 y 1366 px.


## M5 — herramientas, lote 2D
- [ ] Confirmar que la indicación del cúter orienta la hoja en dirección opuesta al cuerpo y al cableado interno.
- [ ] Verificar lectura y presentación de la sección en móvil y escritorio.

- [ ] M5: verificar que las precauciones de la remachadora describen las fallas por crimpeado incorrecto y la protección frente a humedad, vibración y corrosión.

- [ ] M2: comprobar en la versión física del GV300 la numeración, colores y funciones de los pines 4, 5, 7, 12, 15 y 16 contra la etiqueta/ficha de la revisión instalada.
- [ ] M2: confirmar que la nota aclara que las entradas/salidas programables no se conectan sin validar su configuración y que los cables no utilizados quedan aislados.

- [ ] M12: comprobar con lector de pantalla que las regiones de identificación, estados LED, accesorios y especificaciones se distinguen por sus nombres accesibles.


## Resultados automatizados — extracción y QA (2026-12-04, commit b92c3dd)
| Verificación | Resultado |
|---|---|
| Extracción PDF/DOCX, mapa e integradores M3/M5/M7/M11/M12/M4 | PASS — run 47254852055 |
| Auditoría de paridad Word→HTML | PASS — run 47254852055 |
| Navegación y teclado M1–M12 | PASS — run 47254852071 |
| Responsive Chromium | PASS — run 47254852071 |
| Axe-core WCAG M1–M12 | Job SUCCESS — run 47254852071; revisar informe y resultados incomplete, no equivale a cero hallazgos |
| Beta en dispositivos físicos y lector de pantalla | Pendiente; no simulada |

Artefactos publicados: fuentes-extraidas, fuentes-texto-trazabilidad, qa-visual-manual-137, qa-navigation-manual-137 y qa-accessibility-manual-137.


## M5 — coherencia de herramientas de desmontaje
- [ ] Confirmar en móvil y escritorio que la indicación de desarmadores reserva la herramienta plana a tapas/puntos de fijación compatibles y recomienda herramientas plásticas para clips de presión.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 11, auditoría Parte II)
- Archivos documentales: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE11-PARTEII.md, Plan_MAN-ELECTRICAL-CONTENT-102-LOTE11.md, Tareas_activas_33.md, auditoría/plan global, Auditoría.md y checkpoint.md.
- Hallazgo M3: falta el criterio explícito de comunicación y registro en OT de anomalías de funciones eléctricas. Backup exacto M3 creado antes de cualquier cambio de producción.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (lote 11: implementación M3)
- Archivo modificado: modulos/modulo3.html, bloque «VI. Aspectos y funcionalidades».
- Cambio: un párrafo para revisar las funciones disponibles y comunicar/registrar anomalías en la OT.
- Imágenes, otras secciones y scripts permanecen sin cambios. Comparación/QA pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 12, auditoría Parte III)
- Archivos: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE12-PARTEIII.md, Plan_MAN-ELECTRICAL-CONTENT-102-LOTE12.md, tareas, checkpoint y registros globales.
- Hallazgo M4: falta recomendación de distribución de componentes del arnés; backup exacto de M4 creado antes de cualquier cambio de producción.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre lote 11)
- Cierre de M3 §VI «Aspectos y funcionalidades»: una inserción, cero eliminaciones; imágenes preservadas.
- QA en fc28b98: HTML5 154 informativos/0 errores/0 warnings; CSS 0 errores; responsive 136/136 PASS; navegación/teclado 200/200 PASS; axe 26 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages build/deploy SUCCESS.
- Code Review favorable.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (lote 12: implementación M4)
- Archivo modificado: modulos/modulo4.html, bloque «Distribución, tendido y protección del cableado».
- Cambio: un párrafo para evitar concentrar unidad GPS, alimentación, conexiones, relé y botón de pánico en una sola zona o detrás de un panel.
- Sin ubicaciones concretas, instrucciones de ocultamiento ni cambios de cableado. Comparación/QA pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre lote 12)
- Archivo modificado: `modulos/modulo4.html`, bloque «Distribución, tendido y protección del cableado».
- Cambio: una inserción, cero eliminaciones; respaldo M4 `384074acaf23c57fd5f9e322203ec141c1005c9f`.
- Code Review favorable. QA: HTML5 0 errores/0 warnings; CSS 0 errores; responsive 136/136; navegación/teclado 200/200; axe 0 violaciones/0 críticas-serias (REVIEW por incomplete). Jobs de Actions SUCCESS.
- No se declara despliegue Pages nuevo. main sin cambios.

## 2026-12-05 — MAN-DEV-RESOURCE-EFFICIENCY-001
- Se incorpora a `Normas_repositorio.md` un procedimiento para reducir consumo de memoria durante consultas, descargas y análisis de QA, sin omitir verificaciones ni degradar criterios de aceptación.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 13)
- Fuente: Parte IV §5.5; destino: M2 §2.3.1 «Botón de pánico».
- Hallazgo: faltan tres ubicaciones orientativas presentes en la fuente. Auditoría y plan registrados; sin cambios productivos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre auditoría lote 13)
- M2 §2.3.1 ya contiene las cuatro ubicaciones del botón de pánico de Parte IV §5.5. El hallazgo inicial se corrigió tras leer el bloque completo; no hubo cambios productivos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 14)
- Fuente: Parte III §2.5; destino: M4 4.1. Se registra la brecha del criterio general de selección de calibre/aislamiento. Valores específicos 16/22 y color café quedan sujetos a validación técnica; no hay cambios productivos en este commit.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (implementación lote 14)
- Archivo: `modulos/modulo4.html`, panel 4.1. Dos líneas añadidas, cero eliminadas. Backup M4: `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`.
- Cambio: criterio general de calibre según corriente/especificaciones, aislamiento adecuado y no sustitución por conductor de menor capacidad. Calibres 16/22 y color café no migrados sin validación específica. QA pendiente.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre auditoría lote 15)
- Parte IV §5.3 y §6.2–6.5 revisados. Se excluyen asignaciones de cables/pines y procedimientos de corte no validados para modelo/arnés/vehículo; M7 conserva validación OEM y métodos no invasivos. Sin cambios productivos.


## 2026-12-05 — cierre lote 14 M4
- QA HTML5, CSS, JS, responsive 136/136, navegación 200/200 y axe finalizados; responsive y navegación PASS, axe 0 violaciones/0 críticas-serias (REVIEW por incomplete). Code Review favorable.
- Backup M4 `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`; diff dos inserciones, cero eliminaciones. Pages no ejecutado.


## 2026-12-05 — hito MAN-ELECTRICAL-CONTENT-102 Partes I–IV
- Bloques cotejados de Partes I–IV: cubiertos o con exclusiones técnicas documentadas. Lotes 1–15 registrados.
- Próxima fase: Partes V–VII y medios, sin repetir auditorías cerradas.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001
- Auditoría de `main.js`, `navigation.js`, CSS y estructura de acordeones completada. Se registra la ausencia de avance automático y el diseño de preservación de navegación/ARIA. Implementación pendiente.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001
- Preparada lógica de avance automático en main.js y ampliación de navigation-manual.cjs. Backups exactos registrados. Code Review y QA pendientes.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001 (corrección de hash)
- QA detectó un caso límite de hash directo por IDs dinámicos. main.js re-sincroniza tras DOMContentLoaded mediante requestAnimationFrame; navigation.js no se modifica. QA rerun pendiente.


## 2026-12-05 — cierre MAN-UX-ACCORDION-AUTONEXT-001
- Autoavance de acordeones implementado y QA completo: navegación 213/213, responsive 136/136, axe 0 violaciones/0 críticas-serias (REVIEW por incomplete), HTML5/JS/CSS correctos. Code Review favorable. Fix de hash directo incorporado; no se modificó navigation.js ni CSS. Pages no ejecutado.


## 2026-12-05 — compactación de checkpoint
- checkpoint.md reducido de 254 a 30 registros; 224 archivados. checkpoint_historico.md queda con 938 registros. Se eliminaron solo 3 bloques exactamente duplicados; todo contenido único preservado. Backups íntegros registrados en Auditoria_checkpoint.md.


## 2026-12-05 — delimitación del archivo checkpoint
- Se añadió un marcador MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 para separar el histórico previo de los 224 registros trasladados; checkpoint activo permanece en 30.


## 2026-12-05 — inicio MAN-UX-EDITORIAL-MOCKUPS-001
- Auditoría estructural y visual inicial de M1–M12; inventario editorial y plan de prototipo registrados. Sin cambios en módulos de producción.


## 2026-12-05 — prototipo editorial M1–M12
- Creado Mockup_Editorial_M1-M12.html independiente; QA HTML5, accesibilidad y responsive/navegación ampliado. Sin cambios en módulos de producción.


## 2026-12-05 — ajuste de prueba del mockup editorial
- El escenario de autoavance ahora activa explícitamente el primer acordeón mediante cierre/reapertura antes del scroll. Sin cambios a main.js ni a módulos de producción.


## 2026-12-05 — cierre MAN-UX-EDITORIAL-MOCKUPS-001
- Prototipo editorial validado: navegación 230/230, responsive 136/136, axe 28 escaneos sin violaciones; HTML5 0 errores. Sin cambios en módulos de producción.


## 2026-12-05 — MAN-UX-CONSOLE-101
- Ampliada la trazabilidad de errores de consola en todas las rutas del harness responsive; reporte JSON/Markdown incluye ubicación y origen cuando está disponible. Sin cambios productivos.


## 2026-12-05 — fix de instrumentación M7
- Corregida la inicialización de los arreglos de errores de consola en la verificación especial de embeds M7. QA completo pendiente de repetición.


## 2026-12-05 — reejecución MAN-UX-CONSOLE-101
- Responsive Chromium 136/136 PASS, 0 incidencias; navegación 230/230; axe 28 escaneos, 0 violaciones. Se corrige el fallo de inicialización del bloque M7.
- Se añade una salida compacta de diagnósticos de consola al log CI para validar la procedencia sin descargar el artefacto visual de gran tamaño.


## 2026-12-05 — norma visual-first y cierre MAN-UX-CONSOLE-101
- Se incorpora a `Normas_repositorio.md` el flujo de implementación visual-first: inspección directa de código/contenido, mockups basados en estilos reales, revisión de proporciones/alineación/responsive y QA automatizado proporcional al riesgo, sin repetir suites completas innecesariamente ni reducir calidad.
- MAN-UX-CONSOLE-101 cerrada con run 47520500769: responsive 136/136, navegación 230/230, axe 28 escaneos/0 violaciones. El único error de consola observado en M7/768 se atribuye con evidencia al reproductor externo YouTube (línea 5163, columna 0), no al manual.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 16
- Cotejo final de Partes V–VII contra M2–M9, sin duplicar lotes 4, 6, 8 y 9 ni auditorías previas de periféricos/medios.
- M4 §4.4.2 incorpora verificación de indicadores del GPS según documentación del modelo/servicio, sin universalizar secuencias LED. Sin cambios visuales ni de estilos.
- Se documenta como pendiente operativo el detalle de fotografías Tracklink/ControlCar hasta cotejar formularios vigentes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, adenda de evidencias por servicio
- Parte VII §8.3 cotejada con la fuente primaria; M4 §4.4.7 incorpora requisitos fotográficos resumidos y diferenciados para Tracklink y ControlCar.
- Se agrega tratamiento de evidencia restringida: IMEI/SIM, formularios, ubicación precisa del GPS y del botón de pánico solo por canales internos autorizados; no se publican fotos sensibles ni plantillas no verificadas en el repositorio público.
- Inspección estática focalizada; sin cambios de CSS/JS ni suite completa innecesaria.


## Cierre de adenda fotográfica — validación puntual (2026-12-05)
- Run HTML5 `47522222484`, commit `53c1195183bddbd61fa5a035e60410cc669365e4`: Nu HTML Checker exit 0; 154 mensajes informativos, 0 errores y 0 warnings. CSS tinycss2: 0 errores.
- El job `html5-conformance` terminó SUCCESS. El alcance del validador incluyó index, M1–M12 y el mockup editorial.
- No se ejecutó una suite responsive/axe adicional para esta modificación exclusivamente textual. El workflow visual iniciado por el push no se usa como criterio de aceptación de esta adenda.
- Lote 16 queda COMPLETADO en su alcance documental y de validación HTML5; quedan aparte las pruebas físicas/Beta y las validaciones OEM de medios excluidos.
- Integridad del árbol: el commit intermedio `429b5b6` se creó con una base de árbol incorrecta y generó una instantánea incompleta. Se restauró inmediatamente con `53c1195`, usando el árbol completo de su padre. La comparación entre `7dc4b80` y `53c1195` confirma únicamente seis archivos modificados; todos los demás archivos del repositorio están presentes. La rama `main` no fue modificada.


## 2026-12-05 — MAN-SOURCE-EXTRACT-IDEMPOTENCE-004
- Se corrige el integrador ST-907 para reconocer la figura de arnés vigente en M11 y se hace consistente el modo `[parity-only]` para omitir también los integradores ST-907, Dashcam y motocicletas.
- El fallo anterior ocurrió después de extraer/inventariar fuentes sin errores y antes de cualquier commit automático; no se modificó producción.


## 2026-12-05 — cierre MAN-ELECTRICAL-CONTENT-102
- Se cierra el cotejo y migración documental general segura de Partes I–VII (lotes 1–16). Contenido general integrado sin duplicar bloques existentes; exclusiones OEM, licencias y evidencia sensible documentadas.
- Último cambio M4 §4.4.7 validado con HTML5: 154 info, 0 errores, 0 warnings; CSS 0 errores. Beta física/lector de pantalla y validaciones OEM quedan separadas.


## 2026-12-05 — cierre MAN-SOURCE-EXTRACT-IDEMPOTENCE-004
- Run 47522657129 SUCCESS: compilación Python/self-test PASS, extracción y mapeo SUCCESS, inventario 645 filas/0 errores y paridad Word→HTML de 35 bloques.
- Los integradores productivos M3/M5/M7, ST-907, Dashcam y motocicletas fueron omitidos por el modo `[parity-only]`; sin escrituras ni commits automáticos.


### QA final del cambio M4 §4.4.7 — run 47522222483
- Responsive Chromium: SUCCESS, `QA PASS: 136 ejecuciones; 0 incidencias`.
- Navegación/teclado: SUCCESS, `230/230`.
- axe-core: SUCCESS, 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios. El informe mantiene estado REVIEW por comprobaciones incomplete; no se declara certificación WCAG global.
- HTML5 run 47522222484: SUCCESS, 154 informativos, 0 errores, 0 warnings; CSS tinycss2 0 errores.
- Pages build/deploy run 47522221647: SUCCESS.
- Artefacto visual de 244,980,691 bytes no descargado; se conservaron logs compactos y resultados resumidos.


## 2026-12-05 — Beta manual M4, indicadores y evidencia fotográfica
- Se añadieron puntos de revisión física/editorial para M4 §4.4.2, §4.4.6 y §4.4.7, incluida la protección de IMEI/SIM, formularios y ubicaciones sensibles. Las pruebas permanecen pendientes; no se marcan como ejecutadas.


## 2026-12-05 — inicio MAN-UX-DASHCAM-ALT-016
- Auditoría visual individual de siete imágenes de M12 con alt genérico; se prepara corrección exclusivamente de atributos alt. No se modificarán assets ni contenido técnico.
- Se registra aparte la necesidad de confirmar si los datos visibles en el formulario de ejemplo son sintéticos; no se reproducen valores ni se alteran bytes en esta tarea.


## 2026-12-05 — MAN-UX-DASHCAM-ALT-016 (implementación)
- Se actualizan siete atributos `alt` en `modulos/modulo12.html` para describir los elementos visibles de las figuras de accesorios, cámaras, esquema de habitáculo, caja de fusibles, vehículo pesado y formulario.
- No se modifican imágenes, rutas, estructura, estilos, orden ni contenido técnico. Comparación normalizada contra el blob previo confirma que solo cambiaron atributos `alt`.
- Code Review y QA HTML5 puntual pendientes. La confirmación/anonimización del formulario queda fuera de alcance.


## 2026-12-05 — MAN-UX-DASHCAM-ALT-016, QA parcial
- HTML5 run 47523880589 SUCCESS: 154 info, 0 errores/0 warnings; JS syntax PASS; CSS 0 errores. Navegación/teclado 230/230 PASS; axe 28 escaneos, 0 violaciones/0 críticos-serios (REVIEW por incomplete); Pages run 47523880259 SUCCESS.
- Responsive run 47523880703 permanece en ejecución; no se declara PASS hasta su conclusión. Diff M12 limitado a siete atributos alt; siete assets preservados.

## 2026-12-05 — MAN-IMG-GROUPS-AUDIT-003, reauditoría M3
- Inspección visual de las imágenes 21/22 de M3 confirma que representan vistas complementarias del vehículo y deben permanecer en pareja horizontal. CSS actual conserva proporción, altura 260 px, foco, scroll interno y ayuda móvil. Sin cambios productivos.
- El inventario de secuencias del informe anterior no coincide con las clases actuales; se inicia re-inventario de bloques consecutivos en M2/M4/M5/M7.


## 2026-12-05 — inicio MAN-IMG-GROUP-ORDER-004
- Auditoría de M2 confirma que la figura marcada IMAGEN 3 aparece antes de la composición IMAGEN 1/2. El DOCX fuente y su texto extraído establecen el orden 1/2→3.
- Se autoriza únicamente mover los dos bloques de imagen en `modulos/modulo2.html`; sin cambios de contenido técnico ni assets.


## 2026-12-05 — MAN-IMG-GROUP-ORDER-004 (implementación)
- Se corrige el orden de las figuras del conector GV300 en M2 para respetar la fuente: IMAGEN 1/2 antes de IMAGEN 3. El diff se limita al movimiento de dos contenedores; sin cambios en assets ni contenido técnico.
- Code Review y QA HTML5/Chromium/Pages pendientes.


## 2026-12-05 — cierre MAN-UX-DASHCAM-ALT-016
- HTML5 SUCCESS (154 info/0 errores/0 warnings), JS PASS, CSS 0 errores; navegación 230/230; responsive 136/136 sin incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages build/deploy SUCCESS.
- Seguimientos externos: Beta físico/lector de pantalla y confirmación de que los datos visibles en el formulario son ficticios o deben anonimizarse.

## 2026-12-05 — MAN-IMG-GROUP-ORDER-004, QA inicial
- HTML5 run 47524748899 SUCCESS; Chromium responsive/navegación/axe run 47524748894 en ejecución.


## 2026-12-05 — MAN-IMG-GROUP-ORDER-004 y MAN-IMG-GROUPS-AUDIT-003
- M2 GV300: orden 1/2→3 corregido; HTML5 SUCCESS; responsive 136/136 sin incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- Revisión manual de secuencias M2/M3/M4/M5/M7 completada; grupos coherentes, sin otros cambios de CSS/JS. M3 grupo 14/15 conserva 10 px de scroll interno para preservar legibilidad.

## 2026-12-05 — MAN-UX-009 y MAN-UX-RESP-098
- TOC de portada validado en navegador: 230/230 pruebas de navegación/teclado; 12 grupos del índice y enlaces profundos verificados; Pages SUCCESS.
- Harness responsive ampliado: 136/136, 0 incidencias. Artifact de 245 MB no descargado; logs revisados y limitación documentada.


## 2026-12-05 — inicio MAN-UX-011
- Captura de portada a 360 px revela que el título ocupa tres líneas; 768 y 1366 px cumplen dos líneas centradas. Se autoriza ajuste tipográfico móvil mínimo, sin tocar HTML.


## 2026-12-05 — MAN-UX-011 implementación
- Se reduce el tamaño del H1 solo en la media query móvil para mantener «Manual de capacitación» en una línea y «Técnica» en la segunda. Diff limitado a un valor CSS; QA visual pendiente.


## 2026-12-05 — MAN-UX-011, segunda iteración
- La primera reducción de fuente no evitó que el título se dividiera en tres líneas a 360 px. Se amplió el ancho del H1 móvil 32 px, con márgenes laterales simétricos y `white-space:nowrap`; QA visual pendiente.


## 2026-12-05 — cierre visual MAN-UX-010/011
- Capturas index 360/768/1366 del artifact qa-navigation-manual-207 confirman el título en dos líneas centradas y la portada compacta; navegación/teclado 230/230 PASS.
- CSS/HTML5 SUCCESS; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS. Responsive suite global run 47526513791 sigue en curso.


## 2026-12-05 — cierre MAN-UX-011
- La segunda iteración del H1 móvil mantiene «Manual de capacitación» en una línea y «Técnica» en la segunda; capturas 360/768/1366 revisadas.
- HTML5/CSS SUCCESS; navegación 230/230; responsive 136/136, 0 incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.


## 2026-12-05 — transferencia a Beta MAN-UX-010/011 y M2
- Actualizada `Pruebas_Beta_Manual.md` con verificación de título de portada en 360/390/768/1366 y orden de figuras 1/2→3 de M2. QA automatizado de commit 3db59: HTML5/CSS/Pages SUCCESS; navegación 230/230; responsive 136/136 sin incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete). Pruebas físicas/lector de pantalla pendientes.


## 2026-12-05 — inicio ajuste de matriz MAN-UX-012
- El baseline responsive de 136 ejecuciones usa siete anchos y no cubre exactamente la matriz solicitada. Se autoriza sustituirlos por 320/360/390/430/768/850/1024/1440, total previsto 148.


## 2026-12-05 — MAN-UX-012 implementación de matriz
- `scripts/qa/visual-manual.cjs` actualizado a ocho anchos productivos 320/360/390/430/768/850/1024/1440; checks desktop ahora verifican 1440. Total esperado 148 ejecuciones; QA pendiente.


## 2026-12-05 — cierre MAN-UX-012 matriz responsive
- Harness M1–M12 actualizado a 320/360/390/430/768/850/1024/1440; run 47527518399 SUCCESS: 149 ejecuciones, 0 incidencias. Navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete).
- Artifact visual de 251,658,240 bytes no descargado; logs y resumen revisados. Beta físico/orientación/zoom/lector de pantalla pendiente.


## 2026-12-05 — inicio MAN-UX-CSS-103
- Auditoría de UX013-B detecta que tinycss2 solo valida sintaxis; falta lint semántico objetivo para la única hoja `assets/css/style.css`. Se registra integración Stylelint temporal de CI, sin reglas de formato ni cambios productivos especulativos.


## 2026-12-05 — MAN-UX-CSS-103, incidencia del primer CI
- Stylelint se ejecutó, pero emitió JSON por stderr; el parser leyó stdout vacío y falló. El workflow ocultó el fallo al salir con el código 0 del linter. Se registra como incidencia de instrumentación; el QA no se considera aprobado. Se corrige captura de ambos canales y propagación de errores.


## 2026-12-05 — cierre MAN-UX-CSS-103
- Stylelint 16 agregado a `qa-html5-manual.yml` con nueve reglas semánticas; el informe JSON se captura desde stdout/stderr y los fallos de parseo/lint detienen el job. Run 47540902420 SUCCESS: 1 CSS, 0 warnings, 0 opciones inválidas, 0 parse errors.
- Nu HTML Checker 154 info/0 errores/0 warnings; tinycss2 0 errores; JS 3/3 PASS. CSS productivo sin cambios.


## 2026-12-05 — inicio MAN-UX-JS-104
- Auditoría de UX013-B detecta que `node --check` valida sintaxis de los tres scripts, pero no lint estático. Se registra integración ESLint temporal en CI con reglas objetivas, sin autofix ni cambios de producción.


## 2026-12-05 — MAN-UX-JS-104, primer lint
- ESLint run 47541219512 detectó únicamente dos globals estándar de navegador no declaradas en config: CSS y DOMParser en navigation.js. Inspección confirma usos legítimos; sin cambios productivos. Se ajusta configuración y se repite.


## 2026-12-05 — cierre MAN-UX-JS-104
- ESLint 9 integrado en `qa-html5-manual.yml` con reglas objetivas y globals explícitas. Run 47541337201 SUCCESS: 3 archivos, 0 errores/0 warnings/0 fatales. No se modificaron scripts productivos.
- Se mantienen node --check, Stylelint, tinycss2 y Nu HTML Checker; todos PASS. CSS/JS productivos intactos.


## 2026-12-05 — inicio MAN-UX-A11Y-105
- Auditoría del harness axe detecta que el log imprime el array de escaneos como `[object Object]` y el Markdown no agrega reglas incomplete. Se registra corrección de observabilidad, sin modificar criterios ni resultados de accesibilidad.


## 2026-12-05 — MAN-UX-A11Y-105, incidencia de sintaxis
- El primer workflow run 47541663899 no llegó a ejecutar axe: SyntaxError en accessibility-manual.cjs por secuencia literal `\\n` insertada entre sentencias console.log. Se registra como defecto del harness; corregir y repetir.


## 2026-12-05 — cierre MAN-UX-A11Y-105
- El resumen axe usa `report.scans.length` y agrega reglas incomplete por ID/páginas/anchos/nodos, sin descargar artifact grande. Run 47541808858 axe SUCCESS: 28 escaneos, 0 violaciones/0 críticas-serias; color-contrast 36 nodos en M10/M12/M2/M8/editorial-mockup; frame-tested 8 nodos en M7. REVIEW conservado.
- Primer SyntaxError del harness corregido; no hay cambios productivos. Navegación SUCCESS; responsive del run aún en ejecución.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 19 / Parte V
- Archivo: `modulos/modulo7.html`, panel 7.5.
- Cambio: se amplían los criterios de lectura de alimentación de bomba (tradicional, tipo ignición y temporizada) y localización de fusibles/relés de ignición; se documenta el ejemplo Ford Territory 2025 (RY02 y F29 10 A) con alcance específico.
- No se modificaron CSS, JavaScript, otros módulos ni diagramas. No se agregaron pinouts, colores ni instrucciones de corte exploratorio.
- Medios originales inspeccionados; image5/image6 excluidas por marca de agua. La integración de image15–17 permanece pendiente.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 20 / Parte V
- M7 §7.5 amplía bloqueo de arranque y motocicletas: START frente a alimentación del switch, localización orientativa de fusilera, Kill Switch, señal Shock, EFI y precauciones de acceso.
- Se documenta Honda Africa Twin 2022 FUEL PUMP 10 A como ejemplo exclusivo del modelo/año.
- Sin pinouts, colores, procedimientos de corte ni cambios en CSS/JS/otros módulos. Imágenes pendientes de validación e integración.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 21 / Parte VII
- M9 incorpora §9.4 Desinstalación del dispositivo GPS y §9.5 Reactivación del servicio GPS.
- Se añadieron localización, identificación de accesorios, restauración de circuitos, pruebas, OT, evidencia, notificación a Monitoreo, evaluación de unidad, REC, reprogramación autorizada y cierre.
- Se actualiza la matriz de trazabilidad. IMEI/SIM y evidencia fotográfica sensible quedan restringidos a sistemas corporativos internos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 22 / Parte VII
- M4 §4.4.1 amplía las pruebas manuales con comunicación y posicionamiento GNSS, y registro por función instalada/no aplicable.
- Se aclara que los LEDs no acreditan ubicación y que la prueba manual no sustituye la validación remota de Monitoreo.
- Sin pruebas invasivas, cortes, puentes, cambios CSS/JS ni otros módulos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 23 / Parte VII
- M8 §8.4.5 añade una nota de autodescarga de 24–48 h condicionada a procedimiento de banco y autorización OEM.
- Se advierte que desconectar la batería del vehículo puede afectar módulos y memorias; la caída de tensión no es diagnóstico definitivo.
- Las tablas y comparaciones ya presentes no se duplicaron.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 24 / Parte VII
- M4 §§4.4.2–4.4.4 amplía tendido y protección del arnés, seguridad de conectores, reinstalación de paneles y comprobación de mecanismos.
- Sin cambios CSS/JS, imágenes ni diagramas; validación física pendiente.


## 2026-12-05 — reconciliación de trazabilidad Parte VII (lotes 21–24)
- Se agrega una sección de estado vigente en la matriz para pruebas manuales, documentación, Monitoreo, ocultamiento, reinstalación, desinstalación, reactivación y diagnóstico de batería.
- Se conservan los registros históricos; se separan los elementos implementados de los bloqueados por OEM y de las pruebas Beta pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 25 / Parte VII
- M4 §4.4.8 incorpora criterios de aceptación de instalación en norma; §4.4.6 aclara que una prueba obligatoria pendiente impide declarar la instalación aprobada.
- Sin cambios CSS/JS ni diagramas.


## 2026-12-05 — cierre documental lote 25
- Matriz de trazabilidad Parte VII 305–366 actualizada a implementado en M4 §§4.4.1–4.4.8.
- Lista Beta incorpora revisión del criterio de aceptación; sigue pendiente de ejecución manual.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 26 / Parte VII
- M8 §8.3 añade flujo seguro para vehículo que no arranca después de una prueba de bloqueo: detener, registrar, identificar fusible OEM, verificar de forma adecuada y escalar.
- Se excluyen pinout 87a e inversión genérica de terminales; no se permiten puentes ni fusibles de mayor capacidad.


## 2026-12-05 — reconciliación de trazabilidad lotes 25–26
- Parte VII 305–366 pasa a implementado en M4 §4.4.8.
- Parte VII 515–592 refleja el nuevo flujo seguro de no-arranque en M8 §8.3; pinout 87a e inversión genérica permanecen excluidos.
- Lista Beta actualizada; pruebas físicas pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 27 / PDF páginas 63–68
- M7 §7.5 añade flujo de localización documental del fusible/relé de bomba y relación con la caja/arnés.
- Se restringe continuidad a circuito desenergizado y procedimiento OEM; se excluyen pruebas exploratorias, colores y cortes genéricos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 28 / PDF páginas 74–76
- M9 §9.1 concreta la restricción de GPS convencional para motocross 2T sin alimentación DC/batería adecuada y orienta al servicio GPS Móvil.
- Sin pinouts ni instrucciones de corte.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 29 / PDF páginas 97–98
- M4 §4.4.6 incorpora mensaje modelo para solicitar pruebas a Monitoreo y la referencia de ubicación/puntos cercanos para validar GNSS.
- Se mantiene la restricción de datos sensibles a canales autorizados.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 30 / PDF páginas 109–115
- M8 §§8.2–8.3 incorpora reemplazo preferente por REC, diagnóstico de señal IGN/movimiento falso, botón de pánico y causas externas al GPS.
- Se mantiene la derivación de fallas externas y la restricción de intervenir solo bajo procedimientos autorizados.


## 2026-12-05 — reconciliación de cobertura PDF páginas 63–115
- Se agrega mapa de cobertura para M7, M9, M4 y M8, con bloqueos OEM y medios pendientes identificados.
- Se actualiza el registro de tareas y Beta; pruebas físicas no ejecutadas.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-I-001 / precisión GNSS y glosario
- M1 §1.1.2 corrige la explicación de triangulación por trilateración y aclara el papel de las señales satelitales y constelaciones GNSS.
- Se precisa que A-GPS aporta datos de asistencia, sin sustituir el cálculo satelital, y se agregan términos técnicos al glosario.
- Se refuerza el manejo autorizado de IMEI e ICCID. Sin cambios CSS/JS ni cableados.

## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-001 / capacidades y seguridad de conectores
- M2 detalla cuatro grupos de capacidades de los equipos GPS y aclara que dependen de modelo, accesorios, configuración y servicio.
- Se elimina la recomendación general de suprimir el conector GV75W para empalmar directamente y se sustituye por escalamiento y repuesto/procedimiento aprobado.
- Se elimina la secuencia universal de conexión basada en color para GV58LAU; se remite a la ficha técnica de la revisión exacta.

## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-001 / multímetro digital
- M5 diferencia correctamente las condiciones para medir resistencia/continuidad y corriente.
- Se incorpora procedimiento seguro de medición de consumo en serie, límites del instrumento y advertencia contra conectar el amperímetro en paralelo con la batería.

## 2026-12-05 — MAN-MEDIA-FUEL-IGNITION-001 / trazabilidad visual
- Se identifican en los medios originales de Parte V las figuras Ford Territory 2025 (RY02 y F29 10 A) y Honda Africa Twin 2022 (FUEL PUMP 10 A).
- M7 incorpora contexto textual restringido a esos modelos/años; se mantiene pendiente la publicación de los binarios.
- La fotografía image17 queda retenida hasta confirmar su correspondencia con el esquema. No se usan recreaciones.


| 2026-12-03 | scripts/integrar_st907_sin_pdf.py, modulos/modulo11.html, assets/images/st907_referencia_arnes.webp, assets/images/st907_orden_trabajo.webp, checkpoint.md | MAN-SOURCE-MIGRATION-NO-PDF-003 | Se reemplazan figuras de página completa por medios DOCX independientes y se conserva el texto operativo en HTML. QA pendiente. |


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |


| 2026-12-03 | modulos/modulo4.html, assets/images/moto_*.webp, Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md | MAN-WORD-MIGRATION-002-PARTE-IV-MOTO | Se incorpora la configuración de relé para motocicletas con pulso negativo y dos figuras originales; aplicación condicionada al modelo. QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-05 — M7: explicación de lectura de referencias de fusibles
- Se amplía el ejemplo Ford Territory 2025 con una secuencia de lectura de RY02 y F29 (10 A), distinguiendo tabla de relés y esquema de fusibles y remitiendo a la verificación física OEM.
- Se amplía el ejemplo Honda Africa Twin 2022 para explicar la lectura de la etiqueta FUEL PUMP y el cotejo de posición/valor en documentación de la variante exacta.
- No se añaden conexiones, pinouts ni instrucciones de corte.


## 2026-12-05 — reconciliación documental MAN-MEDIA-FUEL-IGNITION-001
- Se corrigen los estados históricos de la integración de image15/image16/image31: los tres WebP ya existen en `assets/images/` y están referenciados en M7 §7.5 con alt y pie.
- Se actualizan la matriz de trazabilidad y la auditoría global. image17 permanece retenida; image5/image6 excluidas.
- La revisión fue estática; la aceptación visual Beta en navegador móvil/escritorio y dispositivos reales sigue pendiente.


## 2026-12-05 — reconciliación de verificación estática Beta M1/M2/M5/M7/M11
- Se actualizaron las listas Beta para separar verificaciones de contenido/markup observables en el repositorio de pruebas visuales o prácticas que requieren navegador y dispositivos reales.
- M1: GNSS/trilateración, GSM/LTE, A-GPS e identificadores IMEI/ICCID/canales autorizados verificados estáticamente.
- M2: capacidades dependientes de configuración, tratamiento del conector GV75W dañado y remisión del GV58LAU a ficha técnica exacta verificados estáticamente.
- M5: condiciones de resistencia/continuidad, medición de corriente en serie, límites del multímetro y devolución de punta al borne de voltaje/resistencia verificados estáticamente.
- M7/M11: se mantienen separados los checks estáticos de los de navegador real. Responsive visual, legibilidad y práctica supervisada siguen pendientes.


## 2026-12-05 — reconciliación de trazabilidad MAN-ELECTRICAL-CONTENT-102, lotes 27–30
- Se actualiza la matriz para reflejar la integración de las figuras originales image15/image16/image31 en M7 §7.5 y corregir estados históricos de binarios pendientes.
- Se registra la implementación textual ya documentada en M9 §9.1 (lote 28), M4 §4.4.6 (lote 29) y M8 §§8.2–8.3 (lote 30), sin declarar pruebas físicas.
- Se mantienen pendientes la aceptación visual real, validación OEM de pinouts/diagramas y estados LED por modelo/firmware; image17 sigue retenida y image5/image6 excluidas.


## 2026-12-05 — auditoría estática M3 §3.1.3 / aseguramiento del área
- Se localiza en el HTML el bloque de preparación del área, cinco verificaciones previas y la infografía asociada; la matriz deja de clasificar V.3 como no localizado.
- Se actualiza la lista Beta para separar presencia estática de cotejo DOCX, validación de figura, presentación responsive y práctica real, que siguen pendientes.
- No se modifica contenido productivo ni se declara paridad con la fuente sin cotejo.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-002 / unidades descontinuadas
- M2 amplía la definición de unidad descontinuada para incluir la obsolescencia de tecnología de comunicación, con el ejemplo contextual de redes 2G en zonas con apagón tecnológico.
- Se conserva el criterio de reemplazo por modelo vigente y el reporte a Central de Monitoreo y a un superior; el cambio productivo se limita a un párrafo.
- Auditoría, plan, respaldo y checks estáticos Beta registrados.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-003 / guía rápida GV300
- M2 indica cotejar el arnés con la infografía lateral de la unidad antes de energizar y confirmar cada asignación con etiqueta/ficha técnica de la variante y revisión exactas.
- No se modifican tablas, pinouts, colores, imágenes ni especificaciones; se mantiene el aislamiento individual de conductores no utilizados.
- Auditoría, plan, respaldo y checks estáticos Beta registrados; validación eléctrica OEM sigue pendiente.


## 2026-12-05 — reconciliación de herramientas Parte I, III / M5
- La matriz se actualiza para reflejar la cobertura existente de multímetro digital y probador de línea en M5, incluidas sus funciones y precauciones.
- Se documenta la diferencia técnica frente a la redacción imprecisa de la fuente sobre medición de corriente/resistencia: continuidad/resistencia con circuito desenergizado y corriente en serie.
- La práctica supervisada con instrumentos reales permanece pendiente; no se declara aceptación física.


## 2026-12-05 — reconciliación M3 §3.1.4 / aproximación inicial
- Se actualiza la matriz para reflejar la cobertura textual ya presente de atención en taller/domicilio, saludo, presentación, solicitud de llaves y documentos del vehículo.
- La lista Beta distingue el contenido HTML verificado del cotejo visual de la infografía y la recepción práctica, que siguen pendientes.


## 2026-12-05 — reconciliación M3 / procedimiento de encendido
- Se documenta la cobertura existente del arranque con llave mecánica, el procedimiento Smart Key dependiente del fabricante, la aplicación de freno/embrague cuando corresponda y el registro de testigos persistentes.
- Se evita generalizar una secuencia fija de pulsaciones Smart Key. La inspección del resto de V.4–V.8 y la práctica real siguen pendientes.


## 2026-12-05 — M3 / advertencia de no desconectar batería
- M3 incorpora la regla de no desconectar la batería durante la instalación, conforme a la fuente Parte III y a `Normas_repositorio.md`.
- Se documenta el riesgo condicional de testigos en determinados modelos y el caso de algunos vehículos Honda, sin generalizar ni indicar que el técnico conduzca para apagarlos.
- Se actualizan matriz, tareas y Beta; práctica con vehículo real sigue pendiente.


## 2026-12-05 — reconciliación M4 §4.4.5 / higiene y limpieza
- Se actualiza la matriz para reflejar que M4 §4.4.5 cubre los requisitos textuales de limpieza durante y después de la instalación de Parte III, párrafos 136–161.
- La lista Beta incorpora verificaciones estáticas de contenido y mantiene pendiente la inspección de entrega en un vehículo real.


## 2026-12-05 — reconciliación M5 / identificación de conductores
- Se actualiza la matriz para reflejar la cobertura existente de coaxial, fibra óptica y conductores comunes en M5, con advertencias para líneas sensibles, sensores trenzados y SRS/airbag.
- Se mantiene pendiente la inspección visual de la figura y la práctica supervisada; no se declara aceptación física.


## 2026-12-05 — reconciliación M6 / desmontaje de paneles
- Se actualiza la matriz para reflejar la cobertura de herramientas plásticas, fijaciones ocultas, fuerza gradual, desconexión segura de periféricos, almacenamiento y reporte de daños en M6 §§6.1–6.5.
- No se incorpora la sugerencia de lubricante en aerosol de la fuente sin validación de compatibilidad. Prueba práctica y revisión visual siguen pendientes.


## 2026-12-05 — auditoría M3 §3.1.3 / figura de aseguramiento del área
- Se confirmó que M3 contiene las cinco verificaciones textuales de preparación del área.
- Se documentó la referencia de la figura fuente image16.png (SHA-256 y tamaño) y la figura WebP actualmente publicada; no se afirmó equivalencia visual porque el PNG original no estaba disponible en el artefacto ligero.
- No se descargó el artefacto completo de 181 MB y no se modificó HTML ni assets de producción. Comparación visual pendiente de extracción selectiva.


## 2026-12-05 — auditoría Parte III §2.6–2.8 / configuración de relé
- Se cotejó la configuración de relé de la fuente y se identificó que la topología genérica cambia en el ejemplo Mitsubishi L200 2025.
- Se documentó la exclusión de pines, puentes y colores sin identificación de GPS/arnés, relé, variante y diagrama OEM. M7 §7.5 conserva el criterio seguro vigente.
- No se modificó código ni contenido productivo; no se ejecutaron pruebas de código.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 / extracción selectiva M3 image16
- Se instrumenta el workflow existente para extraer únicamente `word/media/image16.png` del DOCX Parte II, comprobar SHA-256/tamaño y publicar un artifact independiente.
- Se evita descargar el artifact general de 181 MB; se usa `[parity-only]` para omitir integradores productivos. Sin cambios de producción.
- Comparación visual fuente→WebP pendiente de ejecución y revisión del artifact selectivo.


## 2026-12-05 — cierre de validación visual M3 image16
- Se extrajo únicamente `word/media/image16.png` mediante CI; run `47561905399` SUCCESS, artifact `15950236500`.
- SHA-256/tamaño del PNG coinciden con la fuente. El cotejo visual con el WebP de M3 confirma cinco bloques, textos, iconos, fotografías, marca y secuencia coincidentes.
- No se modificaron HTML, CSS ni assets productivos. La figura queda validada; aceptación responsive y práctica real permanecen en Beta.


## 2026-12-05 — MAN-MEDIA-FUEL-IGNITION-001 / extracción selectiva image17
- Se añade al workflow la extracción aislada de `word/media/image17.png` de Parte V DOCX, con verificación de SHA-256/tamaño y artifact dedicado.
- Se mantiene la fotografía excluida hasta comprobar la correspondencia exacta de variante con las figuras Ford Territory image15/image16. No hay cambios de producción.


## 2026-12-05 — cierre de cotejo visual image17 Parte V
- Extracción selectiva completada en run `47562251079` SUCCESS; artifact `15951310143`; integridad del PNG verificada.
- La fotografía muestra una caja de fusibles/relés y una flecha, pero no identifica de forma legible vehículo/variante o referencia de caja. El contexto textual Ford Territory 2025 no prueba correspondencia exacta con image15/image16.
- Decisión: mantener excluida. Sin cambios productivos; reabrir solo con evidencia OEM verificable.


## 2026-12-05 — inicio MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001
- Auditoría y plan para cotejar la figura original Parte II §V.4 image17.png contra el WebP de M3 §3.1.5.
- Fuente inventariada: 9,103,894 bytes; SHA-256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`.
- No se modifica producción; extracción visual pendiente.


## 2026-12-05 — instrumentación de extracción selectiva Parte II image17
- Archivo: `.github/workflows/extraccion-fuentes.yml`; se añade extracción del PNG original V.4 con verificación de SHA-256/tamaño y artifact independiente `parte-ii-image17-selectiva`.
- Respaldo: blob `4d7d188958280e90aff49ff7b6dcfdcab0fb7952`. Sin cambios productivos.


## 2026-12-05 — cierre de cotejo Parte II V.4 / M3 §3.1.5
- Workflow `47562891291` SUCCESS; artifact selectivo `15951076975`; PNG original verificado por SHA-256/tamaño.
- Comparación visual directa con el WebP publicado confirma título, objetivo, ilustración, ocho componentes, pertenencias y registro fotográfico en el mismo orden. Sin omisiones ni añadidos observables.
- El OCR TSV contenía texto de pasos de encendido de párrafos adyacentes; la imagen V.4 no contiene esa secuencia. Se conserva el procedimiento separado en §3.1.6/V.5.
- Sin cambios productivos. Cotejo de figura completado; Beta responsive/práctica pendiente.


## 2026-12-05 — inicio cotejo Parte II V.2 / identidad del vehículo
- Auditoría y plan para comparar image15.png original con la infografía M3 publicada.
- Tamaño/hash fuente inventariados; no se modifica producción antes de cotejo visual.


## 2026-12-05 — instrumentación selectiva Parte II image15
- Workflow `.github/workflows/extraccion-fuentes.yml`: extracción aislada de la figura de identidad del vehículo con validación estricta de SHA-256/tamaño y artifact dedicado.
- Sin cambios productivos; el commit de activación utiliza `[parity-only]`.


## 2026-12-05 — resultado parcial Parte II V.2 / identidad del vehículo
- Workflow `47563230602` SUCCESS; artifact `15950883092` extraído y PNG verificado por tamaño/SHA-256.
- Confirmada cobertura semántica de seis campos y regla de contraste/reportar discrepancias en M3. La comparación gráfica del WebP no pudo ejecutarse al no recuperarse su binario.
- No se modifica producción; cotejo visual permanece abierto.


### M3 §3.1.6 — procedimiento de encendido (Parte II V.5)
- [ ] Ejecutar extracción selectiva de image18–image24 y verificar tamaño/SHA-256 de cada original.
- [ ] Inspeccionar las cinco figuras del párrafo 239 y las dos del párrafo 245; convertir copias WMF/EMF solo para visualización.
- [ ] Comparar secuencia de llave mecánica, Smart Key, pedales y registro de testigos con M3.
- [ ] Revisar procedencia, marcas de agua y atribución de recursos.
- [ ] Confirmar que M3 no fija pulsaciones Smart Key ni aplica embrague a todos los vehículos.
- [ ] Revisar responsive y legibilidad en Beta real.


## 2026-12-05 — inicio Parte II V.5 / procedimiento de encendido
- Se registra auditoría/plan para cotejar siete figuras originales (image18–image24) con M3 §3.1.6.
- Se añade extracción selectiva con validación estricta de bytes/SHA-256 y artifact dedicado. Sin cambios productivos.


## 2026-12-05 — reversión de instrumentación V.5
- El workflow modificado falló antes de crear jobs; no hay artifact V.5 disponible.
- Se restaura `.github/workflows/extraccion-fuentes.yml` al blob conocido como válido `a1f2f882bcf9099e5faa67d750a9edc2c26be015`.
- Auditoría/plan V.5 permanecen abiertos; no hay cambios productivos.


## 2026-12-05 — MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001
- Archivo: `modulos/modulo2.html`, bloque GV58LAU, lista de código de colores.
- Se añade al conductor rojo el rango 8–32 V registrado en la tabla 4 de Parte I, con confirmación de etiqueta y ficha técnica de la revisión exacta.
- Diff: una frase. Respaldo previo blob `0273c2f491102fe0b8b45c172f0004f8bc6d76e1`. Se documenta discrepancia de fuente «GV50Lau»/«GV58LAU» sin corregirla por inferencia.


## 2026-12-05 — MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001
- Reconciliación de Parte II V.6–V.8 con M3: las instrucciones de inspección de testigos, revisión de funciones eléctricas y registro de anomalías ya están presentes. Sin cambios productivos.
- Se registraron hashes de medios y duplicados para evitar migración repetida. Paridad visual pendiente.



## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102-PARTEII-V5 / revisión estática
- Se inspeccionó M3 §3.1.6 y se confirmó cobertura textual de freno de estacionamiento, posición P/neutral, llave mecánica START, Smart Key según fabricante y registro de testigos persistentes.
- Una presentación derivada muestra una secuencia Smart Key concreta que difiere de la redacción conservadora de M3. No se cambia producción; resolver contra el DOCX primario y las siete figuras image18–image24.
- Se abandona la dependencia de GitHub Actions para la extracción; las ejecuciones anteriores fallaron antes de crear jobs. El cotejo visual primario sigue abierto.


## 2026-12-05 — MAN-WORD-MIGRATION-002-PARTEII-V6-V8 / revisión visual secundaria
- Se inspeccionaron las diapositivas 9–10 de la presentación derivada: panel de testigos, diagrama interior y grupos de funciones del vehículo.
- Los grupos temáticos se corresponden con el texto y referencias de M3; se mantiene pendiente el cotejo directo de los originales DOCX image25–image30. Sin cambios productivos.



## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102-PARTEII-V2 / referencia secundaria
- Se inspeccionó la diapositiva 4 de la presentación derivada: marca, modelo, color, año, placa y VIN, con regla de comparación y reporte de discrepancias.
- M3 §3.1.6.1 contiene los seis campos y exige detener recepción, registrar/reportar y confirmar antes de intervenir.
- Se mantiene pendiente el cotejo primario image15 del DOCX contra el WebP M3; no se copian datos de ejemplo ni se sustituye el recurso.



## 2026-12-05 — cierre visual Parte II V.2 / M3 §3.1.6.1
- Se recuperó el artifact selectivo `15950883092` (run `47563230602`) y se verificó el PNG image15: 1,386,998 bytes, 1047 × 1203 px, SHA-256 exacto.
- Comparación visual directa con `m3_identificacion_vehiculo.webp`: seis campos, textos, iconos, vehículo, marca, regla y distribución coincidentes. Datos de ejemplo preservados como ilustrativos.
- Sin cambios de HTML ni assets; cotejo visual cerrado. Beta responsive/práctica continúa pendiente.



## 2026-12-05 — revisión visual secundaria M3 Parte II V.6–V.8
- Se inspeccionaron los recursos M3 `m1_inspeccion_de_vehiculo_12.png`, `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png`.
- Coinciden visualmente con las láminas de tablero/mandos y funciones de la presentación derivada (diapositivas 9–10). La comparación no sustituye los originales DOCX image25–image30.
- `m3_testigos_tablero_compacto.webp` no pudo visualizarse por truncamiento de la respuesta base64; se mantiene pendiente.
- Sin cambios productivos; cotejo primario y responsive siguen abiertos.



## 2026-12-05 — revisión visual secundaria M3 Parte II V.5
- Se visualizaron los siete recursos actuales de M3 §3.1.6: freno, selector, cambio manual, llave/testigos, posiciones de llave, pedal y botón Start/Stop.
- Correspondencia temática confirmada con la diapositiva 8 de la presentación derivada. La diferencia Smart Key se mantiene pendiente de resolución contra el DOCX primario; no se adopta una secuencia de pulsaciones fija.
- No se inspeccionaron los originales image18–image24 del DOCX. Sin cambios productivos; cotejo primario pendiente.



## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / incidencia confirmada
- Se auditó `assets/images/m3_testigos_tablero_compacto.webp`: GitHub reporta 5,817 bytes; la cabecera RIFF/WebP declara 9,044 bytes y el decodificador rechaza el archivo.
- M3 §3.1.6 referencia el recurso en el bloque de verificación de testigos. El texto alternativo enumera siete categorías, pero la imagen puede no mostrarse.
- Fuente de recuperación: Parte II DOCX image25.png, 148,181 bytes, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- Sin reemplazo ni cambios productivos hasta recuperar y validar la fuente original.



## 2026-12-05 — GV58LAU / inspección visual de etiqueta
- Se inspeccionó `m1_modelos_de_gps_y_sus_funciones_8.png`: la etiqueta identifica rojo/VIN y los demás conductores, pero no muestra rango numérico de alimentación.
- El rango 8–32 V procede de la tabla textual; el encabezado GV58LAU contrasta con la mención «GV50Lau» del párrafo introductorio.
- Se conserva la advertencia de confirmar ficha técnica/etiqueta de la revisión exacta. Sin cambio productivo; validación OEM pendiente.


## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación local
- Se extrajo xref125 de `Modulo 1.pdf` (página física 8 / impresa 28), JPEG 889×377, 36,320 B, SHA-256 `d2638c1b65e617ce9131689da65145745265692b3f38394ec0cca10c33ca931c`.
- Se generó WebP local 20,056 B, SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`. Siete testigos/rótulos confirmados; decodificación y RIFF PASS.
- El binario aún no se publica; el asset de rama permanece dañado. No se modificó HTML. DOCX image25 y Beta responsive pendientes.


## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación de fuente primaria
- Recuperado image25 del artifact `15933803623`: 148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- Candidato WebP local desde el PNG primario: 33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`. Validación de decodificación/RIFF PASS.
- Se recuperaron image26–image30; image27=image29 e image28=image30 son duplicados exactos. No se publicó binario; la reparación productiva y Beta siguen pendientes.


## 2026-12-05 — M3 §3.1.6 / cotejo visual primario V.5
- Se cotejaron image18–image24 del DOCX Parte II con los siete recursos visuales ya utilizados por M3.
- Se verificaron tamaños/SHA-256 y se inspeccionaron copias de WMF/EMF sin modificar originales.
- No se detectaron omisiones visuales relevantes ni se justifican duplicaciones/reemplazos. No se modificó HTML/CSS/assets.
- Se mantiene Smart Key sujeto al procedimiento OEM. Beta responsive y práctica supervisada continúan pendientes.


## 2026-12-05 — cierre de cotejo visual primario Parte II V.6–V.8
- Se recuperaron image25–image30 del DOCX original y se verificaron hashes/tamaños.
- image25 se comparó con un WebP candidato reconstruido desde el PNG primario; siete testigos y precaución preservados. image26 y los grupos duplicados image27–30 coinciden con los recursos existentes.
- No se duplican figuras ni se modifica HTML/CSS. La publicación del WebP corregido y Beta responsive siguen pendientes; no se declara reparación productiva.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-INSPECTION-001
- Cotejados los párrafos 1–49 de Parte III (§§9–12) contra M3 §3.1.7–3.1.10.
- Se confirmó cobertura de inspección interior/exterior, registro en orden de trabajo, comunicación al cliente, teléfono, firma y condición de inicio.
- Sin cambios HTML/CSS/assets; Beta responsive y práctica siguen pendientes.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-PREINSTALL-001
- M3: unificado el criterio de desconexión de batería bajo procedimiento OEM; no se aplica como regla automática y se mantienen precauciones para Honda, SRS/airbag y líneas sensibles.
- M5: añadida precaución para no identificar CAN/coaxial/fibra óptica solo por apariencia y confirmar con documentación del fabricante antes de intervenir.
- Respaldos por blob registrados en auditoría. Diff limitado a un párrafo de M3 y un elemento de lista de M5. Code Review y HTMLParser PASS; Beta física pendiente.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-INSTALL-001
- Se cotejaron instrucciones de desmontaje de Parte III con M5 y ensamble/tendido del arnés con M4.
- M5: sustituido consejo de aerosol genérico para clips rígidos por instrucción de no forzar y confirmar compatibilidad OEM del método/producto.
- Sin cambios en diagramas, imágenes, colores, calibres o pinouts. Code Review y HTMLParser PASS; Beta práctica pendiente.


## 2026-12-06 — MAN-ELECTRICAL-CONTENT-102-LOTE31 / coherencia de relés M7
- Auditoría complementaria detectó que M7 §7.1 aún publicaba un esquema genérico de puente 30–85/activación por señal negativa en 86 y una variante Mitsubishi L200 2025 no validada, en contradicción con el criterio de §7.5 y la exclusión OEM documentada.
- M7 §7.1 sustituye las instrucciones de conexión por explicación funcional no operativa y remisión a §7.5. Se retiran las figuras de cableado no validadas asociadas a esa configuración; se conservan la descripción general de terminales y el bloque independiente de motocicletas.
- Respaldo exacto previo: blob `fe0d8b4822591b8debeb35f95d15a429a4d8b935`. Commits productivos: `a5c148f29a07292711a4c9a4cc9cfae78373017b` y `7151e761d6c3638423726c67a487f14c15828f8f`.
- Verificación estática: 32/32 etiquetas div, 63/63 párrafos y 6/6 encabezados h2; no quedan menciones L200, puentes genéricos ni referencias a las tres figuras retiradas; todas las anclas internas verificadas tienen destino.
- M4 §4.2–4.3 ya cubre empalmes y terminales por calibre/especificación. No se generalizan calibre 16/color café ni calibre 22 de la fuente.
- No se ejecutó prueba OEM, conexión física, vehículo ni Beta visual desplegada. Estas validaciones siguen pendientes.


## 2026-12-06 — MAN-SRC-007A / precisión de seguridad M7
- M7 §7.1: se sustituyó «El más seguro en carretera» por una descripción precisa: el bloqueo de arranque impide un nuevo arranque después de apagar el motor y no detiene el vehículo en marcha.
- M7 §7.3: se sustituyó «Puntee el cable sospechoso» por medición en punto de prueba autorizado mediante método no invasivo, sin perforar aislamiento ni dañar el conductor.
- Respaldo M7: blob `8ac8fe0ca9f78870658c39dcb9a04c676f84359b`; commit productivo `cf2a767fac2106e3f84c4ecfc9d7cf5e65b9d567`.
- Se mantienen sin cambios los valores ON/START y demás procedimientos pendientes de validación OEM. No se realizaron pruebas eléctricas ni Beta física.


## 2026-12-06 — conservación de contenido y depuración editorial M7
- Se añadió a NORMAS_DESARROLLO.md la regla de conservación: no eliminar contenido ni imágenes originales salvo duplicado u obsoleto demostrado y registrado.
- Se separó la trazabilidad interna de la presentación pública: M7 no debe mencionar documentos Word/PDF, nombres de archivos ni identificadores de párrafos o imágenes.
- Se depuró M7 para retirar notas editoriales internas.
- Se identificó image17.png como fotografía física de la fusilera del Ford Territory 2025. Su archivo binario original aún no está incorporado en assets/images; la integración permanece pendiente y no se presenta como completada.
- Continúa abierta la migración visual de M7.


## 2026-12-06 — corrección visual parcial Ford Territory 2025
- Se ajustó el recorte de presentación de la tabla RY02 para ocultar el margen negro sin modificar ni eliminar el recurso original.
- Se inspeccionó la fotografía física de la fusilera: está legible y no presenta el defecto. Su archivo binario aún no se ha incorporado a los assets publicados; la integración permanece pendiente.


## 2026-12-06 — migración textual M7
- Se ampliaron las consideraciones sobre relé frente a fusible y la bobina de ignición.
- Se incorporaron las variantes Push Start de señal única, doble y positiva, incluyendo el ejemplo ZNA Rich 6/Rich 7.
- Se precisaron los ejemplos de salida GPS para GV310LAU y GV58LAU.
- Se corrigió el criterio de conservación de figuras con marcas de agua: permanecen en el inventario y no se excluyen por esa sola condición.


## 2026-12-06 — migración textual BCM y bloqueo de arranque
- Se amplió la explicación sobre señales de ignición gestionadas por BCM y se restituyeron las configuraciones descritas para START y alimentación positiva del switch, con condiciones de aplicación al diagrama exacto.


## 2026-12-06 — migración textual de procedimientos de motocicletas
- Se amplió el procedimiento de identificación del Kill Switch y su cableado hacia CDI/ECU.
- Se amplió la explicación de señal de ahogador/CDI y el uso de relé de interfaz, con condiciones de comprobación segura.
- Se reforzaron los criterios de acceso y selección de circuito en motocicletas.


## 2026-12-06 — norma de fidelidad visual de imágenes fuente
- Se amplió `documentos/gestion/Normas_repositorio.md` con criterios obligatorios para conservar dimensiones de referencia, proporciones, orientación, alineación, orden y ubicación contextual de las imágenes originales.
- Se prohíbe agrupar figuras independientes en galerías/carruseles/filas horizontales cuando la fuente las presenta separadas; se exige presentación responsive sin desplazamiento horizontal ni recortes arbitrarios.
- Se registra la tarea MAN-M7-IMG-LAYOUT-002 para auditar y corregir la disposición visual de las imágenes ya migradas. La incorporación de la norma no implica que la revisión visual esté completada.


## 2026-12-06 — continuidad de migración M7: L200 y bomba de combustible
- `modulos/modulo7.html`: se restableció el orden de las dos figuras del caso Mitsubishi L200 GL 2025 para que coincida con la secuencia original (diagrama y luego fotografía). Commit 9017762629b967b446b6b2fbd0515fbd2fe8e857.
- `modulos/modulo7.html`: se ajustó el intervalo orientativo de apagado por corte de bomba de 30 segundos–4 minutos a 30 segundos–3 minutos, conforme al rango documentado. Commit 4860b9bd4ff00c0a2879ed1758abaaabb4299eaa.
- Cambios puntuales; no se eliminaron textos ni recursos gráficos. Inspección visual responsive y migración de las figuras restantes siguen pendientes.


## 2026-12-06 — migración adicional M7: alimentación temporizada de bomba
- Se conservaron diferenciados los dos intervalos originales: 30 s–3 min en la descripción del corte mediante relé y 30 s–4 min en las consideraciones generales.
- Se añadió el paso de espera de 2–3 min para permitir el reposo de módulos, volver a medir y confirmar la reactivación tras desbloquear el vehículo.
- M7 commits 34c629e73c75561661fac1fb78c03593b14808d3 y fc5790ee919747ebd1d3c559790f0b9edf1bc3e0. Revisión estática focalizada: etiquetas div/p/figure/ol/ul/li/h2–h5 balanceadas; sin contenedor de lista vacío. Revisión visual en navegador pendiente.


## 2026-12-06 — migración adicional M7: comportamientos de alimentación de bomba
- Se detalló el ciclo de la bomba tradicional: activación breve al seleccionar IGN, desactivación automática y condición de no reactivación hasta volver a arrancar.
- Se precisó el comportamiento tipo ignición: caída leve durante el arranque sin interrupción/parpadeo y ausencia de voltaje al seleccionar IGN sin arrancar.
- Se recuperó el paso de simulación de cierre del pestillo para permitir el reposo de módulos con puerta abierta, incluyendo precaución de no forzarlo y restablecerlo antes de cerrar.
- M7 commit bea0178c6391ea071c2e14595aeaa4cdce5647dd. Estructura HTML balanceada; revisión visual en navegador pendiente.


## 2026-12-06 — migración adicional M7: ejemplos BCM e ignición
- Se incorporaron las referencias de Toyota Tacoma y Buick Envision como ejemplos de intervención BCM, y Ford Territory híbrido como ejemplo de intervención en el terminal negativo de la bobina del relé de ignición.
- Se añadió aclaración de que son casos particulares y no asignaciones universales; se exige confirmar año, versión, motorización y diagrama.
- M7 commit 1deb23a7c035fe126ab6c733a18c847c4c85ec2f. Las figuras originales de BCM continúan pendientes de incorporación binaria.


## 2026-12-06 — MAN-M7-IMG-SOURCE-001 / ejemplos BCM e ignición
- Archivo: `modulos/modulo7.html`.
- Se incorporaron referencias nominales de Toyota Tacoma y Buick Envision para los casos BCM, y Ford Territory híbrido para el caso del terminal negativo de la bobina del relé de ignición.
- Se condicionan a la identificación exacta de marca, modelo, año, variante y diagrama; no se presentan como conexiones universales.
- Commit productivo: `1deb23a7c035fe126ab6c733a18c847c4c85ec2f`.
- Pendiente: integrar las figuras originales asociadas y revisar su presentación conforme a MAN-M7-IMG-LAYOUT-002. No se declara Beta visual ni validación OEM.


## 2026-12-06 — MAN-M7-IMG-LAYOUT-002 / presentación completa de RY02
- Archivo: `modulos/modulo7.html`.
- Se retiró el escalado al 132%, el desplazamiento negativo y el recorte `overflow:hidden` de la figura RY02 Ford Territory 2025.
- La figura vuelve a mostrar el recurso completo, dentro de un contenedor independiente y con proporción natural.
- Respaldo previo: blob `e93a153508d801d67eafd0d5a0418a404bf59aef`. Inspección visual real móvil/escritorio pendiente.
- La fotografía física de la fusilera continúa pendiente de integración binaria; no se añadió una referencia inexistente.


## 2026-12-06 — MAN-MIGRACION-INTEGRAL-PDF-DOCX-001
- Se formaliza la prioridad de completar primero la migración de todas las fuentes PDF/DOCX del repositorio y verificar integridad; la auditoría/editoría comparativa de contenido, imágenes y aspecto visual se ejecutará después.
- Se inventariaron 14 archivos fuente en `documentos/fuentes/` y se registraron sus SHA Git y tamaños en `Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md`.
- Se amplió el alcance para incluir PDF consolidado, PDF históricos, GPS Tracker ST y Dashcam JC371, además de las siete partes DOCX.
- No se declara terminada ninguna migración global ni se descartan fuentes históricas sin cotejo.


## 2026-12-06 — M7: integrar fotografía física Ford Territory
- Se actualizó `scripts/integrar_medios_bomba_ignicion_m7.py` para validar y convertir el medio original image17 de Parte V y agregarlo de forma idempotente después de la figura F29.
- Se incorporó la figura en `modulos/modulo7.html` junto al contexto que la anuncia, con alt y pie descriptivo.
- Respaldo previo del integrador: blob `57a140ad19ad761e1f7e8e960f9c62906eba0012`. Publicación binaria y commit automático pendientes de confirmar por el workflow.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de publicación de image17
- El workflow generó el WebP de la fotografía física Ford Territory, pero la lista explícita de `git add` omitía ese nombre; el recurso no quedó en el commit automático.
- Se corrigió `.github/workflows/extraccion-fuentes.yml` para incluir el archivo nuevo en la publicación M7. Confirmación final pendiente de la siguiente ejecución.


## 2026-12-06 — extracción selectiva de imágenes Parte V
- Se añadió al workflow la publicación de los medios originales de Parte V en el artefacto `parte-v-m7-media-selective`, separado del artefacto completo para evitar transferencias voluminosas innecesarias.
- Los binarios se copian sin transformación; la inspección y migración contextual quedan pendientes.


## 2026-12-06 — corrección de concurrencia al publicar M12
- Se identificó que `scripts/integrar_dashcam_jc371.py` hacía push directo y fallaba si la rama avanzaba durante el workflow.
- Se añadió sincronización pull --rebase y hasta tres intentos acotados de publicación. Respaldo previo del integrador: `1c1da3d559de30c356b7c03c417547aca9ce50ce`.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — M7: lote de figuras originales Parte V
- Se preparó la incorporación de 26 medios originales adicionales (image1–13 e image18–30) en M7, con hash SHA-256 verificado y copia binaria sin transformación.
- Se añadieron figuras contextuales para Push Start, bomba, ignición, Ford Territory híbrido, BCM, bloqueo de arranque y motocicletas.
- Se preservan repeticiones de image4/image13/image24, la imagen compuesta original image13 y los cuatro QR con sus enlaces decodificados.
- Publicación binaria y validación de rutas pendientes del workflow.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cierre de medios Parte V en M7
- Se publicaron 26 imágenes originales adicionales de Parte V en M7 y se verificó la cobertura de 31/31 medios fuente.
- Verificación estática: 48 referencias de imagen, 44 nombres únicos, cero referencias requeridas ausentes; repeticiones de origen y QR conservados.
- HTML5 conformance SUCCESS; extracción de fuentes SUCCESS. La paridad textual y auditoría visual global siguen abiertas.


## 2026-12-06 — corrección de extracción integral PDF/Word
- Se corrigieron los recorridos de extracción para incluir subcarpetas, incluidos los PDF históricos.
- Se corrigió el comparador para retirar marcadores `[PARRAFO N]` y analizar todos los archivos TXT PDF/DOCX, no solo bloques de Partes I y VII.
- Workflow de verificación pendiente; el reporte anterior no se considera evidencia de integridad.


## 2026-12-06 — armonización de recomendación sobre batería
- Se corrigieron M3 y M5 para alinearlos con M4 y `Normas_repositorio.md`: no recomendar desconexión general de batería durante la instalación ni como alternativa para identificar líneas.
- La excepción queda limitada a procedimientos OEM específicos que exijan aislar un circuito. Se mantienen las precauciones SRS/airbag, CAN/LIN y el caso Honda sin conducir el vehículo.
- Respaldos M3/M5: `31a1530b2c68670fc5b420b7687b8fa7fd1432db` / `d8e01bf6fb5d5a3eb582b9a4c6216fb832903d71`.


## 2026-12-06 — cierre de cobertura textual M2 Parte I
- Se verificó que M2 ya contiene los dos puntos de Parte I documentados en MAN-CONTENT-PARITY-PART-II-002 y -003: criterio de obsolescencia por red 2G y cotejo del arnés con la infografía GV300 exacta antes de energizar.
- Se cerraron ambas auditorías sin cambios productivos adicionales.


## 2026-12-06 — M12 estructura fuente y revisión PDF Dashcam
- Se preparó la restitución de encabezados fuente 01–06 y subsecciones 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento en M12.
- Se identificó un medio PDF único en página 15 (`p015_img002_xref146.png`, 7,885 bytes) que aún debe inspeccionarse. El bloque genérico `Consideraciones finales` del integrador no es una extracción comprobada del PDF.
- Se añadió al workflow un artefacto selectivo de medios PDF únicos de GPS Tracker ST y Dashcam para evitar descargar el paquete completo.


## 2026-12-06 — extracción de medios y corrección de artefacto selectivo
- La extracción recursiva y el inventario de medios completaron: 752 filas, 330 medios PDF únicos, 261 medios DOCX auditados, 156 duplicados reutilizados y cero errores.
- El artefacto selectivo de imágenes PDF ST/Dashcam falló por un delimitador TSV incorrecto; workflow corregido con `delimiter=chr(9)`.
- M8 recibió detalles textuales de PDF pp.110–115; M9 ya cubría reactivación de p.109. Verificación de publicación pendiente.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — revisión de medios PDF de dispositivos
- Se corrigió el inventario: 43 medios PDF únicos (38 Dashcam, 5 ST-907), no 14.
- M11 integra la fotografía interna del ST-907 desde un medio PDF incrustado independiente, con hash verificado; no se usan capturas de página completa.
- Se clasifican como no técnicos el logotipo y la imagen negra sin información; el formulario manuscrito se considera representado por el formulario de trabajo sin datos manuscritos.
- Los 38 medios únicos Dashcam siguen pendientes de comparación contra DOCX/M12.
- Se corrigió el integrador M12 para conservar los encabezados fuente en cada generación; publicación pendiente.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cierre de migración de fuentes de dispositivo
- Run de extracción `47674695819`: SUCCESS; publicó artefactos selectivos PDF/DOCX y trazabilidad. Integración M11 y M12 SUCCESS.
- M11 integra fotografía interna ST-907 desde PDF p.1 image1 con hash verificado; diagrama de arnés, tabla de pines, registro R2 y prueba de ubicación están presentes.
- M12: 28 imágenes técnicas únicas del PDF representadas; 29 referencias HTML. Dos logos y ocho elementos negros/transparentes se excluyen como decorativos/sin información. El texto de Consideraciones finales PDF p.15 está integrado.
- Commits de integración: M11 `0472e663a16711a89f550e21023afbfdd470a45d`; M12 `e492fe9ab3497bdeefd7510997113395890f898f`. Pages deploy run `47674857613` SUCCESS.


## 2026-12-06 — apertura cotejo de medios PDF M4/M7
- Se añadió artefacto selectivo `main-pdf-m4-m7-media` para recursos PDF únicos de páginas 41–42, 67–68 y 72–73.
- Objetivo: cotejar medios no duplicados en DOCX, conservar contexto Ford Territory 2025/Yamaha WR155 y completar M4/M7 sin universalizar diagramas o métodos de corte.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cotejo de medios PDF M4/M7
- Se revisaron 14 medios de páginas 41–42 y 67–73. Se identificaron dos posibles omisiones (diagrama de ubicaciones p.41 y fotografía de ruta p.42); los demás recursos útiles coinciden con assets actuales o son iconos duplicados.
- Cuatro imágenes aparecen negras al extraerlas. Se añadieron renders de página completa al workflow para verificar el PDF original antes de descartarlas.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — M8 diagnóstico externo PDF p.115
- Se completó la brecha textual de diagnóstico externo: batería descargada, terminales defectuosas, batería dañada, compresión y sincronización.
- La medición inicial de batería se describe en reposo sin recomendar desconexión. Revisión automatizada pendiente del commit de integración.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — migración PDF M4/M7 páginas 41–73
- modulos/modulo4.html: añadido el bloque de extensión del arnés, puntos de localización y dos figuras originales PDF.
- modulos/modulo7.html: añadidos contextos Yamaha WR155 e Italika DM150; QR recuperado y enlazado.
- Assets: m4_puntos_conexion_arnes.jpg, m4_ruta_cableado_puerta_estribo.jpg, m7_yamaha_wr155_video_qr.png. SHA-256 QR: ca644a5e30dbea1508bb4d292ba5ab089e89266ad2318d4ed554086b46edc5ce.
- Script de integración reproducible: scripts/integrar_medios_pdf_m4_m7.py.


## 2026-12-06 — corrección QR y siguiente lote histórico
- Se detectó que el primer recorte QR Yamaha tomó la fotografía en lugar del código; integrador corregido para recortar la región del QR desde el render completo de PDF p.72.
- Se añadió al workflow la publicación selectiva de 37 medios PDF únicos de los dos PDF históricos.
- QA base run 47680583399: navegación PASS; axe-core FAIL (4 violaciones); responsive FAIL (24 incidencias). Pendiente repetir tras la corrección.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección del integrador QR
- Run 47681791751: la extracción y los integradores previos completaron; el nuevo script falló al imprimir dimensiones del QR por una referencia residual a pix.width/pix.height. Corregido a qr.width/qr.height.
- El artefacto histórico quedó omitido por el fallo; se repetirá con el siguiente run.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — corrección del QR Yamaha WR155
- Se corrigió el recorte del QR de p.72; la primera ejecución había seleccionado la fotografía por un rectángulo de XObject incorrecto.
- El asset actual se obtiene del render completo de la página PDF y se conserva escaneable. SHA-256: 04bddb72e6c61806dd1e1aa7257e63a15b98662a2bc1cf116d8ab3cc7e079d84.


## 2026-12-06 — rótulo PDF Ford Territory
- M7: se añadió a la figura F29 la procedencia del manual de usuario del vehículo Ford Territory 2025.
- Se registró para auditoría la diferencia de orden de figuras PDF/Word (PDF F29→RY02; Word/M7 RY02→F29).


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — comparación cruzada de medios históricos
- Workflow ampliado para publicar 221 medios DOCX verificados, 10 medios no estándar (8 WDP y 2 WMF/EMF) y todas las imágenes referenciadas por los módulos M1–M12.
- Próximo cotejo: comparar esos recursos con los 37 medios PDF históricos para clasificar duplicados, omisiones y recursos obsoletos.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — inspección de medios PDF M4/M7
- Run extracción `47678069602` SUCCESS; artefacto selectivo de 14 medios inspeccionado.
- Se confirmaron equivalentes actuales en M4 para p.41/p.42 y en M7 para advertencia, Ford Territory, Yamaha WR155 e Italika DM150. QR Yamaha recuperado del render, decodificado y coincidente con el enlace M7.
- Pendiente: resolver posible figura exclusiva p.73 img003, contrastar cuatro recursos oscuros contra páginas completas y documentar discrepancia de orden Ford PDF/Word para la fase auditor/editor.
- Pages build/deploy run `47683786933` SUCCESS.


## 2026-12-06 — primera inspección visual de PDF históricos
- Artefacto corregido `historical-pdf-media` del run `47682674969`: 37 imágenes únicas + índice, sin colisión de nombres. Hoja de contacto revisada.
- Mapeo preliminar de figuras a M2–M7 documentado en `Auditoria_MAN-HISTORICAL-PDF-MIGRATION-001.md`.
- Sigue pendiente el cotejo exacto contra 221 medios Word y assets M1–M12, además de 8 WDP y 2 WMF/EMF. No declarar migración visual histórica cerrada.


## 2026-12-06 — preparación de comparación cruzada histórica
- Se confirmó que el workflow actual incluye publicación de 221 medios DOCX verificados, 10 medios no estándar y assets actuales M1–M12. El run anterior no ejecutó esos pasos; se añadió un marcador documental no funcional al workflow para disparar la extracción actualizada.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — hallazgo adicional PDF M7 p.73
- Se identificó una figura de relé p.73 img003 con leyenda «No es necesario cortar ningún cable» cuya equivalencia exacta no está demostrada por los diagramas M7 actuales.
- Se registró como posible omisión y se preparó su integración en M7 con validación SHA-256 y contexto específico.


## 2026-12-06 — corrección de extracción de assets con espacios
- Workflow `.github/workflows/extraccion-fuentes.yml`: decodificar URL-encoding del atributo `src` antes de resolver el nombre del asset local. Corrige el fallo `imagen%20st907_referencia_arnes2.png` sin alterar el recurso.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — hallazgos de medios PDF históricos y p.73
- Comparación SHA-256: 36/37 medios PDF históricos coinciden exactamente con assets web actuales; el único no coincidente es la foto del interruptor de encendido histórico II p.25 img001, que se integrará en M7 como referencia contextual.
- Se decidió migrar también el diagrama de relé PDF consolidado p.73 img003 por sus leyendas adicionales; no sustituye los diagramas existentes.
- Pendiente revisar 10 medios DOCX no estándar WDP/WMF/EMF y validar Beta visual.


## 2026-12-06 — implementación de dos figuras PDF exclusivas en M7
- scripts/integrar_medios_pdf_m4_m7.py: añade validación por bytes/SHA para la fotografía histórica del interruptor (p.25) y el diagrama de relé «No es necesario cortar ningún cable» (p.73).
- El integrador agrega las figuras de forma idempotente, en los apartados de identificación 12V+/ACC/IGN/START y señal Shock, respectivamente.
- modulos/modulo7.html y assets/images se actualizarán automáticamente al ejecutar el integrador.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de staging de figuras PDF M7
- Workflow: añadir validación de existencia/referencia de los dos PNG generados y agregarlos explícitamente a `git add` antes del commit de integración.
- Corrige fallo de publicación por archivos no rastreados; no altera el contenido de las figuras.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — evitar rebase sobre extracción temporal
- Workflow de extracción: eliminar `git pull --rebase` en el paso de integración, ya que el directorio `extraccion/` contiene archivos generados no rastreados y bloquea el rebase.
- El grupo de concurrencia serializa los runs; el push directo fast-forward evita sobrescrituras y fallará de forma segura si HEAD remoto cambió.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — retirar rebase en pasos de integración
- Se eliminaron ambas llamadas `git pull --rebase` de los pasos automáticos de integración; se mantiene push directo fast-forward bajo concurrencia serializada.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integración de figuras PDF adicionales en M7
- modulos/modulo7.html: añadidas fotografía del conector del interruptor de encendido (histórico II p.25) y figura de relé «No es necesario cortar ningún cable» (PDF consolidado p.73).
- assets/images: m7_interruptor_ignicion_conectores.png y m7_moto_rele_sin_corte.png; ambos recursos se validan por tamaño y SHA-256 desde el integrador.
- scripts/integrar_medios_pdf_m4_m7.py: copia e inserción idempotente de ambos recursos.


## 2026-12-06 — cierre de medios PDF y revisión de formatos Word no estándar
- M4/M7: integración de fotografía del interruptor histórico II p.25 y diagrama de relé PDF p.73 completada; hashes validados. Pages deploy SUCCESS.
- PDF históricos: 36/37 medios ya coincidían exactamente con assets web; el recurso único p.25 fue integrado. Los cuatro XObjects oscuros no aparecen en páginas completas.
- DOCX no estándar: 10 medios inspeccionados; nueve resueltos como duplicados/elementos de marca/formulario llenado; un WDP de relé gris en Parte II requiere confirmar relación OOXML.


## 2026-12-06 — auditoría de referencias OOXML para medios no estándar
- Se añade verificación por relaciones OOXML de los 10 medios WDP/WMF/EMF; se publicará artefacto pequeño con el estado real de cada archivo, incluyendo referencias en headers/footers.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de extracción OOXML no estándar
- La auditoría de relaciones detectó 11 medios WDP/WMF/EMF referenciados, pero el ZIP de inspección contenía solo 10.
- Se actualiza el workflow para copiar directamente desde los paquetes DOCX cada medio no estándar, registrar relaciones y hashes y evitar conteos fijos derivados de un inventario incompleto.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cotejo cruzado de medios PDF históricos y DOCX
- Se documenta `Auditoria_MAN-HISTORICAL-PDF-CROSSCHECK-002.md`: los 37 medios históricos se cotejaron contra 166 assets actuales; 36 coincidencias SHA-256 y el recurso restante ya estaba integrado en M7.
- Se corrigió la lectura de estado: el lote histórico tiene cobertura gráfica completa, sin duplicados pendientes.
- Extracción DOCX no estándar confirmada en 11/11 recursos y 11/11 relaciones REFERENCED; se identificó que Parte II hdphoto2 es duplicado binario exacto de Parte I hdphoto1.
- Se mantienen pendientes cuatro relaciones con imágenes de relés/prueba eléctrica para recuperar contexto OOXML antes de decidir integración. No se declaran cerradas por mera equivalencia temática.


## 2026-12-06 — trazabilidad contextual de medios OOXML
- El workflow de extracción ahora captura el índice de párrafo y texto adyacente para cada relación WDP/WMF/EMF, además de rId, parte XML, cantidad de usos y estado.
- El TSV ampliado permitirá resolver la ubicación real de las imágenes pendientes sin asumir equivalencias por tema.


## 2026-12-06 — publicación segura del integrador Dashcam
- `scripts/integrar_dashcam_jc371.py`: se elimina `git pull --rebase` interno, que había causado conflicto con CHANGESLOG.md durante el run 47695257183.
- Se mantiene push fast-forward directo; ante avance concurrente, el integrador detiene el paso de forma segura y permite repetir el workflow desde el HEAD actual.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — instrumentar integración contextual WDP en M7
- Se crea `scripts/integrar_medios_wdp_m7.py` para integrar tres imágenes únicas de relés y comprobación eléctrica desde los DOCX, validando SHA-256 de los originales y convirtiendo con ImageMagick.
- El workflow instala la dependencia, compila el script y ejecuta el paso al finalizar las integraciones M4/M7.


## 2026-12-06 — corregir trigger YAML del integrador WDP
- Se corrige una secuencia `\\n` literal que impedía interpretar el workflow; se añade el script WDP a la validación `py_compile`.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — reforzar verificación del integrador WDP
- El integrador WDP ahora registra por separado referencias HTML y assets faltantes; evita considerar completa la integración si existe una referencia sin archivo o un archivo sin referencia.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — diagnóstico de staging de medios WDP
- El integrador WDP añade staging forzado y reportes de referencias HTML, tamaño de assets, estado Git y diff staged; no permite terminar en éxito si los medios siguen ausentes y no hay cambios registrados.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.


## 2026-12-06 — integración WDP de relés y prueba eléctrica
- M7 recibe tres figuras exclusivas recuperadas de los DOCX: relé de carcasa sellada, probador de línea con brillo alto y dos relés ProLink con marcados.
- Integración reproducible con validación SHA-256 de los WDP fuente; commit `132b79470bdb1d3b5b3c5785f6e8a31a8eee472a`.
- Workflow `47697403455` SUCCESS; referencias y assets confirmados en el HEAD remoto.


## 2026-12-06 — completar término de glosario de Parte I
- M10 incorpora «19. Datos de instalación», omitido en la versión web y diferenciado de «Datos de Orden de Trabajo».
- Se documenta el triage dirigido de candidatos de Parte I y se dejan pendientes las discrepancias de identificación GV50Lau/GV58LAU y la descripción del probador digital LED.


## 2026-12-06 — instrumentar integración de calibres y empalmes de Parte III
- Se incorpora `scripts/integrar_medios_parte_iii_m4.py` al workflow para verificar SHA-256, migrar dos imágenes originales y registrar el contenido de calibres en M4.


## 2026-12-06 — corrección preventiva de YAML para integrador M4
- Se corrige el salto de línea de la ruta `scripts/integrar_medios_parte_iii_m4.py` en el trigger para mantener YAML válido.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.


## 2026-12-06 — corregir publicación del integrador de cables
- Se corrige el import `os` faltante en `integrar_medios_parte_iii_m4.py` y se asegura que el commit final añada una actualización nueva al checkpoint y registros de Beta.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.

## 2026-12-06 — migrar calibres de cable y empalmes escalonados
- M4 incorpora los calibres y advertencias documentados en Parte III, además de dos imágenes originales con hashes verificados.


## 2026-12-06 — cierre de lote de medios DOCX no estándar y contenido M4/M7/M12
- Extracción OOXML corregida y verificada: 11/11 recursos no estándar, con contexto de párrafo y relación.
- M7 recibe tres imágenes WDP seleccionadas por contexto; se documentan las exclusiones por duplicidad, equivalencia o datos manuscritos.
- M4 recibe contenido y figuras de calibres/empalmes de Parte III; M12 recibe el módulo de Dashcam JC371.
- La validación final de Pages y Beta queda pendiente de los commits más recientes; la paridad textual de las 14 fuentes continúa abierta.


## 2026-12-06 — migrar criterios de viabilidad del bloqueo remoto a M4
- Se añade una sección que distingue la instalación de ubicación GPS de la función de bloqueo, con criterios de exclusión para vehículos eléctricos, arquitecturas avanzadas y modelos sin método validado.
- Se evita recomendar conexiones directas a batería como regla general.


## 2026-12-06 — triage de periféricos de Parte VII
- Se verificó cobertura equivalente de micrófono, parlante, buzzer y sensor de temperatura en M2, y de criterios generales de instalación en M4.
- La recomendación fuente de empalme tipo «cola de rata» queda pendiente de validación por discrepancia con el estándar mecánico automotriz vigente del manual.


## 2026-12-06 — robustecer prueba de teclado para paneles largos
- La prueba PageDown deja de asumir que un panel M4 cabe en ocho páginas; recorre hasta 24 y verifica el avance del scroll sin modificar el comportamiento de la interfaz.


## 2026-12-06 — correcciones de accesibilidad semántica M7/M12
- Se reubican figuras dentro de sus elementos de lista en M7 para cumplir estructura HTML válida.
- Se corrige la jerarquía de encabezados de M12, evitando saltos de h1 a h3.


## 2026-12-06 — completar preparación y aislamiento del micrófono en M2
- M2 §2.3.3 incorpora la preparación previa del micrófono unido al arnés y el aislamiento individual de las uniones.
- Se preservan las técnicas mencionadas en la fuente como referencias condicionadas; no se convierten en métodos universales ni sustituyen el estándar mecánico automotriz vigente de M4.
- Cambio limitado a un párrafo; sin modificaciones de imágenes, estructura externa, CSS o JavaScript.


## 2026-12-06 — completar ubicación y fijación del parlante en M2
- M2 §2.3.4 especifica el bastidor o soporte metálico fijo del tablero como estructura de fijación cuando el diseño del vehículo lo permita.
- Se conserva la propagación del sonido y se excluyen paneles plásticos móviles/desmontables.
- Cambio limitado a un párrafo; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar ejemplo funcional del buzzer en M2
- M2 §2.3.5 incorpora alerta audible por superar una velocidad máxima previamente configurada, condicionada a disponibilidad y habilitación del equipo/servicio.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar finalidad del sensor de temperatura en M2
- M2 §2.3.6 especifica registro en tiempo real y supervisión de variaciones de temperatura que puedan afectar la conservación de la carga.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar verificación y aislamiento de conexiones del parlante
- M2 §2.3.4 exige comprobar la correspondencia conductor-pin con el diagrama exacto y aislar cada unión para evitar contactos entre circuitos/falsos contactos.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar alcance del sensor de nivel de combustible en M2
- M2 §2.3.6 precisa compatibilidad documentada para GV300W/GV310LAU, condicionada a revisión exacta, uso poco frecuente y variabilidad de instalación/calibración.
- No se añaden pinouts ni parámetros genéricos.


## 2026-12-06 — preparación previa del arnés del parlante
- M2 §2.3.4 incorpora la preparación previa de los conductores de señal para trabajos fuera del taller, condicionada al método de unión aprobado.
- No se universaliza la soldadura; se mantienen pinouts y contenido existente.


## 2026-12-06 — completar el primer paso de recepción del vehículo en M3
- M3 §3.1.3 incorpora saludo cordial y presentación profesional antes de la inspección y el registro.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar precaución de desmontaje en M5
- M5 prohíbe explícitamente el uso de cinceles y herramientas de impacto al desmontar paneles o clips, además de evitar el uso excesivo del desarmador como palanca.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar distribución y sujeción del arnés en M4
- M4 especifica el uso de fajillas o sujetadores adecuados y completa la condición de que la unidad GPS, alimentación, conexiones, relé y botón de pánico no queden visibles ni fácilmente accesibles.
- Cambio textual acotado a una viñeta y un párrafo; sin modificaciones de imágenes, estilos ni scripts.


## 2026-12-06 — completar planificación de funciones del arnés en M4
- M4 explicita la selección previa del modelo GPS, las funciones de bloqueo/apertura y los accesorios requeridos antes de integrar físicamente el arnés.
- Cambio limitado a un párrafo; sin cambios de imágenes, estilos o scripts.


## 2026-12-06 — completar identificación del conductor del relé en M7
- M7 incorpora el marcado de un único conductor, preferentemente pin 30, después de retirar parcialmente el aislante para distinguir líneas switch/arranque en la configuración específica documentada.
- Cambio limitado a una frase; sin cambios de diagramas, imágenes, estilos o scripts.


## 2026-12-06 — acceso al conector Push Start en M7
- Se añadió advertencia de que acceder al conector puede requerir desmontar paneles interiores y referencia a las técnicas de M5.
- Cambio de una oración; sin cambios de imágenes, estilos, scripts ni configuraciones eléctricas.


## 2026-12-06 — conservar hebras al remachar terminales en M4
- Se añadió que no deben cortarse hebras para forzar dos conductores en un terminal y que debe utilizarse uno dimensionado para cantidad/calibre.
- Cambio de una oración; sin cambios de imágenes, estilos o scripts.


## 2026-12-06 — señal CDI AC/pulsante en M7
- Se añadió advertencia de que algunas señales CDI–bobina de alta son AC pulsantes y varían con RPM; no deben tratarse como DC constante ni conectarse con interfaces genéricas sin validar compatibilidad.
- Cambio de un párrafo; sin modificaciones de diagramas, estilos o scripts.


## 2026-12-06 — checklist de reinstalación de paneles en M6
- Se añadió una lista para reinstalar paneles y fijaciones, proteger el arnés, reconectar periféricos y revisar daños visibles.
- La limpieza remite a 6.4; no se renumeraron acordeones.


## 2026-12-06 — diagnóstico de zumbido/vibración del relé en M7
- Se añadió en §7.1 la explicación del ciclo repetitivo cuando la bobina depende del circuito que el relé conmuta, junto con pasos de revisión y criterios de verificación.
- La corrección de conexiones quedó condicionada al diagrama del vehículo y a la configuración real; no se estableció inversión universal de terminales.
- Archivo: `modulos/modulo7.html`; comparación contra respaldo PASS; sin cambios en diagramas, imágenes, estilos o scripts.


## 2026-12-06 — diagnóstico de no arranque y fusibles en M7
- Se añadió un procedimiento para revisar el circuito intervenido, identificar fusibles y comprobarlos con instrumento adecuado.
- Se incorporaron criterios de interpretación de tensión, reemplazo por mismo tipo/amperaje y suspensión si el fusible vuelve a abrirse.
- Se mantienen las precauciones de no medir continuidad en circuito energizado, no puentear fusibles y no recomendar desconexión de batería.
- Archivo: `modulos/modulo7.html`; comparación contra respaldo PASS; M8 sin cambios.


## 2026-12-06 — prueba temporal de alimentación por ignición en M8
- Se añadió en §8.4.4 una prueba temporal y opcional para evaluar el comportamiento del GPS durante el estacionamiento.
- Se condicionó al modelo/firmware y autorización, con coordinación de Monitoreo, advertencia de funciones que pueden dejar de operar y restauración/verificación al finalizar.
- Archivo: `modulos/modulo8.html`; comparación contra respaldo PASS; sin cambios de cableado, pines, imágenes, estilos o scripts.


## 2026-12-06 — MAN-PARTE-VII-PARKING-AREA-CLEANUP-001
- Se abre una migración acotada desde Parte VII, párrafos 536–539, para explicitar la limpieza del área donde estuvo estacionado el vehículo y retirar restos de cable.
- Auditoría y plan creados; implementación pendiente en M4 §4.4.5. No se modifica ningún procedimiento eléctrico.


## 2026-12-06 — implementación MAN-PARTE-VII-PARKING-AREA-CLEANUP-001
- M4 §4.4.5 ahora incluye la revisión del área donde estuvo estacionado el vehículo y el retiro de recortes/restos de cable.
- Cambio aditivo de una línea, sin eliminaciones; backup exacto y Code Review focalizado PASS.
- Beta visual/operativa pendiente.


## 2026-12-06 — trazabilidad y apertura MAN-PARTE-VII-GPS-STARTUP-001
- Se registra el commit `03a4fd57398948f9e80a6e35375fdfddea5ebb83` de limpieza del área de estacionamiento en M4.
- Se abre la migración de la secuencia de puesta en marcha del GPS desde Parte VII, párrafos 264–279, hacia M4 §4.4.2. Auditoría y plan creados; implementación pendiente.


## 2026-12-06 — implementación MAN-PARTE-VII-GPS-STARTUP-001
- M4 §4.4.2 ahora documenta la secuencia de puesta en marcha después de conectar el arnés, con indicadores condicionados al modelo y servicio.
- Se excluye la secuencia de colores como regla universal y no se recomienda desconectar la batería.
- Diff aditivo de un párrafo; backup exacto y Code Review focalizado PASS.
- Beta visual pendiente.


## 2026-12-06 — trazabilidad y apertura MAN-PDF-BLOCK-ACTIVE-LOCK-001
- Se registra el commit `967e12dcde21b4acd4ab3d4726b74efcef181ae0` de puesta en marcha del GPS en M4; HTML5 conformance PASS y QA responsive en ejecución.
- Se abre la migración del contexto de bloqueo activo del PDF consolidado, bloque 627, hacia M8 §8.1.2. Auditoría y plan creados; implementación pendiente.


## 2026-12-06 — implementación MAN-PDF-BLOCK-ACTIVE-LOCK-001
- M8 §8.1.2 conserva el contexto de solicitudes de bloqueo vigentes de usuarios/terceros autorizados, con entidad financiera condicionada al contrato.
- Se mantiene la verificación con Monitoreo y no se añaden instrucciones para eludir el bloqueo o intervenir relés/fusibles.
- Cambio limitado a una celda; backup exacto y Code Review focalizado PASS.
- Beta de tabla móvil/escritorio pendiente.


## 2026-12-06 — apertura MAN-PARTE-VII-FUSE-FORMATS-001 y auditoría de medios
- Se abre la migración de los formatos físicos de fusibles desde Parte VII, imagen 23, hacia M7. La tabla de colores/amperajes de la imagen 22 queda excluida como regla universal.
- Se registra el cotejo inicial de 221 imágenes Word frente a 170 recursos actuales: 18 coincidencias exactas, 133 perceptuales preliminares y 88 candidatos pendientes de revisión contextual.
- El commit `6d99740d90377e58338dde17261284bbb8ca301b` implementa el contexto de bloqueo activo en M8; HTML5 conformance PASS y QA responsive en ejecución.


## 2026-12-06 — implementación MAN-PARTE-VII-FUSE-FORMATS-001
- M7 incorpora la lista de formatos físicos comunes de fusibles y la advertencia de verificar formato, amperaje y especificación OEM.
- Se excluye la tabla de colores/amperajes como regla universal.
- Cambio aditivo, backup exacto y Code Review focalizado PASS.
- Beta de lectura móvil/escritorio pendiente.


## 2026-12-06 — apertura MAN-PARTE-VII-FUSE-TEST-001
- Se abre la migración del procedimiento de inspección visual y comprobación de fusibles desde las imágenes 20–21 de Parte VII hacia M7.
- La implementación condicionará posición de llave, tierra de referencia y uso de instrumentos al procedimiento OEM; continuidad solo con circuito desenergizado.
- Se registra el commit `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220` de formatos físicos de fusibles (HTML5 PASS; QA responsive en ejecución).


## 2026-12-06 — implementación MAN-PARTE-VII-FUSE-TEST-001
- M7 incorpora la inspección visual y comprobación de fusibles con instrumentos adecuados según OEM.
- La continuidad solo se verifica con el circuito desenergizado; la sustitución exige el mismo formato y capacidad.
- No se permiten puentes, adaptaciones ni fusibles de mayor amperaje.
- Cambio aditivo, backup exacto y Code Review focalizado PASS; Beta pendiente.


## 2026-12-06 — precisión de seguridad MAN-PARTE-VII-FUSE-TEST-001
- M7 ahora indica apagar el vehículo antes de retirar/sustituir el fusible, revisar conexiones antes de reiniciar y suspender pruebas si el fusible vuelve a fundirse.
- Se conserva la instrucción de no desconectar la batería como paso general.

## 2026-12-06 — cierre técnico MAN-PARTE-VII-FUSE-TEST-001
- Commits `f1374f98d475370a39e2f7f198b66e2e134fc611` y `bfa45b632714221fcd2bbb4db4f44107542c41bf` incorporan comprobación de fusibles y verificaciones antes de reiniciar el vehículo.


## 2026-12-06 — cotejo de medios Parte VII (lote A1)
- Se revisaron y clasificaron 20 imágenes fuente; 3 contenidos se migraron en texto a M7, una tabla de colores se excluyó como universal y varios recursos quedaron sujetos a validación de modelo o privacidad.
- El siguiente lote del cotejo visual es Parte VI.


## 2026-12-06 — hallazgo pendiente GV50LAU
- Se detecta contenido fuente específico del GV50LAU (bloques 54–56) ausente de M2.
- No se migra todavía: requiere confirmar vigencia operativa, variante exacta y pinout OEM.


## 2026-12-06 — triage textual Parte VII, lote 1
- Se revisaron los primeros 60/231 candidatos; 59 tienen cobertura equivalente o migración previa y 1 queda retenido por privacidad (instrucción de ocultamiento del micrófono).
- El siguiente lote comprende los candidatos 61–120.


## 2026-12-06 — triage textual Parte VII, lote 2
- Se revisaron los candidatos 61–120; todos tienen cobertura equivalente o están integrados en M1–M9.
- Acumulado: 120/231 revisados, 119 cubiertos/migrados y 1 retenido por privacidad; 111 pendientes.


## 2026-12-06 — triage textual Parte VII, lote 3
- Se revisaron los candidatos 121–180; todos tienen cobertura equivalente en los módulos actuales.
- Acumulado: 180/231 revisados, 179 cubiertos/migrados y 1 retenido por privacidad; 51 pendientes.


## 2026-12-06 — cierre de triage textual Parte VII
- Se revisaron y clasificaron los 231 candidatos automáticos de Parte VII: 230 cubiertos/migrados o condicionados por modelo; 1 retenido por privacidad/aviso.
- No se migra la instrucción de ocultamiento del micrófono.


## 2026-12-06 — cierre de triage Parte I
- Se revisaron los 52 candidatos vigentes de Parte I; una omisión ya migrada a M10, 48 cubiertos/no técnicos y dos validaciones técnicas abiertas (GV50LAU y diodo LED de probador).
- Se corrige el conteo anterior de 53, que provenía de una extracción previa.


## 2026-12-06 — validación pendiente de probador digital LED
- Se abre revisión de la afirmación de Parte I sobre la función interna del diodo LED en probadores digitales. No se incorporará como característica universal sin identificar el modelo exacto y su ficha técnica.
- La discrepancia GV50Lau/GV50LAU se agrupa con la validación de modelo ya abierta.


## 2026-12-06 — MAN-PARTE-III-M6-DISASSEMBLY-001 (auditoría)
- Se identifican omisiones puntuales en M6: localización de fijaciones alrededor de manijas/portavasos y registro de orientación/posición/fotografías de piezas durante el desmontaje.
- Se registra la discrepancia sobre lubricante en aerosol para clips rígidos; se mantiene la precaución actual de no usar lubricantes genéricos.


## 2026-12-06 — MAN-PARTE-III-M6-DISASSEMBLY-001 (implementación)
- Archivo: `modulos/modulo6.html`, §§6.2 y 6.5.
- Se precisó la localización de fijaciones alrededor de manijas/portavasos y el registro de orientación/posición/fotografías para el reensamble.
- Comparación contra backup: dos reemplazos de texto; sin cambios estructurales, visuales ni funcionales.
- Code Review focalizado PASS; Beta visual pendiente.


## 2026-12-06 — MAN-PARTE-III-M3-TACHOMETER-001 (auditoría)
- Se detecta que M3 no menciona expresamente el tacómetro como posible ubicación del indicador de voltaje; se registra una ampliación puntual, manteniendo la confirmación con multímetro.


## 2026-12-06 — MAN-PARTE-III-M3-TACHOMETER-001 (implementación)
- M3 conserva la referencia al indicador de voltaje en el tacómetro cuando el vehículo dispone de esa función.
- Se mantiene la lectura como referencia y la confirmación con multímetro; no se usa el brillo del probador como medición.
- Una sustitución de frase; Code Review focalizado PASS; Beta visual pendiente.


## 2026-12-06 — cierre de triage textual Parte III
- Se revisaron los 91 candidatos del cotejo Word→HTML: 85 cubiertos/sin contenido independiente, cuatro migrados y dos retenidos por conflicto técnico.
- Queda pendiente el cotejo visual de 13 medios originales de Parte III.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (preparación)
- Se añade extracción selectiva de los medios originales de Parte III, con verificación de SHA-256 y contexto de párrafos, evitando descargar el artefacto completo de 255 MB.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (corrección de workflow)
- Se corrige el orden del paso selectivo: ahora se ejecuta después de crear `inventario_medios_fuentes.tsv`.
- El run previo falló por secuenciación; no se detectó corrupción de medios ni discrepancia del hash del DOCX.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (clasificación visual)
- Se inspeccionaron los 13 candidatos de Parte III sin coincidencia perceptual cercana: 11 figuras independientes para integrar y 2 equivalentes visuales ya representados (coaxial/fibra y guantes).
- Se preparó un script idempotente con validación SHA-256 para integrar las 11 imágenes originales en M2, M3 y M7.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (ejecución preparada)
- Se preparó un integrador idempotente que valida el DOCX y los 11 medios, añade figuras a M2/M3/M7 y actualiza registros.
- La ejecución se aislará mediante las etiquetas `[parity-only][part-iii-media-only]`.


## 2026-12-06 — corrección de sintaxis del workflow de medios Parte III
- Se corrige la ruta de script concatenada y se incluye el integrador visual en py_compile.


## 2026-12-06 — integración visual Parte III
- Se integraron 11 imágenes originales en M2, M3 y M7 con SHA-256 verificado.
- Dos figuras se clasificaron como equivalentes visuales existentes y no se duplicaron.
- Se mantiene pendiente la validación Beta visual.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (integración verificada)
- Commit `6c3e22b9a7f8c396059b6075209b9791570941b0`; workflow run `47740334163` success.
- 11 imágenes originales integradas en M2/M3/M7; 2 equivalentes visuales no duplicadas.
- Referencias de imágenes verificadas automáticamente; Beta visual pendiente.


## 2026-12-07 — MAN-DOCX-NONSTANDARD-OOXML-003
- Se actualiza `Tareas_activas.md` para resolver la referencia WDP pendiente de Parte II mediante el contexto OOXML recuperado.
- Se confirma la integración de tres medios WDP únicos en M7 y la exclusión justificada de duplicados/formularios; Beta visual continúa pendiente.


## 2026-12-07 — MAN-PARTE-IV-IGNITION-CUT-001 (auditoría inicial)
- Se registran dos brechas textuales en M7: distancia de 20 cm desde el conector y ejemplo Ford Escape 2013–2019.
- Se identifican dos figuras originales de Parte IV por tamaño y SHA-256; su inspección visual queda pendiente.
- No se modifica M4 ni M7 durante esta fase.


## 2026-12-07 — extracción selectiva de figuras Parte IV
- Workflow actualizado para extraer solo image34.png e image36.png, con validación del DOCX, bytes, SHA-256 y contexto de párrafo.
- El artefacto de revisión es independiente del ZIP completo de fuentes.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.

## 2026-12-06 — migrar calibres de cable y empalmes escalonados
- M4 incorpora los calibres y advertencias documentados en Parte III, además de dos imágenes originales con hashes verificados.


## 2026-12-07 — MAN-PARTE-IV-IGNITION-CUT-001 (integración)
- Commit `ad25f49796738d7ad1d10f79ad5502b66960cb71`; workflow run `47813044576` SUCCESS.
- M7 incorpora la distancia mínima de 20 cm, las ubicaciones alternativas y el caso específico Ford Escape 2013–2019.
- Se integran los dos PNG originales image34/image36, sin recorte ni transformación; SHA-256 y referencias verificados.
- Beta visual móvil/escritorio permanece pendiente.


## 2026-12-07 — MAN-PARTE-IV-MOTO-RELAY-001
- M7 completa la configuración específica de pulso negativo en motocicletas: terminal 87a sin uso, sin corte del conductor original y referencia negativa recomendada.
- Se mantiene validación obligatoria del esquema exacto; no se generaliza la configuración.


## 2026-12-07 — MAN-PARIDAD-PARTE-IV-001
- Triage 20/20 de candidatos POSIBLE_OMISION de Parte IV: 11 cubiertos, cinco migrados, una referencia obsoleta y tres excluidos/bloqueados.
- Se mantienen pendientes los candidatos REVISAR_PARAFRASIS y PROBABLEMENTE_PRESENTE.


## 2026-12-07 — MAN-PARTE-IV-CUT-SAFETY-001
- M7 incorpora la precaución de separar y aislar los extremos cuando un procedimiento autorizado requiera interrumpir un conductor, y restaurar la continuidad con un conector/terminal aprobado si la identificación es incorrecta.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (auditoría inicial)
- Se identifica image35.png como figura original adicional de Parte IV relacionada con identificación de extremos; extracción/inspección pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (preparación)
- Inspeccionada image35: fotografía de probador de línea sobre conductor del arnés (1280 × 572 px); bytes y SHA-256 coinciden con el DOCX.
- Preparada integración contextual en M7, excluyendo el mapeo universal +12 V/30/87a.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (integrador preparado)
- Se incorpora integrador idempotente para publicar el PNG original image35 en M7, con controles de blob fuente/M7 y SHA-256.
- El workflow incluye compilación del script y ejecución selectiva, sin activar otros integradores.

## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (integración)
- M7 incorpora la fotografía original image35 de un probador de línea aplicado al arnés, con alt y pie que condicionan su interpretación al diagrama OEM y al procedimiento autorizado.
- PNG conservado sin transformación; tamaño y SHA-256 verificados.
- No se publica el mapeo genérico +12 V/30/87a de la fuente.
- Beta visual móvil/escritorio pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (cierre técnico)
- Commit de integración `5b92e5cd2633f968f70fc9daf2266583ef69dcb2`; workflow run `47826251466` SUCCESS.
- Diff y referencia única de M7 revisados; CSS existente conserva proporción y adaptación responsive.
- Code Review focalizado PASS; Beta visual móvil/escritorio pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (paso textual de identificación)
- M7 añade la identificación de cada extremo con diagrama OEM e instrumento compatible después de la separación/aislamiento.
- Se excluyen asignaciones genéricas de terminales y criterios por color/posición.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (corrección de HTML)
- Se corrige un salto de línea literal introducido en M7 durante la adición del paso de identificación; no cambia el texto ni la estructura de figuras.


## 2026-12-07 — MAN-PARIDAD-PARTE-IV-001 (cierre textual)
- Se revisan los 36 candidatos REVISAR_PARAFRASIS y 26 PROBABLEMENTE_PRESENTE restantes.
- Se confirma cobertura en M1/M2/M4/M7; se mantienen las exclusiones técnicas registradas.
- La paridad textual de Parte IV queda cerrada; revisión visual global sigue aplazada hasta completar las 14 fuentes.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (inicio de auditoría)
- Se registra el triage de Parte V: 124 bloques, con 24 candidatos POSIBLE_OMISION para revisión prioritaria.
- Se documentan destinos M1/M2/M3/M4/M7 y riesgos de procedimientos de bomba, Push Start, BCM y motocicletas.


## 2026-12-07 — QA responsive M7 (run 47827519079)
- HTML5 conformance, axe-core WCAG y navegación/teclado finalizaron correctamente.
- Chromium responsive falló: 149 ejecuciones, 32 incidencias; el log resumido no incluye detalle individual.
- Se registra el resultado sin atribuirlo a image35; revisar reporte de forma selectiva antes de proponer correcciones.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (image28)
- Se inspecciona image28 de Yamaha WR155 y se confirma equivalencia visual con `m7_moto_kill_switch_arnes.png` existente en M7.
- Se evita duplicar el recurso; se mantiene la referencia contextual vigente.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (contraste HTML/image28)
- Se registró cobertura existente para varios candidatos POSIBLE_OMISION.
- image28 se confirmó equivalente a la fotografía Yamaha WR155 ya publicada; no se añadió un duplicado.
- No se modificó código, contenido de módulos ni assets.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (cierre POSIBLE_OMISION)
- Se clasificaron 24/24 candidatos frente a M1/M2/M3/M4/M7.
- No se confirmó omisión textual que requiera cambio HTML; image28 se clasificó como equivalente visual a la imagen Yamaha WR155 existente.
- Se documentaron restricciones para no generalizar cortes, selección de fusibles/relés ni fuentes informales.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (REVISAR_PARAFRASIS lote 1)
- Contraste de bloques Push Start, bomba, patrones de alimentación, tiempo de apagado y selección de fuentes.
- Confirmada cobertura funcional existente en M7/M4; se mantienen excluidas pruebas activas y conexiones universales por color/pin.
- Sin cambios productivos.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (REVISAR_PARAFRASIS, lote 2)
- Se contrastaron los 35 candidatos restantes de Parte V sobre fusibles/relés, BCM, bloqueo de arranque y motocicletas.
- Se confirmó cobertura condicionada al modelo y se mantuvieron fuera instrucciones de intervención genéricas o pruebas de apagado exploratorias.
- Resultado acumulado: 70/70 candidatos REVISAR_PARAFRASIS revisados; sin cambios HTML por este lote.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (cierre de triage textual)
- Se revisaron 28 candidatos PROBABLEMENTE_PRESENTE y 2 EXACTO.
- Resultado acumulado: 124/124 bloques clasificados; no se detectó omisión textual adicional.
- Próximo: revisar medios visuales retenidos de Parte V conforme a la matriz, sin integrar imágenes sin procedencia/contexto técnico suficiente.




## 2026-12-07 — MAN-PARTE-VI-MEDIA-001 (inicio de auditoría)
- Se registra el inventario de 30 referencias visuales de Parte VI, con 25 medios propios únicos y reutilizaciones entre fuentes.
- Se respalda el workflow de extracción y se prepara la extracción selectiva con verificación de integridad y contexto.



## 2026-12-07 — MAN-PARTE-VI-MEDIA-001 (extractor selectivo)
- Se añade un extractor de medios originales de Parte VI con validación de SHA Git, tamaño y SHA-256.
- Se actualiza el workflow para publicar un artefacto de 25 medios únicos y su contexto bajo etiqueta aislada; no se modifican módulos ni assets.


## 2026-12-07 — MAN-PARTE-V-MEDIA-RECONCILE-001
- Revisión de 31 medios originales Parte V contra inventario, assets y M7.
- image29 QR decodificado al video de motocicletas ya enlazado; image28 duplicado visual confirmado.
- Detectada discrepancia entre matriz y HTML para image5 (marca de agua ManualsLib); queda pendiente de procedencia/derechos.
- CSS M7 revisado estáticamente; Beta real pendiente.


## 2026-12-07 — corrección de auditoría de image6 Parte V
- Confirmado que image6 ya estaba integrada en M7 entre image5 e image7; no se añade duplicado ni se modifica el HTML.
- Se corrige el estado anterior de la matriz y auditoría.



## 2026-12-07 — MAN-PARTE-V-MEDIA-RECONCILE-001 (resolución de derechos)
- Se identificaron marcas de agua ManualsLib y RustyAutos en dos figuras de M7.
- Se decide retirar ambas referencias y archivos publicados; image7 permanece con alcance Kia explícito.


## 2026-12-07 — cierre corregido de medios Parte V
- Reconciliados 31/31 medios con contexto OOXML y HTML M7.
- Corregidos estados provisionales: image6 e image17 ya estaban integradas; image20/21/30 tienen SHA-256 exacto; image13 aparece en dos contextos fuente; image29 QR enlaza al video ya integrado.
- Sin cambios productivos; Beta visual pendiente.


## 2026-12-07 — MAN-HISTORICAL-PDF-MIGRATION-001
- Comparados por SHA-256 los 37 medios raster de los PDF históricos contra inventario DOCX y assets vigentes.
- 37/37 coincidencias exactas; sin recursos históricos exclusivos ni cambios productivos.
- Se mantiene pendiente el análisis de formatos Word no estándar y páginas vectoriales.


## 2026-12-07 — MAN-PARTE-VI-MEDIA-001
- Extractor selectivo reforzado con detección de colisiones de nombres de archivo antes de escribir medios OOXML.
- Respaldo exacto del script previo: blob `b7126644a9b33c36d882c1a191365ded8b9b4f7d`.
- Pendiente ejecutar extracción aislada y comparar 25 medios/30 referencias.


## 2026-12-07 — MAN-PARTE-VI-MEDIA-001
- Se corrigió el extractor selectivo de Parte VI para aplicar el workaround CRC ya utilizado por el extractor general; se mantuvieron las verificaciones de tamaño y SHA-256.
- Workflow 47840500125 SUCCESS: 25 medios únicos y 30 referencias contextuales en el artefacto 16068333613.
- Triage visual preliminar: image2/image3/image9 coinciden por SHA-256 con assets M7; image24 es pixel-idéntica a un asset M1. Los otros 21 medios quedan pendientes de cotejo individual.
- Sin cambios de HTML, CSS ni assets productivos.


## 2026-12-07 — MAN-M7-QR-VIDEO-EMBED-001
- `modulos/modulo7.html`: cinco apariciones QR sustituidas por reproductores en su contexto; los reproductores de bomba tradicional/ignición se reubicaron junto a sus explicaciones y se añadieron los contextos de alimentación temporizada y Yamaha WR155.
- Se mantienen seis reproductores en M7 para cuatro IDs únicos, con enlaces alternativos de YouTube. Se eliminaron las referencias HTML a QR; los archivos fuente permanecen en assets.
- Se reutiliza el CSS responsive existente; no se modifican estilos.
- Verificación estática: seis iframes, cuatro IDs únicos, seis bloques y cero referencias QR. Reproducción manual y revisión Beta responsive pendientes.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-001 y reorganización documental
- Se creó una única auditoría activa para comparar el PDF y las siete partes DOCX: `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`. Incluye hallazgos, evidencia, correcciones propuestas y plan de continuación; no se modificó código productivo.
- Se consolidó el backlog en `Tareas_activas_38.md`; el registro raíz anterior se preservó íntegro como `Tareas_activas_historico_2026-12-07.md` y `Tareas_activas.md` pasó a ser índice.
- Se compactó `checkpoint.md`: 240 registros antiguos trasladados a `checkpoint_historico.md`; se conservan 29 recientes y se añade el checkpoint de esta etapa (30 entradas activas).
- Inventario de auditorías: 173 archivos `Auditoria*.md` más el registro acumulado `Auditoría.md`; los históricos se conservan. Esta revisión tiene un único archivo activo.
- QA responsive run 47846422017: 149 ejecuciones, 34 incidencias; axe-core y navegación/teclado SUCCESS; responsive FAILURE.
- No se realizaron cambios en HTML, CSS, JavaScript ni assets. La auditoría y validación manual siguen abiertas.

- Addendum MAN-QA-VISUAL-FUNCIONAL-001: se registró la diferencia de orden de las figuras Ford Territory 2025 (PDF F29→RY02; M7 RY02→F29); la secuencia DOCX debe confirmarse antes de corregir.

- Addendum de auditoría: Parte II image15 coincide visualmente con la infografía M3 de identificación del vehículo; Parte IV image34/image36 coinciden con los recursos web de M7 y conservan composición/contexto. La escala renderizada continúa pendiente.

- Addendum de auditoría Parte V: image24 es un icono de advertencia amarillo que M7 presenta en dos figuras de ancho completo; image14 coincide con Check Engine pero hereda 260 px; image13 es una cuadrícula de iconos recortados en Word y M7 conserva dos iconos individuales Lock/Unlock. Se registraron F-017 a F-019; sin cambios de código.

- Addendum de clasificación de medios Parte V/VI: QR de Parte V sustituidos por players; imagen13/image9 de candados tratada como recorte de iconos; image14 Check Engine; image24/image3 triángulo amarillo; tablas/fusilera Ford Territory presentes; imágenes con marca de agua excluidas y diagramas/pinouts Parte VI retenidos por validación OEM/derechos.

- Addendum de auditoría: inventario actual de 66 acordeones en M1–M12, cero activos al cargar; el avance automático previo no cubre la apertura inicial. Se registró F-020. README.txt mantiene 18 secciones con todas las casillas [x] pese a tareas abiertas; se registró F-021.

- Se formalizó el plan de fase `Plan_MAN-QA-VISUAL-FUNCIONAL-001.md`; el único archivo de auditoría continúa siendo `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`. No se modifica código.

- Addendum de estado heredado: se incorporó a la auditoría y al registro maestro el resumen de triage textual de Partes I–VII. Se distingue expresamente el cierre textual de la paridad visual, que continúa abierta.


## 2026-12-07 — MAN-CP-DOCS-CLEANUP-TASKS-001
- Se contrastó el estado remoto de la rama `redesign/manual-ux-2026-11-30` con el registro maestro y el checkpoint.
- Auditorías: 174 archivos identificados en la raíz de gestión; la revisión visual/funcional actual usa un único informe activo. Los informes anteriores se mantienen como históricos para preservar trazabilidad y referencias.
- Tareas: `Tareas_activas_38.md` ya centraliza las tareas vigentes; `Tareas_activas.md` es el índice y los registros previos se conservan como históricos. Se detectó que falta el archivo numerado `Tareas_activas_30.md` dentro de la secuencia descrita por el índice; queda pendiente verificar su destino histórico.
- No se eliminó ningún archivo ni se modificó código productivo. Esta actividad confirma el trabajo de limpieza/consolidación que ya estaba aplicado en HEAD.


## 2026-12-07 — MAN-CP-DOCS-AUDIT-RESET-002
- Por orden directa del responsable se eliminaron 175 archivos de auditoría antiguos, incluidas copias en respaldos y el mockup de auditoría.
- Se creó `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md` como único registro de la nueva auditoría visual/funcional. Comienza desde cero; no se copiaron hallazgos ni conclusiones previas.
- Se actualizaron el registro maestro de tareas, su índice y checkpoint. Los registros históricos de tareas se conservaron.
- No se modificó código productivo ni la rama protegida `main`.

- Corrección documental posterior al reset: se actualizaron referencias residuales en `Tareas_activas_38.md` para que apunten exclusivamente al nuevo archivo de auditoría; los antecedentes de tareas quedaron expresamente sujetos a revalidación.


## 2026-12-07 — MAN-CP-CLEANUP-AUDIT-COPIES-003
- Eliminadas 13 copias residuales de informes `Auditoría.md` ubicadas dentro de respaldos históricos.
- Conservados los respaldos de código, planes de implementación, scripts auxiliares y registros históricos de tareas.
- Normalizados saltos de línea y referencia de auditoría vigente en `Tareas_activas_38.md`.
- No se modificó código productivo.

## 2026-12-07 — MAN-CP-TASK-HISTORY-RECONCILE-004
- Corregido el índice de tareas para no afirmar que existe `Tareas_activas_30.md`; se verificó su ausencia en el árbol actual y en el árbol histórico consultado.
- Se conserva todo el historial de tareas disponible sin reconstrucciones especulativas.
- Cierre de limpieza documental: informes antiguos eliminados, un único archivo de auditoría nuevo y referencias vigentes actualizadas.

## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo textual M1
- Se cotejó M1 con PDF pp. 5–8 y DOCX Parte I, párrafos 109–182, usando el extracto textual de fuentes y el contexto de medios disponible; el blob DOCX de Parte I se mantiene identificado en la rama.
- La introducción coincide con la fuente; el bloque de presaberes conserva el contenido principal. No se identificaron imágenes fuente en los pasajes de M1 cotejados.
- Se registraron QA-VIS-002 (condensación de competencias), QA-VIS-003 (definiciones del glosario abreviadas y cambio de «Ubicación (Pooling)») y QA-VIS-004 (diferencia «Triangulación/Trilateración» pendiente de validación técnica).
- Se confirma que el glosario al final de M1 es la ubicación editorial correcta. No se modificó código ni recursos productivos; Beta responsive sigue pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo textual M2
- Cotejados PDF pp. 9–13 y DOCX Parte I, párrafos 199–395: clasificación de unidades, modelos GV300, GV58LAU, GV75W y tablas de pines.
- Se registran QA-VIS-005 a QA-VIS-009: precauciones GV58LAU incompletas; contradicción fuente/web en conexión GV75W; afirmaciones IP67/maquinaria pesada sin respaldo en el pasaje; punto de tierra pin 6 incompleto; diferencia de versiones GV58LAU omitida.
- Se mantiene como conforme la advertencia que distingue 8–36 V en texto fuente de 8–32 V en etiquetas GV300, condicionada a la revisión exacta.
- Figuras y etiquetas requieren cotejo visual individual; periféricos y CAN/LIN deben cotejarse con sus fuentes respectivas. No se modificó código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M3
- Cotejados PDF pp. 20–35 y DOCX Parte II, párrafos 154–245: preparación, OT, recepción, inspección y comienzo de preinstalación.
- Se registran QA-VIS-010 (orden de recepción reordenado y saludo duplicado), QA-VIS-011 (fuente inconsistente en secuencia Smart Key; web remite al OEM) y QA-VIS-012 (diferencia sobre usar brillo del probador de línea para estimar voltaje).
- Verificación visual de tres figuras fuente: image15, image16 e image17 coinciden con las imágenes web de identificación del vehículo, aseguramiento del área e inspección visual interior.
- Resto de imágenes, formulario OT, responsive y navegación quedan pendientes. Sin cambios de código ni assets productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M4
- Cotejados DOCX Parte III/IV: arnés, conexiones, calibres 16/22, tendido, empalmes, encintado y terminales. La correspondencia textual se conserva en los puntos revisados.
- Verificadas visualmente cuatro figuras fuente (image39–42): puntos de conexión, recorrido del arnés, calibres de cable y empalmes escalonados; coinciden con los recursos web.
- Se registran QA-VIS-013 (contradicción de soldadura en micrófono), QA-VIS-014 (detalles de conexión/ubicación de micrófono omitidos) y QA-VIS-015 («Norma Técnica» sin referencia identificada).
- Quedan pendientes imágenes de empalmes/terminales/relés/periféricos, pruebas, aceptación y responsive. Sin cambios de código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M5
- Cotejados PDF pp. 14–20 y DOCX Parte II, párrafos 1–165: multímetro, probador de línea, desarmadores, cúter, pelacables, remachadora, otras herramientas y materiales.
- Se registran QA-VIS-016 (medidas de desarmadores/cubos añadidas sin respaldo en el pasaje), QA-VIS-017 (criterios contradictorios M3/M5 sobre brillo del probador) y QA-VIS-018 (duplicación coaxial/fibra entre M4/M5 y desmontaje entre M5/M6).
- Imágenes fuente de herramientas y seguridad pendientes de cotejo visual individual; responsive pendiente. Sin cambios de código ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M6
- Cotejados PDF pp. 100–108 y DOCX Parte VII: reinstalación, limpieza, desinstalación y reactivación.
- Se registran QA-VIS-019 (falta método/figura de localización por botón de pánico), QA-VIS-020 (falta umbral de un mes y condiciones de reemplazo con unidad REC) y QA-VIS-021 (contenido adicional de desmontaje/almacenamiento sin fuente directa identificada en los pasajes).
- Figuras y responsive pendientes. Sin cambios de código ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / inspección preliminar M7
- Inventario estático de `modulos/modulo7.html`: cinco acordeones principales, seis instancias de video con cuatro IDs únicos y recursos de relés, señales, Push Start, bomba, BCM y motocicletas.
- QA-VIS-022: el mismo recurso compuesto `m7_bloqueo_seguros_iconos.png` aparece dos veces en 7.2.2; la pertinencia de la repetición queda pendiente de cotejo con la fuente.
- Check Engine requiere confirmar escala en navegador; no se declara defecto sin evidencia.
- No se completó aún el cotejo PDF/DOCX de M7, ni las pruebas responsive o de reproducción real. No se modificó código ni assets.
- Se registró la aclaración estructural del responsable: glosario al final; introducción breve en panel lateral y completa al inicio de M1; navegación lateral propia en sustitución de la tabla de contenido del PDF.

## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA estático complementario M7
- Verificadas 53 referencias de imagen: todas las rutas locales existen en el árbol del repositorio.
- Verificados seis iframes y cuatro IDs únicos; cero anclas locales rotas y cero IDs HTML duplicados.
- Se identificaron cuatro recursos gráficos referenciados dos veces; las repeticiones quedan pendientes de cotejo contextual y no se consideran errores automáticos.
- Sin workflows push asociados al commit documental. La comprobación no sustituye pruebas en navegador ni reproducción audiovisual real.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / control secuencial M1–M12
- Se revisó el estado real del informe: los cotejos textuales M1–M6 existen en orden, pero no representan cierres integrales; M7 cuenta únicamente con inventario estructural y QA estático, sin cotejo completo PDF/DOCX.
- Se agregó a la auditoría una matriz explícita M1–M12 y una regla de avance por puertas: terminar todas las secciones, medios, estructura, interacción y responsive del módulo actual antes de pasar al siguiente.
- La reanudación vuelve a M1 para completar su cobertura visual/funcional pendiente; no se repiten ni eliminan los hallazgos textuales QA-VIS-002 a QA-VIS-021. M7 se mantiene preliminar y M8–M10 no iniciados.
- No se modificó código, CSS, JavaScript ni recursos productivos. No se declara ningún módulo cerrado ni prueba visual/Beta aprobada por esta actualización documental.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / M1, cobertura de sección 1.2
- La inspección completa del HTML de M1 identificó diez subsecciones de fundamentos eléctricos sin trazabilidad PDF/DOCX en el cotejo M1 registrado (PDF pp.5–8; DOCX Parte I párrs.109–182). Se registra QA-VIS-023 como pendiente de evidencia, no como omisión confirmada.
- Inventario estático: cuatro acordeones, dos tablas en 1.2, tabla de glosario, dos iconos de advertencia; sin formularios ni reproductores. La presentación responsive y la correspondencia visual de iconos/tablas siguen pendientes.
- M1 permanece abierto y bloquea el avance a M2. Sin cambios en código, estilos ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / trazabilidad de M1 1.2 con las siete fuentes
- Se inspeccionó el artefacto textual del run 47842603679 (artifact 16070121595; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19) y se verificaron los blobs actuales del PDF y siete DOCX.
- La sección web M1 1.2 agrupa temas distribuidos entre Partes III, VI y VII, no una sección equivalente de Parte I. QA-VIS-023 detalla correspondencias por subapartado y contenido que no se localizó en las fuentes principales.
- No se localizaron Ley de Ohm, P=V×I, PWM ni clasificación analógica/digital en las siete partes principales/PDF. Se excluyen manuales complementarios como evidencia para el manual principal.
- Se documenta una diferencia PDF/DOCX en alternador: DOCX Parte VII párrs.1266–1291 desarrolla diagnóstico del sistema de carga; el PDF extraído no contiene el término.
- M1 sigue abierto; sin cambios productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-024 y QA-VIS-025
- QA-VIS-024 registra conceptos de M1 1.2.1–1.2.3 (Ley de Ohm, P=V×I, PWM, clasificación analógica/digital y sentido de electrones) sin correspondencia directa localizada en las siete fuentes principales/PDF; queda pendiente aprobación técnica.
- QA-VIS-025 registra diferencia entre fuentes: DOCX Parte VII párrs.1266–1291 contiene diagnóstico del sistema de carga/alternador, mientras que el PDF consolidado no contiene ese bloque en su extracción textual.
- M1 sigue abierto; no se modificó código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / inventario visual M1
- DOCX Parte I párrs.109–182 y PDF pp.5–8 no contienen figuras didácticas en los bloques M1 cotejados.
- Los dos usos web de warning_icon.png se inspeccionaron como iconos de advertencia (triángulo amarillo/exclamación), no como figuras; CSS 34×34 px.
- Las tablas M1 están envueltas en .table-scroll; se mantiene pendiente prueba visual responsive y teclado. Sin cambios productivos.


## 2026-12-07 — mantenimiento del checkpoint
- Se trasladaron los siete registros más antiguos de checkpoint.md a checkpoint_historico.md, conservando el contenido íntegro y manteniendo exactamente 30 registros recientes en checkpoint.md.
- Histórico commit b066d343d3698c54d03ff16be8204652d649347a; checkpoint actualizado commit bc895f66d5ff490d587a1f0c607479ff3e2ed7fb.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-026
- Se registró el requisito de evaluar la cobertura introductoria de electrónica vehicular y sistemas modernos de encendido en M1 1.2. La diferencia respecto del PDF/DOCX no se considera defecto por sí sola cuando se trata de ampliaciones didácticas correctas incorporadas después de la migración.
- Se incluyeron como criterios DC/AC, magnitudes eléctricas, polaridad, sistemas nominales de 12/24 V, batería, alternador, regulación, distribución/protección y una explicación breve de encendido por llave, botón/Smart Key, tarjeta y arranque sin botón mediante autorización electrónica y pedal de freno.
- La solicitud queda registrada para evaluación; no se modificó contenido productivo ni se implementaron todavía estas ampliaciones.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / matriz individual de M1 1.2
- Se amplió QA-VIS-023 con trazabilidad individual de los diez subapartados: PDF p.7 y pp.32–33; DOCX Partes III, VI y VII con párrafos específicos para voltaje/baterías, ignición, fusibles, relés, masa y ubicaciones.
- Se clasificaron correspondencias parciales, ampliaciones didácticas y diferencia documental del alternador. No se trató la ausencia en PDF/DOCX como defecto automático.
- QA-VIS-024 incluye validaciones técnicas pendientes sobre corriente convencional/electrones, referencia 12/24 V, rango analógico 0–12 V, afirmación PWM y regla universal Add-a-Fuse.
- QA-VIS-025 mantiene la diferencia PDF/DOCX sobre alternador; QA-VIS-026 conserva el requisito de electrónica básica y tipos modernos de encendido sin implementar cambios de contenido.
- Sin cambios productivos ni pruebas visuales de navegador; M1 continúa abierto y bloquea M2.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M1 1.3 y glosario
- Cotejados 1.3 contra PDF p.7 y DOCX Parte I párrs.140–163; se registran diferencias en detalles de competencias que QA-VIS-002 ya identificaba.
- Cotejado glosario contra PDF p.8 y DOCX Parte I párrs.166–182; QA-VIS-003 mantiene omisiones de precisión y diferencia terminológica «Ubicación (Pooling)».
- Se confirma que las entradas complementarias de telemática no desplazan el glosario fuente y que su ubicación al final de M1 es correcta.
- No hubo cambios productivos. No se ejecutó navegador ni investigación externa; se registra como limitación, no como prueba aprobada.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA estructural estático M1
- Inspeccionados modulos/modulo1.html, assets/css/style.css, assets/js/main.js, assets/js/navigation.js y referencias locales.
- Sin IDs duplicados ni enlaces internos rotos en M1; dos tablas están contenidas en wrappers de scroll horizontal; dos iconos de advertencia usan escala CSS 34×34 px.
- Los breakpoints y reglas focus-visible existen, pero no prueban el renderizado real. No se ejecutó navegador; QA visual móvil/escritorio permanece pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-027
- **Archivos:** `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambios:** registro de cotejo de introducción y presaberes M1 (PDF pp.5–6; DOCX Parte I párrs.109–138), correspondencias y ampliaciones que requieren validación de alcance.
- **Resultado:** sin cambios en HTML, CSS, JavaScript ni recursos. M1 permanece abierto; QA visual y consulta técnica externa no ejecutados por falta de herramientas disponibles.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-028
- **Archivos:** auditoría única, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambios:** cotejo de tablas/avisos M1 y revisión estática de acordeones, navegación, búsqueda, accesibilidad y CSS responsive.
- **Resultado:** sin cambios productivos. No se ejecutó prueba visual real: Chromium headless agotó el tiempo de espera al cargar el sitio remoto. M1 permanece abierto.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-029
- **Archivos:** auditoría única, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambio:** registro de excepción local de alineación izquierda en `#m1-introduccion` frente a norma de texto justificado.
- **Resultado:** hallazgo pendiente; no se modificó CSS ni contenido productivo.


## 2026-12-07 — Aclaración de alcance MAN-QA-VISUAL-FUNCIONAL-002
- Se formaliza que la fase actual es exclusivamente auditoría visual comparativa web vs PDF/Word.
- Se prohíbe modificar código, estilos, recursos, imágenes, estructura o contenido del manual y aplicar correcciones durante la auditoría.
- Los hallazgos se registran en el archivo único. La inspección estática no se contabiliza como comparación visual; sin renderizado real, el control visual queda pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / norma de auditoría y QA-VIS-030
- **Norma:** añadida a `documentos/gestion/Normas_repositorio.md` la regla de auditoría exclusivamente visual/comparativa, prohibiendo modificaciones del manual durante la fase.
- **Auditoría:** registrado QA-VIS-030 para PDF pp.5–8, Word Parte I párrs.109–182 y M1 web.
- **Resultado:** el cotejo visual lado a lado queda pendiente por falta de vistas renderizadas. No se modificó el manual productivo.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-031 — evidencia CI M1
- Se recuperó el artefacto Chromium/Playwright del run 47858867300 con capturas reales de M1 en ocho anchos de 320 a 1440 px.
- Las ocho pruebas de M1 reportan HTTP 200, sin overflow horizontal, dos imágenes cargadas, cero rotas/sin alt y cero errores JS/consola.
- Se actualizó la auditoría única para reemplazar la limitación anterior de falta de captura web: ahora queda pendiente únicamente conseguir renders de las páginas PDF/Word correspondientes para la comparación lado a lado.
- Se confirmó que los commits posteriores al render solo cambiaron documentación de gestión/históricos; no hubo cambios en código o assets productivos. Sin modificaciones al manual.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-032 y recuperación de fuente M1
- Se registró que los avisos «REGLA DE FUSIBLES» e «Importante: la ubicación no es universal» comparten el mismo icono de advertencia; queda pendiente confirmar su clasificación frente a la convención general del manual.
- Se inspeccionaron los artefactos Pages y de extracción, además de la biblioteca de archivos: no se recuperaron los renders fuente PDF pp.5–8 ni páginas Word Parte I 109–182.
- Se mantiene la comparación visual fuente-web pendiente sin sustituir las fuentes por presentaciones. No se modificó el manual ni los documentos fuente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-033 — tabla M1 móvil
- Se confirmó que la tabla 1.2.10 se comprime en 320/390 px, con fragmentación excesiva de palabras y filas altas. El hint de scroll aparece sin overflow horizontal real.
- Causa observada en la estructura actual: el wrapper no usa la variante `.table-scroll--wide` a la que CSS aplica ancho mínimo de 520 px.
- Se registra el hallazgo sin corregir código. La tabla es complemento web; no existe en los pasajes fuente M1 cotejados.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / confirmación visual QA-VIS-029
- Las capturas Chromium M1 confirman alineación izquierda del bloque «Propósito del manual» a 390 y 1440 px, frente a la norma de texto justificado.
- La tabla de glosario se revisó en 320/390 px sin recorte lateral aparente; se mantiene observación de legibilidad sin nuevo hallazgo independiente.
- No se modificó CSS ni contenido productivo.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / requisitos ampliados y QA-VIS-034
- Se ampliaron en la norma los controles de imágenes, iconos funcionales en línea, dimensiones, relaciones de aspecto, ajuste de texto, alineación, navegación, economía del lenguaje y metatexto editorial.
- Se registró el título extenso de M1 1.3 y dos frases metatextuales al cierre de 1.3/1.4 para revisión editorial futura.
- Se distinguieron las referencias internas concretas útiles de las frases que describen la estructura del manual. No se modificó contenido productivo.


## 2026-12-07 — corrección de trazabilidad de fuentes M1
- Confirmado que el PDF consolidado y Word Parte I sí están versionados en el repositorio. Se corrigió el registro para distinguir la búsqueda fallida en Library de la disponibilidad real en GitHub.
- Sigue pendiente obtener render de las páginas fuente M1 para cotejo visual; no se modificaron fuentes ni manual.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / criterios editoriales e iconográficos adicionales
- Se precisó que rótulos como «Imágenes para referencia visual» no deben aparecer en el manual web; todas las imágenes ya cumplen esa función. Se deben registrar las apariciones y retirarlas únicamente en una fase de corrección autorizada, sin retirar imágenes ni pies técnicos útiles.
- Se incorporó la semántica de triángulos: amarillo para nota importante que requiere atención; rojo para advertencia cuyo incumplimiento puede dañar el sistema eléctrico del vehículo.
- Se identificaron los recursos `warning_icon.png` (amarillo) y `warning_icon1.png` (segundo triángulo, categoría roja según el criterio del responsable), además de iconos independientes `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png` para Lock y Unlock.
- Se actualizaron normas, auditoría única, tareas, plan y checkpoint. Solo cambios de gestión documental; no se modificaron módulos, código, estilos ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-036
- Se hizo un inventario estático preliminar de rótulos de referencia visual, triángulos de advertencia y Lock/Unlock en M1–M12.
- No se encontró el rótulo literal «Imágenes para referencia visual»; se separaron pies descriptivos útiles de metatexto genérico que deberá revisarse.
- Se identificó uso de triángulo amarillo en M1/M3 y rojo en M2–M9; la clasificación final requiere leer cada aviso por su consecuencia técnica.
- Se confirmó en M7 el uso de recursos distintos para Lock y Unlock. No se modificaron archivos productivos.

 
## 2026-12-07 — prioridad de comparación visual / workflow de renders M1
- Se estableció la comparación visual directa PDF/Word contra el manual web como prioridad general obligatoria de auditoría.
- Se documentó la obligación de resolver impedimentos técnicos en la misma sesión y dejar un procedimiento reproducible en auditoría/checkpoint.
- Se agregó el workflow auxiliar `.github/workflows/qa-source-visual-m1.yml` para renderizar PDF pp.5–8 y páginas Word asociadas a párrafos 109–182. Ejecución #47890510692 en curso.
- No se modificaron módulos, estilos, imágenes ni contenido fuente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / diagnóstico QA-VIS-038
- Se inspeccionó el log del run 47890510692: la etapa DOCX falló por CRC defectuoso en `word/media/image5.png` al validar el paquete completo con python-docx; no se publicó artefacto.
- Se confirmó que HEAD c63ba8b ya contiene lectura XML directa de `word/document.xml` con zipfile/lxml para evitar validar medios ajenos al texto. Se ajustó el disparador del workflow para ejecutar esta versión al actualizar checkpoint.
- Sin cambios al manual productivo ni a las fuentes. La comparación visual queda pendiente del nuevo artefacto.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-039, primer cotejo visual M1 completado
- Se resolvió el renderizado de Word mediante lectura XML directa y conversión LibreOffice; run 47893102337 SUCCESS, artifact 16091319603.
- Se compararon PDF pp.5–8, Word Parte I páginas 6–9 y capturas web M1 desktop 1440/móvil 390. No hay figuras didácticas fuente en el tramo; introducción, presaberes, competencias y glosario están presentes. Se mantienen diferencias de texto/definiciones ya registradas en QA-VIS-002/003/004/034.
- Próxima etapa: cotejo visual de M1 1.2.1–1.2.10 con PDF pp.7,32–33 y DOCX Partes III/VI/VII. M1 abierto; M2 bloqueado. Sin cambios productivos.


## 2026-12-07 — consolidación del workflow de renders M1
- El flujo independiente de fuentes eléctricas no generó ejecución en su primer push; se integró como segundo job del workflow M1 ya registrado para asegurar ejecución y trazabilidad.
- Se añadieron los DOCX Partes III/VI/VII a los filtros y se preparó el render PDF pp.32–33 y párrafos mapeados de 1.2. Se eliminará el workflow duplicado no ejecutado.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-040, render de fuentes M1 1.2
- Run 47894752310 SUCCESS; artifact 16094590575 con PDF pp.32–33 y páginas relevantes de DOCX Partes III/VI/VII.
- Se clasificaron figuras de baterías, arneses, empalmes, ignición, fusibles, relés y alternador por su contexto operativo; no son imágenes que deban duplicarse en el bloque introductorio M1 1.2.
- La tabla de ubicaciones 1.2.10 confirma compresión excesiva a 390 px (QA-VIS-033); el glosario móvil queda como observación de legibilidad. M1 sigue abierto; M2 bloqueado.


## 2026-12-07 — ajuste de disparadores QA visual M1
- Se limitaron los eventos push a cambios en los PDF/DOCX fuente que afectan la evidencia; los commits de gestión documental ya no repiten la conversión y render. Se conserva ejecución manual por workflow_dispatch.


## 2026-12-07 — verificación final de estado del repositorio
- GitHub API confirma rama de trabajo HEAD 6f663e3753f88c700d8604d3a40f6f6f4aa3742b y main HEAD 9371492ebe968f9b4f6913d1d6f5e319c5e063e9; main no fue modificada.
- La API reporta `protected=false` para ambas ramas; se deja constancia sin alterar configuración. El README de raíz disponible es `README.txt`, no `README.md`.


## 2026-12-07 — MAN-DEV-BLOCKER-LOG-001 y continuidad M1
- Se creó Registro_bloqueos_y_metodos_resolucion.md con procedimientos reproducibles e incidentes BLK-001 a BLK-004.
- Se incorporó a Normas_repositorio.md la regla de continuidad ante fallas de conexión, comunicación, herramientas y permisos. NORMAS_DESARROLLO.md no se modificó por su prohibición expresa.
- Se continuó M1 inspeccionando los dos avisos triangulares de modulo1.html; QA-VIS-041 registra clasificación contextual pendiente. Sin cambios productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / continuidad M1 tras registro de bloqueos
- Se inspeccionaron los dos avisos triangulares de modulo1.html; ambos usan warning_icon.png amarillo. QA-VIS-041 mantiene pendiente la clasificación contextual; Add-a-Fuse sigue cuestionado en QA-VIS-024.
- Sin cambios productivos. M1 abierto; M2 bloqueado.


## 2026-12-07 — QA-VIS-041, avisos triangulares M1
- Se registró que los dos avisos de M1 1.2 utilizan el triángulo amarillo. La clasificación final queda pendiente según consecuencia técnica; Add-a-Fuse sigue cuestionado por QA-VIS-024. No se modificó código productivo.


## 2026-12-07 — ampliación de pruebas Beta M1
- Se añadieron verificaciones específicas de tabla 1.2.10, glosario, acordeones, navegación por hash, sincronización del panel y triángulos. Permanecen pendientes de ejecución en navegador real.
- Inspección estática de main.js/navigation.js/CSS confirma estructura y lógica declarada, pero no sustituye la prueba interactiva. QA-VIS-033 sigue abierto.


## 2026-12-07 — actualización del plan MAN-QA-VISUAL-FUNCIONAL-002
- Se incorporó el nuevo registro de bloqueos y el procedimiento de continuidad; QA-VIS-041 y los controles Beta M1 quedan reflejados en el plan. Sin cambios productivos.


## 2026-12-07 — continuación M1 QA-VIS-042 a QA-VIS-044
- Se inspeccionaron renders fuente PDF p.33, Word Parte III p.4 y Word Parte VII p.56 desde el artefacto 16094590575. Se documentó la composición de las figuras de batería, el alcance de diagnóstico de alternador y la clasificación contextual del aviso de ubicación.
- QA-VIS-042/043/044 agregados a la auditoría única; pruebas Beta y plan actualizados. Sin cambios a código, recursos o fuentes.


## 2026-12-07 — QA-VIS-045, automatización de navegación M1
- Se descargó y revisó el artefacto 16076068382 del run 47858867300. report.md confirma 230/230 PASS, incluidos deep links, acordeón, retorno al índice, teclado y autoavance contextual M1.
- QA-VIS-045 agregado al informe único; Pruebas Beta y plan separan los controles automatizados de los pendientes manuales. QA-VIS-001 sigue abierto. Sin cambios productivos.


## 2026-12-07 — QA-VIS-046 y actualización responsive M1
- Se descargó y analizó el artefacto responsive 16077667877. El reporte marca FAIL (149 ejecuciones, 34 incidencias), sin errores de consola. M1 no tiene fallos de carga ni overflow global en ocho viewports; QA-VIS-033 sigue confirmado por compresión visual de tabla y mensaje de scroll sin scroll interno.
- Se separaron señales automatizadas de defectos confirmados en M4/M7/M11; todos requieren cotejo directo con las fuentes antes de cambios.


## 2026-12-07 — QA-VIS-047, accesibilidad automatizada M1
- Se descargó y revisó artifact 16077167032 del run 47858867300. M1 obtuvo cero violaciones axe-core e incomplete en 390/1366 px. El job general queda REVIEW por hallazgos en otros módulos; no se atribuyen a M1.
- QA-VIS-047, Beta y checkpoint actualizados. Sin cambios productivos.


## 2026-12-07 — QA-VIS-048, cotejo visual de competencias y glosario M1
- Comparados los renders PDF pp.7–8 y Word Parte I pp.8–9 con capturas web M1 390/1440. Se documentó la estructura visual de 1.3 y 1.4 y se confirmó visualmente el contexto de QA-VIS-002/003.
- Se reutilizaron artefactos existentes; no se modificaron fuentes ni código productivo.


## 2026-12-07 — QA-VIS-049, cotejo visual de presaberes M1
- Comparados PDF p.6, Word Parte I p.7 y capturas web 390/1440. Se confirma visualmente la ampliación y diferencia terminológica de 1.1.2 ya registrada en QA-VIS-004.
- No se modificó código ni fuentes.


## 2026-12-07 — QA-VIS-050, cotejo visual M1 1.2.1–1.2.10
- Se inspeccionaron directamente los renders PNG de PDF pp.32–33 y Word Partes III, VI y VII, además de la captura Chromium móvil 390 px completa por tramos y referencia de escritorio 1440 px.
- Se documentó qué material fuente pertenece a preinstalación, arnés, fusibles, relés y diagnóstico, evitando clasificar como omisiones de M1 figuras de otros contextos.
- Se confirmó visualmente la deficiencia responsive de la tabla 1.2.10 ya registrada en QA-VIS-033. Add-a-Fuse queda pendiente de validación técnica.
- Se actualizaron informe único, tareas, Beta, plan y checkpoint. Sin cambios productivos ni modificaciones a main.


## 2026-12-07 — QA-VIS-051, cotejo visual de la introducción general M1
- Comparados PDF p.5, Word Parte I p.6 y capturas web M1 390/1440 px.
- Se confirma conservación de los cuatro párrafos y su orden, junto con fragmentación de palabras mediante guiones en cortes de línea en la web, especialmente móvil.
- Hallazgo incorporado al informe único, checkpoint, tareas, Beta y plan. No se realizaron cambios productivos.


- Se amplió QA-VIS-051 mediante inspección de las capturas M1 a 320/360/390/430/768/1024/1440 px; el patrón de fragmentación aparece en los siete anchos, más evidente en 320/360 px. Sin cambios productivos.


## 2026-12-07 — QA-VIS-052, incorporación de fuente HTML original del PDF
- Localizado `documentos/fuentes/manual/manual.html` en `documentos/fuentes/manual/`, con 115 páginas y PNG asociados. Verificada la combinación de imagen de página y texto HTML posicionado.
- Se inspeccionaron visualmente portada y páginas 9–10; se comprobó que páginas 5–8 tienen contenido textual en HTML aunque su PNG sea blanco. Se documentó método alternativo para consultar páginas/imágenes ante fallas de render.
- La fuente se utilizará solo como referencia visual/contenido; no se copiará su diseño ni se sustituirá el manual web actual. Sin cambios productivos.


## 2026-12-07 — QA-VIS-053, diferencia de jerarquía y numeración de M1
- El HTML fuente convertido presenta presaberes 1.1–1.4 en p.6, competencias bajo 2.1 en p.7 y glosario como capítulo 3 en p.8; la web reorganiza estos contenidos como 1.1.1–1.1.4, 1.3 y 1.4.
- Se registró diferencia de jerarquía/numeración y se dejó pendiente determinar prevalencia con PDF/Word vigentes. Se comprobó que p.5–8 no contienen imágenes de contenido y que p.9 sí contiene cuatro GPS rotulados (Parte II).
- Sin cambios productivos; auditoría observacional.


## 2026-12-07 — QA-VIS-053, control cruzado de rutas del PDF
- Se verificó que `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` apuntan al mismo blob SHA; no son versiones distintas.
- QA-VIS-049 confirma que PDF p.6 y Word Parte I p.7 contienen los cuatro temas en el mismo orden, pero su registro no explicita la numeración individual. Se mantiene abierta la diferencia observada entre HTML convertido y web sin atribuir prevalencia ni afirmar divergencia PDF/Word.
- Auditoría observacional; sin cambios productivos. M1 sigue abierto y M2 bloqueado.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-054
- Se amplió el cotejo de M1 1.2.8–1.2.10 con las páginas 5–9 del HTML fuente convertido y el marcado/CSS vigente.
- Se clasificaron las tres subsecciones como ampliaciones web sin figuras equivalentes en páginas fuente 5–8; la p.9 inicia Parte II y sus imágenes no deben trasladarse a M1.
- Se mantuvieron abiertos QA-VIS-033 (tabla sin scroll interno real), QA-VIS-024 (Add-a-Fuse) y QA-VIS-044 (clasificación roja del aviso de ubicación). Sin cambios productivos ni pruebas de navegador nuevas.


## 2026-12-07 — QA-VIS-055 / QA-VIS-056: cierre visual M1 e inicio M2
- Se registró QA-VIS-055: M1 cerrado como auditoría visual tras completar cotejos de introducción, presaberes, competencias, glosario, fundamentos eléctricos y referencia HTML. Las incidencias existentes permanecen abiertas para una fase independiente de corrección.
- Se registró QA-VIS-056: comparación visual inicial de páginas fuente 9–13 y recursos de imagen de M2. Se anotaron agrupación/orden de unidades descontinuadas, diferencia de acercamiento de etiquetas GV300 y correspondencias de conectores, mapa de pines, GV58 B1 y GV75W.
- Las imágenes fuente manual011.png–manual013.png ya están disponibles y fueron inspeccionadas. No se dispone de captura Chromium M2; posición web y responsive siguen pendientes. Sin cambios productivos.


## 2026-12-07 — QA-VIS-057: auditoría visual de periféricos M2
- Se compararon las imágenes fuente manual055/056 y manual084–090 con el inventario visual de M2.
- Se confirmó que los cuatro sujetos del botón de pánico están presentes, pero el orden DOM de los tres primeros difiere de la secuencia fuente.
- Se registraron omisiones de imágenes/diagramas en antena externa, micrófono, parlante, buzzer y sensores de temperatura/combustible. No se modificó el HTML ni se incorporaron recursos.
- La posición responsive de M2 queda pendiente por falta de captura Chromium renderizada.


## 2026-12-07 — QA-VIS-058: refinamiento de recursos GV300/GV58 en M2
- Se confirmó que las dos vistas de etiquetas GV300W/GV300LAU están presentes como recursos web separados; se corrige la sospecha provisional de QA-VIS-056.
- Se identificó que las imágenes de arnés GV300/GV58 corresponden a la sección fuente de ensamble de arnés (p.40), aunque aparecen dentro del bloque de modelos M2.
- Se registró la ambigüedad visual del arnés GV58 con portafusible 5A junto al texto fuente de ausencia de fusible aéreo. Sin cambios productivos.


## 2026-12-07 — QA-VIS-059: jerarquía y tablas de M2
- Se registró la diferencia entre la jerarquía de fuente p.9 y la distribución web en acordeones 2.1/2.2.
- Se compararon las tablas fuente de p.11–13 con listas/diagramas web; se verificó que los pines 1–16 GV300 aparecen enumerados, por lo que el hallazgo se limita a cambio de formato/jerarquía.
- Sin captura Chromium M2; no se evaluó maquetación responsive. Sin cambios productivos.


## 2026-12-07 — QA-VIS-060: cotejo detallado de periféricos M2
- Se inspeccionaron visualmente las páginas fuente manual084–manual090 y se compararon con M2 2.3.2–2.3.6.
- Se registraron diferencias textuales de antena, micrófono (asignación rojo→pin 1 MICP y dorado→pin 2 AGND), parlante y sensor de temperatura, además de contenido CAN/BCM añadido en el apartado de sensor de combustible sin correspondencia en ese pasaje fuente.
- Se documentaron las fotografías, diagramas y triángulos amarillos ausentes de los bloques web. Sin cambios productivos ni captura Chromium.


## 2026-12-07 — QA-VIS-061/062: botón de pánico y modelos/pines M2
- Se cotejó el texto de botón de pánico con páginas 55–57 y se registraron condensaciones y referencia de color naranja añadida.
- Se confirmó diferencia de color en pin 10 GV300 (fuente morado/línea blanca; web morado/línea negra) y omisión de los puntos de conexión del pin 6.
- Se registraron omisiones de precauciones GV58 y discrepancia entre fuente y web sobre empalmes del conector GV75W. Pendiente validación técnica independiente; sin cambios productivos.


## 2026-12-07 — QA-VIS-063: escala de triángulos amarillos M2
- Se cotejaron los marcadores de precaución de las páginas fuente 12–13 con los avisos GV58/GV75W de M2.
- El CSS web fija `.warning-icon` en 34×34 px; los triángulos fuente ocupan aproximadamente 75–80 px sobre página de 918 px y aparecen junto a marcos horizontales. Se registró diferencia estática de escala/tratamiento; sin captura Chromium ni cambios de CSS.


## 2026-12-07 — QA-VIS-064: trazabilidad del bloque de configuración estándar M2
- Se buscó el contenido de «Configuración de instalación estándar» en todo el HTML fuente convertido; no se encontraron coincidencias de las indicaciones de medidas, corte diagonal o longitud de reserva.
- Se registró como contenido añadido sin trazabilidad localizada, pendiente de cotejo DOCX. No se modificó el bloque.


## 2026-12-07 — QA-VIS-065: cotejo de micrófono y parlante M2
- Se compararon las páginas fuente 10–14 con M2 2.3.3–2.3.4. Se registró omisión de la asignación de micrófono rojo→MICP pin 1 y dorado→AGND pin 2, diferencia en el requisito de ocultamiento y ampliación de la redacción de autorización/confidencialidad.
- Se confirmó que M2 conserva las asignaciones fuente del parlante (rojo/positivo, negro/GND, blanco/pin 9, azul/pin 10) y los criterios principales de ubicación.
- No se modificó código ni recursos.


## 2026-12-07 — QA-VIS-066: figuras de periféricos M2
- Comparadas páginas fuente 14–15 con M2 2.3.4–2.3.6. Se identificaron cuatro figuras sin referencia web: ubicación del parlante, buzzer, conjunto de sensor de temperatura y sensor de nivel de combustible.
- Se precisó la diferencia entre ilustración didáctica y fotografías de componentes. No se modificaron recursos ni HTML.


## 2026-12-07 — QA-VIS-067: buzzer y sensores M2
- Se cotejaron las secciones 2.3.5–2.3.6 con fuente p.15. Se confirmó conservación del pinout de buzzer, módulo/configuración de temperatura y compatibilidad/variabilidad del sensor de combustible.
- No se detectaron omisiones textuales sustantivas en estos apartados; las figuras ausentes siguen registradas en QA-VIS-066. Sin cambios productivos.


## 2026-12-07 — QA-VIS-068: secuencia de figuras de modelos GPS M2
- Se compararon las figuras fuente p.9–10 con los recursos web de identificación de modelos. Se registró inversión del orden visual CalAmp/GMT100 en p.9; los cuatro modelos de p.10 están representados.
- Sin cambios de HTML ni recursos.


## 2026-12-07 — QA-VIS-069: cotejo DOCX de configuración estándar M2
- Revisadas las extracciones textuales de las siete partes DOCX originales (artefacto run 47842603679; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19).
- No se localizaron las instrucciones generales de medir antes de cortar, cortar en diagonal conductores no utilizados ni conservar longitud de reserva.
- La coincidencia de Parte IV, párrafo 155, se limita al cable del botón de pánico y no respalda el bloque general.
- Sin cambios productivos.


## 2026-12-07 — QA-VIS-070: cierre de inspección visual renderizada M2
- Se renderizaron 15 páginas del HTML convertido del PDF (índices 9–13, 55–57 y 84–90) con Chromium a 918×1188 px, y Word Parte I páginas 10–15 a 1102×1426 px mediante LibreOffice/PyMuPDF.
- Se capturó M2 web a 390×844, 768×1024 y 1366×900. Los cuatro acordeones quedaron expandidos; 21 imágenes cargaron; no hubo imágenes rotas, alt ausentes, overflow horizontal ni errores JS/consola.
- Se confirmó solapamiento del botón sticky «Contenido» con el encabezado 2.3.6 en móvil y tablet. Se mantienen los hallazgos de orden CalAmp/GMT100, tablas de pines, botón de pánico y ausencia de figuras periféricas ya trazados.
- Se registró que 2.4 CAN/LIN no tiene sección fuente equivalente identificada; la fuente solo contiene menciones aisladas de CAN/BCM en otros contextos.
- Artefactos: run 47936007594; web ID 16112901093 (SHA-256 b6ea22f2a0f6e6485bb699a22c8eb6e645f7756ed009159613704b49e46ccfed); Word ID 16111492718 (SHA-256 7d69d53b6188fc4ce9fb08e245c7d6a4945586aec7daef0e778e5f03510f6a84).
- M2 queda cerrado en fase observacional. No se modificó código, contenido ni recursos productivos; las correcciones quedan para fase posterior autorizada.


## 2026-12-07 — QA-VIS-071: evidencia renderizada inicial de M3
- Se renderizaron 16 páginas del HTML convertido del PDF (pp.20–35) y Word Parte II (párrafos 155–259, páginas Word 6–15).
- Se capturó M3 web a 360, 390, 768 y 1366 px. Los 38 recursos de imagen cargaron, sin errores JS/consola ni overflow; tres alt vacíos son iconos decorativos de advertencia.
- Se confirmó que las fotografías reales de baterías están presentes en una imagen compuesta; se cierra la ausencia reportada en QA-VIS-013. Se mantiene QA-VIS-042 por el orden distinto de fotografías y diagramas.
- Se registraron el solapamiento sticky con 3.1.6.1, las tarjetas de procedimiento estrechas en móvil y diferencias de secuencia/voltaje/Smart Key.
- Workflow run 47937089125; web ID 16111408977, SHA-256 bcd047a033bfba4dae30569e7733071d1d2855d9ef2528695ab0b99923b9f5c5; Word ID 16112502131, SHA-256 159541c9bc6ddbe3c2aa2724d7784dbbcfbd70e8dce6f6440e4162277642dda6.
- M3 permanece en curso; no se modificó código, contenido ni recursos productivos.


## 2026-12-07 — QA-VIS-072: cierre visual M3 y continuidad M4
- M3 queda cerrado en la fase observacional tras renderizar PDF/HTML pp.20–35, Word Parte II párrs.155–259 y web a 360/390/768/1366 px.
- Se confirmó que las fotos reales de baterías están presentes en la imagen compuesta; QA-VIS-013 se cierra. QA-VIS-042 permanece por el orden distinto de fotos/diagramas.
- Se verificó que las imágenes de ratchet/llaves métricas/palanca y cable coaxial/fibra óptica están representadas en M5; no son omisiones globales. La imagen del relé general 12/24 V no se localizó en M3/M4/M5 y queda pendiente.
- Se mantienen diferencias técnicas de Smart Key/voltaje y de secuencia de procedimiento, documentadas en QA-VIS-010/011/012.
- Siguiente etapa: M4, arnés, conexiones, empalmes, terminales y periféricos. No se modificó el manual web.


## 2026-12-07 — QA-VIS-073: cierre visual M4 y continuidad M5
- Se renderizaron 26 páginas HTML/PDF (índices 10–12, 35–50 y 84–90), 14 páginas Word (Parte III párrs.194–236 y Parte IV párrs.21–138) y M4 web a 360/390/768/1366 px.
- Resultados web: cinco acordeones expandidos, 24 imágenes cargadas, cero rotas, cero alt ausentes, cuatro alt vacíos decorativos, cero overflow y cero errores JS/consola.
- Se confirma solapamiento sticky en el encabezado de distribución/tendido en móvil/tablet.
- QA-VIS-014/015/016 se revalidan: contradicción de soldadura para micrófono, sección 4.5 sin imágenes/pinouts/ubicación de periféricos y afirmación «Norma Técnica» Western Union sin referencia.
- M4 queda cerrado en fase observacional; no se modificó el manual web.
- Siguiente etapa: M5, seguridad y herramientas; revalidar QA-VIS-016/017/018.


## 2026-12-07 — QA-VIS-074: cierre visual M5 y continuidad M6
- Se renderizaron PDF/HTML pp.14–20 (7 páginas), Word Parte II párrs.1–151 (páginas 1–5) y M5 web a 360/390/768/1366 px.
- Resultados: cuatro acordeones, 33 imágenes cargadas, cero rotas, cero alt ausentes, cinco alt vacíos decorativos, cero overflow y cero errores JS/consola.
- QA-VIS-016 se confirma: medidas Torx/hex/sockets y ejemplo Ford Escape 2008–2012 no aparecen en las fuentes.
- QA-VIS-017 se confirma como discrepancia intermodular: M5 sigue la fuente p.15 sobre brillo aproximado; M3 presenta una restricción distinta.
- QA-VIS-018 se cierra como no duplicación sustantiva: M4/M5/M6 presentan contenidos complementarios.
- M5 queda cerrado en fase observacional; siguiente módulo M6, desmontaje, desinstalación y reactivación.


## 2026-12-07 — QA-VIS-075: cierre visual M6 y continuidad M7
- Renderizados PDF/HTML pp.100–108, Word Parte VII párrs.555–721 (páginas principales 22–28) y web M6 a 360/390/768/1366 px.
- Resultados: siete acordeones, dos imágenes, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow y cero errores JS/consola.
- QA-VIS-019/020 confirmados: falta método/figura del botón de pánico y umbral de un mes/condición REC. QA-VIS-021 se cierra por respaldo en PDF pp.25–28.
- M6 cerrado en fase observacional; siguiente etapa M7, señales y relés.


## 2026-12-07 — QA-VIS-076: cierre visual M7 y continuidad M8
- Se renderizaron 33 páginas HTML/PDF, 39 páginas Word (Partes III/IV/V/VI) y M7 web a 360/390/768/1366 px.
- Resultados: cinco acordeones, 53 imágenes cargadas, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow/errores, seis iframes (cuatro IDs únicos).
- Los reproductores se ven negros en las capturas automatizadas, aunque existen enlaces alternativos a YouTube; reproducción real pendiente de verificación.
- Sticky se solapa en móvil/tablet y las galerías dejan espacios verticales excesivos. Se confirma trazabilidad de modelos/relés y se cierra la brecha del relé general 12/24 V (QA-VIS-072) por imágenes en M7.
- M7 queda cerrado en fase observacional; siguiente etapa M8, configuración y diagnóstico.


## 2026-12-07 — QA-VIS-077: cierre visual M8 y continuidad M9
- Se renderizaron PDF/HTML índices109–115 (7 páginas) y M8 web a 360/390/768/1366 px.
- Resultados: cuatro acordeones, tres tablas, tres iconos de advertencia, cero imágenes rotas, cero alt ausentes, cero overflow y cero errores JS/consola.
- La tabla principal usa scroll horizontal con aviso visible; el sticky se solapa con el encabezado inicial en móvil/tablet.
- M8 coincide con el capítulo fuente X «Revisión por falla»; no se identificó DOCX específico.
- M8 queda cerrado en fase observacional; siguiente etapa M9, casos especiales.


## 2026-12-07 — QA-VIS-078: M9 cerrado y M10 iniciado
- Renderizados Word Parte VI párrs.23–75 y Parte VII párrs.555–721; PDF/HTML índices100–108 como contexto M6; web M9 a 360/390/768/1366.
- Cinco acordeones, tres iconos cargados, cero imágenes rotas, cero overflow y cero errores JS/consola. Sticky se superpone en móvil/tablet.
- 9.2 solo contiene un enunciado de caso de parabrisas térmico, sin desarrollo ni fuente Word localizada. Se registra como sección incompleta.
- 9.3 coincide sustancialmente con la lista de modelos restringidos en Word Parte VI. 9.4 y 9.5 amplían contenidos resumidos en M6; no son duplicaciones completas.
- Word Parte VII p.22–23 explica seguir el cable del botón de pánico hasta el arnés GPS; la web solo indica que puede ayudar a localizarlo. Omisión parcial registrada.
- M9 queda cerrado observacionalmente. M10 inicia con investigación de fabricantes, glosario y control documental.
- Artefactos: web 16114372972 (SHA-256 59ad863d2f36a16ad3581dc92bdf8fdd61a969d183bc4e6421729555cf5d40f3); Word 16116056979 (SHA-256 c90f361c7db155ea5e214e0ff015e7c366eb8aa1e122d3741c1fc34e73363dc6).


## 2026-12-07 — QA-VIS-079: M10 cerrado y M11 iniciado
- Renderizados índices PDF/HTML 66–73 y 94–98 como contexto (13 páginas) y web M10 en cuatro viewports.
- Cinco acordeones, cero imágenes, cero overflow y cero errores JS/consola. Sticky se superpone en móvil/tablet; el glosario ocupa 4466 px a 360 px.
- Los índices PDF renderizados corresponden a contenido M7 y no respaldan directamente M10. No se identificó DOCX/PDF específico para fabricantes, glosario o control documental.
- M10 queda cerrado con alcance limitado por ausencia de fuente directa. M11 inicia con las fuentes dedicadas GPS Tracker ST.pdf y GPS Tracker ST.docx.
- Artefacto M10 16114089500, SHA-256 69522a2e7f3aabc748fd3f2f9ef3c0dc86ead98189583f7004d837f64f519144.


## 2026-12-07 — QA-VIS-080: M11 cerrado y M12 iniciado
- Renderizados GPS Tracker ST.pdf (2 páginas) y GPS Tracker ST.docx (3 páginas, página 2 en blanco); M11 web en cuatro viewports.
- Tres acordeones, tres imágenes cargadas, cero rotas, cero overflow y cero errores JS/consola. Sticky se solapa en móvil/tablet.
- Confirmado pinout: 86 rojo +12 V constante, 85 negro GND, 30 verde y 87a azul no se utilizan. La tabla web coincide, pero el diagrama web no muestra la referencia al pin 87a azul que sí aparece en PDF.
- Coinciden prefijo R2 en IMEI/SIM, campos Serie 1/2 y pruebas con monitoreo limitadas a ubicación.
- Defecto HTML: aparece «\\n» literal antes de la primera figura. M11 queda cerrado observacionalmente; M12 inicia con Dashcam JC371.
- Artefacto 16116104021, SHA-256 91026bdfda8f54b2bcf1bed03733af82ff76abb54b24368303391958a79edf63.

## 2026-12-07 — QA-VIS-088: cierre de auditoría visual M12 y corrección del identificador de capturas
- Se renderizaron Dashcam_JC371_Manual_v2.pdf (15 páginas), Dashcam_JC371_Manual_v2.docx (16 páginas convertidas) y M12 web en 360/390/768/1366 px.
- Se expandieron 19 acordeones; 29 referencias de imagen (28 WebP únicos), 0 rotas, 0 alt ausentes/vacíos, 0 overflow horizontal, 0 errores JS/consola y 0 solicitudes fallidas.
- Se registraron QA-VIS-081–087: tabla de operación agrupada bajo accesorios, colores LED incorrectos, marcadores de paso duplicados, pares de imágenes fuente apilados, figura de comunicación celular duplicada/pixelada con texto alt repetido, encabezado 4.7 desplazado y solapamiento sticky.
- M12 queda cerrado en fase observacional. No se modificó HTML, CSS, contenido ni imágenes productivas.
- Se corrigió únicamente el auxiliar `scripts/qa/visual-m12.cjs`: nombres de captura `m11-*` pasan a `m12-*`. La lógica de navegación/captura y las rutas no cambian. Respaldo exacto previo conservado fuera del repositorio durante el cambio.
- Evidencia inicial: run 47946450268, artifact 16116716375, SHA-256 8cf1462c565f5428f786b152caf6ab5869191cb1670870ce635a00a93c400f46. Se ejecutará nuevamente el workflow tras el cambio del auxiliar.

## 2026-12-07 — QA auxiliar M12 revalidado y continuidad de backlog
- `scripts/qa/visual-m12.cjs`: dos prefijos de salida `m11-` cambiados a `m12-`; diff revisado contra respaldo temporal exacto y `node --check` PASS.
- GitHub Actions run 47948110709 SUCCESS; cuatro capturas M12, cero fallos; artifact 16116703377, SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1.
- QA-VIS-089 registra colisiones históricas de IDs 016, 023, 024 y 031 y establece alias de desambiguación sin reescribir registros previos.
- Próxima fase: consolidar/priorizar backlog correctivo sin tocar producción hasta autorización expresa.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: matriz inicial del backlog M1–M12
- Se creó `Matriz_backlog_correctivo_M1-M12.md` con grupos P1–P4, referencias QA, dependencias técnicas, fuentes no localizadas y controles Beta.
- Se mantuvo la fase en análisis/planificación: no se modificó HTML, CSS, JavaScript, contenido ni recursos productivos.
- Se registró que las decisiones técnicas de pines, alimentación, soldadura, medición de voltaje y prevalencia PDF/DOCX requieren validación autorizada antes de proponer cambios.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: lista de cambios atómicos por archivo
- Se creó `Lista_cambios_atomicos_MAN-QA-CORRECTIVO-001.md`, que desglosa los hallazgos por archivo, referencias QA, dependencias técnicas y orden sugerido de lotes.
- No se editó ningún archivo productivo. La fase permanece en análisis y planificación, pendiente de validación del responsable y autorización expresa.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: lotes y dependencias definidos
- Se documentaron lotes 0–4: decisiones técnicas; modelos/conexiones; contenido/medios; UX compartida; aceptación Beta.
- Se actualizó Tareas_activas_51.md: matriz, lista atómica y lotes propuestos completados como planificación. La ejecución de cualquier lote sigue bloqueada hasta autorización expresa.

## 2026-12-07 — QA-VIS-090 y reconciliación de tareas heredadas
- Se documentó la contradicción de ubicación de montaje JC371 (QA-VIS-090) y se incorporó a matriz, lista atómica, plan y Beta.
- Se reconciliaron planes previos: UX013/lector de pantalla, revisión manual de grupos de imágenes, privacidad de image11, estado de MAN-UX-EDT-141 y recursos OEM M10 pendientes.
- Se confirmó como cerrada la corrección MAN-UX-SAFETY-011 mediante MAN-UX-IGN-SAFE-012 y la migración segura MAN-ELECTRICAL-CONTENT-102; no reabrir tareas completadas.
- No se modificó producción.

## 2026-12-07 — MAN-QA-CORRECTIVO-002: backlog ejecutable y plan por fases
- Se creó `Backlog_ejecutable_QA_VIS_001-090.md` con paquetes de tareas atómicas, acciones, archivos, dependencias y criterios de aceptación.
- Se creó `Plan_MAN-QA-CORRECTIVO-002.md` con fases 0–7, orden de ejecución, gates y próxima tarea.
- Se creó `Tareas_activas_52.md` y se actualizó el registro maestro para apuntar a la nueva tarea vigente.
- Se distinguieron hallazgos accionables de registros de evidencia/cierre; se conservaron alias históricos de QA-VIS-016/023/024/031.
- No se modificaron archivos productivos ni fuentes Word/PDF. Próxima tarea: MAN-CORR-A02, corrección sticky/encabezados tras inspección y respaldo.

## 2026-12-07 — Ajuste de trazabilidad individual QA-VIS-001–090
- Se reemplazó la tabla de rangos por una asignación individual para cada identificador QA-VIS-001–090.
- Se preservaron alias de identificadores históricos duplicados y se separaron defectos accionables de registros de evidencia/proceso/cierre.
- Próxima tarea: MAN-CORR-A02 — inspección y corrección focalizada del sticky/encabezados en móvil/tablet.

## 2026-12-07 — Inicio MAN-CORR-A02: auditoría focalizada sticky/encabezados
- Archivos auditados: `assets/css/style.css` (línea 1, 17, 108), `assets/js/navigation.js` (navegación por hash y scrollIntoView, líneas 145–180) y estructura común de módulos 1–12.
- Causa identificada: el control sticky móvil/tablet ocupa la franja superior; los destinos internos se alinean al inicio del viewport y no reservan margen suficiente.
- Se creó `Auditoria_MAN-CORR-A02.md`, `Plan_MAN-CORR-A02.md` y `Tareas_activas_53.md`.
- No se modificó código productivo en el commit de inicio. Próximo: respaldo exacto de style.css y aplicación del offset CSS focalizado.

## 2026-12-07 — MAN-CORR-A02: offset de navegación sticky en móvil/tablet
- Archivo: `assets/css/style.css`, dentro de `@media(max-width:850px)`; añadido `scroll-margin-top:4.5rem` para encabezado del módulo, destinos con ID dentro de main y acordeones.
- Respaldo exacto SHA: `1f0e46677acdb6e7dc0b67785c6d57c8e278d8d7`. Comparación PASS: única regla añadida, 376→377 líneas.
- Code Review estático PASS. No se alteró JavaScript, HTML ni comportamiento desktop.
- Inspección visual de navegador pendiente por falta de previsualizador en el entorno; no se declara aceptación visual.
- Próxima tarea: MAN-CORR-A01 después de completar la verificación visual pendiente de A02.

## 2026-12-07 — Ajuste de offset y previsualización MAN-CORR-A02
- `assets/css/style.css`: `scroll-margin-top` ajustado a 3.5rem; combinado con el `scroll-padding-top:1rem` existente, el offset total es 4.5rem (72 px).
- Respaldo exacto de la versión previa al ajuste: SHA `2510eada9bc11e611aa96cc702240232b2c661c9`; el ajuste modifica un único valor.
- Mockup local focalizado probado con Playwright 1.57.0/Chromium 144.0.7559.96. Targets accordion/panel/heading en 360, 390, 768 y 1366 px: cero intersecciones; capturas 390 y 768 inspeccionadas.
- El mockup no representa el sitio completo. La validación integrada queda pendiente porque el navegador no pudo acceder a GitHub por falta de resolución de red.
- Próxima tarea: MAN-CORR-A01.

## 2026-12-07 — Inicio MAN-CORR-A01: sincronización de navegación activa
- Auditoría de `assets/js/navigation.js`: el estado `aria-current` depende solo del hash; no hay sincronización con scroll manual.
- Se confirmó que el índice contiene enlaces a doce módulos y subenlaces M3; la futura lógica debe filtrar pathname actual y mantener IDs dinámicos.
- Se crearon `Auditoria_MAN-CORR-A01.md`, `Plan_MAN-CORR-A01.md`, `Tareas_activas_54.md`; maestro actualizado.
- Se corrigió la documentación A02 para reflejar `scroll-margin-top:3.5rem` más `scroll-padding-top:1rem`; mockup PASS en cuatro viewports, validación integrada pendiente.
- No se modificó `navigation.js` en el checkpoint de inicio. Siguiente paso: respaldo exacto e implementación del observador.

## 2026-12-07 — MAN-CORR-A01: sincronizar enlace activo con desplazamiento
- Archivo: `assets/js/navigation.js`; se añadió observación de destinos del módulo actual con IntersectionObserver y fallback pasivo con requestAnimationFrame.
- `updateActiveLink()` ahora filtra por pathname y hash; `setActiveLink()` centraliza aria-current. No se altera hash/history durante scroll manual.
- Respaldo exacto SHA `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`; diff revisado y Code Review estático PASS.
- Mockup Playwright/Chromium: scroll a acordeones y subencabezado M3 en 390/768/1366; enlace correcto activo, otros módulos excluidos, hash intacto. Fallback probado en 390/1366. Capturas inspeccionadas.
- Integración del sitio completo pendiente por falta de red en navegador local.
- Próxima tarea: MAN-CORR-A03 — tabla eléctrica M1.

## 2026-12-07 — Inicio MAN-CORR-A03: tabla eléctrica M1 y hints
- Se auditó M1 §1.2.10 y el glosario, reglas de tabla/hint y el script común main.js.
- Se confirmó que M1 no aplica table-scroll--wide, aunque CSS ya define min-width 520 px para ese modificador; el hint actual se muestra por breakpoint, no por overflow.
- Se inspeccionaron los hints de M8, M10 y M11 y se confirmó que los doce módulos cargan main.js; el helper común debe medir el overflow real.
- Se crearon Auditoria_MAN-CORR-A03.md, Plan_MAN-CORR-A03.md, Tareas_activas_55.md; se actualizó el backlog y maestro.
- No se modificó código productivo en este commit. Próximo: respaldos exactos y corrección acotada.

## 2026-12-07 — MAN-CORR-A03: tabla eléctrica M1 y hints por overflow
- modulos/modulo1.html: agregado table-scroll--wide al wrapper de §1.2.10; no se alteró el contenido.
- assets/css/style.css: el hint queda oculto por defecto y se muestra mediante .is-visible.
- assets/js/main.js: medición scrollWidth > clientWidth con ResizeObserver, fallback MutationObserver, resize y eventos de apertura/hash.
- Respaldos exactos: modulo1.html 3bc55e4f56c87630307653dba927d1b0a593c3c5; style.css c43d771820e375175d7332d7499e9215747cc9bc; main.js e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55.
- Mockup Playwright/Chromium PASS en 320/390/575/576/700/768/851/915/1366: hint visible solo con overflow real; glosario sin hint; página sin overflow. Fallback MutationObserver PASS.
- Validación integrada del sitio completo pendiente por falta de red en navegador local.
- Próxima tarea: MAN-CORR-A04.

## 2026-12-07 — Inicio MAN-CORR-A04: propósito y economía editorial M1
- Se confirmó que la excepción de alineación izquierda fue registrada como hallazgo pendiente, no como aprobación; se aplicará la norma de texto justificado.
- Se delimitaron cambios editoriales: título 1.3 más breve, conservar referencia a módulos concretos, retirar segunda oración metatextual de 1.3 y frase final genérica de 1.4; conservar contenido técnico y cuatro párrafos del propósito.
- Se crearon Auditoria_MAN-CORR-A04.md, Plan_MAN-CORR-A04.md y Tareas_activas_56.md; se actualizó el backlog y registro maestro.
- No se modificó código productivo en este commit. Próximo: respaldos exactos e implementación focalizada.

## 2026-12-07 — MAN-CORR-A04: alineación y economía editorial M1
- modulos/modulo1.html: título 1.3 acortado; referencia concreta a módulos conservada; metatexto redundante de 1.3 y frase final genérica de 1.4 retirados.
- assets/css/style.css: #m1-introduccion ahora usa text-align:justify, según la norma y sin excepción local no aprobada.
- Respaldos exactos: modulo1.html 7fc4a477d16c1226cf6201041f414b2a82ab8208; style.css 280911fcd324d01654477f3e0ff58c43c55da2fe.
- Cuatro párrafos de propósito y siete competencias permanecen intactos; Code Review PASS.
- Mockup Playwright/Chromium en 390×844 y 1440×1000: justificación correcta y sin overflow; sitio completo no disponible por red.
- Próxima tarea: MAN-CORR-A05.

## 2026-12-07 — Inicio MAN-CORR-A05: clasificación de avisos M1/M2
- Se clasificaron por consecuencia cinco avisos: M1 ubicación no universal (rojo); M1 Add-a-Fuse (pendiente de validación); M2 rango GV300, secuencia GV58LAU y conector GV75W (rojos).
- Se identificó diferencia dimensional de M2: icono fijo 34 px frente a 75–80 px en página fuente; se definió modifier exclusivo M2 de 34–80 px.
- Se crearon Auditoria_MAN-CORR-A05.md, Plan_MAN-CORR-A05.md, Tareas_activas_57.md; maestro y backlog actualizados.
- No se modificaron archivos productivos en este commit. Próximo: respaldos exactos y cambios puntuales.

## 2026-12-07 — MAN-CORR-A05: clasificación y escala de avisos M1/M2
- M1: el aviso «Importante: la ubicación no es universal» cambia al icono rojo warning_icon1.png. Add-a-Fuse queda amarillo y sin decisión final hasta validar QA-VIS-024.
- M2: los avisos GV300, GV58LAU y GV75W permanecen rojos y reciben modifier warning-icon--m2; CSS escala de 34 a 80 px según viewport.
- Respaldos exactos: modulo1.html 524820ae2892b78d71907f0699289ae87252eb54; modulo2.html 1a394d6806492ef0d2af3e1de8a9593eabf4a647; style.css 7187a219134437cd6afdc7ff4a1f1eb8d37e9bec.
- Code Review PASS. Mockup 390/768/1366: iconos 34/61.44/80 px, sin overflow, textos legibles.
- Integración visual del sitio completo pendiente por falta de red.
- Próxima tarea: MAN-CORR-A06.

## 2026-12-07 — Inicio MAN-CORR-A06: galerías y medios M7
- Se descargaron y revisaron artefactos QA web (16113249254) y Word (16114323798), incluidos PDF/Word renderizados.
- Se confirmó duplicación de m7_bloqueo_seguros_iconos.png; se mantendrá una sola figura suplementaria y los iconos individuales Lock/Unlock.
- Se identificaron grupos dinámicos de figuras M7 con relaciones de aspecto muy distintas; se definió apilado responsive en móvil/tablet y galería horizontal en escritorio.
- Se verificaron seis iframes, cuatro IDs únicos y cinco fallbacks reconocidos por URL youtube.com; el primer iframe carece de fallback. Se añadirá el sexto. Reproducción real no validada por captura.
- Se actualizó A02 para registrar el solapamiento sticky adicional observado en M7.
- Se crearon Auditoria_MAN-CORR-A06.md, Plan_MAN-CORR-A06.md y Tareas_activas_58.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldos exactos e implementación.

## 2026-12-07 — MAN-CORR-A06: galerías y videos M7
- modulos/modulo7.html: figura compuesta Lock/Unlock duplicada reducida a una; fallback añadido al primer iframe. Se conservan iconos individuales y seis videos.
- assets/js/image-layout.js: grupos formados solo por m7-source-figure reciben image-sequence--m7.
- assets/css/style.css: M7 apila secuencias en ≤850 px, imágenes con max-height40vh y object-fit:contain; escritorio horizontal con límite 40vh.
- Respaldos exactos: modulo7.html 337fb01e4a7752602aed660ff2178c0f8ba6f0e1; style.css 756bc8018217b265f1bde4e6722e504e0f0f0331; image-layout.js e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca.
- Mockup Playwright/Chromium con relaciones de aspecto fuente a 390/768/1366: sin overflow; galerías responsive; capturas revisadas.
- Seis iframes, cuatro IDs únicos y seis fallbacks; reproducción real pendiente de validación externa.
- Sticky M7 permanece bajo MAN-CORR-A02.
- Próxima tarea: MAN-CORR-B01.

## 2026-12-07 — Inicio MAN-CORR-B01: competencias de instalación M1
- Se descargaron y cotejaron el texto extraído y las páginas renderizadas de PDF p.7 y DOCX Parte I p.8; se confirmaron las omisiones/reemplazos en las siete competencias.
- Se definió restaurar títulos y detalles fuente y mantener las aclaraciones web únicamente como complemento.
- Se crearon Auditoria_MAN-CORR-B01.md, Plan_MAN-CORR-B01.md y Tareas_activas_59.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldo exacto y edición del acordeón 1.3.

## 2026-12-07 — MAN-CORR-B01: restituir competencias de instalación M1
- modulos/modulo1.html, acordeón 1.3: restaurados los siete títulos y detalles de PDF p.7/DOCX Parte I p.8.
- Se conservaron complementos actuales de seguridad y referencia al M5; no se agregaron procedimientos, valores ni pinouts.
- Respaldo: 53991a019d890830a71643bf825087b4d9dbe52f; archivo actualizado: 445240b1d1557297855a0a066de01fd8778be8c5.
- Code Review PASS; comparación fuente PASS; mockup 390/1366 PASS sin overflow.
- Próxima tarea: MAN-CORR-B02 — glosario y terminología M1.

## 2026-12-07 — Inicio MAN-CORR-B02: glosario y terminología M1
- Se cotejaron PDF p.8 y DOCX Parte I p.9 (párrafos 166–182); se confirmaron atributos omitidos en nueve definiciones y el cambio de «Ubicación (Pooling)» a «Consulta de ubicación».
- Se definió restaurar las 14 entradas fuente y conservar GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID como complementarias.
- Se crearon Auditoria_MAN-CORR-B02.md, Plan_MAN-CORR-B02.md y Tareas_activas_60.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldo exacto y edición de la tabla.

## 2026-12-07 — MAN-CORR-B02: restaurar glosario M1
- modulos/modulo1.html: restituidos los atributos fuente de las 14 definiciones y «Ubicación (Pooling)»; siete términos GNSS/telemática complementarios conservados al final.
- Se añadió table-scroll--wide al wrapper existente para activar el desplazamiento interno en móvil; no se modificó CSS/JS.
- Respaldo 445240b1d1557297855a0a066de01fd8778be8c5; archivo actualizado 4960333488d81084d8ddc3d23bafcb2032ca8fb8.
- Code Review PASS; mockup 390/768/1366 PASS, sin overflow de página; hint visible solo cuando hay scroll.
- Próxima tarea: MAN-CORR-B03 — resolver «Triangulación»/«Trilateración».

## 2026-12-07 — MAN-CORR-B03: decisión terminológica GNSS pendiente
- QA-VIS-004/049: fuente PDF/DOCX usa «Triangulación» y coordenadas latitud/longitud/altitud; web usa «Trilateración» y omite altitud en la frase.
- Se documentó que trilateración es el término técnico preciso para el cálculo basado en distancias; se propone conservar la precisión técnica y mencionar la terminología fuente.
- La tarea queda BLOQUEADA hasta aprobación del responsable; no se modifica HTML.
- Siguiente tarea ejecutable: MAN-CORR-B04, matriz de trazabilidad de ampliaciones eléctricas M1.

## 2026-12-07 — MAN-CORR-B04: matriz de trazabilidad de M1 1.2
- Se cotejaron las diez subsecciones con PDF y DOCX I–VII, usando extracción verificable artifact 16070121595.
- Se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación respaldado/parcial/ampliación no localizada.
- Se documentó como riesgo prioritario «Use siempre Add-a-Fuse», además de PWM, 0–12V, Ley de Ohm y P=V×I sin respaldo directo.
- Se aclaró que el panel 1.2 contiene una tabla y dos avisos; la segunda tabla de M1 es el glosario 1.4.
- No se modificó código productivo. Próximo: MAN-CORR-B05, cobertura de alternador PDF/DOCX.

## 2026-12-07 — MAN-CORR-B05: cobertura del alternador PDF/DOCX
- Se verificó que el PDF consolidado no contiene alternador/regulador/sistema de carga y que DOCX Parte VII ¶1266–1291 sí desarrolla el tema.
- La web M1 1.2.5 es una síntesis conceptual compatible con DOCX VII; las normas no definen precedencia entre PDF y DOCX cuando difieren.
- Se creó Decision_Alternador_B05.md y la tarea queda BLOQUEADA hasta decisión del responsable. No se modificó código ni fuentes.
- Siguiente tarea independiente: MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.

## 2026-12-07 — Inicio MAN-CORR-C04: orden y jerarquía M2
- Se cotejó DOCX Parte I p.9–13 y artifact visual QA 16112901093.
- Se confirmó que el PNG compuesto coloca CalAmp antes de GMT100; la fuente ordena GV55/GV100 → GV300 → GMT100 → CalAmp.
- Se definió reutilizar el PNG original con dos recortes CSS, mover las cuatro capacidades al inicio de 2.2 y ordenar las galerías según la fuente.
- Se verificó que los pinouts GV300 (16), GV58LAU (6) y GV75W (4) están completos en listas; se conservan por legibilidad móvil.
- Se crearon Auditoria_MAN-CORR-C04.md y Plan_MAN-CORR-C04.md; próximo: respaldo e implementación.

## 2026-12-07 — MAN-CORR-C04: reordenar jerarquía y figuras M2
- modulos/modulo2.html: clasificación/capacidades movidas al inicio; unidades descontinuadas, galería, protocolo, unidades actuales, figuras y funcionalidades en orden fuente.
- La galería obsoleta ahora muestra GV55/GV100 + GV300, GMT100 y CalAmp. El PNG compuesto original se reutiliza mediante dos recortes CSS; no se modificó el recurso.
- assets/css/style.css: estilos scoped de recorte proporcionales al alto editorial de 260px.
- Se conservaron listas/diagramas de pinout completos: 16 pines GV300, 6 GV58LAU y 4 GV75W.
- Mockup Playwright/Chromium 390/768/1366 PASS; sin overflow de página y con scroll interno de galerías.
- Próxima tarea: MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.

## 2026-12-07 — Inicio MAN-CORR-C05: botón de pánico y periféricos M2
- Se cotejaron QA-VIS-057/060/061/066/067 y páginas fuente manual055–056 y manual084–090.
- Botón de pánico: los cuatro recursos existen; orden DOM actual difiere de fuente. Se autoriza reordenar a redondo, rectangular, empalme e instalado.
- Antena, micrófono, parlante, buzzer y sensores: figuras fuente confirmadas ausentes en M2; no hay recursos individuales equivalentes en assets/images. Los PNG disponibles son páginas completas, por lo que la extracción fiel debe resolverse antes de publicar.
- Se crearon Auditoria_MAN-CORR-C05.md, Plan_MAN-CORR-C05.md y Tareas_activas_65.md; maestro y backlog actualizados.
- No se modificó código ni recursos productivos en este commit. Próximo: respaldo exacto y corrección acotada del orden del botón de pánico.

## 2026-12-07 — MAN-CORR-C05: orden de imágenes del botón de pánico M2
- modulos/modulo2.html respaldado (SHA 47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde).
- Secuencia corregida a pulsador redondo (_2), rectangular (_1), empalme (_3) e instalado (_4), conforme a manual055–056.
- Verificación estática PASS: imágenes/alt conservados; solo reordenamiento DOM, sin cambios técnicos.
- Figuras individuales faltantes de antena, micrófono, parlante, buzzer y sensores continúan pendientes de extracción fiel desde DOCX/PDF; C05 permanece abierta.

## 2026-12-07 — MAN-CORR-C05: habilitar extracción verificable de medios fuente
- Se localizó el extractor existente scripts/extraer_medios_fuentes.py y el workflow que publica docx-media-verified (221 medios verificados por tamaño/hash) con inventario/contexto.
- .github/workflows/extraccion-fuentes.yml ahora incluye modulos/modulo2.html como ruta de disparo; el siguiente commit usa [parity-only] para evitar integradores productivos.
- No se añaden imágenes en esta fase. Próximo: inspeccionar el artefacto y mapear los medios originales de periféricos M2.

## 2026-12-08 — MAN-CORR-C05: extracción verificada de figuras originales
- Se descargaron los artefactos docx-media-verified y fuentes-texto-trazabilidad del workflow 47840500125.
- Hojas de contacto e índice contextual permitieron identificar 14 medios originales únicos de Parte I/VI/VII para antena, micrófono, parlante, buzzer y sensores.
- Parte VI image24 es duplicado exacto de Parte I image8; se reutiliza una sola copia. Parte VII image6 no aparece como medio único verificado y se mantiene fuera hasta validar su diferencia.
- Se preparó scripts/integrar_perifericos_m2.py para validar hash Git de fuentes, SHA-256, dimensiones y formato, incorporar medios y actualizar registros en un commit.
- Workflow ahora valida e invoca el integrador con marcador dedicado y [parity-only].

## 2026-12-08 — MAN-CORR-C05: corrección del integrador de medios M2
- Se ajustó el localizador del cierre de los bloques HTML 2.3.2–2.3.6 a la indentación real, evitando inserciones fuera de sección.
- Se verificó que las variables CSS utilizadas existen y que el workflow ejecuta py_compile antes de la integración.
- Próximo: ejecutar/revisar workflow dedicado y QA visual responsive.

## 2026-12-08 — MAN-CORR-C05: corrección del integrador tras QA
- El primer run extrajo y verificó los medios sin errores; la integración se detuvo en git diff --check por una línea en blanco extra al final del changelog. No se publicó ningún archivo.
- Se corrigió la terminación del changelog y se ajustó el orden de figuras de micrófono para seguir la fuente.
- Próximo: reejecutar el integrador y revisar QA visual.


## 2026-12-08 — MAN-CORR-C05: incorporación de figuras originales M2
- 14 medios originales extraídos de DOCX Partes I, VI y VII con validación de hashes y dimensiones.
- Se incorporaron figuras de antena, micrófono, pinout MICP/AGND, ubicaciones, parlante, cableado, ubicación, buzzer y sensores.
- Se añadió galería responsive en 2.3.2–2.3.6; no se modificaron textos ni datos técnicos.
- Manifiesto de trazabilidad: Manifest_medios_MAN-CORR-C05.tsv.
- QA visual integrado pendiente antes del cierre final.

## 2026-12-08 — MAN-CORR-C05: 14 figuras originales incorporadas a M2
- Commit automático verificado: 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- Workflow extracción 47971849430 finalizó SUCCESS.
- Se integraron 14 recursos fuente originales en seis galerías para antena, micrófono, parlante, buzzer y sensores; manifiesto con SHA-256 y dimensiones.
- El orden de las cuatro figuras del botón de pánico coincide con la fuente.
- Sin cambios en textos técnicos, pinouts ni documentos fuente.
- Pendiente QA visual integrado en 390/768/1366 px; C05 sigue abierta.

## 2026-12-08 — MAN-CORR-C05: triggers QA para recursos gráficos
- qa-visual-manual.yml y qa-html5-manual.yml ahora ejecutan sus verificaciones también cuando cambian assets/images/**.
- Se evita que nuevas figuras o reemplazos de recursos queden sin validación automatizada.
- Próximo: revisar el run responsive/HTML5 sobre la integración de M2.

## 2026-12-08 — MAN-CORR-C05: ajuste de configuración ESLint
- Se registró ResizeObserver como global readonly en eslint-manual.config.cjs para reconocer la API nativa usada por main.js.
- No se modificó JavaScript productivo; se corrige un falso positivo del linter para poder evaluar HTML5/JS.
- Próximo: revisar el run HTML5 y QA visual responsive.

## 2026-12-08 — MAN-CORR-C05: calibrar QA de iconos M2
- QA visual 315 confirma M2 sin overflow, imágenes rotas ni alt ausentes en ocho viewports.
- Se corrigió la aserción obsoleta 34×34 para validar triángulos 34×37 y escala responsive clamp(34px,8vw,80px).
- Incidencias restantes de M4/M7/M11 se separan de C05.
- Próximo: repetir QA visual y cerrar C05 si M2 permanece sin incidencias.

## 2026-12-08 — Cierre MAN-CORR-C05 y comienzo MAN-CORR-C06
- C05: 14 figuras originales en seis galerías M2, orden de botón de pánico correcto; QA visual de M2 PASS en 8 viewports (320–1440 px), sin overflow, imágenes rotas ni alt ausentes. Accesibilidad/navegación 230/230 PASS.
- El run global 47973710823 terminó FAIL por incidencias de otros módulos; no hay fallos M2. C05 se cierra dentro de su alcance.
- C06: cotejo Parte VI ¶236–286, Parte VII ¶4–133, Parte I ¶222–320/474–475 y Parte V ¶164–169. Auditoría y plan creados.
- Cambios a implementar: detalles fuente de antena, micrófono MICP/AGND y aislamiento, alimentación/soldadura del parlante y módulo adicional del sensor de temperatura. Buzzer y sensor de nivel conformes.
- Afirmaciones CAN/LIN/BCM no trazadas directamente quedan pendientes de aprobación; no se editarán por inferencia.
- Próximo: respaldo exacto y edición acotada de modulo2.html.

## 2026-12-08 — MAN-CORR-C06: fidelidad textual de periféricos M2
- modulos/modulo2.html: restituida información fuente de antena (GV310LAU/GV300W, 2G, conector tipo F y cuidado del cable); micrófono (rojo MICP/pin 1, dorado AGND/pin 2, soldadura y aislamiento); parlante (rojo/negro alimentación, señales 9/10 y soldadura recomendada); temperatura (módulo adicional requerido).
- Se retiró lenguaje no respaldado de representante formalmente autorizado y normativa aplicable en el bloque de micrófono.
- Respaldo exacto: 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Se conservaron seis galerías, 14 figuras, buzzer, sensor de nivel y CAN/LIN/BCM sin cambios.
- Verificación estática PASS; QA HTML5/responsive/accesibilidad pendiente.


## 2026-12-08 — MAN-CORR-C06: consistencia de leyenda de temperatura y QA focalizado
- modulos/modulo2.html: el pie de m2_sensor_temperatura.jpeg ahora indica que la integración requiere el módulo adicional, en concordancia con el párrafo principal y Parte VII ¶118–120.
- Se conservan imagen, alt, posición, galería y los demás textos.
- Se añadió scripts/qa/m2-peripherals.cjs y un job específico al workflow QA visual para revisar M2 en ocho anchos, con cuatro acordeones, seis galerías y 14 figuras.
- Resultado del job Chromium: pendiente de ejecución tras el commit.

## 2026-12-08 — MAN-CORR-C07: auditoría de trazabilidad de configuración estándar
- Se documentaron tres instrucciones y sus coincidencias parciales en Parte IV ¶155, Parte I ¶318 y Parte III ¶213/220.
- El bloque se conserva sin cambios; la implementación queda bloqueada hasta fuente técnica o aprobación escrita.


## 2026-12-08 — Cierre MAN-CORR-C06 y corrección responsive MAN-CORR-C08
- C06: QA focalizado M2 PASS en ocho anchos, seis galerías/14 figuras, 14 imágenes cargadas con alt, cero overflow y errores JS/consola. HTML5 PASS; navegación 230/230; axe M2 0 violaciones; contraste incomplete revisado manualmente.
- C08: añadido ID al encabezado 2.3.6 y scroll-margin-top específico de 4.5rem en móvil para evitar que el botón sticky «Contenido» lo cubra.
- scripts/qa/m2-peripherals.cjs ahora comprueba separación geométrica ≥8 px en móvil/tablet además de los criterios visuales previos. QA posterior al commit pendiente.


## 2026-12-08 — Cierre MAN-CORR-C08 y auditoría MAN-CORR-C09
- C08: encabezado M2 2.3.6 protegido frente al botón sticky; QA PASS 8/8, gap 31–32 px en seis anchos móviles/tablet, control oculto en escritorio.
- C09: auditoría detecta causa común de sticky en M3/M4/M7/M8/M9/M11: h2/h3/h4 sin ID no reciben scroll-margin-top. Plan de selector responsive común y QA geométrico en preparación.


## 2026-12-08 — MAN-CORR-C09: offset sticky compartido
- assets/css/style.css: scroll-margin-top de 4.5rem aplicado a h2/h3/h4 dentro de main en móvil/tablet, además de IDs y acordeones.
- El offset M2 específico queda integrado en la regla común; se conserva su ID estable.
- scripts/qa/sticky-heading-offset.cjs y job Chromium añadido para M3/M4/M7/M8/M9/M11 en 390/768 px. Resultado pendiente.


## 2026-12-08 — MAN-CORR-C09: clasificación acotada de avisos externos
- Primer QA recorrió 284 encabezados y midió gaps ≥31 px; falló por dos avisos compute-pressure de reproductores YouTube en M7.
- El test registra esos avisos como externos solo si existe iframe YouTube; no se suprimen otros errores. Repetición pendiente.


## 2026-12-08 — MAN-CORR-C10: trazabilidad gráfica ST-907
- M11: alt y pie del diagrama identifican pin 87a como cable azul, conforme a GPS Tracker ST.pdf p.1.
- Eliminado el literal `\n` entre el párrafo introductorio y la figura.
- No se cambió la advertencia de uso del pin 87a; la fuente revisada no confirma que deba permanecer sin uso. Validación técnica pendiente.


## 2026-12-08 — MAN-CORR-C09: protección de títulos h1
- Se amplió scroll-margin-top a h1 de encabezado y main, además de h2/h3/h4.
- La prueba sticky ahora recorre M1–M12 en 390/768 px y mide todos los encabezados.
- QA visual M11 ahora trata la superposición del h1 como fallo y se dispara también por cambios en CSS. Resultado pendiente.


## 2026-12-08 — cierre MAN-CORR-C09 y C10 descriptivo
- C09: offset sticky común para h1–h4; QA M1–M12 PASS en 24 páginas y 448 encabezados, gap mínimo 31 px.
- M11 render PASS en 360/390/768/1366, focus.overlap=false; tres imágenes cargadas y cero errores.
- C10: alt/caption del pin 87a y literal `\n` corregidos; estado de uso del pin 87a queda pendiente de validación técnica (BLK-006).


## 2026-12-08 — MAN-CORR-C11: estructura y figuras M12
- Reordenados encabezados 01–06 y tabla de parámetros bajo sección 03.
- Tabla LED reconstruida con patrones de color por grupo; numeración duplicada de pasos 1–3 retirada.
- Pares de imágenes de pasos 1 y 3 en grid responsive; figura celular agrupada con una sola captura sin ampliación y texto OCR retirado.
- Encabezado 4.7 colocado después de 4.6. QA Chromium pendiente.


## 2026-12-08 — MAN-CORR-C11: ajuste de selector QA
- La primera ejecución validó estructura, orden, responsive, figuras, imágenes y overflow en los tres viewports.
- Se corrigió el selector de test para leer los grupos LED desde el contenedor accesible; repetición pendiente.


## 2026-12-08 — MAN-CORR-C11: legibilidad de tabla LED
- La revisión de la captura móvil detectó compresión de columnas; se fijó min-width 760 px dentro del contenedor horizontal desplazable.
- QA ahora verifica scroll interno a 390/768 y ancho mínimo; repetición pendiente.
# Lista de pruebas Beta — Manual Técnico GPS

**Propósito:** validar el manual desplegado en su entorno real. Esta lista es seguimiento posterior al despliegue y no bloquea la implementación, Code Review ni QA automatizado en Chromium.

## Antes de iniciar
- [ ] Confirmar URL y versión/commit desplegado.
- [ ] Registrar navegador, sistema operativo y dispositivo.
- [ ] Guardar fecha, responsable y evidencia de cada incidencia.

## Presentación y responsive
- [ ] Portada y navegación en móvil (360 y 390 px).
- [ ] Portada y navegación en tablet (768 px).
- [ ] M1–M12 en escritorio (1366 px).
- [ ] Comprobar que no exista desplazamiento horizontal inesperado.
- [ ] Revisar alineación de títulos, párrafos, tarjetas, tablas, avisos e imágenes.
- [ ] Confirmar que diagramas, formularios e infografías se puedan leer y ampliar cuando corresponda.
- [ ] Confirmar que no haya imágenes rotas, recortes ni superposiciones.
- [ ] M11: abrir el manual desplegado en un navegador real y confirmar que las dos imágenes estáticas (unidad/arnés y orden de trabajo) cargan en móvil y escritorio; comprobar zoom, proporción y ausencia de overflow horizontal.

## Navegación y operación
- [ ] Abrir cada módulo desde la portada.
- [ ] Probar índice, enlaces internos, enlaces profundos y retorno al inicio.
- [ ] Abrir/cerrar acordeones en móvil y escritorio.
- [ ] Verificar botones, enlaces y estados activos.
- [ ] Recorrer controles con teclado y comprobar foco visible.
- [ ] Revisar que el contenido no quede oculto tras el panel móvil.

## Contenido y medios
- [ ] M7: confirmar que los cuatro videos externos (Sleep Mode, bomba de combustible — método tradicional y tipo ignición, y motocicletas) cargan y reproducen el contenido esperado; registrar pantallas negras, errores o restricciones de acceso.
- [ ] Confirmar que cada imagen corresponde al paso o explicación junto a la que aparece.
- [ ] M11: confirmar que no hay visor PDF, iframe, embed, object ni enlace al PDF fuente en la interfaz.
- [ ] Revisar que los avisos críticos e importantes estén presentes y sean legibles.
- [ ] Comprobar títulos, numeración, tablas y pies de figura.
- [ ] Registrar cualquier discrepancia con módulo, sección y captura.

## Registro de resultados
- [ ] Clasificar cada hallazgo como bloqueante, importante o menor.
- [ ] Adjuntar captura y pasos para reproducir.
- [ ] No ejecutar procedimientos eléctricos del manual como parte de la prueba visual.
- [ ] Registrar resultados y crear tareas correctivas independientes.

**Criterio:** la ausencia de ejecución Beta no detiene el desarrollo. Las correcciones de seguridad que requieran fuente OEM/aprobación técnica conservan su propio estado y no bloquean tareas independientes.


## Accesibilidad manual post-despliegue
- [ ] M3: comprobar con lector de pantalla el orden de lectura de los datos de recepción, la advertencia ante discrepancias y las indicaciones Neutral/P; verificar foco y lectura de encabezados.
- [ ] M8 y M10: recorrer las tablas con teclado y lector de pantalla; comprobar asociación de encabezados, lectura de celdas y desplazamiento horizontal sin pérdida de foco.
- [ ] M7: revisar manualmente los reproductores externos que axe marca como incomplete y confirmar carga/reproducción de los cuatro videos.


## M11 — referencias visuales ST-907 sin visor PDF
- [ ] Confirmar que aparecen las dos imágenes estáticas (unidad/arnés y orden de trabajo) en móvil y escritorio.
- [ ] Ampliar las imágenes y comprobar legibilidad, proporción y ausencia de recorte.
- [ ] Confirmar que M11 no contiene visor PDF ni enlaces de apertura del PDF fuente.


## M12 — Dashcam JC371
- [ ] Revisar texto, tablas e imágenes frente al DOCX y PDF fuente.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor PDF.
- [ ] Validar ubicación de montaje antes de presentarla como definitiva.


## M12 — Dashcam JC371
- [ ] Comparar las 18 secciones HTML con el DOCX y el PDF de 15 páginas.
- [ ] Revisar las 29 figuras y sus 28 imágenes WebP únicas en el contexto correcto.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor/enlace PDF.
- [ ] Confirmar que la ubicación controvertida no se presenta como definitiva.


## MAN-SOURCE-EXTRACT-SEPARATION-001 — extracción PDF/Word
- [ ] Confirmar que ninguna página PDF completa se publique como imagen.
- [ ] Comprobar extracción textual de PDF nativo y PDF escaneado mediante OCR.
- [ ] Comprobar que diagramas, iconos y señalizaciones se extraen como figuras independientes y conservan su texto integrado.
- [ ] Verificar orden de párrafos, tablas e imágenes en DOCX frente al documento original.
- [ ] Confirmar que cada imagen aparece junto a su explicación y que no existen notas de procedencia/editoriales en el contenido visible.
- [ ] Revisar carga, proporción, nitidez y ampliación a 360/390/768/1366 px.


## Resultados automatizados — MAN-SOURCE-EXTRACT-SEPARATION-001 (2026-12-03)

| Verificación | Resultado |
|---|---|
| Extracción PDF/Word y self-test | PASS |
| Cero páginas completas en artefactos | PASS |
| Orden DOCX párrafo/tabla/imagen | PASS |
| Responsive, 71 ejecuciones | PASS, 0 fallos |
| Overflow horizontal | 0 |
| Imágenes rotas | 0 |
| Imágenes sin alt | 0 |
| Navegación y teclado | PASS |
| Axe-core WCAG | Job SUCCESS; 1 violación moderada landmark-unique en M12, corrección en curso |
| Revisión manual en dispositivos físicos | Pendiente; no simulada |

M11 ST-907: dos imágenes WebP canónicas, sin duplicados; capturas revisadas a 390 y 1366 px. M12 JC371: 29 referencias y 28 WebP únicos; diagramas con rótulos conservados y capturas revisadas a 390 y 1366 px.


## M5 — herramientas, lote 2D
- [ ] Confirmar que la indicación del cúter orienta la hoja en dirección opuesta al cuerpo y al cableado interno.
- [ ] Verificar lectura y presentación de la sección en móvil y escritorio.

- [ ] M5: verificar que las precauciones de la remachadora describen las fallas por crimpeado incorrecto y la protección frente a humedad, vibración y corrosión.

- [ ] M2: comprobar en la versión física del GV300 la numeración, colores y funciones de los pines 4, 5, 7, 12, 15 y 16 contra la etiqueta/ficha de la revisión instalada.
- [ ] M2: confirmar que la nota aclara que las entradas/salidas programables no se conectan sin validar su configuración y que los cables no utilizados quedan aislados.

- [ ] M12: comprobar con lector de pantalla que las regiones de identificación, estados LED, accesorios y especificaciones se distinguen por sus nombres accesibles.


## Resultados automatizados — extracción y QA (2026-12-04, commit b92c3dd)
| Verificación | Resultado |
|---|---|
| Extracción PDF/DOCX, mapa e integradores M3/M5/M7/M11/M12/M4 | PASS — run 47254852055 |
| Auditoría de paridad Word→HTML | PASS — run 47254852055 |
| Navegación y teclado M1–M12 | PASS — run 47254852071 |
| Responsive Chromium | PASS — run 47254852071 |
| Axe-core WCAG M1–M12 | Job SUCCESS — run 47254852071; revisar informe y resultados incomplete, no equivale a cero hallazgos |
| Beta en dispositivos físicos y lector de pantalla | Pendiente; no simulada |

Artefactos publicados: fuentes-extraidas, fuentes-texto-trazabilidad, qa-visual-manual-137, qa-navigation-manual-137 y qa-accessibility-manual-137.


## M5 — coherencia de herramientas de desmontaje
- [ ] Confirmar en móvil y escritorio que la indicación de desarmadores reserva la herramienta plana a tapas/puntos de fijación compatibles y recomienda herramientas plásticas para clips de presión.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 11, auditoría Parte II)
- Archivos documentales: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE11-PARTEII.md, Plan_MAN-ELECTRICAL-CONTENT-102-LOTE11.md, Tareas_activas_33.md, auditoría/plan global, Auditoría.md y checkpoint.md.
- Hallazgo M3: falta el criterio explícito de comunicación y registro en OT de anomalías de funciones eléctricas. Backup exacto M3 creado antes de cualquier cambio de producción.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (lote 11: implementación M3)
- Archivo modificado: modulos/modulo3.html, bloque «VI. Aspectos y funcionalidades».
- Cambio: un párrafo para revisar las funciones disponibles y comunicar/registrar anomalías en la OT.
- Imágenes, otras secciones y scripts permanecen sin cambios. Comparación/QA pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 12, auditoría Parte III)
- Archivos: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE12-PARTEIII.md, Plan_MAN-ELECTRICAL-CONTENT-102-LOTE12.md, tareas, checkpoint y registros globales.
- Hallazgo M4: falta recomendación de distribución de componentes del arnés; backup exacto de M4 creado antes de cualquier cambio de producción.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre lote 11)
- Cierre de M3 §VI «Aspectos y funcionalidades»: una inserción, cero eliminaciones; imágenes preservadas.
- QA en fc28b98: HTML5 154 informativos/0 errores/0 warnings; CSS 0 errores; responsive 136/136 PASS; navegación/teclado 200/200 PASS; axe 26 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages build/deploy SUCCESS.
- Code Review favorable.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (lote 12: implementación M4)
- Archivo modificado: modulos/modulo4.html, bloque «Distribución, tendido y protección del cableado».
- Cambio: un párrafo para evitar concentrar unidad GPS, alimentación, conexiones, relé y botón de pánico en una sola zona o detrás de un panel.
- Sin ubicaciones concretas, instrucciones de ocultamiento ni cambios de cableado. Comparación/QA pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre lote 12)
- Archivo modificado: `modulos/modulo4.html`, bloque «Distribución, tendido y protección del cableado».
- Cambio: una inserción, cero eliminaciones; respaldo M4 `384074acaf23c57fd5f9e322203ec141c1005c9f`.
- Code Review favorable. QA: HTML5 0 errores/0 warnings; CSS 0 errores; responsive 136/136; navegación/teclado 200/200; axe 0 violaciones/0 críticas-serias (REVIEW por incomplete). Jobs de Actions SUCCESS.
- No se declara despliegue Pages nuevo. main sin cambios.

## 2026-12-05 — MAN-DEV-RESOURCE-EFFICIENCY-001
- Se incorpora a `Normas_repositorio.md` un procedimiento para reducir consumo de memoria durante consultas, descargas y análisis de QA, sin omitir verificaciones ni degradar criterios de aceptación.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 13)
- Fuente: Parte IV §5.5; destino: M2 §2.3.1 «Botón de pánico».
- Hallazgo: faltan tres ubicaciones orientativas presentes en la fuente. Auditoría y plan registrados; sin cambios productivos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre auditoría lote 13)
- M2 §2.3.1 ya contiene las cuatro ubicaciones del botón de pánico de Parte IV §5.5. El hallazgo inicial se corrigió tras leer el bloque completo; no hubo cambios productivos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 14)
- Fuente: Parte III §2.5; destino: M4 4.1. Se registra la brecha del criterio general de selección de calibre/aislamiento. Valores específicos 16/22 y color café quedan sujetos a validación técnica; no hay cambios productivos en este commit.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (implementación lote 14)
- Archivo: `modulos/modulo4.html`, panel 4.1. Dos líneas añadidas, cero eliminadas. Backup M4: `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`.
- Cambio: criterio general de calibre según corriente/especificaciones, aislamiento adecuado y no sustitución por conductor de menor capacidad. Calibres 16/22 y color café no migrados sin validación específica. QA pendiente.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre auditoría lote 15)
- Parte IV §5.3 y §6.2–6.5 revisados. Se excluyen asignaciones de cables/pines y procedimientos de corte no validados para modelo/arnés/vehículo; M7 conserva validación OEM y métodos no invasivos. Sin cambios productivos.


## 2026-12-05 — cierre lote 14 M4
- QA HTML5, CSS, JS, responsive 136/136, navegación 200/200 y axe finalizados; responsive y navegación PASS, axe 0 violaciones/0 críticas-serias (REVIEW por incomplete). Code Review favorable.
- Backup M4 `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`; diff dos inserciones, cero eliminaciones. Pages no ejecutado.


## 2026-12-05 — hito MAN-ELECTRICAL-CONTENT-102 Partes I–IV
- Bloques cotejados de Partes I–IV: cubiertos o con exclusiones técnicas documentadas. Lotes 1–15 registrados.
- Próxima fase: Partes V–VII y medios, sin repetir auditorías cerradas.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001
- Auditoría de `main.js`, `navigation.js`, CSS y estructura de acordeones completada. Se registra la ausencia de avance automático y el diseño de preservación de navegación/ARIA. Implementación pendiente.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001
- Preparada lógica de avance automático en main.js y ampliación de navigation-manual.cjs. Backups exactos registrados. Code Review y QA pendientes.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001 (corrección de hash)
- QA detectó un caso límite de hash directo por IDs dinámicos. main.js re-sincroniza tras DOMContentLoaded mediante requestAnimationFrame; navigation.js no se modifica. QA rerun pendiente.


## 2026-12-05 — cierre MAN-UX-ACCORDION-AUTONEXT-001
- Autoavance de acordeones implementado y QA completo: navegación 213/213, responsive 136/136, axe 0 violaciones/0 críticas-serias (REVIEW por incomplete), HTML5/JS/CSS correctos. Code Review favorable. Fix de hash directo incorporado; no se modificó navigation.js ni CSS. Pages no ejecutado.


## 2026-12-05 — compactación de checkpoint
- checkpoint.md reducido de 254 a 30 registros; 224 archivados. checkpoint_historico.md queda con 938 registros. Se eliminaron solo 3 bloques exactamente duplicados; todo contenido único preservado. Backups íntegros registrados en Auditoria_checkpoint.md.


## 2026-12-05 — delimitación del archivo checkpoint
- Se añadió un marcador MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 para separar el histórico previo de los 224 registros trasladados; checkpoint activo permanece en 30.


## 2026-12-05 — inicio MAN-UX-EDITORIAL-MOCKUPS-001
- Auditoría estructural y visual inicial de M1–M12; inventario editorial y plan de prototipo registrados. Sin cambios en módulos de producción.


## 2026-12-05 — prototipo editorial M1–M12
- Creado Mockup_Editorial_M1-M12.html independiente; QA HTML5, accesibilidad y responsive/navegación ampliado. Sin cambios en módulos de producción.


## 2026-12-05 — ajuste de prueba del mockup editorial
- El escenario de autoavance ahora activa explícitamente el primer acordeón mediante cierre/reapertura antes del scroll. Sin cambios a main.js ni a módulos de producción.


## 2026-12-05 — cierre MAN-UX-EDITORIAL-MOCKUPS-001
- Prototipo editorial validado: navegación 230/230, responsive 136/136, axe 28 escaneos sin violaciones; HTML5 0 errores. Sin cambios en módulos de producción.


## 2026-12-05 — MAN-UX-CONSOLE-101
- Ampliada la trazabilidad de errores de consola en todas las rutas del harness responsive; reporte JSON/Markdown incluye ubicación y origen cuando está disponible. Sin cambios productivos.


## 2026-12-05 — fix de instrumentación M7
- Corregida la inicialización de los arreglos de errores de consola en la verificación especial de embeds M7. QA completo pendiente de repetición.


## 2026-12-05 — reejecución MAN-UX-CONSOLE-101
- Responsive Chromium 136/136 PASS, 0 incidencias; navegación 230/230; axe 28 escaneos, 0 violaciones. Se corrige el fallo de inicialización del bloque M7.
- Se añade una salida compacta de diagnósticos de consola al log CI para validar la procedencia sin descargar el artefacto visual de gran tamaño.


## 2026-12-05 — norma visual-first y cierre MAN-UX-CONSOLE-101
- Se incorpora a `Normas_repositorio.md` el flujo de implementación visual-first: inspección directa de código/contenido, mockups basados en estilos reales, revisión de proporciones/alineación/responsive y QA automatizado proporcional al riesgo, sin repetir suites completas innecesariamente ni reducir calidad.
- MAN-UX-CONSOLE-101 cerrada con run 47520500769: responsive 136/136, navegación 230/230, axe 28 escaneos/0 violaciones. El único error de consola observado en M7/768 se atribuye con evidencia al reproductor externo YouTube (línea 5163, columna 0), no al manual.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 16
- Cotejo final de Partes V–VII contra M2–M9, sin duplicar lotes 4, 6, 8 y 9 ni auditorías previas de periféricos/medios.
- M4 §4.4.2 incorpora verificación de indicadores del GPS según documentación del modelo/servicio, sin universalizar secuencias LED. Sin cambios visuales ni de estilos.
- Se documenta como pendiente operativo el detalle de fotografías Tracklink/ControlCar hasta cotejar formularios vigentes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, adenda de evidencias por servicio
- Parte VII §8.3 cotejada con la fuente primaria; M4 §4.4.7 incorpora requisitos fotográficos resumidos y diferenciados para Tracklink y ControlCar.
- Se agrega tratamiento de evidencia restringida: IMEI/SIM, formularios, ubicación precisa del GPS y del botón de pánico solo por canales internos autorizados; no se publican fotos sensibles ni plantillas no verificadas en el repositorio público.
- Inspección estática focalizada; sin cambios de CSS/JS ni suite completa innecesaria.


## Cierre de adenda fotográfica — validación puntual (2026-12-05)
- Run HTML5 `47522222484`, commit `53c1195183bddbd61fa5a035e60410cc669365e4`: Nu HTML Checker exit 0; 154 mensajes informativos, 0 errores y 0 warnings. CSS tinycss2: 0 errores.
- El job `html5-conformance` terminó SUCCESS. El alcance del validador incluyó index, M1–M12 y el mockup editorial.
- No se ejecutó una suite responsive/axe adicional para esta modificación exclusivamente textual. El workflow visual iniciado por el push no se usa como criterio de aceptación de esta adenda.
- Lote 16 queda COMPLETADO en su alcance documental y de validación HTML5; quedan aparte las pruebas físicas/Beta y las validaciones OEM de medios excluidos.
- Integridad del árbol: el commit intermedio `429b5b6` se creó con una base de árbol incorrecta y generó una instantánea incompleta. Se restauró inmediatamente con `53c1195`, usando el árbol completo de su padre. La comparación entre `7dc4b80` y `53c1195` confirma únicamente seis archivos modificados; todos los demás archivos del repositorio están presentes. La rama `main` no fue modificada.


## 2026-12-05 — MAN-SOURCE-EXTRACT-IDEMPOTENCE-004
- Se corrige el integrador ST-907 para reconocer la figura de arnés vigente en M11 y se hace consistente el modo `[parity-only]` para omitir también los integradores ST-907, Dashcam y motocicletas.
- El fallo anterior ocurrió después de extraer/inventariar fuentes sin errores y antes de cualquier commit automático; no se modificó producción.


## 2026-12-05 — cierre MAN-ELECTRICAL-CONTENT-102
- Se cierra el cotejo y migración documental general segura de Partes I–VII (lotes 1–16). Contenido general integrado sin duplicar bloques existentes; exclusiones OEM, licencias y evidencia sensible documentadas.
- Último cambio M4 §4.4.7 validado con HTML5: 154 info, 0 errores, 0 warnings; CSS 0 errores. Beta física/lector de pantalla y validaciones OEM quedan separadas.


## 2026-12-05 — cierre MAN-SOURCE-EXTRACT-IDEMPOTENCE-004
- Run 47522657129 SUCCESS: compilación Python/self-test PASS, extracción y mapeo SUCCESS, inventario 645 filas/0 errores y paridad Word→HTML de 35 bloques.
- Los integradores productivos M3/M5/M7, ST-907, Dashcam y motocicletas fueron omitidos por el modo `[parity-only]`; sin escrituras ni commits automáticos.


### QA final del cambio M4 §4.4.7 — run 47522222483
- Responsive Chromium: SUCCESS, `QA PASS: 136 ejecuciones; 0 incidencias`.
- Navegación/teclado: SUCCESS, `230/230`.
- axe-core: SUCCESS, 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios. El informe mantiene estado REVIEW por comprobaciones incomplete; no se declara certificación WCAG global.
- HTML5 run 47522222484: SUCCESS, 154 informativos, 0 errores, 0 warnings; CSS tinycss2 0 errores.
- Pages build/deploy run 47522221647: SUCCESS.
- Artefacto visual de 244,980,691 bytes no descargado; se conservaron logs compactos y resultados resumidos.


## 2026-12-05 — Beta manual M4, indicadores y evidencia fotográfica
- Se añadieron puntos de revisión física/editorial para M4 §4.4.2, §4.4.6 y §4.4.7, incluida la protección de IMEI/SIM, formularios y ubicaciones sensibles. Las pruebas permanecen pendientes; no se marcan como ejecutadas.


## 2026-12-05 — inicio MAN-UX-DASHCAM-ALT-016
- Auditoría visual individual de siete imágenes de M12 con alt genérico; se prepara corrección exclusivamente de atributos alt. No se modificarán assets ni contenido técnico.
- Se registra aparte la necesidad de confirmar si los datos visibles en el formulario de ejemplo son sintéticos; no se reproducen valores ni se alteran bytes en esta tarea.


## 2026-12-05 — MAN-UX-DASHCAM-ALT-016 (implementación)
- Se actualizan siete atributos `alt` en `modulos/modulo12.html` para describir los elementos visibles de las figuras de accesorios, cámaras, esquema de habitáculo, caja de fusibles, vehículo pesado y formulario.
- No se modifican imágenes, rutas, estructura, estilos, orden ni contenido técnico. Comparación normalizada contra el blob previo confirma que solo cambiaron atributos `alt`.
- Code Review y QA HTML5 puntual pendientes. La confirmación/anonimización del formulario queda fuera de alcance.


## 2026-12-05 — MAN-UX-DASHCAM-ALT-016, QA parcial
- HTML5 run 47523880589 SUCCESS: 154 info, 0 errores/0 warnings; JS syntax PASS; CSS 0 errores. Navegación/teclado 230/230 PASS; axe 28 escaneos, 0 violaciones/0 críticos-serios (REVIEW por incomplete); Pages run 47523880259 SUCCESS.
- Responsive run 47523880703 permanece en ejecución; no se declara PASS hasta su conclusión. Diff M12 limitado a siete atributos alt; siete assets preservados.

## 2026-12-05 — MAN-IMG-GROUPS-AUDIT-003, reauditoría M3
- Inspección visual de las imágenes 21/22 de M3 confirma que representan vistas complementarias del vehículo y deben permanecer en pareja horizontal. CSS actual conserva proporción, altura 260 px, foco, scroll interno y ayuda móvil. Sin cambios productivos.
- El inventario de secuencias del informe anterior no coincide con las clases actuales; se inicia re-inventario de bloques consecutivos en M2/M4/M5/M7.


## 2026-12-05 — inicio MAN-IMG-GROUP-ORDER-004
- Auditoría de M2 confirma que la figura marcada IMAGEN 3 aparece antes de la composición IMAGEN 1/2. El DOCX fuente y su texto extraído establecen el orden 1/2→3.
- Se autoriza únicamente mover los dos bloques de imagen en `modulos/modulo2.html`; sin cambios de contenido técnico ni assets.


## 2026-12-05 — MAN-IMG-GROUP-ORDER-004 (implementación)
- Se corrige el orden de las figuras del conector GV300 en M2 para respetar la fuente: IMAGEN 1/2 antes de IMAGEN 3. El diff se limita al movimiento de dos contenedores; sin cambios en assets ni contenido técnico.
- Code Review y QA HTML5/Chromium/Pages pendientes.


## 2026-12-05 — cierre MAN-UX-DASHCAM-ALT-016
- HTML5 SUCCESS (154 info/0 errores/0 warnings), JS PASS, CSS 0 errores; navegación 230/230; responsive 136/136 sin incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages build/deploy SUCCESS.
- Seguimientos externos: Beta físico/lector de pantalla y confirmación de que los datos visibles en el formulario son ficticios o deben anonimizarse.

## 2026-12-05 — MAN-IMG-GROUP-ORDER-004, QA inicial
- HTML5 run 47524748899 SUCCESS; Chromium responsive/navegación/axe run 47524748894 en ejecución.


## 2026-12-05 — MAN-IMG-GROUP-ORDER-004 y MAN-IMG-GROUPS-AUDIT-003
- M2 GV300: orden 1/2→3 corregido; HTML5 SUCCESS; responsive 136/136 sin incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- Revisión manual de secuencias M2/M3/M4/M5/M7 completada; grupos coherentes, sin otros cambios de CSS/JS. M3 grupo 14/15 conserva 10 px de scroll interno para preservar legibilidad.

## 2026-12-05 — MAN-UX-009 y MAN-UX-RESP-098
- TOC de portada validado en navegador: 230/230 pruebas de navegación/teclado; 12 grupos del índice y enlaces profundos verificados; Pages SUCCESS.
- Harness responsive ampliado: 136/136, 0 incidencias. Artifact de 245 MB no descargado; logs revisados y limitación documentada.


## 2026-12-05 — inicio MAN-UX-011
- Captura de portada a 360 px revela que el título ocupa tres líneas; 768 y 1366 px cumplen dos líneas centradas. Se autoriza ajuste tipográfico móvil mínimo, sin tocar HTML.


## 2026-12-05 — MAN-UX-011 implementación
- Se reduce el tamaño del H1 solo en la media query móvil para mantener «Manual de capacitación» en una línea y «Técnica» en la segunda. Diff limitado a un valor CSS; QA visual pendiente.


## 2026-12-05 — MAN-UX-011, segunda iteración
- La primera reducción de fuente no evitó que el título se dividiera en tres líneas a 360 px. Se amplió el ancho del H1 móvil 32 px, con márgenes laterales simétricos y `white-space:nowrap`; QA visual pendiente.


## 2026-12-05 — cierre visual MAN-UX-010/011
- Capturas index 360/768/1366 del artifact qa-navigation-manual-207 confirman el título en dos líneas centradas y la portada compacta; navegación/teclado 230/230 PASS.
- CSS/HTML5 SUCCESS; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS. Responsive suite global run 47526513791 sigue en curso.


## 2026-12-05 — cierre MAN-UX-011
- La segunda iteración del H1 móvil mantiene «Manual de capacitación» en una línea y «Técnica» en la segunda; capturas 360/768/1366 revisadas.
- HTML5/CSS SUCCESS; navegación 230/230; responsive 136/136, 0 incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.


## 2026-12-05 — transferencia a Beta MAN-UX-010/011 y M2
- Actualizada `Pruebas_Beta_Manual.md` con verificación de título de portada en 360/390/768/1366 y orden de figuras 1/2→3 de M2. QA automatizado de commit 3db59: HTML5/CSS/Pages SUCCESS; navegación 230/230; responsive 136/136 sin incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete). Pruebas físicas/lector de pantalla pendientes.


## 2026-12-05 — inicio ajuste de matriz MAN-UX-012
- El baseline responsive de 136 ejecuciones usa siete anchos y no cubre exactamente la matriz solicitada. Se autoriza sustituirlos por 320/360/390/430/768/850/1024/1440, total previsto 148.


## 2026-12-05 — MAN-UX-012 implementación de matriz
- `scripts/qa/visual-manual.cjs` actualizado a ocho anchos productivos 320/360/390/430/768/850/1024/1440; checks desktop ahora verifican 1440. Total esperado 148 ejecuciones; QA pendiente.


## 2026-12-05 — cierre MAN-UX-012 matriz responsive
- Harness M1–M12 actualizado a 320/360/390/430/768/850/1024/1440; run 47527518399 SUCCESS: 149 ejecuciones, 0 incidencias. Navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete).
- Artifact visual de 251,658,240 bytes no descargado; logs y resumen revisados. Beta físico/orientación/zoom/lector de pantalla pendiente.


## 2026-12-05 — inicio MAN-UX-CSS-103
- Auditoría de UX013-B detecta que tinycss2 solo valida sintaxis; falta lint semántico objetivo para la única hoja `assets/css/style.css`. Se registra integración Stylelint temporal de CI, sin reglas de formato ni cambios productivos especulativos.


## 2026-12-05 — MAN-UX-CSS-103, incidencia del primer CI
- Stylelint se ejecutó, pero emitió JSON por stderr; el parser leyó stdout vacío y falló. El workflow ocultó el fallo al salir con el código 0 del linter. Se registra como incidencia de instrumentación; el QA no se considera aprobado. Se corrige captura de ambos canales y propagación de errores.


## 2026-12-05 — cierre MAN-UX-CSS-103
- Stylelint 16 agregado a `qa-html5-manual.yml` con nueve reglas semánticas; el informe JSON se captura desde stdout/stderr y los fallos de parseo/lint detienen el job. Run 47540902420 SUCCESS: 1 CSS, 0 warnings, 0 opciones inválidas, 0 parse errors.
- Nu HTML Checker 154 info/0 errores/0 warnings; tinycss2 0 errores; JS 3/3 PASS. CSS productivo sin cambios.


## 2026-12-05 — inicio MAN-UX-JS-104
- Auditoría de UX013-B detecta que `node --check` valida sintaxis de los tres scripts, pero no lint estático. Se registra integración ESLint temporal en CI con reglas objetivas, sin autofix ni cambios de producción.


## 2026-12-05 — MAN-UX-JS-104, primer lint
- ESLint run 47541219512 detectó únicamente dos globals estándar de navegador no declaradas en config: CSS y DOMParser en navigation.js. Inspección confirma usos legítimos; sin cambios productivos. Se ajusta configuración y se repite.


## 2026-12-05 — cierre MAN-UX-JS-104
- ESLint 9 integrado en `qa-html5-manual.yml` con reglas objetivas y globals explícitas. Run 47541337201 SUCCESS: 3 archivos, 0 errores/0 warnings/0 fatales. No se modificaron scripts productivos.
- Se mantienen node --check, Stylelint, tinycss2 y Nu HTML Checker; todos PASS. CSS/JS productivos intactos.


## 2026-12-05 — inicio MAN-UX-A11Y-105
- Auditoría del harness axe detecta que el log imprime el array de escaneos como `[object Object]` y el Markdown no agrega reglas incomplete. Se registra corrección de observabilidad, sin modificar criterios ni resultados de accesibilidad.


## 2026-12-05 — MAN-UX-A11Y-105, incidencia de sintaxis
- El primer workflow run 47541663899 no llegó a ejecutar axe: SyntaxError en accessibility-manual.cjs por secuencia literal `\\n` insertada entre sentencias console.log. Se registra como defecto del harness; corregir y repetir.


## 2026-12-05 — cierre MAN-UX-A11Y-105
- El resumen axe usa `report.scans.length` y agrega reglas incomplete por ID/páginas/anchos/nodos, sin descargar artifact grande. Run 47541808858 axe SUCCESS: 28 escaneos, 0 violaciones/0 críticas-serias; color-contrast 36 nodos en M10/M12/M2/M8/editorial-mockup; frame-tested 8 nodos en M7. REVIEW conservado.
- Primer SyntaxError del harness corregido; no hay cambios productivos. Navegación SUCCESS; responsive del run aún en ejecución.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 19 / Parte V
- Archivo: `modulos/modulo7.html`, panel 7.5.
- Cambio: se amplían los criterios de lectura de alimentación de bomba (tradicional, tipo ignición y temporizada) y localización de fusibles/relés de ignición; se documenta el ejemplo Ford Territory 2025 (RY02 y F29 10 A) con alcance específico.
- No se modificaron CSS, JavaScript, otros módulos ni diagramas. No se agregaron pinouts, colores ni instrucciones de corte exploratorio.
- Medios originales inspeccionados; image5/image6 excluidas por marca de agua. La integración de image15–17 permanece pendiente.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 20 / Parte V
- M7 §7.5 amplía bloqueo de arranque y motocicletas: START frente a alimentación del switch, localización orientativa de fusilera, Kill Switch, señal Shock, EFI y precauciones de acceso.
- Se documenta Honda Africa Twin 2022 FUEL PUMP 10 A como ejemplo exclusivo del modelo/año.
- Sin pinouts, colores, procedimientos de corte ni cambios en CSS/JS/otros módulos. Imágenes pendientes de validación e integración.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 21 / Parte VII
- M9 incorpora §9.4 Desinstalación del dispositivo GPS y §9.5 Reactivación del servicio GPS.
- Se añadieron localización, identificación de accesorios, restauración de circuitos, pruebas, OT, evidencia, notificación a Monitoreo, evaluación de unidad, REC, reprogramación autorizada y cierre.
- Se actualiza la matriz de trazabilidad. IMEI/SIM y evidencia fotográfica sensible quedan restringidos a sistemas corporativos internos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 22 / Parte VII
- M4 §4.4.1 amplía las pruebas manuales con comunicación y posicionamiento GNSS, y registro por función instalada/no aplicable.
- Se aclara que los LEDs no acreditan ubicación y que la prueba manual no sustituye la validación remota de Monitoreo.
- Sin pruebas invasivas, cortes, puentes, cambios CSS/JS ni otros módulos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 23 / Parte VII
- M8 §8.4.5 añade una nota de autodescarga de 24–48 h condicionada a procedimiento de banco y autorización OEM.
- Se advierte que desconectar la batería del vehículo puede afectar módulos y memorias; la caída de tensión no es diagnóstico definitivo.
- Las tablas y comparaciones ya presentes no se duplicaron.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 24 / Parte VII
- M4 §§4.4.2–4.4.4 amplía tendido y protección del arnés, seguridad de conectores, reinstalación de paneles y comprobación de mecanismos.
- Sin cambios CSS/JS, imágenes ni diagramas; validación física pendiente.


## 2026-12-05 — reconciliación de trazabilidad Parte VII (lotes 21–24)
- Se agrega una sección de estado vigente en la matriz para pruebas manuales, documentación, Monitoreo, ocultamiento, reinstalación, desinstalación, reactivación y diagnóstico de batería.
- Se conservan los registros históricos; se separan los elementos implementados de los bloqueados por OEM y de las pruebas Beta pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 25 / Parte VII
- M4 §4.4.8 incorpora criterios de aceptación de instalación en norma; §4.4.6 aclara que una prueba obligatoria pendiente impide declarar la instalación aprobada.
- Sin cambios CSS/JS ni diagramas.


## 2026-12-05 — cierre documental lote 25
- Matriz de trazabilidad Parte VII 305–366 actualizada a implementado en M4 §§4.4.1–4.4.8.
- Lista Beta incorpora revisión del criterio de aceptación; sigue pendiente de ejecución manual.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 26 / Parte VII
- M8 §8.3 añade flujo seguro para vehículo que no arranca después de una prueba de bloqueo: detener, registrar, identificar fusible OEM, verificar de forma adecuada y escalar.
- Se excluyen pinout 87a e inversión genérica de terminales; no se permiten puentes ni fusibles de mayor capacidad.


## 2026-12-05 — reconciliación de trazabilidad lotes 25–26
- Parte VII 305–366 pasa a implementado en M4 §4.4.8.
- Parte VII 515–592 refleja el nuevo flujo seguro de no-arranque en M8 §8.3; pinout 87a e inversión genérica permanecen excluidos.
- Lista Beta actualizada; pruebas físicas pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 27 / PDF páginas 63–68
- M7 §7.5 añade flujo de localización documental del fusible/relé de bomba y relación con la caja/arnés.
- Se restringe continuidad a circuito desenergizado y procedimiento OEM; se excluyen pruebas exploratorias, colores y cortes genéricos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 28 / PDF páginas 74–76
- M9 §9.1 concreta la restricción de GPS convencional para motocross 2T sin alimentación DC/batería adecuada y orienta al servicio GPS Móvil.
- Sin pinouts ni instrucciones de corte.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 29 / PDF páginas 97–98
- M4 §4.4.6 incorpora mensaje modelo para solicitar pruebas a Monitoreo y la referencia de ubicación/puntos cercanos para validar GNSS.
- Se mantiene la restricción de datos sensibles a canales autorizados.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 30 / PDF páginas 109–115
- M8 §§8.2–8.3 incorpora reemplazo preferente por REC, diagnóstico de señal IGN/movimiento falso, botón de pánico y causas externas al GPS.
- Se mantiene la derivación de fallas externas y la restricción de intervenir solo bajo procedimientos autorizados.


## 2026-12-05 — reconciliación de cobertura PDF páginas 63–115
- Se agrega mapa de cobertura para M7, M9, M4 y M8, con bloqueos OEM y medios pendientes identificados.
- Se actualiza el registro de tareas y Beta; pruebas físicas no ejecutadas.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-I-001 / precisión GNSS y glosario
- M1 §1.1.2 corrige la explicación de triangulación por trilateración y aclara el papel de las señales satelitales y constelaciones GNSS.
- Se precisa que A-GPS aporta datos de asistencia, sin sustituir el cálculo satelital, y se agregan términos técnicos al glosario.
- Se refuerza el manejo autorizado de IMEI e ICCID. Sin cambios CSS/JS ni cableados.

## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-001 / capacidades y seguridad de conectores
- M2 detalla cuatro grupos de capacidades de los equipos GPS y aclara que dependen de modelo, accesorios, configuración y servicio.
- Se elimina la recomendación general de suprimir el conector GV75W para empalmar directamente y se sustituye por escalamiento y repuesto/procedimiento aprobado.
- Se elimina la secuencia universal de conexión basada en color para GV58LAU; se remite a la ficha técnica de la revisión exacta.

## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-001 / multímetro digital
- M5 diferencia correctamente las condiciones para medir resistencia/continuidad y corriente.
- Se incorpora procedimiento seguro de medición de consumo en serie, límites del instrumento y advertencia contra conectar el amperímetro en paralelo con la batería.

## 2026-12-05 — MAN-MEDIA-FUEL-IGNITION-001 / trazabilidad visual
- Se identifican en los medios originales de Parte V las figuras Ford Territory 2025 (RY02 y F29 10 A) y Honda Africa Twin 2022 (FUEL PUMP 10 A).
- M7 incorpora contexto textual restringido a esos modelos/años; se mantiene pendiente la publicación de los binarios.
- La fotografía image17 queda retenida hasta confirmar su correspondencia con el esquema. No se usan recreaciones.


| 2026-12-03 | scripts/integrar_st907_sin_pdf.py, modulos/modulo11.html, assets/images/st907_referencia_arnes.webp, assets/images/st907_orden_trabajo.webp, checkpoint.md | MAN-SOURCE-MIGRATION-NO-PDF-003 | Se reemplazan figuras de página completa por medios DOCX independientes y se conserva el texto operativo en HTML. QA pendiente. |


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |


| 2026-12-03 | modulos/modulo4.html, assets/images/moto_*.webp, Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md | MAN-WORD-MIGRATION-002-PARTE-IV-MOTO | Se incorpora la configuración de relé para motocicletas con pulso negativo y dos figuras originales; aplicación condicionada al modelo. QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-05 — M7: explicación de lectura de referencias de fusibles
- Se amplía el ejemplo Ford Territory 2025 con una secuencia de lectura de RY02 y F29 (10 A), distinguiendo tabla de relés y esquema de fusibles y remitiendo a la verificación física OEM.
- Se amplía el ejemplo Honda Africa Twin 2022 para explicar la lectura de la etiqueta FUEL PUMP y el cotejo de posición/valor en documentación de la variante exacta.
- No se añaden conexiones, pinouts ni instrucciones de corte.


## 2026-12-05 — reconciliación documental MAN-MEDIA-FUEL-IGNITION-001
- Se corrigen los estados históricos de la integración de image15/image16/image31: los tres WebP ya existen en `assets/images/` y están referenciados en M7 §7.5 con alt y pie.
- Se actualizan la matriz de trazabilidad y la auditoría global. image17 permanece retenida; image5/image6 excluidas.
- La revisión fue estática; la aceptación visual Beta en navegador móvil/escritorio y dispositivos reales sigue pendiente.


## 2026-12-05 — reconciliación de verificación estática Beta M1/M2/M5/M7/M11
- Se actualizaron las listas Beta para separar verificaciones de contenido/markup observables en el repositorio de pruebas visuales o prácticas que requieren navegador y dispositivos reales.
- M1: GNSS/trilateración, GSM/LTE, A-GPS e identificadores IMEI/ICCID/canales autorizados verificados estáticamente.
- M2: capacidades dependientes de configuración, tratamiento del conector GV75W dañado y remisión del GV58LAU a ficha técnica exacta verificados estáticamente.
- M5: condiciones de resistencia/continuidad, medición de corriente en serie, límites del multímetro y devolución de punta al borne de voltaje/resistencia verificados estáticamente.
- M7/M11: se mantienen separados los checks estáticos de los de navegador real. Responsive visual, legibilidad y práctica supervisada siguen pendientes.


## 2026-12-05 — reconciliación de trazabilidad MAN-ELECTRICAL-CONTENT-102, lotes 27–30
- Se actualiza la matriz para reflejar la integración de las figuras originales image15/image16/image31 en M7 §7.5 y corregir estados históricos de binarios pendientes.
- Se registra la implementación textual ya documentada en M9 §9.1 (lote 28), M4 §4.4.6 (lote 29) y M8 §§8.2–8.3 (lote 30), sin declarar pruebas físicas.
- Se mantienen pendientes la aceptación visual real, validación OEM de pinouts/diagramas y estados LED por modelo/firmware; image17 sigue retenida y image5/image6 excluidas.


## 2026-12-05 — auditoría estática M3 §3.1.3 / aseguramiento del área
- Se localiza en el HTML el bloque de preparación del área, cinco verificaciones previas y la infografía asociada; la matriz deja de clasificar V.3 como no localizado.
- Se actualiza la lista Beta para separar presencia estática de cotejo DOCX, validación de figura, presentación responsive y práctica real, que siguen pendientes.
- No se modifica contenido productivo ni se declara paridad con la fuente sin cotejo.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-002 / unidades descontinuadas
- M2 amplía la definición de unidad descontinuada para incluir la obsolescencia de tecnología de comunicación, con el ejemplo contextual de redes 2G en zonas con apagón tecnológico.
- Se conserva el criterio de reemplazo por modelo vigente y el reporte a Central de Monitoreo y a un superior; el cambio productivo se limita a un párrafo.
- Auditoría, plan, respaldo y checks estáticos Beta registrados.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-003 / guía rápida GV300
- M2 indica cotejar el arnés con la infografía lateral de la unidad antes de energizar y confirmar cada asignación con etiqueta/ficha técnica de la variante y revisión exactas.
- No se modifican tablas, pinouts, colores, imágenes ni especificaciones; se mantiene el aislamiento individual de conductores no utilizados.
- Auditoría, plan, respaldo y checks estáticos Beta registrados; validación eléctrica OEM sigue pendiente.


## 2026-12-05 — reconciliación de herramientas Parte I, III / M5
- La matriz se actualiza para reflejar la cobertura existente de multímetro digital y probador de línea en M5, incluidas sus funciones y precauciones.
- Se documenta la diferencia técnica frente a la redacción imprecisa de la fuente sobre medición de corriente/resistencia: continuidad/resistencia con circuito desenergizado y corriente en serie.
- La práctica supervisada con instrumentos reales permanece pendiente; no se declara aceptación física.


## 2026-12-05 — reconciliación M3 §3.1.4 / aproximación inicial
- Se actualiza la matriz para reflejar la cobertura textual ya presente de atención en taller/domicilio, saludo, presentación, solicitud de llaves y documentos del vehículo.
- La lista Beta distingue el contenido HTML verificado del cotejo visual de la infografía y la recepción práctica, que siguen pendientes.


## 2026-12-05 — reconciliación M3 / procedimiento de encendido
- Se documenta la cobertura existente del arranque con llave mecánica, el procedimiento Smart Key dependiente del fabricante, la aplicación de freno/embrague cuando corresponda y el registro de testigos persistentes.
- Se evita generalizar una secuencia fija de pulsaciones Smart Key. La inspección del resto de V.4–V.8 y la práctica real siguen pendientes.


## 2026-12-05 — M3 / advertencia de no desconectar batería
- M3 incorpora la regla de no desconectar la batería durante la instalación, conforme a la fuente Parte III y a `Normas_repositorio.md`.
- Se documenta el riesgo condicional de testigos en determinados modelos y el caso de algunos vehículos Honda, sin generalizar ni indicar que el técnico conduzca para apagarlos.
- Se actualizan matriz, tareas y Beta; práctica con vehículo real sigue pendiente.


## 2026-12-05 — reconciliación M4 §4.4.5 / higiene y limpieza
- Se actualiza la matriz para reflejar que M4 §4.4.5 cubre los requisitos textuales de limpieza durante y después de la instalación de Parte III, párrafos 136–161.
- La lista Beta incorpora verificaciones estáticas de contenido y mantiene pendiente la inspección de entrega en un vehículo real.


## 2026-12-05 — reconciliación M5 / identificación de conductores
- Se actualiza la matriz para reflejar la cobertura existente de coaxial, fibra óptica y conductores comunes en M5, con advertencias para líneas sensibles, sensores trenzados y SRS/airbag.
- Se mantiene pendiente la inspección visual de la figura y la práctica supervisada; no se declara aceptación física.


## 2026-12-05 — reconciliación M6 / desmontaje de paneles
- Se actualiza la matriz para reflejar la cobertura de herramientas plásticas, fijaciones ocultas, fuerza gradual, desconexión segura de periféricos, almacenamiento y reporte de daños en M6 §§6.1–6.5.
- No se incorpora la sugerencia de lubricante en aerosol de la fuente sin validación de compatibilidad. Prueba práctica y revisión visual siguen pendientes.


## 2026-12-05 — auditoría M3 §3.1.3 / figura de aseguramiento del área
- Se confirmó que M3 contiene las cinco verificaciones textuales de preparación del área.
- Se documentó la referencia de la figura fuente image16.png (SHA-256 y tamaño) y la figura WebP actualmente publicada; no se afirmó equivalencia visual porque el PNG original no estaba disponible en el artefacto ligero.
- No se descargó el artefacto completo de 181 MB y no se modificó HTML ni assets de producción. Comparación visual pendiente de extracción selectiva.


## 2026-12-05 — auditoría Parte III §2.6–2.8 / configuración de relé
- Se cotejó la configuración de relé de la fuente y se identificó que la topología genérica cambia en el ejemplo Mitsubishi L200 2025.
- Se documentó la exclusión de pines, puentes y colores sin identificación de GPS/arnés, relé, variante y diagrama OEM. M7 §7.5 conserva el criterio seguro vigente.
- No se modificó código ni contenido productivo; no se ejecutaron pruebas de código.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 / extracción selectiva M3 image16
- Se instrumenta el workflow existente para extraer únicamente `word/media/image16.png` del DOCX Parte II, comprobar SHA-256/tamaño y publicar un artifact independiente.
- Se evita descargar el artifact general de 181 MB; se usa `[parity-only]` para omitir integradores productivos. Sin cambios de producción.
- Comparación visual fuente→WebP pendiente de ejecución y revisión del artifact selectivo.


## 2026-12-05 — cierre de validación visual M3 image16
- Se extrajo únicamente `word/media/image16.png` mediante CI; run `47561905399` SUCCESS, artifact `15950236500`.
- SHA-256/tamaño del PNG coinciden con la fuente. El cotejo visual con el WebP de M3 confirma cinco bloques, textos, iconos, fotografías, marca y secuencia coincidentes.
- No se modificaron HTML, CSS ni assets productivos. La figura queda validada; aceptación responsive y práctica real permanecen en Beta.


## 2026-12-05 — MAN-MEDIA-FUEL-IGNITION-001 / extracción selectiva image17
- Se añade al workflow la extracción aislada de `word/media/image17.png` de Parte V DOCX, con verificación de SHA-256/tamaño y artifact dedicado.
- Se mantiene la fotografía excluida hasta comprobar la correspondencia exacta de variante con las figuras Ford Territory image15/image16. No hay cambios de producción.


## 2026-12-05 — cierre de cotejo visual image17 Parte V
- Extracción selectiva completada en run `47562251079` SUCCESS; artifact `15951310143`; integridad del PNG verificada.
- La fotografía muestra una caja de fusibles/relés y una flecha, pero no identifica de forma legible vehículo/variante o referencia de caja. El contexto textual Ford Territory 2025 no prueba correspondencia exacta con image15/image16.
- Decisión: mantener excluida. Sin cambios productivos; reabrir solo con evidencia OEM verificable.


## 2026-12-05 — inicio MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001
- Auditoría y plan para cotejar la figura original Parte II §V.4 image17.png contra el WebP de M3 §3.1.5.
- Fuente inventariada: 9,103,894 bytes; SHA-256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`.
- No se modifica producción; extracción visual pendiente.


## 2026-12-05 — instrumentación de extracción selectiva Parte II image17
- Archivo: `.github/workflows/extraccion-fuentes.yml`; se añade extracción del PNG original V.4 con verificación de SHA-256/tamaño y artifact independiente `parte-ii-image17-selectiva`.
- Respaldo: blob `4d7d188958280e90aff49ff7b6dcfdcab0fb7952`. Sin cambios productivos.


## 2026-12-05 — cierre de cotejo Parte II V.4 / M3 §3.1.5
- Workflow `47562891291` SUCCESS; artifact selectivo `15951076975`; PNG original verificado por SHA-256/tamaño.
- Comparación visual directa con el WebP publicado confirma título, objetivo, ilustración, ocho componentes, pertenencias y registro fotográfico en el mismo orden. Sin omisiones ni añadidos observables.
- El OCR TSV contenía texto de pasos de encendido de párrafos adyacentes; la imagen V.4 no contiene esa secuencia. Se conserva el procedimiento separado en §3.1.6/V.5.
- Sin cambios productivos. Cotejo de figura completado; Beta responsive/práctica pendiente.


## 2026-12-05 — inicio cotejo Parte II V.2 / identidad del vehículo
- Auditoría y plan para comparar image15.png original con la infografía M3 publicada.
- Tamaño/hash fuente inventariados; no se modifica producción antes de cotejo visual.


## 2026-12-05 — instrumentación selectiva Parte II image15
- Workflow `.github/workflows/extraccion-fuentes.yml`: extracción aislada de la figura de identidad del vehículo con validación estricta de SHA-256/tamaño y artifact dedicado.
- Sin cambios productivos; el commit de activación utiliza `[parity-only]`.


## 2026-12-05 — resultado parcial Parte II V.2 / identidad del vehículo
- Workflow `47563230602` SUCCESS; artifact `15950883092` extraído y PNG verificado por tamaño/SHA-256.
- Confirmada cobertura semántica de seis campos y regla de contraste/reportar discrepancias en M3. La comparación gráfica del WebP no pudo ejecutarse al no recuperarse su binario.
- No se modifica producción; cotejo visual permanece abierto.


### M3 §3.1.6 — procedimiento de encendido (Parte II V.5)
- [ ] Ejecutar extracción selectiva de image18–image24 y verificar tamaño/SHA-256 de cada original.
- [ ] Inspeccionar las cinco figuras del párrafo 239 y las dos del párrafo 245; convertir copias WMF/EMF solo para visualización.
- [ ] Comparar secuencia de llave mecánica, Smart Key, pedales y registro de testigos con M3.
- [ ] Revisar procedencia, marcas de agua y atribución de recursos.
- [ ] Confirmar que M3 no fija pulsaciones Smart Key ni aplica embrague a todos los vehículos.
- [ ] Revisar responsive y legibilidad en Beta real.


## 2026-12-05 — inicio Parte II V.5 / procedimiento de encendido
- Se registra auditoría/plan para cotejar siete figuras originales (image18–image24) con M3 §3.1.6.
- Se añade extracción selectiva con validación estricta de bytes/SHA-256 y artifact dedicado. Sin cambios productivos.


## 2026-12-05 — reversión de instrumentación V.5
- El workflow modificado falló antes de crear jobs; no hay artifact V.5 disponible.
- Se restaura `.github/workflows/extraccion-fuentes.yml` al blob conocido como válido `a1f2f882bcf9099e5faa67d750a9edc2c26be015`.
- Auditoría/plan V.5 permanecen abiertos; no hay cambios productivos.


## 2026-12-05 — MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001
- Archivo: `modulos/modulo2.html`, bloque GV58LAU, lista de código de colores.
- Se añade al conductor rojo el rango 8–32 V registrado en la tabla 4 de Parte I, con confirmación de etiqueta y ficha técnica de la revisión exacta.
- Diff: una frase. Respaldo previo blob `0273c2f491102fe0b8b45c172f0004f8bc6d76e1`. Se documenta discrepancia de fuente «GV50Lau»/«GV58LAU» sin corregirla por inferencia.


## 2026-12-05 — MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001
- Reconciliación de Parte II V.6–V.8 con M3: las instrucciones de inspección de testigos, revisión de funciones eléctricas y registro de anomalías ya están presentes. Sin cambios productivos.
- Se registraron hashes de medios y duplicados para evitar migración repetida. Paridad visual pendiente.



## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102-PARTEII-V5 / revisión estática
- Se inspeccionó M3 §3.1.6 y se confirmó cobertura textual de freno de estacionamiento, posición P/neutral, llave mecánica START, Smart Key según fabricante y registro de testigos persistentes.
- Una presentación derivada muestra una secuencia Smart Key concreta que difiere de la redacción conservadora de M3. No se cambia producción; resolver contra el DOCX primario y las siete figuras image18–image24.
- Se abandona la dependencia de GitHub Actions para la extracción; las ejecuciones anteriores fallaron antes de crear jobs. El cotejo visual primario sigue abierto.


## 2026-12-05 — MAN-WORD-MIGRATION-002-PARTEII-V6-V8 / revisión visual secundaria
- Se inspeccionaron las diapositivas 9–10 de la presentación derivada: panel de testigos, diagrama interior y grupos de funciones del vehículo.
- Los grupos temáticos se corresponden con el texto y referencias de M3; se mantiene pendiente el cotejo directo de los originales DOCX image25–image30. Sin cambios productivos.



## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102-PARTEII-V2 / referencia secundaria
- Se inspeccionó la diapositiva 4 de la presentación derivada: marca, modelo, color, año, placa y VIN, con regla de comparación y reporte de discrepancias.
- M3 §3.1.6.1 contiene los seis campos y exige detener recepción, registrar/reportar y confirmar antes de intervenir.
- Se mantiene pendiente el cotejo primario image15 del DOCX contra el WebP M3; no se copian datos de ejemplo ni se sustituye el recurso.



## 2026-12-05 — cierre visual Parte II V.2 / M3 §3.1.6.1
- Se recuperó el artifact selectivo `15950883092` (run `47563230602`) y se verificó el PNG image15: 1,386,998 bytes, 1047 × 1203 px, SHA-256 exacto.
- Comparación visual directa con `m3_identificacion_vehiculo.webp`: seis campos, textos, iconos, vehículo, marca, regla y distribución coincidentes. Datos de ejemplo preservados como ilustrativos.
- Sin cambios de HTML ni assets; cotejo visual cerrado. Beta responsive/práctica continúa pendiente.



## 2026-12-05 — revisión visual secundaria M3 Parte II V.6–V.8
- Se inspeccionaron los recursos M3 `m1_inspeccion_de_vehiculo_12.png`, `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png`.
- Coinciden visualmente con las láminas de tablero/mandos y funciones de la presentación derivada (diapositivas 9–10). La comparación no sustituye los originales DOCX image25–image30.
- `m3_testigos_tablero_compacto.webp` no pudo visualizarse por truncamiento de la respuesta base64; se mantiene pendiente.
- Sin cambios productivos; cotejo primario y responsive siguen abiertos.



## 2026-12-05 — revisión visual secundaria M3 Parte II V.5
- Se visualizaron los siete recursos actuales de M3 §3.1.6: freno, selector, cambio manual, llave/testigos, posiciones de llave, pedal y botón Start/Stop.
- Correspondencia temática confirmada con la diapositiva 8 de la presentación derivada. La diferencia Smart Key se mantiene pendiente de resolución contra el DOCX primario; no se adopta una secuencia de pulsaciones fija.
- No se inspeccionaron los originales image18–image24 del DOCX. Sin cambios productivos; cotejo primario pendiente.



## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / incidencia confirmada
- Se auditó `assets/images/m3_testigos_tablero_compacto.webp`: GitHub reporta 5,817 bytes; la cabecera RIFF/WebP declara 9,044 bytes y el decodificador rechaza el archivo.
- M3 §3.1.6 referencia el recurso en el bloque de verificación de testigos. El texto alternativo enumera siete categorías, pero la imagen puede no mostrarse.
- Fuente de recuperación: Parte II DOCX image25.png, 148,181 bytes, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- Sin reemplazo ni cambios productivos hasta recuperar y validar la fuente original.



## 2026-12-05 — GV58LAU / inspección visual de etiqueta
- Se inspeccionó `m1_modelos_de_gps_y_sus_funciones_8.png`: la etiqueta identifica rojo/VIN y los demás conductores, pero no muestra rango numérico de alimentación.
- El rango 8–32 V procede de la tabla textual; el encabezado GV58LAU contrasta con la mención «GV50Lau» del párrafo introductorio.
- Se conserva la advertencia de confirmar ficha técnica/etiqueta de la revisión exacta. Sin cambio productivo; validación OEM pendiente.


## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación local
- Se extrajo xref125 de `Modulo 1.pdf` (página física 8 / impresa 28), JPEG 889×377, 36,320 B, SHA-256 `d2638c1b65e617ce9131689da65145745265692b3f38394ec0cca10c33ca931c`.
- Se generó WebP local 20,056 B, SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`. Siete testigos/rótulos confirmados; decodificación y RIFF PASS.
- El binario aún no se publica; el asset de rama permanece dañado. No se modificó HTML. DOCX image25 y Beta responsive pendientes.


## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación de fuente primaria
- Recuperado image25 del artifact `15933803623`: 148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- Candidato WebP local desde el PNG primario: 33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`. Validación de decodificación/RIFF PASS.
- Se recuperaron image26–image30; image27=image29 e image28=image30 son duplicados exactos. No se publicó binario; la reparación productiva y Beta siguen pendientes.


## 2026-12-05 — M3 §3.1.6 / cotejo visual primario V.5
- Se cotejaron image18–image24 del DOCX Parte II con los siete recursos visuales ya utilizados por M3.
- Se verificaron tamaños/SHA-256 y se inspeccionaron copias de WMF/EMF sin modificar originales.
- No se detectaron omisiones visuales relevantes ni se justifican duplicaciones/reemplazos. No se modificó HTML/CSS/assets.
- Se mantiene Smart Key sujeto al procedimiento OEM. Beta responsive y práctica supervisada continúan pendientes.


## 2026-12-05 — cierre de cotejo visual primario Parte II V.6–V.8
- Se recuperaron image25–image30 del DOCX original y se verificaron hashes/tamaños.
- image25 se comparó con un WebP candidato reconstruido desde el PNG primario; siete testigos y precaución preservados. image26 y los grupos duplicados image27–30 coinciden con los recursos existentes.
- No se duplican figuras ni se modifica HTML/CSS. La publicación del WebP corregido y Beta responsive siguen pendientes; no se declara reparación productiva.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-INSPECTION-001
- Cotejados los párrafos 1–49 de Parte III (§§9–12) contra M3 §3.1.7–3.1.10.
- Se confirmó cobertura de inspección interior/exterior, registro en orden de trabajo, comunicación al cliente, teléfono, firma y condición de inicio.
- Sin cambios HTML/CSS/assets; Beta responsive y práctica siguen pendientes.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-PREINSTALL-001
- M3: unificado el criterio de desconexión de batería bajo procedimiento OEM; no se aplica como regla automática y se mantienen precauciones para Honda, SRS/airbag y líneas sensibles.
- M5: añadida precaución para no identificar CAN/coaxial/fibra óptica solo por apariencia y confirmar con documentación del fabricante antes de intervenir.
- Respaldos por blob registrados en auditoría. Diff limitado a un párrafo de M3 y un elemento de lista de M5. Code Review y HTMLParser PASS; Beta física pendiente.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-INSTALL-001
- Se cotejaron instrucciones de desmontaje de Parte III con M5 y ensamble/tendido del arnés con M4.
- M5: sustituido consejo de aerosol genérico para clips rígidos por instrucción de no forzar y confirmar compatibilidad OEM del método/producto.
- Sin cambios en diagramas, imágenes, colores, calibres o pinouts. Code Review y HTMLParser PASS; Beta práctica pendiente.


## 2026-12-06 — MAN-ELECTRICAL-CONTENT-102-LOTE31 / coherencia de relés M7
- Auditoría complementaria detectó que M7 §7.1 aún publicaba un esquema genérico de puente 30–85/activación por señal negativa en 86 y una variante Mitsubishi L200 2025 no validada, en contradicción con el criterio de §7.5 y la exclusión OEM documentada.
- M7 §7.1 sustituye las instrucciones de conexión por explicación funcional no operativa y remisión a §7.5. Se retiran las figuras de cableado no validadas asociadas a esa configuración; se conservan la descripción general de terminales y el bloque independiente de motocicletas.
- Respaldo exacto previo: blob `fe0d8b4822591b8debeb35f95d15a429a4d8b935`. Commits productivos: `a5c148f29a07292711a4c9a4cc9cfae78373017b` y `7151e761d6c3638423726c67a487f14c15828f8f`.
- Verificación estática: 32/32 etiquetas div, 63/63 párrafos y 6/6 encabezados h2; no quedan menciones L200, puentes genéricos ni referencias a las tres figuras retiradas; todas las anclas internas verificadas tienen destino.
- M4 §4.2–4.3 ya cubre empalmes y terminales por calibre/especificación. No se generalizan calibre 16/color café ni calibre 22 de la fuente.
- No se ejecutó prueba OEM, conexión física, vehículo ni Beta visual desplegada. Estas validaciones siguen pendientes.


## 2026-12-06 — MAN-SRC-007A / precisión de seguridad M7
- M7 §7.1: se sustituyó «El más seguro en carretera» por una descripción precisa: el bloqueo de arranque impide un nuevo arranque después de apagar el motor y no detiene el vehículo en marcha.
- M7 §7.3: se sustituyó «Puntee el cable sospechoso» por medición en punto de prueba autorizado mediante método no invasivo, sin perforar aislamiento ni dañar el conductor.
- Respaldo M7: blob `8ac8fe0ca9f78870658c39dcb9a04c676f84359b`; commit productivo `cf2a767fac2106e3f84c4ecfc9d7cf5e65b9d567`.
- Se mantienen sin cambios los valores ON/START y demás procedimientos pendientes de validación OEM. No se realizaron pruebas eléctricas ni Beta física.


## 2026-12-06 — conservación de contenido y depuración editorial M7
- Se añadió a NORMAS_DESARROLLO.md la regla de conservación: no eliminar contenido ni imágenes originales salvo duplicado u obsoleto demostrado y registrado.
- Se separó la trazabilidad interna de la presentación pública: M7 no debe mencionar documentos Word/PDF, nombres de archivos ni identificadores de párrafos o imágenes.
- Se depuró M7 para retirar notas editoriales internas.
- Se identificó image17.png como fotografía física de la fusilera del Ford Territory 2025. Su archivo binario original aún no está incorporado en assets/images; la integración permanece pendiente y no se presenta como completada.
- Continúa abierta la migración visual de M7.


## 2026-12-06 — corrección visual parcial Ford Territory 2025
- Se ajustó el recorte de presentación de la tabla RY02 para ocultar el margen negro sin modificar ni eliminar el recurso original.
- Se inspeccionó la fotografía física de la fusilera: está legible y no presenta el defecto. Su archivo binario aún no se ha incorporado a los assets publicados; la integración permanece pendiente.


## 2026-12-06 — migración textual M7
- Se ampliaron las consideraciones sobre relé frente a fusible y la bobina de ignición.
- Se incorporaron las variantes Push Start de señal única, doble y positiva, incluyendo el ejemplo ZNA Rich 6/Rich 7.
- Se precisaron los ejemplos de salida GPS para GV310LAU y GV58LAU.
- Se corrigió el criterio de conservación de figuras con marcas de agua: permanecen en el inventario y no se excluyen por esa sola condición.


## 2026-12-06 — migración textual BCM y bloqueo de arranque
- Se amplió la explicación sobre señales de ignición gestionadas por BCM y se restituyeron las configuraciones descritas para START y alimentación positiva del switch, con condiciones de aplicación al diagrama exacto.


## 2026-12-06 — migración textual de procedimientos de motocicletas
- Se amplió el procedimiento de identificación del Kill Switch y su cableado hacia CDI/ECU.
- Se amplió la explicación de señal de ahogador/CDI y el uso de relé de interfaz, con condiciones de comprobación segura.
- Se reforzaron los criterios de acceso y selección de circuito en motocicletas.


## 2026-12-06 — norma de fidelidad visual de imágenes fuente
- Se amplió `documentos/gestion/Normas_repositorio.md` con criterios obligatorios para conservar dimensiones de referencia, proporciones, orientación, alineación, orden y ubicación contextual de las imágenes originales.
- Se prohíbe agrupar figuras independientes en galerías/carruseles/filas horizontales cuando la fuente las presenta separadas; se exige presentación responsive sin desplazamiento horizontal ni recortes arbitrarios.
- Se registra la tarea MAN-M7-IMG-LAYOUT-002 para auditar y corregir la disposición visual de las imágenes ya migradas. La incorporación de la norma no implica que la revisión visual esté completada.


## 2026-12-06 — continuidad de migración M7: L200 y bomba de combustible
- `modulos/modulo7.html`: se restableció el orden de las dos figuras del caso Mitsubishi L200 GL 2025 para que coincida con la secuencia original (diagrama y luego fotografía). Commit 9017762629b967b446b6b2fbd0515fbd2fe8e857.
- `modulos/modulo7.html`: se ajustó el intervalo orientativo de apagado por corte de bomba de 30 segundos–4 minutos a 30 segundos–3 minutos, conforme al rango documentado. Commit 4860b9bd4ff00c0a2879ed1758abaaabb4299eaa.
- Cambios puntuales; no se eliminaron textos ni recursos gráficos. Inspección visual responsive y migración de las figuras restantes siguen pendientes.


## 2026-12-06 — migración adicional M7: alimentación temporizada de bomba
- Se conservaron diferenciados los dos intervalos originales: 30 s–3 min en la descripción del corte mediante relé y 30 s–4 min en las consideraciones generales.
- Se añadió el paso de espera de 2–3 min para permitir el reposo de módulos, volver a medir y confirmar la reactivación tras desbloquear el vehículo.
- M7 commits 34c629e73c75561661fac1fb78c03593b14808d3 y fc5790ee919747ebd1d3c559790f0b9edf1bc3e0. Revisión estática focalizada: etiquetas div/p/figure/ol/ul/li/h2–h5 balanceadas; sin contenedor de lista vacío. Revisión visual en navegador pendiente.


## 2026-12-06 — migración adicional M7: comportamientos de alimentación de bomba
- Se detalló el ciclo de la bomba tradicional: activación breve al seleccionar IGN, desactivación automática y condición de no reactivación hasta volver a arrancar.
- Se precisó el comportamiento tipo ignición: caída leve durante el arranque sin interrupción/parpadeo y ausencia de voltaje al seleccionar IGN sin arrancar.
- Se recuperó el paso de simulación de cierre del pestillo para permitir el reposo de módulos con puerta abierta, incluyendo precaución de no forzarlo y restablecerlo antes de cerrar.
- M7 commit bea0178c6391ea071c2e14595aeaa4cdce5647dd. Estructura HTML balanceada; revisión visual en navegador pendiente.


## 2026-12-06 — migración adicional M7: ejemplos BCM e ignición
- Se incorporaron las referencias de Toyota Tacoma y Buick Envision como ejemplos de intervención BCM, y Ford Territory híbrido como ejemplo de intervención en el terminal negativo de la bobina del relé de ignición.
- Se añadió aclaración de que son casos particulares y no asignaciones universales; se exige confirmar año, versión, motorización y diagrama.
- M7 commit 1deb23a7c035fe126ab6c733a18c847c4c85ec2f. Las figuras originales de BCM continúan pendientes de incorporación binaria.


## 2026-12-06 — MAN-M7-IMG-SOURCE-001 / ejemplos BCM e ignición
- Archivo: `modulos/modulo7.html`.
- Se incorporaron referencias nominales de Toyota Tacoma y Buick Envision para los casos BCM, y Ford Territory híbrido para el caso del terminal negativo de la bobina del relé de ignición.
- Se condicionan a la identificación exacta de marca, modelo, año, variante y diagrama; no se presentan como conexiones universales.
- Commit productivo: `1deb23a7c035fe126ab6c733a18c847c4c85ec2f`.
- Pendiente: integrar las figuras originales asociadas y revisar su presentación conforme a MAN-M7-IMG-LAYOUT-002. No se declara Beta visual ni validación OEM.


## 2026-12-06 — MAN-M7-IMG-LAYOUT-002 / presentación completa de RY02
- Archivo: `modulos/modulo7.html`.
- Se retiró el escalado al 132%, el desplazamiento negativo y el recorte `overflow:hidden` de la figura RY02 Ford Territory 2025.
- La figura vuelve a mostrar el recurso completo, dentro de un contenedor independiente y con proporción natural.
- Respaldo previo: blob `e93a153508d801d67eafd0d5a0418a404bf59aef`. Inspección visual real móvil/escritorio pendiente.
- La fotografía física de la fusilera continúa pendiente de integración binaria; no se añadió una referencia inexistente.


## 2026-12-06 — MAN-MIGRACION-INTEGRAL-PDF-DOCX-001
- Se formaliza la prioridad de completar primero la migración de todas las fuentes PDF/DOCX del repositorio y verificar integridad; la auditoría/editoría comparativa de contenido, imágenes y aspecto visual se ejecutará después.
- Se inventariaron 14 archivos fuente en `documentos/fuentes/` y se registraron sus SHA Git y tamaños en `Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md`.
- Se amplió el alcance para incluir PDF consolidado, PDF históricos, GPS Tracker ST y Dashcam JC371, además de las siete partes DOCX.
- No se declara terminada ninguna migración global ni se descartan fuentes históricas sin cotejo.


## 2026-12-06 — M7: integrar fotografía física Ford Territory
- Se actualizó `scripts/integrar_medios_bomba_ignicion_m7.py` para validar y convertir el medio original image17 de Parte V y agregarlo de forma idempotente después de la figura F29.
- Se incorporó la figura en `modulos/modulo7.html` junto al contexto que la anuncia, con alt y pie descriptivo.
- Respaldo previo del integrador: blob `57a140ad19ad761e1f7e8e960f9c62906eba0012`. Publicación binaria y commit automático pendientes de confirmar por el workflow.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de publicación de image17
- El workflow generó el WebP de la fotografía física Ford Territory, pero la lista explícita de `git add` omitía ese nombre; el recurso no quedó en el commit automático.
- Se corrigió `.github/workflows/extraccion-fuentes.yml` para incluir el archivo nuevo en la publicación M7. Confirmación final pendiente de la siguiente ejecución.


## 2026-12-06 — extracción selectiva de imágenes Parte V
- Se añadió al workflow la publicación de los medios originales de Parte V en el artefacto `parte-v-m7-media-selective`, separado del artefacto completo para evitar transferencias voluminosas innecesarias.
- Los binarios se copian sin transformación; la inspección y migración contextual quedan pendientes.


## 2026-12-06 — corrección de concurrencia al publicar M12
- Se identificó que `scripts/integrar_dashcam_jc371.py` hacía push directo y fallaba si la rama avanzaba durante el workflow.
- Se añadió sincronización pull --rebase y hasta tres intentos acotados de publicación. Respaldo previo del integrador: `1c1da3d559de30c356b7c03c417547aca9ce50ce`.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — M7: lote de figuras originales Parte V
- Se preparó la incorporación de 26 medios originales adicionales (image1–13 e image18–30) en M7, con hash SHA-256 verificado y copia binaria sin transformación.
- Se añadieron figuras contextuales para Push Start, bomba, ignición, Ford Territory híbrido, BCM, bloqueo de arranque y motocicletas.
- Se preservan repeticiones de image4/image13/image24, la imagen compuesta original image13 y los cuatro QR con sus enlaces decodificados.
- Publicación binaria y validación de rutas pendientes del workflow.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cierre de medios Parte V en M7
- Se publicaron 26 imágenes originales adicionales de Parte V en M7 y se verificó la cobertura de 31/31 medios fuente.
- Verificación estática: 48 referencias de imagen, 44 nombres únicos, cero referencias requeridas ausentes; repeticiones de origen y QR conservados.
- HTML5 conformance SUCCESS; extracción de fuentes SUCCESS. La paridad textual y auditoría visual global siguen abiertas.


## 2026-12-06 — corrección de extracción integral PDF/Word
- Se corrigieron los recorridos de extracción para incluir subcarpetas, incluidos los PDF históricos.
- Se corrigió el comparador para retirar marcadores `[PARRAFO N]` y analizar todos los archivos TXT PDF/DOCX, no solo bloques de Partes I y VII.
- Workflow de verificación pendiente; el reporte anterior no se considera evidencia de integridad.


## 2026-12-06 — armonización de recomendación sobre batería
- Se corrigieron M3 y M5 para alinearlos con M4 y `Normas_repositorio.md`: no recomendar desconexión general de batería durante la instalación ni como alternativa para identificar líneas.
- La excepción queda limitada a procedimientos OEM específicos que exijan aislar un circuito. Se mantienen las precauciones SRS/airbag, CAN/LIN y el caso Honda sin conducir el vehículo.
- Respaldos M3/M5: `31a1530b2c68670fc5b420b7687b8fa7fd1432db` / `d8e01bf6fb5d5a3eb582b9a4c6216fb832903d71`.


## 2026-12-06 — cierre de cobertura textual M2 Parte I
- Se verificó que M2 ya contiene los dos puntos de Parte I documentados en MAN-CONTENT-PARITY-PART-II-002 y -003: criterio de obsolescencia por red 2G y cotejo del arnés con la infografía GV300 exacta antes de energizar.
- Se cerraron ambas auditorías sin cambios productivos adicionales.


## 2026-12-06 — M12 estructura fuente y revisión PDF Dashcam
- Se preparó la restitución de encabezados fuente 01–06 y subsecciones 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento en M12.
- Se identificó un medio PDF único en página 15 (`p015_img002_xref146.png`, 7,885 bytes) que aún debe inspeccionarse. El bloque genérico `Consideraciones finales` del integrador no es una extracción comprobada del PDF.
- Se añadió al workflow un artefacto selectivo de medios PDF únicos de GPS Tracker ST y Dashcam para evitar descargar el paquete completo.


## 2026-12-06 — extracción de medios y corrección de artefacto selectivo
- La extracción recursiva y el inventario de medios completaron: 752 filas, 330 medios PDF únicos, 261 medios DOCX auditados, 156 duplicados reutilizados y cero errores.
- El artefacto selectivo de imágenes PDF ST/Dashcam falló por un delimitador TSV incorrecto; workflow corregido con `delimiter=chr(9)`.
- M8 recibió detalles textuales de PDF pp.110–115; M9 ya cubría reactivación de p.109. Verificación de publicación pendiente.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — revisión de medios PDF de dispositivos
- Se corrigió el inventario: 43 medios PDF únicos (38 Dashcam, 5 ST-907), no 14.
- M11 integra la fotografía interna del ST-907 desde un medio PDF incrustado independiente, con hash verificado; no se usan capturas de página completa.
- Se clasifican como no técnicos el logotipo y la imagen negra sin información; el formulario manuscrito se considera representado por el formulario de trabajo sin datos manuscritos.
- Los 38 medios únicos Dashcam siguen pendientes de comparación contra DOCX/M12.
- Se corrigió el integrador M12 para conservar los encabezados fuente en cada generación; publicación pendiente.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cierre de migración de fuentes de dispositivo
- Run de extracción `47674695819`: SUCCESS; publicó artefactos selectivos PDF/DOCX y trazabilidad. Integración M11 y M12 SUCCESS.
- M11 integra fotografía interna ST-907 desde PDF p.1 image1 con hash verificado; diagrama de arnés, tabla de pines, registro R2 y prueba de ubicación están presentes.
- M12: 28 imágenes técnicas únicas del PDF representadas; 29 referencias HTML. Dos logos y ocho elementos negros/transparentes se excluyen como decorativos/sin información. El texto de Consideraciones finales PDF p.15 está integrado.
- Commits de integración: M11 `0472e663a16711a89f550e21023afbfdd470a45d`; M12 `e492fe9ab3497bdeefd7510997113395890f898f`. Pages deploy run `47674857613` SUCCESS.


## 2026-12-06 — apertura cotejo de medios PDF M4/M7
- Se añadió artefacto selectivo `main-pdf-m4-m7-media` para recursos PDF únicos de páginas 41–42, 67–68 y 72–73.
- Objetivo: cotejar medios no duplicados en DOCX, conservar contexto Ford Territory 2025/Yamaha WR155 y completar M4/M7 sin universalizar diagramas o métodos de corte.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cotejo de medios PDF M4/M7
- Se revisaron 14 medios de páginas 41–42 y 67–73. Se identificaron dos posibles omisiones (diagrama de ubicaciones p.41 y fotografía de ruta p.42); los demás recursos útiles coinciden con assets actuales o son iconos duplicados.
- Cuatro imágenes aparecen negras al extraerlas. Se añadieron renders de página completa al workflow para verificar el PDF original antes de descartarlas.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — M8 diagnóstico externo PDF p.115
- Se completó la brecha textual de diagnóstico externo: batería descargada, terminales defectuosas, batería dañada, compresión y sincronización.
- La medición inicial de batería se describe en reposo sin recomendar desconexión. Revisión automatizada pendiente del commit de integración.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — migración PDF M4/M7 páginas 41–73
- modulos/modulo4.html: añadido el bloque de extensión del arnés, puntos de localización y dos figuras originales PDF.
- modulos/modulo7.html: añadidos contextos Yamaha WR155 e Italika DM150; QR recuperado y enlazado.
- Assets: m4_puntos_conexion_arnes.jpg, m4_ruta_cableado_puerta_estribo.jpg, m7_yamaha_wr155_video_qr.png. SHA-256 QR: ca644a5e30dbea1508bb4d292ba5ab089e89266ad2318d4ed554086b46edc5ce.
- Script de integración reproducible: scripts/integrar_medios_pdf_m4_m7.py.


## 2026-12-06 — corrección QR y siguiente lote histórico
- Se detectó que el primer recorte QR Yamaha tomó la fotografía en lugar del código; integrador corregido para recortar la región del QR desde el render completo de PDF p.72.
- Se añadió al workflow la publicación selectiva de 37 medios PDF únicos de los dos PDF históricos.
- QA base run 47680583399: navegación PASS; axe-core FAIL (4 violaciones); responsive FAIL (24 incidencias). Pendiente repetir tras la corrección.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección del integrador QR
- Run 47681791751: la extracción y los integradores previos completaron; el nuevo script falló al imprimir dimensiones del QR por una referencia residual a pix.width/pix.height. Corregido a qr.width/qr.height.
- El artefacto histórico quedó omitido por el fallo; se repetirá con el siguiente run.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — corrección del QR Yamaha WR155
- Se corrigió el recorte del QR de p.72; la primera ejecución había seleccionado la fotografía por un rectángulo de XObject incorrecto.
- El asset actual se obtiene del render completo de la página PDF y se conserva escaneable. SHA-256: 04bddb72e6c61806dd1e1aa7257e63a15b98662a2bc1cf116d8ab3cc7e079d84.


## 2026-12-06 — rótulo PDF Ford Territory
- M7: se añadió a la figura F29 la procedencia del manual de usuario del vehículo Ford Territory 2025.
- Se registró para auditoría la diferencia de orden de figuras PDF/Word (PDF F29→RY02; Word/M7 RY02→F29).


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — comparación cruzada de medios históricos
- Workflow ampliado para publicar 221 medios DOCX verificados, 10 medios no estándar (8 WDP y 2 WMF/EMF) y todas las imágenes referenciadas por los módulos M1–M12.
- Próximo cotejo: comparar esos recursos con los 37 medios PDF históricos para clasificar duplicados, omisiones y recursos obsoletos.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — inspección de medios PDF M4/M7
- Run extracción `47678069602` SUCCESS; artefacto selectivo de 14 medios inspeccionado.
- Se confirmaron equivalentes actuales en M4 para p.41/p.42 y en M7 para advertencia, Ford Territory, Yamaha WR155 e Italika DM150. QR Yamaha recuperado del render, decodificado y coincidente con el enlace M7.
- Pendiente: resolver posible figura exclusiva p.73 img003, contrastar cuatro recursos oscuros contra páginas completas y documentar discrepancia de orden Ford PDF/Word para la fase auditor/editor.
- Pages build/deploy run `47683786933` SUCCESS.


## 2026-12-06 — primera inspección visual de PDF históricos
- Artefacto corregido `historical-pdf-media` del run `47682674969`: 37 imágenes únicas + índice, sin colisión de nombres. Hoja de contacto revisada.
- Mapeo preliminar de figuras a M2–M7 documentado en `Auditoria_MAN-HISTORICAL-PDF-MIGRATION-001.md`.
- Sigue pendiente el cotejo exacto contra 221 medios Word y assets M1–M12, además de 8 WDP y 2 WMF/EMF. No declarar migración visual histórica cerrada.


## 2026-12-06 — preparación de comparación cruzada histórica
- Se confirmó que el workflow actual incluye publicación de 221 medios DOCX verificados, 10 medios no estándar y assets actuales M1–M12. El run anterior no ejecutó esos pasos; se añadió un marcador documental no funcional al workflow para disparar la extracción actualizada.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — hallazgo adicional PDF M7 p.73
- Se identificó una figura de relé p.73 img003 con leyenda «No es necesario cortar ningún cable» cuya equivalencia exacta no está demostrada por los diagramas M7 actuales.
- Se registró como posible omisión y se preparó su integración en M7 con validación SHA-256 y contexto específico.


## 2026-12-06 — corrección de extracción de assets con espacios
- Workflow `.github/workflows/extraccion-fuentes.yml`: decodificar URL-encoding del atributo `src` antes de resolver el nombre del asset local. Corrige el fallo `imagen%20st907_referencia_arnes2.png` sin alterar el recurso.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — hallazgos de medios PDF históricos y p.73
- Comparación SHA-256: 36/37 medios PDF históricos coinciden exactamente con assets web actuales; el único no coincidente es la foto del interruptor de encendido histórico II p.25 img001, que se integrará en M7 como referencia contextual.
- Se decidió migrar también el diagrama de relé PDF consolidado p.73 img003 por sus leyendas adicionales; no sustituye los diagramas existentes.
- Pendiente revisar 10 medios DOCX no estándar WDP/WMF/EMF y validar Beta visual.


## 2026-12-06 — implementación de dos figuras PDF exclusivas en M7
- scripts/integrar_medios_pdf_m4_m7.py: añade validación por bytes/SHA para la fotografía histórica del interruptor (p.25) y el diagrama de relé «No es necesario cortar ningún cable» (p.73).
- El integrador agrega las figuras de forma idempotente, en los apartados de identificación 12V+/ACC/IGN/START y señal Shock, respectivamente.
- modulos/modulo7.html y assets/images se actualizarán automáticamente al ejecutar el integrador.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de staging de figuras PDF M7
- Workflow: añadir validación de existencia/referencia de los dos PNG generados y agregarlos explícitamente a `git add` antes del commit de integración.
- Corrige fallo de publicación por archivos no rastreados; no altera el contenido de las figuras.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — evitar rebase sobre extracción temporal
- Workflow de extracción: eliminar `git pull --rebase` en el paso de integración, ya que el directorio `extraccion/` contiene archivos generados no rastreados y bloquea el rebase.
- El grupo de concurrencia serializa los runs; el push directo fast-forward evita sobrescrituras y fallará de forma segura si HEAD remoto cambió.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — retirar rebase en pasos de integración
- Se eliminaron ambas llamadas `git pull --rebase` de los pasos automáticos de integración; se mantiene push directo fast-forward bajo concurrencia serializada.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integración de figuras PDF adicionales en M7
- modulos/modulo7.html: añadidas fotografía del conector del interruptor de encendido (histórico II p.25) y figura de relé «No es necesario cortar ningún cable» (PDF consolidado p.73).
- assets/images: m7_interruptor_ignicion_conectores.png y m7_moto_rele_sin_corte.png; ambos recursos se validan por tamaño y SHA-256 desde el integrador.
- scripts/integrar_medios_pdf_m4_m7.py: copia e inserción idempotente de ambos recursos.


## 2026-12-06 — cierre de medios PDF y revisión de formatos Word no estándar
- M4/M7: integración de fotografía del interruptor histórico II p.25 y diagrama de relé PDF p.73 completada; hashes validados. Pages deploy SUCCESS.
- PDF históricos: 36/37 medios ya coincidían exactamente con assets web; el recurso único p.25 fue integrado. Los cuatro XObjects oscuros no aparecen en páginas completas.
- DOCX no estándar: 10 medios inspeccionados; nueve resueltos como duplicados/elementos de marca/formulario llenado; un WDP de relé gris en Parte II requiere confirmar relación OOXML.


## 2026-12-06 — auditoría de referencias OOXML para medios no estándar
- Se añade verificación por relaciones OOXML de los 10 medios WDP/WMF/EMF; se publicará artefacto pequeño con el estado real de cada archivo, incluyendo referencias en headers/footers.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de extracción OOXML no estándar
- La auditoría de relaciones detectó 11 medios WDP/WMF/EMF referenciados, pero el ZIP de inspección contenía solo 10.
- Se actualiza el workflow para copiar directamente desde los paquetes DOCX cada medio no estándar, registrar relaciones y hashes y evitar conteos fijos derivados de un inventario incompleto.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cotejo cruzado de medios PDF históricos y DOCX
- Se documenta `Auditoria_MAN-HISTORICAL-PDF-CROSSCHECK-002.md`: los 37 medios históricos se cotejaron contra 166 assets actuales; 36 coincidencias SHA-256 y el recurso restante ya estaba integrado en M7.
- Se corrigió la lectura de estado: el lote histórico tiene cobertura gráfica completa, sin duplicados pendientes.
- Extracción DOCX no estándar confirmada en 11/11 recursos y 11/11 relaciones REFERENCED; se identificó que Parte II hdphoto2 es duplicado binario exacto de Parte I hdphoto1.
- Se mantienen pendientes cuatro relaciones con imágenes de relés/prueba eléctrica para recuperar contexto OOXML antes de decidir integración. No se declaran cerradas por mera equivalencia temática.


## 2026-12-06 — trazabilidad contextual de medios OOXML
- El workflow de extracción ahora captura el índice de párrafo y texto adyacente para cada relación WDP/WMF/EMF, además de rId, parte XML, cantidad de usos y estado.
- El TSV ampliado permitirá resolver la ubicación real de las imágenes pendientes sin asumir equivalencias por tema.


## 2026-12-06 — publicación segura del integrador Dashcam
- `scripts/integrar_dashcam_jc371.py`: se elimina `git pull --rebase` interno, que había causado conflicto con CHANGESLOG.md durante el run 47695257183.
- Se mantiene push fast-forward directo; ante avance concurrente, el integrador detiene el paso de forma segura y permite repetir el workflow desde el HEAD actual.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — instrumentar integración contextual WDP en M7
- Se crea `scripts/integrar_medios_wdp_m7.py` para integrar tres imágenes únicas de relés y comprobación eléctrica desde los DOCX, validando SHA-256 de los originales y convirtiendo con ImageMagick.
- El workflow instala la dependencia, compila el script y ejecuta el paso al finalizar las integraciones M4/M7.


## 2026-12-06 — corregir trigger YAML del integrador WDP
- Se corrige una secuencia `\\n` literal que impedía interpretar el workflow; se añade el script WDP a la validación `py_compile`.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — reforzar verificación del integrador WDP
- El integrador WDP ahora registra por separado referencias HTML y assets faltantes; evita considerar completa la integración si existe una referencia sin archivo o un archivo sin referencia.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — diagnóstico de staging de medios WDP
- El integrador WDP añade staging forzado y reportes de referencias HTML, tamaño de assets, estado Git y diff staged; no permite terminar en éxito si los medios siguen ausentes y no hay cambios registrados.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.


## 2026-12-06 — integración WDP de relés y prueba eléctrica
- M7 recibe tres figuras exclusivas recuperadas de los DOCX: relé de carcasa sellada, probador de línea con brillo alto y dos relés ProLink con marcados.
- Integración reproducible con validación SHA-256 de los WDP fuente; commit `132b79470bdb1d3b5b3c5785f6e8a31a8eee472a`.
- Workflow `47697403455` SUCCESS; referencias y assets confirmados en el HEAD remoto.


## 2026-12-06 — completar término de glosario de Parte I
- M10 incorpora «19. Datos de instalación», omitido en la versión web y diferenciado de «Datos de Orden de Trabajo».
- Se documenta el triage dirigido de candidatos de Parte I y se dejan pendientes las discrepancias de identificación GV50Lau/GV58LAU y la descripción del probador digital LED.


## 2026-12-06 — instrumentar integración de calibres y empalmes de Parte III
- Se incorpora `scripts/integrar_medios_parte_iii_m4.py` al workflow para verificar SHA-256, migrar dos imágenes originales y registrar el contenido de calibres en M4.


## 2026-12-06 — corrección preventiva de YAML para integrador M4
- Se corrige el salto de línea de la ruta `scripts/integrar_medios_parte_iii_m4.py` en el trigger para mantener YAML válido.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.


## 2026-12-06 — corregir publicación del integrador de cables
- Se corrige el import `os` faltante en `integrar_medios_parte_iii_m4.py` y se asegura que el commit final añada una actualización nueva al checkpoint y registros de Beta.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.

## 2026-12-06 — migrar calibres de cable y empalmes escalonados
- M4 incorpora los calibres y advertencias documentados en Parte III, además de dos imágenes originales con hashes verificados.


## 2026-12-06 — cierre de lote de medios DOCX no estándar y contenido M4/M7/M12
- Extracción OOXML corregida y verificada: 11/11 recursos no estándar, con contexto de párrafo y relación.
- M7 recibe tres imágenes WDP seleccionadas por contexto; se documentan las exclusiones por duplicidad, equivalencia o datos manuscritos.
- M4 recibe contenido y figuras de calibres/empalmes de Parte III; M12 recibe el módulo de Dashcam JC371.
- La validación final de Pages y Beta queda pendiente de los commits más recientes; la paridad textual de las 14 fuentes continúa abierta.


## 2026-12-06 — migrar criterios de viabilidad del bloqueo remoto a M4
- Se añade una sección que distingue la instalación de ubicación GPS de la función de bloqueo, con criterios de exclusión para vehículos eléctricos, arquitecturas avanzadas y modelos sin método validado.
- Se evita recomendar conexiones directas a batería como regla general.


## 2026-12-06 — triage de periféricos de Parte VII
- Se verificó cobertura equivalente de micrófono, parlante, buzzer y sensor de temperatura en M2, y de criterios generales de instalación en M4.
- La recomendación fuente de empalme tipo «cola de rata» queda pendiente de validación por discrepancia con el estándar mecánico automotriz vigente del manual.


## 2026-12-06 — robustecer prueba de teclado para paneles largos
- La prueba PageDown deja de asumir que un panel M4 cabe en ocho páginas; recorre hasta 24 y verifica el avance del scroll sin modificar el comportamiento de la interfaz.


## 2026-12-06 — correcciones de accesibilidad semántica M7/M12
- Se reubican figuras dentro de sus elementos de lista en M7 para cumplir estructura HTML válida.
- Se corrige la jerarquía de encabezados de M12, evitando saltos de h1 a h3.


## 2026-12-06 — completar preparación y aislamiento del micrófono en M2
- M2 §2.3.3 incorpora la preparación previa del micrófono unido al arnés y el aislamiento individual de las uniones.
- Se preservan las técnicas mencionadas en la fuente como referencias condicionadas; no se convierten en métodos universales ni sustituyen el estándar mecánico automotriz vigente de M4.
- Cambio limitado a un párrafo; sin modificaciones de imágenes, estructura externa, CSS o JavaScript.


## 2026-12-06 — completar ubicación y fijación del parlante en M2
- M2 §2.3.4 especifica el bastidor o soporte metálico fijo del tablero como estructura de fijación cuando el diseño del vehículo lo permita.
- Se conserva la propagación del sonido y se excluyen paneles plásticos móviles/desmontables.
- Cambio limitado a un párrafo; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar ejemplo funcional del buzzer en M2
- M2 §2.3.5 incorpora alerta audible por superar una velocidad máxima previamente configurada, condicionada a disponibilidad y habilitación del equipo/servicio.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar finalidad del sensor de temperatura en M2
- M2 §2.3.6 especifica registro en tiempo real y supervisión de variaciones de temperatura que puedan afectar la conservación de la carga.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar verificación y aislamiento de conexiones del parlante
- M2 §2.3.4 exige comprobar la correspondencia conductor-pin con el diagrama exacto y aislar cada unión para evitar contactos entre circuitos/falsos contactos.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar alcance del sensor de nivel de combustible en M2
- M2 §2.3.6 precisa compatibilidad documentada para GV300W/GV310LAU, condicionada a revisión exacta, uso poco frecuente y variabilidad de instalación/calibración.
- No se añaden pinouts ni parámetros genéricos.


## 2026-12-06 — preparación previa del arnés del parlante
- M2 §2.3.4 incorpora la preparación previa de los conductores de señal para trabajos fuera del taller, condicionada al método de unión aprobado.
- No se universaliza la soldadura; se mantienen pinouts y contenido existente.


## 2026-12-06 — completar el primer paso de recepción del vehículo en M3
- M3 §3.1.3 incorpora saludo cordial y presentación profesional antes de la inspección y el registro.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar precaución de desmontaje en M5
- M5 prohíbe explícitamente el uso de cinceles y herramientas de impacto al desmontar paneles o clips, además de evitar el uso excesivo del desarmador como palanca.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar distribución y sujeción del arnés en M4
- M4 especifica el uso de fajillas o sujetadores adecuados y completa la condición de que la unidad GPS, alimentación, conexiones, relé y botón de pánico no queden visibles ni fácilmente accesibles.
- Cambio textual acotado a una viñeta y un párrafo; sin modificaciones de imágenes, estilos ni scripts.


## 2026-12-06 — completar planificación de funciones del arnés en M4
- M4 explicita la selección previa del modelo GPS, las funciones de bloqueo/apertura y los accesorios requeridos antes de integrar físicamente el arnés.
- Cambio limitado a un párrafo; sin cambios de imágenes, estilos o scripts.


## 2026-12-06 — completar identificación del conductor del relé en M7
- M7 incorpora el marcado de un único conductor, preferentemente pin 30, después de retirar parcialmente el aislante para distinguir líneas switch/arranque en la configuración específica documentada.
- Cambio limitado a una frase; sin cambios de diagramas, imágenes, estilos o scripts.


## 2026-12-06 — acceso al conector Push Start en M7
- Se añadió advertencia de que acceder al conector puede requerir desmontar paneles interiores y referencia a las técnicas de M5.
- Cambio de una oración; sin cambios de imágenes, estilos, scripts ni configuraciones eléctricas.


## 2026-12-06 — conservar hebras al remachar terminales en M4
- Se añadió que no deben cortarse hebras para forzar dos conductores en un terminal y que debe utilizarse uno dimensionado para cantidad/calibre.
- Cambio de una oración; sin cambios de imágenes, estilos o scripts.


## 2026-12-06 — señal CDI AC/pulsante en M7
- Se añadió advertencia de que algunas señales CDI–bobina de alta son AC pulsantes y varían con RPM; no deben tratarse como DC constante ni conectarse con interfaces genéricas sin validar compatibilidad.
- Cambio de un párrafo; sin modificaciones de diagramas, estilos o scripts.


## 2026-12-06 — checklist de reinstalación de paneles en M6
- Se añadió una lista para reinstalar paneles y fijaciones, proteger el arnés, reconectar periféricos y revisar daños visibles.
- La limpieza remite a 6.4; no se renumeraron acordeones.


## 2026-12-06 — diagnóstico de zumbido/vibración del relé en M7
- Se añadió en §7.1 la explicación del ciclo repetitivo cuando la bobina depende del circuito que el relé conmuta, junto con pasos de revisión y criterios de verificación.
- La corrección de conexiones quedó condicionada al diagrama del vehículo y a la configuración real; no se estableció inversión universal de terminales.
- Archivo: `modulos/modulo7.html`; comparación contra respaldo PASS; sin cambios en diagramas, imágenes, estilos o scripts.


## 2026-12-06 — diagnóstico de no arranque y fusibles en M7
- Se añadió un procedimiento para revisar el circuito intervenido, identificar fusibles y comprobarlos con instrumento adecuado.
- Se incorporaron criterios de interpretación de tensión, reemplazo por mismo tipo/amperaje y suspensión si el fusible vuelve a abrirse.
- Se mantienen las precauciones de no medir continuidad en circuito energizado, no puentear fusibles y no recomendar desconexión de batería.
- Archivo: `modulos/modulo7.html`; comparación contra respaldo PASS; M8 sin cambios.


## 2026-12-06 — prueba temporal de alimentación por ignición en M8
- Se añadió en §8.4.4 una prueba temporal y opcional para evaluar el comportamiento del GPS durante el estacionamiento.
- Se condicionó al modelo/firmware y autorización, con coordinación de Monitoreo, advertencia de funciones que pueden dejar de operar y restauración/verificación al finalizar.
- Archivo: `modulos/modulo8.html`; comparación contra respaldo PASS; sin cambios de cableado, pines, imágenes, estilos o scripts.


## 2026-12-06 — MAN-PARTE-VII-PARKING-AREA-CLEANUP-001
- Se abre una migración acotada desde Parte VII, párrafos 536–539, para explicitar la limpieza del área donde estuvo estacionado el vehículo y retirar restos de cable.
- Auditoría y plan creados; implementación pendiente en M4 §4.4.5. No se modifica ningún procedimiento eléctrico.


## 2026-12-06 — implementación MAN-PARTE-VII-PARKING-AREA-CLEANUP-001
- M4 §4.4.5 ahora incluye la revisión del área donde estuvo estacionado el vehículo y el retiro de recortes/restos de cable.
- Cambio aditivo de una línea, sin eliminaciones; backup exacto y Code Review focalizado PASS.
- Beta visual/operativa pendiente.


## 2026-12-06 — trazabilidad y apertura MAN-PARTE-VII-GPS-STARTUP-001
- Se registra el commit `03a4fd57398948f9e80a6e35375fdfddea5ebb83` de limpieza del área de estacionamiento en M4.
- Se abre la migración de la secuencia de puesta en marcha del GPS desde Parte VII, párrafos 264–279, hacia M4 §4.4.2. Auditoría y plan creados; implementación pendiente.


## 2026-12-06 — implementación MAN-PARTE-VII-GPS-STARTUP-001
- M4 §4.4.2 ahora documenta la secuencia de puesta en marcha después de conectar el arnés, con indicadores condicionados al modelo y servicio.
- Se excluye la secuencia de colores como regla universal y no se recomienda desconectar la batería.
- Diff aditivo de un párrafo; backup exacto y Code Review focalizado PASS.
- Beta visual pendiente.


## 2026-12-06 — trazabilidad y apertura MAN-PDF-BLOCK-ACTIVE-LOCK-001
- Se registra el commit `967e12dcde21b4acd4ab3d4726b74efcef181ae0` de puesta en marcha del GPS en M4; HTML5 conformance PASS y QA responsive en ejecución.
- Se abre la migración del contexto de bloqueo activo del PDF consolidado, bloque 627, hacia M8 §8.1.2. Auditoría y plan creados; implementación pendiente.


## 2026-12-06 — implementación MAN-PDF-BLOCK-ACTIVE-LOCK-001
- M8 §8.1.2 conserva el contexto de solicitudes de bloqueo vigentes de usuarios/terceros autorizados, con entidad financiera condicionada al contrato.
- Se mantiene la verificación con Monitoreo y no se añaden instrucciones para eludir el bloqueo o intervenir relés/fusibles.
- Cambio limitado a una celda; backup exacto y Code Review focalizado PASS.
- Beta de tabla móvil/escritorio pendiente.


## 2026-12-06 — apertura MAN-PARTE-VII-FUSE-FORMATS-001 y auditoría de medios
- Se abre la migración de los formatos físicos de fusibles desde Parte VII, imagen 23, hacia M7. La tabla de colores/amperajes de la imagen 22 queda excluida como regla universal.
- Se registra el cotejo inicial de 221 imágenes Word frente a 170 recursos actuales: 18 coincidencias exactas, 133 perceptuales preliminares y 88 candidatos pendientes de revisión contextual.
- El commit `6d99740d90377e58338dde17261284bbb8ca301b` implementa el contexto de bloqueo activo en M8; HTML5 conformance PASS y QA responsive en ejecución.


## 2026-12-06 — implementación MAN-PARTE-VII-FUSE-FORMATS-001
- M7 incorpora la lista de formatos físicos comunes de fusibles y la advertencia de verificar formato, amperaje y especificación OEM.
- Se excluye la tabla de colores/amperajes como regla universal.
- Cambio aditivo, backup exacto y Code Review focalizado PASS.
- Beta de lectura móvil/escritorio pendiente.


## 2026-12-06 — apertura MAN-PARTE-VII-FUSE-TEST-001
- Se abre la migración del procedimiento de inspección visual y comprobación de fusibles desde las imágenes 20–21 de Parte VII hacia M7.
- La implementación condicionará posición de llave, tierra de referencia y uso de instrumentos al procedimiento OEM; continuidad solo con circuito desenergizado.
- Se registra el commit `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220` de formatos físicos de fusibles (HTML5 PASS; QA responsive en ejecución).


## 2026-12-06 — implementación MAN-PARTE-VII-FUSE-TEST-001
- M7 incorpora la inspección visual y comprobación de fusibles con instrumentos adecuados según OEM.
- La continuidad solo se verifica con el circuito desenergizado; la sustitución exige el mismo formato y capacidad.
- No se permiten puentes, adaptaciones ni fusibles de mayor amperaje.
- Cambio aditivo, backup exacto y Code Review focalizado PASS; Beta pendiente.


## 2026-12-06 — precisión de seguridad MAN-PARTE-VII-FUSE-TEST-001
- M7 ahora indica apagar el vehículo antes de retirar/sustituir el fusible, revisar conexiones antes de reiniciar y suspender pruebas si el fusible vuelve a fundirse.
- Se conserva la instrucción de no desconectar la batería como paso general.

## 2026-12-06 — cierre técnico MAN-PARTE-VII-FUSE-TEST-001
- Commits `f1374f98d475370a39e2f7f198b66e2e134fc611` y `bfa45b632714221fcd2bbb4db4f44107542c41bf` incorporan comprobación de fusibles y verificaciones antes de reiniciar el vehículo.


## 2026-12-06 — cotejo de medios Parte VII (lote A1)
- Se revisaron y clasificaron 20 imágenes fuente; 3 contenidos se migraron en texto a M7, una tabla de colores se excluyó como universal y varios recursos quedaron sujetos a validación de modelo o privacidad.
- El siguiente lote del cotejo visual es Parte VI.


## 2026-12-06 — hallazgo pendiente GV50LAU
- Se detecta contenido fuente específico del GV50LAU (bloques 54–56) ausente de M2.
- No se migra todavía: requiere confirmar vigencia operativa, variante exacta y pinout OEM.


## 2026-12-06 — triage textual Parte VII, lote 1
- Se revisaron los primeros 60/231 candidatos; 59 tienen cobertura equivalente o migración previa y 1 queda retenido por privacidad (instrucción de ocultamiento del micrófono).
- El siguiente lote comprende los candidatos 61–120.


## 2026-12-06 — triage textual Parte VII, lote 2
- Se revisaron los candidatos 61–120; todos tienen cobertura equivalente o están integrados en M1–M9.
- Acumulado: 120/231 revisados, 119 cubiertos/migrados y 1 retenido por privacidad; 111 pendientes.


## 2026-12-06 — triage textual Parte VII, lote 3
- Se revisaron los candidatos 121–180; todos tienen cobertura equivalente en los módulos actuales.
- Acumulado: 180/231 revisados, 179 cubiertos/migrados y 1 retenido por privacidad; 51 pendientes.


## 2026-12-06 — cierre de triage textual Parte VII
- Se revisaron y clasificaron los 231 candidatos automáticos de Parte VII: 230 cubiertos/migrados o condicionados por modelo; 1 retenido por privacidad/aviso.
- No se migra la instrucción de ocultamiento del micrófono.


## 2026-12-06 — cierre de triage Parte I
- Se revisaron los 52 candidatos vigentes de Parte I; una omisión ya migrada a M10, 48 cubiertos/no técnicos y dos validaciones técnicas abiertas (GV50LAU y diodo LED de probador).
- Se corrige el conteo anterior de 53, que provenía de una extracción previa.


## 2026-12-06 — validación pendiente de probador digital LED
- Se abre revisión de la afirmación de Parte I sobre la función interna del diodo LED en probadores digitales. No se incorporará como característica universal sin identificar el modelo exacto y su ficha técnica.
- La discrepancia GV50Lau/GV50LAU se agrupa con la validación de modelo ya abierta.


## 2026-12-06 — MAN-PARTE-III-M6-DISASSEMBLY-001 (auditoría)
- Se identifican omisiones puntuales en M6: localización de fijaciones alrededor de manijas/portavasos y registro de orientación/posición/fotografías de piezas durante el desmontaje.
- Se registra la discrepancia sobre lubricante en aerosol para clips rígidos; se mantiene la precaución actual de no usar lubricantes genéricos.


## 2026-12-06 — MAN-PARTE-III-M6-DISASSEMBLY-001 (implementación)
- Archivo: `modulos/modulo6.html`, §§6.2 y 6.5.
- Se precisó la localización de fijaciones alrededor de manijas/portavasos y el registro de orientación/posición/fotografías para el reensamble.
- Comparación contra backup: dos reemplazos de texto; sin cambios estructurales, visuales ni funcionales.
- Code Review focalizado PASS; Beta visual pendiente.


## 2026-12-06 — MAN-PARTE-III-M3-TACHOMETER-001 (auditoría)
- Se detecta que M3 no menciona expresamente el tacómetro como posible ubicación del indicador de voltaje; se registra una ampliación puntual, manteniendo la confirmación con multímetro.


## 2026-12-06 — MAN-PARTE-III-M3-TACHOMETER-001 (implementación)
- M3 conserva la referencia al indicador de voltaje en el tacómetro cuando el vehículo dispone de esa función.
- Se mantiene la lectura como referencia y la confirmación con multímetro; no se usa el brillo del probador como medición.
- Una sustitución de frase; Code Review focalizado PASS; Beta visual pendiente.


## 2026-12-06 — cierre de triage textual Parte III
- Se revisaron los 91 candidatos del cotejo Word→HTML: 85 cubiertos/sin contenido independiente, cuatro migrados y dos retenidos por conflicto técnico.
- Queda pendiente el cotejo visual de 13 medios originales de Parte III.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (preparación)
- Se añade extracción selectiva de los medios originales de Parte III, con verificación de SHA-256 y contexto de párrafos, evitando descargar el artefacto completo de 255 MB.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (corrección de workflow)
- Se corrige el orden del paso selectivo: ahora se ejecuta después de crear `inventario_medios_fuentes.tsv`.
- El run previo falló por secuenciación; no se detectó corrupción de medios ni discrepancia del hash del DOCX.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (clasificación visual)
- Se inspeccionaron los 13 candidatos de Parte III sin coincidencia perceptual cercana: 11 figuras independientes para integrar y 2 equivalentes visuales ya representados (coaxial/fibra y guantes).
- Se preparó un script idempotente con validación SHA-256 para integrar las 11 imágenes originales en M2, M3 y M7.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (ejecución preparada)
- Se preparó un integrador idempotente que valida el DOCX y los 11 medios, añade figuras a M2/M3/M7 y actualiza registros.
- La ejecución se aislará mediante las etiquetas `[parity-only][part-iii-media-only]`.


## 2026-12-06 — corrección de sintaxis del workflow de medios Parte III
- Se corrige la ruta de script concatenada y se incluye el integrador visual en py_compile.


## 2026-12-06 — integración visual Parte III
- Se integraron 11 imágenes originales en M2, M3 y M7 con SHA-256 verificado.
- Dos figuras se clasificaron como equivalentes visuales existentes y no se duplicaron.
- Se mantiene pendiente la validación Beta visual.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (integración verificada)
- Commit `6c3e22b9a7f8c396059b6075209b9791570941b0`; workflow run `47740334163` success.
- 11 imágenes originales integradas en M2/M3/M7; 2 equivalentes visuales no duplicadas.
- Referencias de imágenes verificadas automáticamente; Beta visual pendiente.


## 2026-12-07 — MAN-DOCX-NONSTANDARD-OOXML-003
- Se actualiza `Tareas_activas.md` para resolver la referencia WDP pendiente de Parte II mediante el contexto OOXML recuperado.
- Se confirma la integración de tres medios WDP únicos en M7 y la exclusión justificada de duplicados/formularios; Beta visual continúa pendiente.


## 2026-12-07 — MAN-PARTE-IV-IGNITION-CUT-001 (auditoría inicial)
- Se registran dos brechas textuales en M7: distancia de 20 cm desde el conector y ejemplo Ford Escape 2013–2019.
- Se identifican dos figuras originales de Parte IV por tamaño y SHA-256; su inspección visual queda pendiente.
- No se modifica M4 ni M7 durante esta fase.


## 2026-12-07 — extracción selectiva de figuras Parte IV
- Workflow actualizado para extraer solo image34.png e image36.png, con validación del DOCX, bytes, SHA-256 y contexto de párrafo.
- El artefacto de revisión es independiente del ZIP completo de fuentes.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.

## 2026-12-06 — migrar calibres de cable y empalmes escalonados
- M4 incorpora los calibres y advertencias documentados en Parte III, además de dos imágenes originales con hashes verificados.


## 2026-12-07 — MAN-PARTE-IV-IGNITION-CUT-001 (integración)
- Commit `ad25f49796738d7ad1d10f79ad5502b66960cb71`; workflow run `47813044576` SUCCESS.
- M7 incorpora la distancia mínima de 20 cm, las ubicaciones alternativas y el caso específico Ford Escape 2013–2019.
- Se integran los dos PNG originales image34/image36, sin recorte ni transformación; SHA-256 y referencias verificados.
- Beta visual móvil/escritorio permanece pendiente.


## 2026-12-07 — MAN-PARTE-IV-MOTO-RELAY-001
- M7 completa la configuración específica de pulso negativo en motocicletas: terminal 87a sin uso, sin corte del conductor original y referencia negativa recomendada.
- Se mantiene validación obligatoria del esquema exacto; no se generaliza la configuración.


## 2026-12-07 — MAN-PARIDAD-PARTE-IV-001
- Triage 20/20 de candidatos POSIBLE_OMISION de Parte IV: 11 cubiertos, cinco migrados, una referencia obsoleta y tres excluidos/bloqueados.
- Se mantienen pendientes los candidatos REVISAR_PARAFRASIS y PROBABLEMENTE_PRESENTE.


## 2026-12-07 — MAN-PARTE-IV-CUT-SAFETY-001
- M7 incorpora la precaución de separar y aislar los extremos cuando un procedimiento autorizado requiera interrumpir un conductor, y restaurar la continuidad con un conector/terminal aprobado si la identificación es incorrecta.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (auditoría inicial)
- Se identifica image35.png como figura original adicional de Parte IV relacionada con identificación de extremos; extracción/inspección pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (preparación)
- Inspeccionada image35: fotografía de probador de línea sobre conductor del arnés (1280 × 572 px); bytes y SHA-256 coinciden con el DOCX.
- Preparada integración contextual en M7, excluyendo el mapeo universal +12 V/30/87a.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (integrador preparado)
- Se incorpora integrador idempotente para publicar el PNG original image35 en M7, con controles de blob fuente/M7 y SHA-256.
- El workflow incluye compilación del script y ejecución selectiva, sin activar otros integradores.

## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (integración)
- M7 incorpora la fotografía original image35 de un probador de línea aplicado al arnés, con alt y pie que condicionan su interpretación al diagrama OEM y al procedimiento autorizado.
- PNG conservado sin transformación; tamaño y SHA-256 verificados.
- No se publica el mapeo genérico +12 V/30/87a de la fuente.
- Beta visual móvil/escritorio pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (cierre técnico)
- Commit de integración `5b92e5cd2633f968f70fc9daf2266583ef69dcb2`; workflow run `47826251466` SUCCESS.
- Diff y referencia única de M7 revisados; CSS existente conserva proporción y adaptación responsive.
- Code Review focalizado PASS; Beta visual móvil/escritorio pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (paso textual de identificación)
- M7 añade la identificación de cada extremo con diagrama OEM e instrumento compatible después de la separación/aislamiento.
- Se excluyen asignaciones genéricas de terminales y criterios por color/posición.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (corrección de HTML)
- Se corrige un salto de línea literal introducido en M7 durante la adición del paso de identificación; no cambia el texto ni la estructura de figuras.


## 2026-12-07 — MAN-PARIDAD-PARTE-IV-001 (cierre textual)
- Se revisan los 36 candidatos REVISAR_PARAFRASIS y 26 PROBABLEMENTE_PRESENTE restantes.
- Se confirma cobertura en M1/M2/M4/M7; se mantienen las exclusiones técnicas registradas.
- La paridad textual de Parte IV queda cerrada; revisión visual global sigue aplazada hasta completar las 14 fuentes.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (inicio de auditoría)
- Se registra el triage de Parte V: 124 bloques, con 24 candidatos POSIBLE_OMISION para revisión prioritaria.
- Se documentan destinos M1/M2/M3/M4/M7 y riesgos de procedimientos de bomba, Push Start, BCM y motocicletas.


## 2026-12-07 — QA responsive M7 (run 47827519079)
- HTML5 conformance, axe-core WCAG y navegación/teclado finalizaron correctamente.
- Chromium responsive falló: 149 ejecuciones, 32 incidencias; el log resumido no incluye detalle individual.
- Se registra el resultado sin atribuirlo a image35; revisar reporte de forma selectiva antes de proponer correcciones.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (image28)
- Se inspecciona image28 de Yamaha WR155 y se confirma equivalencia visual con `m7_moto_kill_switch_arnes.png` existente en M7.
- Se evita duplicar el recurso; se mantiene la referencia contextual vigente.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (contraste HTML/image28)
- Se registró cobertura existente para varios candidatos POSIBLE_OMISION.
- image28 se confirmó equivalente a la fotografía Yamaha WR155 ya publicada; no se añadió un duplicado.
- No se modificó código, contenido de módulos ni assets.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (cierre POSIBLE_OMISION)
- Se clasificaron 24/24 candidatos frente a M1/M2/M3/M4/M7.
- No se confirmó omisión textual que requiera cambio HTML; image28 se clasificó como equivalente visual a la imagen Yamaha WR155 existente.
- Se documentaron restricciones para no generalizar cortes, selección de fusibles/relés ni fuentes informales.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (REVISAR_PARAFRASIS lote 1)
- Contraste de bloques Push Start, bomba, patrones de alimentación, tiempo de apagado y selección de fuentes.
- Confirmada cobertura funcional existente en M7/M4; se mantienen excluidas pruebas activas y conexiones universales por color/pin.
- Sin cambios productivos.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (REVISAR_PARAFRASIS, lote 2)
- Se contrastaron los 35 candidatos restantes de Parte V sobre fusibles/relés, BCM, bloqueo de arranque y motocicletas.
- Se confirmó cobertura condicionada al modelo y se mantuvieron fuera instrucciones de intervención genéricas o pruebas de apagado exploratorias.
- Resultado acumulado: 70/70 candidatos REVISAR_PARAFRASIS revisados; sin cambios HTML por este lote.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (cierre de triage textual)
- Se revisaron 28 candidatos PROBABLEMENTE_PRESENTE y 2 EXACTO.
- Resultado acumulado: 124/124 bloques clasificados; no se detectó omisión textual adicional.
- Próximo: revisar medios visuales retenidos de Parte V conforme a la matriz, sin integrar imágenes sin procedencia/contexto técnico suficiente.




## 2026-12-07 — MAN-PARTE-VI-MEDIA-001 (inicio de auditoría)
- Se registra el inventario de 30 referencias visuales de Parte VI, con 25 medios propios únicos y reutilizaciones entre fuentes.
- Se respalda el workflow de extracción y se prepara la extracción selectiva con verificación de integridad y contexto.



## 2026-12-07 — MAN-PARTE-VI-MEDIA-001 (extractor selectivo)
- Se añade un extractor de medios originales de Parte VI con validación de SHA Git, tamaño y SHA-256.
- Se actualiza el workflow para publicar un artefacto de 25 medios únicos y su contexto bajo etiqueta aislada; no se modifican módulos ni assets.


## 2026-12-07 — MAN-PARTE-V-MEDIA-RECONCILE-001
- Revisión de 31 medios originales Parte V contra inventario, assets y M7.
- image29 QR decodificado al video de motocicletas ya enlazado; image28 duplicado visual confirmado.
- Detectada discrepancia entre matriz y HTML para image5 (marca de agua ManualsLib); queda pendiente de procedencia/derechos.
- CSS M7 revisado estáticamente; Beta real pendiente.


## 2026-12-07 — corrección de auditoría de image6 Parte V
- Confirmado que image6 ya estaba integrada en M7 entre image5 e image7; no se añade duplicado ni se modifica el HTML.
- Se corrige el estado anterior de la matriz y auditoría.



## 2026-12-07 — MAN-PARTE-V-MEDIA-RECONCILE-001 (resolución de derechos)
- Se identificaron marcas de agua ManualsLib y RustyAutos en dos figuras de M7.
- Se decide retirar ambas referencias y archivos publicados; image7 permanece con alcance Kia explícito.


## 2026-12-07 — cierre corregido de medios Parte V
- Reconciliados 31/31 medios con contexto OOXML y HTML M7.
- Corregidos estados provisionales: image6 e image17 ya estaban integradas; image20/21/30 tienen SHA-256 exacto; image13 aparece en dos contextos fuente; image29 QR enlaza al video ya integrado.
- Sin cambios productivos; Beta visual pendiente.


## 2026-12-07 — MAN-HISTORICAL-PDF-MIGRATION-001
- Comparados por SHA-256 los 37 medios raster de los PDF históricos contra inventario DOCX y assets vigentes.
- 37/37 coincidencias exactas; sin recursos históricos exclusivos ni cambios productivos.
- Se mantiene pendiente el análisis de formatos Word no estándar y páginas vectoriales.


## 2026-12-07 — MAN-PARTE-VI-MEDIA-001
- Extractor selectivo reforzado con detección de colisiones de nombres de archivo antes de escribir medios OOXML.
- Respaldo exacto del script previo: blob `b7126644a9b33c36d882c1a191365ded8b9b4f7d`.
- Pendiente ejecutar extracción aislada y comparar 25 medios/30 referencias.


## 2026-12-07 — MAN-PARTE-VI-MEDIA-001
- Se corrigió el extractor selectivo de Parte VI para aplicar el workaround CRC ya utilizado por el extractor general; se mantuvieron las verificaciones de tamaño y SHA-256.
- Workflow 47840500125 SUCCESS: 25 medios únicos y 30 referencias contextuales en el artefacto 16068333613.
- Triage visual preliminar: image2/image3/image9 coinciden por SHA-256 con assets M7; image24 es pixel-idéntica a un asset M1. Los otros 21 medios quedan pendientes de cotejo individual.
- Sin cambios de HTML, CSS ni assets productivos.


## 2026-12-07 — MAN-M7-QR-VIDEO-EMBED-001
- `modulos/modulo7.html`: cinco apariciones QR sustituidas por reproductores en su contexto; los reproductores de bomba tradicional/ignición se reubicaron junto a sus explicaciones y se añadieron los contextos de alimentación temporizada y Yamaha WR155.
- Se mantienen seis reproductores en M7 para cuatro IDs únicos, con enlaces alternativos de YouTube. Se eliminaron las referencias HTML a QR; los archivos fuente permanecen en assets.
- Se reutiliza el CSS responsive existente; no se modifican estilos.
- Verificación estática: seis iframes, cuatro IDs únicos, seis bloques y cero referencias QR. Reproducción manual y revisión Beta responsive pendientes.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-001 y reorganización documental
- Se creó una única auditoría activa para comparar el PDF y las siete partes DOCX: `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`. Incluye hallazgos, evidencia, correcciones propuestas y plan de continuación; no se modificó código productivo.
- Se consolidó el backlog en `Tareas_activas_38.md`; el registro raíz anterior se preservó íntegro como `Tareas_activas_historico_2026-12-07.md` y `Tareas_activas.md` pasó a ser índice.
- Se compactó `checkpoint.md`: 240 registros antiguos trasladados a `checkpoint_historico.md`; se conservan 29 recientes y se añade el checkpoint de esta etapa (30 entradas activas).
- Inventario de auditorías: 173 archivos `Auditoria*.md` más el registro acumulado `Auditoría.md`; los históricos se conservan. Esta revisión tiene un único archivo activo.
- QA responsive run 47846422017: 149 ejecuciones, 34 incidencias; axe-core y navegación/teclado SUCCESS; responsive FAILURE.
- No se realizaron cambios en HTML, CSS, JavaScript ni assets. La auditoría y validación manual siguen abiertas.

- Addendum MAN-QA-VISUAL-FUNCIONAL-001: se registró la diferencia de orden de las figuras Ford Territory 2025 (PDF F29→RY02; M7 RY02→F29); la secuencia DOCX debe confirmarse antes de corregir.

- Addendum de auditoría: Parte II image15 coincide visualmente con la infografía M3 de identificación del vehículo; Parte IV image34/image36 coinciden con los recursos web de M7 y conservan composición/contexto. La escala renderizada continúa pendiente.

- Addendum de auditoría Parte V: image24 es un icono de advertencia amarillo que M7 presenta en dos figuras de ancho completo; image14 coincide con Check Engine pero hereda 260 px; image13 es una cuadrícula de iconos recortados en Word y M7 conserva dos iconos individuales Lock/Unlock. Se registraron F-017 a F-019; sin cambios de código.

- Addendum de clasificación de medios Parte V/VI: QR de Parte V sustituidos por players; imagen13/image9 de candados tratada como recorte de iconos; image14 Check Engine; image24/image3 triángulo amarillo; tablas/fusilera Ford Territory presentes; imágenes con marca de agua excluidas y diagramas/pinouts Parte VI retenidos por validación OEM/derechos.

- Addendum de auditoría: inventario actual de 66 acordeones en M1–M12, cero activos al cargar; el avance automático previo no cubre la apertura inicial. Se registró F-020. README.txt mantiene 18 secciones con todas las casillas [x] pese a tareas abiertas; se registró F-021.

- Se formalizó el plan de fase `Plan_MAN-QA-VISUAL-FUNCIONAL-001.md`; el único archivo de auditoría continúa siendo `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`. No se modifica código.

- Addendum de estado heredado: se incorporó a la auditoría y al registro maestro el resumen de triage textual de Partes I–VII. Se distingue expresamente el cierre textual de la paridad visual, que continúa abierta.


## 2026-12-07 — MAN-CP-DOCS-CLEANUP-TASKS-001
- Se contrastó el estado remoto de la rama `redesign/manual-ux-2026-11-30` con el registro maestro y el checkpoint.
- Auditorías: 174 archivos identificados en la raíz de gestión; la revisión visual/funcional actual usa un único informe activo. Los informes anteriores se mantienen como históricos para preservar trazabilidad y referencias.
- Tareas: `Tareas_activas_38.md` ya centraliza las tareas vigentes; `Tareas_activas.md` es el índice y los registros previos se conservan como históricos. Se detectó que falta el archivo numerado `Tareas_activas_30.md` dentro de la secuencia descrita por el índice; queda pendiente verificar su destino histórico.
- No se eliminó ningún archivo ni se modificó código productivo. Esta actividad confirma el trabajo de limpieza/consolidación que ya estaba aplicado en HEAD.


## 2026-12-07 — MAN-CP-DOCS-AUDIT-RESET-002
- Por orden directa del responsable se eliminaron 175 archivos de auditoría antiguos, incluidas copias en respaldos y el mockup de auditoría.
- Se creó `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md` como único registro de la nueva auditoría visual/funcional. Comienza desde cero; no se copiaron hallazgos ni conclusiones previas.
- Se actualizaron el registro maestro de tareas, su índice y checkpoint. Los registros históricos de tareas se conservaron.
- No se modificó código productivo ni la rama protegida `main`.

- Corrección documental posterior al reset: se actualizaron referencias residuales en `Tareas_activas_38.md` para que apunten exclusivamente al nuevo archivo de auditoría; los antecedentes de tareas quedaron expresamente sujetos a revalidación.


## 2026-12-07 — MAN-CP-CLEANUP-AUDIT-COPIES-003
- Eliminadas 13 copias residuales de informes `Auditoría.md` ubicadas dentro de respaldos históricos.
- Conservados los respaldos de código, planes de implementación, scripts auxiliares y registros históricos de tareas.
- Normalizados saltos de línea y referencia de auditoría vigente en `Tareas_activas_38.md`.
- No se modificó código productivo.

## 2026-12-07 — MAN-CP-TASK-HISTORY-RECONCILE-004
- Corregido el índice de tareas para no afirmar que existe `Tareas_activas_30.md`; se verificó su ausencia en el árbol actual y en el árbol histórico consultado.
- Se conserva todo el historial de tareas disponible sin reconstrucciones especulativas.
- Cierre de limpieza documental: informes antiguos eliminados, un único archivo de auditoría nuevo y referencias vigentes actualizadas.

## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo textual M1
- Se cotejó M1 con PDF pp. 5–8 y DOCX Parte I, párrafos 109–182, usando el extracto textual de fuentes y el contexto de medios disponible; el blob DOCX de Parte I se mantiene identificado en la rama.
- La introducción coincide con la fuente; el bloque de presaberes conserva el contenido principal. No se identificaron imágenes fuente en los pasajes de M1 cotejados.
- Se registraron QA-VIS-002 (condensación de competencias), QA-VIS-003 (definiciones del glosario abreviadas y cambio de «Ubicación (Pooling)») y QA-VIS-004 (diferencia «Triangulación/Trilateración» pendiente de validación técnica).
- Se confirma que el glosario al final de M1 es la ubicación editorial correcta. No se modificó código ni recursos productivos; Beta responsive sigue pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo textual M2
- Cotejados PDF pp. 9–13 y DOCX Parte I, párrafos 199–395: clasificación de unidades, modelos GV300, GV58LAU, GV75W y tablas de pines.
- Se registran QA-VIS-005 a QA-VIS-009: precauciones GV58LAU incompletas; contradicción fuente/web en conexión GV75W; afirmaciones IP67/maquinaria pesada sin respaldo en el pasaje; punto de tierra pin 6 incompleto; diferencia de versiones GV58LAU omitida.
- Se mantiene como conforme la advertencia que distingue 8–36 V en texto fuente de 8–32 V en etiquetas GV300, condicionada a la revisión exacta.
- Figuras y etiquetas requieren cotejo visual individual; periféricos y CAN/LIN deben cotejarse con sus fuentes respectivas. No se modificó código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M3
- Cotejados PDF pp. 20–35 y DOCX Parte II, párrafos 154–245: preparación, OT, recepción, inspección y comienzo de preinstalación.
- Se registran QA-VIS-010 (orden de recepción reordenado y saludo duplicado), QA-VIS-011 (fuente inconsistente en secuencia Smart Key; web remite al OEM) y QA-VIS-012 (diferencia sobre usar brillo del probador de línea para estimar voltaje).
- Verificación visual de tres figuras fuente: image15, image16 e image17 coinciden con las imágenes web de identificación del vehículo, aseguramiento del área e inspección visual interior.
- Resto de imágenes, formulario OT, responsive y navegación quedan pendientes. Sin cambios de código ni assets productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M4
- Cotejados DOCX Parte III/IV: arnés, conexiones, calibres 16/22, tendido, empalmes, encintado y terminales. La correspondencia textual se conserva en los puntos revisados.
- Verificadas visualmente cuatro figuras fuente (image39–42): puntos de conexión, recorrido del arnés, calibres de cable y empalmes escalonados; coinciden con los recursos web.
- Se registran QA-VIS-013 (contradicción de soldadura en micrófono), QA-VIS-014 (detalles de conexión/ubicación de micrófono omitidos) y QA-VIS-015 («Norma Técnica» sin referencia identificada).
- Quedan pendientes imágenes de empalmes/terminales/relés/periféricos, pruebas, aceptación y responsive. Sin cambios de código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M5
- Cotejados PDF pp. 14–20 y DOCX Parte II, párrafos 1–165: multímetro, probador de línea, desarmadores, cúter, pelacables, remachadora, otras herramientas y materiales.
- Se registran QA-VIS-016 (medidas de desarmadores/cubos añadidas sin respaldo en el pasaje), QA-VIS-017 (criterios contradictorios M3/M5 sobre brillo del probador) y QA-VIS-018 (duplicación coaxial/fibra entre M4/M5 y desmontaje entre M5/M6).
- Imágenes fuente de herramientas y seguridad pendientes de cotejo visual individual; responsive pendiente. Sin cambios de código ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M6
- Cotejados PDF pp. 100–108 y DOCX Parte VII: reinstalación, limpieza, desinstalación y reactivación.
- Se registran QA-VIS-019 (falta método/figura de localización por botón de pánico), QA-VIS-020 (falta umbral de un mes y condiciones de reemplazo con unidad REC) y QA-VIS-021 (contenido adicional de desmontaje/almacenamiento sin fuente directa identificada en los pasajes).
- Figuras y responsive pendientes. Sin cambios de código ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / inspección preliminar M7
- Inventario estático de `modulos/modulo7.html`: cinco acordeones principales, seis instancias de video con cuatro IDs únicos y recursos de relés, señales, Push Start, bomba, BCM y motocicletas.
- QA-VIS-022: el mismo recurso compuesto `m7_bloqueo_seguros_iconos.png` aparece dos veces en 7.2.2; la pertinencia de la repetición queda pendiente de cotejo con la fuente.
- Check Engine requiere confirmar escala en navegador; no se declara defecto sin evidencia.
- No se completó aún el cotejo PDF/DOCX de M7, ni las pruebas responsive o de reproducción real. No se modificó código ni assets.
- Se registró la aclaración estructural del responsable: glosario al final; introducción breve en panel lateral y completa al inicio de M1; navegación lateral propia en sustitución de la tabla de contenido del PDF.

## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA estático complementario M7
- Verificadas 53 referencias de imagen: todas las rutas locales existen en el árbol del repositorio.
- Verificados seis iframes y cuatro IDs únicos; cero anclas locales rotas y cero IDs HTML duplicados.
- Se identificaron cuatro recursos gráficos referenciados dos veces; las repeticiones quedan pendientes de cotejo contextual y no se consideran errores automáticos.
- Sin workflows push asociados al commit documental. La comprobación no sustituye pruebas en navegador ni reproducción audiovisual real.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / control secuencial M1–M12
- Se revisó el estado real del informe: los cotejos textuales M1–M6 existen en orden, pero no representan cierres integrales; M7 cuenta únicamente con inventario estructural y QA estático, sin cotejo completo PDF/DOCX.
- Se agregó a la auditoría una matriz explícita M1–M12 y una regla de avance por puertas: terminar todas las secciones, medios, estructura, interacción y responsive del módulo actual antes de pasar al siguiente.
- La reanudación vuelve a M1 para completar su cobertura visual/funcional pendiente; no se repiten ni eliminan los hallazgos textuales QA-VIS-002 a QA-VIS-021. M7 se mantiene preliminar y M8–M10 no iniciados.
- No se modificó código, CSS, JavaScript ni recursos productivos. No se declara ningún módulo cerrado ni prueba visual/Beta aprobada por esta actualización documental.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / M1, cobertura de sección 1.2
- La inspección completa del HTML de M1 identificó diez subsecciones de fundamentos eléctricos sin trazabilidad PDF/DOCX en el cotejo M1 registrado (PDF pp.5–8; DOCX Parte I párrs.109–182). Se registra QA-VIS-023 como pendiente de evidencia, no como omisión confirmada.
- Inventario estático: cuatro acordeones, dos tablas en 1.2, tabla de glosario, dos iconos de advertencia; sin formularios ni reproductores. La presentación responsive y la correspondencia visual de iconos/tablas siguen pendientes.
- M1 permanece abierto y bloquea el avance a M2. Sin cambios en código, estilos ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / trazabilidad de M1 1.2 con las siete fuentes
- Se inspeccionó el artefacto textual del run 47842603679 (artifact 16070121595; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19) y se verificaron los blobs actuales del PDF y siete DOCX.
- La sección web M1 1.2 agrupa temas distribuidos entre Partes III, VI y VII, no una sección equivalente de Parte I. QA-VIS-023 detalla correspondencias por subapartado y contenido que no se localizó en las fuentes principales.
- No se localizaron Ley de Ohm, P=V×I, PWM ni clasificación analógica/digital en las siete partes principales/PDF. Se excluyen manuales complementarios como evidencia para el manual principal.
- Se documenta una diferencia PDF/DOCX en alternador: DOCX Parte VII párrs.1266–1291 desarrolla diagnóstico del sistema de carga; el PDF extraído no contiene el término.
- M1 sigue abierto; sin cambios productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-024 y QA-VIS-025
- QA-VIS-024 registra conceptos de M1 1.2.1–1.2.3 (Ley de Ohm, P=V×I, PWM, clasificación analógica/digital y sentido de electrones) sin correspondencia directa localizada en las siete fuentes principales/PDF; queda pendiente aprobación técnica.
- QA-VIS-025 registra diferencia entre fuentes: DOCX Parte VII párrs.1266–1291 contiene diagnóstico del sistema de carga/alternador, mientras que el PDF consolidado no contiene ese bloque en su extracción textual.
- M1 sigue abierto; no se modificó código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / inventario visual M1
- DOCX Parte I párrs.109–182 y PDF pp.5–8 no contienen figuras didácticas en los bloques M1 cotejados.
- Los dos usos web de warning_icon.png se inspeccionaron como iconos de advertencia (triángulo amarillo/exclamación), no como figuras; CSS 34×34 px.
- Las tablas M1 están envueltas en .table-scroll; se mantiene pendiente prueba visual responsive y teclado. Sin cambios productivos.


## 2026-12-07 — mantenimiento del checkpoint
- Se trasladaron los siete registros más antiguos de checkpoint.md a checkpoint_historico.md, conservando el contenido íntegro y manteniendo exactamente 30 registros recientes en checkpoint.md.
- Histórico commit b066d343d3698c54d03ff16be8204652d649347a; checkpoint actualizado commit bc895f66d5ff490d587a1f0c607479ff3e2ed7fb.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-026
- Se registró el requisito de evaluar la cobertura introductoria de electrónica vehicular y sistemas modernos de encendido en M1 1.2. La diferencia respecto del PDF/DOCX no se considera defecto por sí sola cuando se trata de ampliaciones didácticas correctas incorporadas después de la migración.
- Se incluyeron como criterios DC/AC, magnitudes eléctricas, polaridad, sistemas nominales de 12/24 V, batería, alternador, regulación, distribución/protección y una explicación breve de encendido por llave, botón/Smart Key, tarjeta y arranque sin botón mediante autorización electrónica y pedal de freno.
- La solicitud queda registrada para evaluación; no se modificó contenido productivo ni se implementaron todavía estas ampliaciones.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / matriz individual de M1 1.2
- Se amplió QA-VIS-023 con trazabilidad individual de los diez subapartados: PDF p.7 y pp.32–33; DOCX Partes III, VI y VII con párrafos específicos para voltaje/baterías, ignición, fusibles, relés, masa y ubicaciones.
- Se clasificaron correspondencias parciales, ampliaciones didácticas y diferencia documental del alternador. No se trató la ausencia en PDF/DOCX como defecto automático.
- QA-VIS-024 incluye validaciones técnicas pendientes sobre corriente convencional/electrones, referencia 12/24 V, rango analógico 0–12 V, afirmación PWM y regla universal Add-a-Fuse.
- QA-VIS-025 mantiene la diferencia PDF/DOCX sobre alternador; QA-VIS-026 conserva el requisito de electrónica básica y tipos modernos de encendido sin implementar cambios de contenido.
- Sin cambios productivos ni pruebas visuales de navegador; M1 continúa abierto y bloquea M2.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M1 1.3 y glosario
- Cotejados 1.3 contra PDF p.7 y DOCX Parte I párrs.140–163; se registran diferencias en detalles de competencias que QA-VIS-002 ya identificaba.
- Cotejado glosario contra PDF p.8 y DOCX Parte I párrs.166–182; QA-VIS-003 mantiene omisiones de precisión y diferencia terminológica «Ubicación (Pooling)».
- Se confirma que las entradas complementarias de telemática no desplazan el glosario fuente y que su ubicación al final de M1 es correcta.
- No hubo cambios productivos. No se ejecutó navegador ni investigación externa; se registra como limitación, no como prueba aprobada.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA estructural estático M1
- Inspeccionados modulos/modulo1.html, assets/css/style.css, assets/js/main.js, assets/js/navigation.js y referencias locales.
- Sin IDs duplicados ni enlaces internos rotos en M1; dos tablas están contenidas en wrappers de scroll horizontal; dos iconos de advertencia usan escala CSS 34×34 px.
- Los breakpoints y reglas focus-visible existen, pero no prueban el renderizado real. No se ejecutó navegador; QA visual móvil/escritorio permanece pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-027
- **Archivos:** `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambios:** registro de cotejo de introducción y presaberes M1 (PDF pp.5–6; DOCX Parte I párrs.109–138), correspondencias y ampliaciones que requieren validación de alcance.
- **Resultado:** sin cambios en HTML, CSS, JavaScript ni recursos. M1 permanece abierto; QA visual y consulta técnica externa no ejecutados por falta de herramientas disponibles.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-028
- **Archivos:** auditoría única, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambios:** cotejo de tablas/avisos M1 y revisión estática de acordeones, navegación, búsqueda, accesibilidad y CSS responsive.
- **Resultado:** sin cambios productivos. No se ejecutó prueba visual real: Chromium headless agotó el tiempo de espera al cargar el sitio remoto. M1 permanece abierto.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-029
- **Archivos:** auditoría única, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambio:** registro de excepción local de alineación izquierda en `#m1-introduccion` frente a norma de texto justificado.
- **Resultado:** hallazgo pendiente; no se modificó CSS ni contenido productivo.


## 2026-12-07 — Aclaración de alcance MAN-QA-VISUAL-FUNCIONAL-002
- Se formaliza que la fase actual es exclusivamente auditoría visual comparativa web vs PDF/Word.
- Se prohíbe modificar código, estilos, recursos, imágenes, estructura o contenido del manual y aplicar correcciones durante la auditoría.
- Los hallazgos se registran en el archivo único. La inspección estática no se contabiliza como comparación visual; sin renderizado real, el control visual queda pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / norma de auditoría y QA-VIS-030
- **Norma:** añadida a `documentos/gestion/Normas_repositorio.md` la regla de auditoría exclusivamente visual/comparativa, prohibiendo modificaciones del manual durante la fase.
- **Auditoría:** registrado QA-VIS-030 para PDF pp.5–8, Word Parte I párrs.109–182 y M1 web.
- **Resultado:** el cotejo visual lado a lado queda pendiente por falta de vistas renderizadas. No se modificó el manual productivo.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-031 — evidencia CI M1
- Se recuperó el artefacto Chromium/Playwright del run 47858867300 con capturas reales de M1 en ocho anchos de 320 a 1440 px.
- Las ocho pruebas de M1 reportan HTTP 200, sin overflow horizontal, dos imágenes cargadas, cero rotas/sin alt y cero errores JS/consola.
- Se actualizó la auditoría única para reemplazar la limitación anterior de falta de captura web: ahora queda pendiente únicamente conseguir renders de las páginas PDF/Word correspondientes para la comparación lado a lado.
- Se confirmó que los commits posteriores al render solo cambiaron documentación de gestión/históricos; no hubo cambios en código o assets productivos. Sin modificaciones al manual.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-032 y recuperación de fuente M1
- Se registró que los avisos «REGLA DE FUSIBLES» e «Importante: la ubicación no es universal» comparten el mismo icono de advertencia; queda pendiente confirmar su clasificación frente a la convención general del manual.
- Se inspeccionaron los artefactos Pages y de extracción, además de la biblioteca de archivos: no se recuperaron los renders fuente PDF pp.5–8 ni páginas Word Parte I 109–182.
- Se mantiene la comparación visual fuente-web pendiente sin sustituir las fuentes por presentaciones. No se modificó el manual ni los documentos fuente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-033 — tabla M1 móvil
- Se confirmó que la tabla 1.2.10 se comprime en 320/390 px, con fragmentación excesiva de palabras y filas altas. El hint de scroll aparece sin overflow horizontal real.
- Causa observada en la estructura actual: el wrapper no usa la variante `.table-scroll--wide` a la que CSS aplica ancho mínimo de 520 px.
- Se registra el hallazgo sin corregir código. La tabla es complemento web; no existe en los pasajes fuente M1 cotejados.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / confirmación visual QA-VIS-029
- Las capturas Chromium M1 confirman alineación izquierda del bloque «Propósito del manual» a 390 y 1440 px, frente a la norma de texto justificado.
- La tabla de glosario se revisó en 320/390 px sin recorte lateral aparente; se mantiene observación de legibilidad sin nuevo hallazgo independiente.
- No se modificó CSS ni contenido productivo.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / requisitos ampliados y QA-VIS-034
- Se ampliaron en la norma los controles de imágenes, iconos funcionales en línea, dimensiones, relaciones de aspecto, ajuste de texto, alineación, navegación, economía del lenguaje y metatexto editorial.
- Se registró el título extenso de M1 1.3 y dos frases metatextuales al cierre de 1.3/1.4 para revisión editorial futura.
- Se distinguieron las referencias internas concretas útiles de las frases que describen la estructura del manual. No se modificó contenido productivo.


## 2026-12-07 — corrección de trazabilidad de fuentes M1
- Confirmado que el PDF consolidado y Word Parte I sí están versionados en el repositorio. Se corrigió el registro para distinguir la búsqueda fallida en Library de la disponibilidad real en GitHub.
- Sigue pendiente obtener render de las páginas fuente M1 para cotejo visual; no se modificaron fuentes ni manual.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / criterios editoriales e iconográficos adicionales
- Se precisó que rótulos como «Imágenes para referencia visual» no deben aparecer en el manual web; todas las imágenes ya cumplen esa función. Se deben registrar las apariciones y retirarlas únicamente en una fase de corrección autorizada, sin retirar imágenes ni pies técnicos útiles.
- Se incorporó la semántica de triángulos: amarillo para nota importante que requiere atención; rojo para advertencia cuyo incumplimiento puede dañar el sistema eléctrico del vehículo.
- Se identificaron los recursos `warning_icon.png` (amarillo) y `warning_icon1.png` (segundo triángulo, categoría roja según el criterio del responsable), además de iconos independientes `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png` para Lock y Unlock.
- Se actualizaron normas, auditoría única, tareas, plan y checkpoint. Solo cambios de gestión documental; no se modificaron módulos, código, estilos ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-036
- Se hizo un inventario estático preliminar de rótulos de referencia visual, triángulos de advertencia y Lock/Unlock en M1–M12.
- No se encontró el rótulo literal «Imágenes para referencia visual»; se separaron pies descriptivos útiles de metatexto genérico que deberá revisarse.
- Se identificó uso de triángulo amarillo en M1/M3 y rojo en M2–M9; la clasificación final requiere leer cada aviso por su consecuencia técnica.
- Se confirmó en M7 el uso de recursos distintos para Lock y Unlock. No se modificaron archivos productivos.

 
## 2026-12-07 — prioridad de comparación visual / workflow de renders M1
- Se estableció la comparación visual directa PDF/Word contra el manual web como prioridad general obligatoria de auditoría.
- Se documentó la obligación de resolver impedimentos técnicos en la misma sesión y dejar un procedimiento reproducible en auditoría/checkpoint.
- Se agregó el workflow auxiliar `.github/workflows/qa-source-visual-m1.yml` para renderizar PDF pp.5–8 y páginas Word asociadas a párrafos 109–182. Ejecución #47890510692 en curso.
- No se modificaron módulos, estilos, imágenes ni contenido fuente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / diagnóstico QA-VIS-038
- Se inspeccionó el log del run 47890510692: la etapa DOCX falló por CRC defectuoso en `word/media/image5.png` al validar el paquete completo con python-docx; no se publicó artefacto.
- Se confirmó que HEAD c63ba8b ya contiene lectura XML directa de `word/document.xml` con zipfile/lxml para evitar validar medios ajenos al texto. Se ajustó el disparador del workflow para ejecutar esta versión al actualizar checkpoint.
- Sin cambios al manual productivo ni a las fuentes. La comparación visual queda pendiente del nuevo artefacto.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-039, primer cotejo visual M1 completado
- Se resolvió el renderizado de Word mediante lectura XML directa y conversión LibreOffice; run 47893102337 SUCCESS, artifact 16091319603.
- Se compararon PDF pp.5–8, Word Parte I páginas 6–9 y capturas web M1 desktop 1440/móvil 390. No hay figuras didácticas fuente en el tramo; introducción, presaberes, competencias y glosario están presentes. Se mantienen diferencias de texto/definiciones ya registradas en QA-VIS-002/003/004/034.
- Próxima etapa: cotejo visual de M1 1.2.1–1.2.10 con PDF pp.7,32–33 y DOCX Partes III/VI/VII. M1 abierto; M2 bloqueado. Sin cambios productivos.


## 2026-12-07 — consolidación del workflow de renders M1
- El flujo independiente de fuentes eléctricas no generó ejecución en su primer push; se integró como segundo job del workflow M1 ya registrado para asegurar ejecución y trazabilidad.
- Se añadieron los DOCX Partes III/VI/VII a los filtros y se preparó el render PDF pp.32–33 y párrafos mapeados de 1.2. Se eliminará el workflow duplicado no ejecutado.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-040, render de fuentes M1 1.2
- Run 47894752310 SUCCESS; artifact 16094590575 con PDF pp.32–33 y páginas relevantes de DOCX Partes III/VI/VII.
- Se clasificaron figuras de baterías, arneses, empalmes, ignición, fusibles, relés y alternador por su contexto operativo; no son imágenes que deban duplicarse en el bloque introductorio M1 1.2.
- La tabla de ubicaciones 1.2.10 confirma compresión excesiva a 390 px (QA-VIS-033); el glosario móvil queda como observación de legibilidad. M1 sigue abierto; M2 bloqueado.


## 2026-12-07 — ajuste de disparadores QA visual M1
- Se limitaron los eventos push a cambios en los PDF/DOCX fuente que afectan la evidencia; los commits de gestión documental ya no repiten la conversión y render. Se conserva ejecución manual por workflow_dispatch.


## 2026-12-07 — verificación final de estado del repositorio
- GitHub API confirma rama de trabajo HEAD 6f663e3753f88c700d8604d3a40f6f6f4aa3742b y main HEAD 9371492ebe968f9b4f6913d1d6f5e319c5e063e9; main no fue modificada.
- La API reporta `protected=false` para ambas ramas; se deja constancia sin alterar configuración. El README de raíz disponible es `README.txt`, no `README.md`.


## 2026-12-07 — MAN-DEV-BLOCKER-LOG-001 y continuidad M1
- Se creó Registro_bloqueos_y_metodos_resolucion.md con procedimientos reproducibles e incidentes BLK-001 a BLK-004.
- Se incorporó a Normas_repositorio.md la regla de continuidad ante fallas de conexión, comunicación, herramientas y permisos. NORMAS_DESARROLLO.md no se modificó por su prohibición expresa.
- Se continuó M1 inspeccionando los dos avisos triangulares de modulo1.html; QA-VIS-041 registra clasificación contextual pendiente. Sin cambios productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / continuidad M1 tras registro de bloqueos
- Se inspeccionaron los dos avisos triangulares de modulo1.html; ambos usan warning_icon.png amarillo. QA-VIS-041 mantiene pendiente la clasificación contextual; Add-a-Fuse sigue cuestionado en QA-VIS-024.
- Sin cambios productivos. M1 abierto; M2 bloqueado.


## 2026-12-07 — QA-VIS-041, avisos triangulares M1
- Se registró que los dos avisos de M1 1.2 utilizan el triángulo amarillo. La clasificación final queda pendiente según consecuencia técnica; Add-a-Fuse sigue cuestionado por QA-VIS-024. No se modificó código productivo.


## 2026-12-07 — ampliación de pruebas Beta M1
- Se añadieron verificaciones específicas de tabla 1.2.10, glosario, acordeones, navegación por hash, sincronización del panel y triángulos. Permanecen pendientes de ejecución en navegador real.
- Inspección estática de main.js/navigation.js/CSS confirma estructura y lógica declarada, pero no sustituye la prueba interactiva. QA-VIS-033 sigue abierto.


## 2026-12-07 — actualización del plan MAN-QA-VISUAL-FUNCIONAL-002
- Se incorporó el nuevo registro de bloqueos y el procedimiento de continuidad; QA-VIS-041 y los controles Beta M1 quedan reflejados en el plan. Sin cambios productivos.


## 2026-12-07 — continuación M1 QA-VIS-042 a QA-VIS-044
- Se inspeccionaron renders fuente PDF p.33, Word Parte III p.4 y Word Parte VII p.56 desde el artefacto 16094590575. Se documentó la composición de las figuras de batería, el alcance de diagnóstico de alternador y la clasificación contextual del aviso de ubicación.
- QA-VIS-042/043/044 agregados a la auditoría única; pruebas Beta y plan actualizados. Sin cambios a código, recursos o fuentes.


## 2026-12-07 — QA-VIS-045, automatización de navegación M1
- Se descargó y revisó el artefacto 16076068382 del run 47858867300. report.md confirma 230/230 PASS, incluidos deep links, acordeón, retorno al índice, teclado y autoavance contextual M1.
- QA-VIS-045 agregado al informe único; Pruebas Beta y plan separan los controles automatizados de los pendientes manuales. QA-VIS-001 sigue abierto. Sin cambios productivos.


## 2026-12-07 — QA-VIS-046 y actualización responsive M1
- Se descargó y analizó el artefacto responsive 16077667877. El reporte marca FAIL (149 ejecuciones, 34 incidencias), sin errores de consola. M1 no tiene fallos de carga ni overflow global en ocho viewports; QA-VIS-033 sigue confirmado por compresión visual de tabla y mensaje de scroll sin scroll interno.
- Se separaron señales automatizadas de defectos confirmados en M4/M7/M11; todos requieren cotejo directo con las fuentes antes de cambios.


## 2026-12-07 — QA-VIS-047, accesibilidad automatizada M1
- Se descargó y revisó artifact 16077167032 del run 47858867300. M1 obtuvo cero violaciones axe-core e incomplete en 390/1366 px. El job general queda REVIEW por hallazgos en otros módulos; no se atribuyen a M1.
- QA-VIS-047, Beta y checkpoint actualizados. Sin cambios productivos.


## 2026-12-07 — QA-VIS-048, cotejo visual de competencias y glosario M1
- Comparados los renders PDF pp.7–8 y Word Parte I pp.8–9 con capturas web M1 390/1440. Se documentó la estructura visual de 1.3 y 1.4 y se confirmó visualmente el contexto de QA-VIS-002/003.
- Se reutilizaron artefactos existentes; no se modificaron fuentes ni código productivo.


## 2026-12-07 — QA-VIS-049, cotejo visual de presaberes M1
- Comparados PDF p.6, Word Parte I p.7 y capturas web 390/1440. Se confirma visualmente la ampliación y diferencia terminológica de 1.1.2 ya registrada en QA-VIS-004.
- No se modificó código ni fuentes.


## 2026-12-07 — QA-VIS-050, cotejo visual M1 1.2.1–1.2.10
- Se inspeccionaron directamente los renders PNG de PDF pp.32–33 y Word Partes III, VI y VII, además de la captura Chromium móvil 390 px completa por tramos y referencia de escritorio 1440 px.
- Se documentó qué material fuente pertenece a preinstalación, arnés, fusibles, relés y diagnóstico, evitando clasificar como omisiones de M1 figuras de otros contextos.
- Se confirmó visualmente la deficiencia responsive de la tabla 1.2.10 ya registrada en QA-VIS-033. Add-a-Fuse queda pendiente de validación técnica.
- Se actualizaron informe único, tareas, Beta, plan y checkpoint. Sin cambios productivos ni modificaciones a main.


## 2026-12-07 — QA-VIS-051, cotejo visual de la introducción general M1
- Comparados PDF p.5, Word Parte I p.6 y capturas web M1 390/1440 px.
- Se confirma conservación de los cuatro párrafos y su orden, junto con fragmentación de palabras mediante guiones en cortes de línea en la web, especialmente móvil.
- Hallazgo incorporado al informe único, checkpoint, tareas, Beta y plan. No se realizaron cambios productivos.


- Se amplió QA-VIS-051 mediante inspección de las capturas M1 a 320/360/390/430/768/1024/1440 px; el patrón de fragmentación aparece en los siete anchos, más evidente en 320/360 px. Sin cambios productivos.


## 2026-12-07 — QA-VIS-052, incorporación de fuente HTML original del PDF
- Localizado `documentos/fuentes/manual/manual.html` en `documentos/fuentes/manual/`, con 115 páginas y PNG asociados. Verificada la combinación de imagen de página y texto HTML posicionado.
- Se inspeccionaron visualmente portada y páginas 9–10; se comprobó que páginas 5–8 tienen contenido textual en HTML aunque su PNG sea blanco. Se documentó método alternativo para consultar páginas/imágenes ante fallas de render.
- La fuente se utilizará solo como referencia visual/contenido; no se copiará su diseño ni se sustituirá el manual web actual. Sin cambios productivos.


## 2026-12-07 — QA-VIS-053, diferencia de jerarquía y numeración de M1
- El HTML fuente convertido presenta presaberes 1.1–1.4 en p.6, competencias bajo 2.1 en p.7 y glosario como capítulo 3 en p.8; la web reorganiza estos contenidos como 1.1.1–1.1.4, 1.3 y 1.4.
- Se registró diferencia de jerarquía/numeración y se dejó pendiente determinar prevalencia con PDF/Word vigentes. Se comprobó que p.5–8 no contienen imágenes de contenido y que p.9 sí contiene cuatro GPS rotulados (Parte II).
- Sin cambios productivos; auditoría observacional.


## 2026-12-07 — QA-VIS-053, control cruzado de rutas del PDF
- Se verificó que `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` apuntan al mismo blob SHA; no son versiones distintas.
- QA-VIS-049 confirma que PDF p.6 y Word Parte I p.7 contienen los cuatro temas en el mismo orden, pero su registro no explicita la numeración individual. Se mantiene abierta la diferencia observada entre HTML convertido y web sin atribuir prevalencia ni afirmar divergencia PDF/Word.
- Auditoría observacional; sin cambios productivos. M1 sigue abierto y M2 bloqueado.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-054
- Se amplió el cotejo de M1 1.2.8–1.2.10 con las páginas 5–9 del HTML fuente convertido y el marcado/CSS vigente.
- Se clasificaron las tres subsecciones como ampliaciones web sin figuras equivalentes en páginas fuente 5–8; la p.9 inicia Parte II y sus imágenes no deben trasladarse a M1.
- Se mantuvieron abiertos QA-VIS-033 (tabla sin scroll interno real), QA-VIS-024 (Add-a-Fuse) y QA-VIS-044 (clasificación roja del aviso de ubicación). Sin cambios productivos ni pruebas de navegador nuevas.


## 2026-12-07 — QA-VIS-055 / QA-VIS-056: cierre visual M1 e inicio M2
- Se registró QA-VIS-055: M1 cerrado como auditoría visual tras completar cotejos de introducción, presaberes, competencias, glosario, fundamentos eléctricos y referencia HTML. Las incidencias existentes permanecen abiertas para una fase independiente de corrección.
- Se registró QA-VIS-056: comparación visual inicial de páginas fuente 9–13 y recursos de imagen de M2. Se anotaron agrupación/orden de unidades descontinuadas, diferencia de acercamiento de etiquetas GV300 y correspondencias de conectores, mapa de pines, GV58 B1 y GV75W.
- Las imágenes fuente manual011.png–manual013.png ya están disponibles y fueron inspeccionadas. No se dispone de captura Chromium M2; posición web y responsive siguen pendientes. Sin cambios productivos.


## 2026-12-07 — QA-VIS-057: auditoría visual de periféricos M2
- Se compararon las imágenes fuente manual055/056 y manual084–090 con el inventario visual de M2.
- Se confirmó que los cuatro sujetos del botón de pánico están presentes, pero el orden DOM de los tres primeros difiere de la secuencia fuente.
- Se registraron omisiones de imágenes/diagramas en antena externa, micrófono, parlante, buzzer y sensores de temperatura/combustible. No se modificó el HTML ni se incorporaron recursos.
- La posición responsive de M2 queda pendiente por falta de captura Chromium renderizada.


## 2026-12-07 — QA-VIS-058: refinamiento de recursos GV300/GV58 en M2
- Se confirmó que las dos vistas de etiquetas GV300W/GV300LAU están presentes como recursos web separados; se corrige la sospecha provisional de QA-VIS-056.
- Se identificó que las imágenes de arnés GV300/GV58 corresponden a la sección fuente de ensamble de arnés (p.40), aunque aparecen dentro del bloque de modelos M2.
- Se registró la ambigüedad visual del arnés GV58 con portafusible 5A junto al texto fuente de ausencia de fusible aéreo. Sin cambios productivos.


## 2026-12-07 — QA-VIS-059: jerarquía y tablas de M2
- Se registró la diferencia entre la jerarquía de fuente p.9 y la distribución web en acordeones 2.1/2.2.
- Se compararon las tablas fuente de p.11–13 con listas/diagramas web; se verificó que los pines 1–16 GV300 aparecen enumerados, por lo que el hallazgo se limita a cambio de formato/jerarquía.
- Sin captura Chromium M2; no se evaluó maquetación responsive. Sin cambios productivos.


## 2026-12-07 — QA-VIS-060: cotejo detallado de periféricos M2
- Se inspeccionaron visualmente las páginas fuente manual084–manual090 y se compararon con M2 2.3.2–2.3.6.
- Se registraron diferencias textuales de antena, micrófono (asignación rojo→pin 1 MICP y dorado→pin 2 AGND), parlante y sensor de temperatura, además de contenido CAN/BCM añadido en el apartado de sensor de combustible sin correspondencia en ese pasaje fuente.
- Se documentaron las fotografías, diagramas y triángulos amarillos ausentes de los bloques web. Sin cambios productivos ni captura Chromium.


## 2026-12-07 — QA-VIS-061/062: botón de pánico y modelos/pines M2
- Se cotejó el texto de botón de pánico con páginas 55–57 y se registraron condensaciones y referencia de color naranja añadida.
- Se confirmó diferencia de color en pin 10 GV300 (fuente morado/línea blanca; web morado/línea negra) y omisión de los puntos de conexión del pin 6.
- Se registraron omisiones de precauciones GV58 y discrepancia entre fuente y web sobre empalmes del conector GV75W. Pendiente validación técnica independiente; sin cambios productivos.


## 2026-12-07 — QA-VIS-063: escala de triángulos amarillos M2
- Se cotejaron los marcadores de precaución de las páginas fuente 12–13 con los avisos GV58/GV75W de M2.
- El CSS web fija `.warning-icon` en 34×34 px; los triángulos fuente ocupan aproximadamente 75–80 px sobre página de 918 px y aparecen junto a marcos horizontales. Se registró diferencia estática de escala/tratamiento; sin captura Chromium ni cambios de CSS.


## 2026-12-07 — QA-VIS-064: trazabilidad del bloque de configuración estándar M2
- Se buscó el contenido de «Configuración de instalación estándar» en todo el HTML fuente convertido; no se encontraron coincidencias de las indicaciones de medidas, corte diagonal o longitud de reserva.
- Se registró como contenido añadido sin trazabilidad localizada, pendiente de cotejo DOCX. No se modificó el bloque.


## 2026-12-07 — QA-VIS-065: cotejo de micrófono y parlante M2
- Se compararon las páginas fuente 10–14 con M2 2.3.3–2.3.4. Se registró omisión de la asignación de micrófono rojo→MICP pin 1 y dorado→AGND pin 2, diferencia en el requisito de ocultamiento y ampliación de la redacción de autorización/confidencialidad.
- Se confirmó que M2 conserva las asignaciones fuente del parlante (rojo/positivo, negro/GND, blanco/pin 9, azul/pin 10) y los criterios principales de ubicación.
- No se modificó código ni recursos.


## 2026-12-07 — QA-VIS-066: figuras de periféricos M2
- Comparadas páginas fuente 14–15 con M2 2.3.4–2.3.6. Se identificaron cuatro figuras sin referencia web: ubicación del parlante, buzzer, conjunto de sensor de temperatura y sensor de nivel de combustible.
- Se precisó la diferencia entre ilustración didáctica y fotografías de componentes. No se modificaron recursos ni HTML.


## 2026-12-07 — QA-VIS-067: buzzer y sensores M2
- Se cotejaron las secciones 2.3.5–2.3.6 con fuente p.15. Se confirmó conservación del pinout de buzzer, módulo/configuración de temperatura y compatibilidad/variabilidad del sensor de combustible.
- No se detectaron omisiones textuales sustantivas en estos apartados; las figuras ausentes siguen registradas en QA-VIS-066. Sin cambios productivos.


## 2026-12-07 — QA-VIS-068: secuencia de figuras de modelos GPS M2
- Se compararon las figuras fuente p.9–10 con los recursos web de identificación de modelos. Se registró inversión del orden visual CalAmp/GMT100 en p.9; los cuatro modelos de p.10 están representados.
- Sin cambios de HTML ni recursos.


## 2026-12-07 — QA-VIS-069: cotejo DOCX de configuración estándar M2
- Revisadas las extracciones textuales de las siete partes DOCX originales (artefacto run 47842603679; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19).
- No se localizaron las instrucciones generales de medir antes de cortar, cortar en diagonal conductores no utilizados ni conservar longitud de reserva.
- La coincidencia de Parte IV, párrafo 155, se limita al cable del botón de pánico y no respalda el bloque general.
- Sin cambios productivos.


## 2026-12-07 — QA-VIS-070: cierre de inspección visual renderizada M2
- Se renderizaron 15 páginas del HTML convertido del PDF (índices 9–13, 55–57 y 84–90) con Chromium a 918×1188 px, y Word Parte I páginas 10–15 a 1102×1426 px mediante LibreOffice/PyMuPDF.
- Se capturó M2 web a 390×844, 768×1024 y 1366×900. Los cuatro acordeones quedaron expandidos; 21 imágenes cargaron; no hubo imágenes rotas, alt ausentes, overflow horizontal ni errores JS/consola.
- Se confirmó solapamiento del botón sticky «Contenido» con el encabezado 2.3.6 en móvil y tablet. Se mantienen los hallazgos de orden CalAmp/GMT100, tablas de pines, botón de pánico y ausencia de figuras periféricas ya trazados.
- Se registró que 2.4 CAN/LIN no tiene sección fuente equivalente identificada; la fuente solo contiene menciones aisladas de CAN/BCM en otros contextos.
- Artefactos: run 47936007594; web ID 16112901093 (SHA-256 b6ea22f2a0f6e6485bb699a22c8eb6e645f7756ed009159613704b49e46ccfed); Word ID 16111492718 (SHA-256 7d69d53b6188fc4ce9fb08e245c7d6a4945586aec7daef0e778e5f03510f6a84).
- M2 queda cerrado en fase observacional. No se modificó código, contenido ni recursos productivos; las correcciones quedan para fase posterior autorizada.


## 2026-12-07 — QA-VIS-071: evidencia renderizada inicial de M3
- Se renderizaron 16 páginas del HTML convertido del PDF (pp.20–35) y Word Parte II (párrafos 155–259, páginas Word 6–15).
- Se capturó M3 web a 360, 390, 768 y 1366 px. Los 38 recursos de imagen cargaron, sin errores JS/consola ni overflow; tres alt vacíos son iconos decorativos de advertencia.
- Se confirmó que las fotografías reales de baterías están presentes en una imagen compuesta; se cierra la ausencia reportada en QA-VIS-013. Se mantiene QA-VIS-042 por el orden distinto de fotografías y diagramas.
- Se registraron el solapamiento sticky con 3.1.6.1, las tarjetas de procedimiento estrechas en móvil y diferencias de secuencia/voltaje/Smart Key.
- Workflow run 47937089125; web ID 16111408977, SHA-256 bcd047a033bfba4dae30569e7733071d1d2855d9ef2528695ab0b99923b9f5c5; Word ID 16112502131, SHA-256 159541c9bc6ddbe3c2aa2724d7784dbbcfbd70e8dce6f6440e4162277642dda6.
- M3 permanece en curso; no se modificó código, contenido ni recursos productivos.


## 2026-12-07 — QA-VIS-072: cierre visual M3 y continuidad M4
- M3 queda cerrado en la fase observacional tras renderizar PDF/HTML pp.20–35, Word Parte II párrs.155–259 y web a 360/390/768/1366 px.
- Se confirmó que las fotos reales de baterías están presentes en la imagen compuesta; QA-VIS-013 se cierra. QA-VIS-042 permanece por el orden distinto de fotos/diagramas.
- Se verificó que las imágenes de ratchet/llaves métricas/palanca y cable coaxial/fibra óptica están representadas en M5; no son omisiones globales. La imagen del relé general 12/24 V no se localizó en M3/M4/M5 y queda pendiente.
- Se mantienen diferencias técnicas de Smart Key/voltaje y de secuencia de procedimiento, documentadas en QA-VIS-010/011/012.
- Siguiente etapa: M4, arnés, conexiones, empalmes, terminales y periféricos. No se modificó el manual web.


## 2026-12-07 — QA-VIS-073: cierre visual M4 y continuidad M5
- Se renderizaron 26 páginas HTML/PDF (índices 10–12, 35–50 y 84–90), 14 páginas Word (Parte III párrs.194–236 y Parte IV párrs.21–138) y M4 web a 360/390/768/1366 px.
- Resultados web: cinco acordeones expandidos, 24 imágenes cargadas, cero rotas, cero alt ausentes, cuatro alt vacíos decorativos, cero overflow y cero errores JS/consola.
- Se confirma solapamiento sticky en el encabezado de distribución/tendido en móvil/tablet.
- QA-VIS-014/015/016 se revalidan: contradicción de soldadura para micrófono, sección 4.5 sin imágenes/pinouts/ubicación de periféricos y afirmación «Norma Técnica» Western Union sin referencia.
- M4 queda cerrado en fase observacional; no se modificó el manual web.
- Siguiente etapa: M5, seguridad y herramientas; revalidar QA-VIS-016/017/018.


## 2026-12-07 — QA-VIS-074: cierre visual M5 y continuidad M6
- Se renderizaron PDF/HTML pp.14–20 (7 páginas), Word Parte II párrs.1–151 (páginas 1–5) y M5 web a 360/390/768/1366 px.
- Resultados: cuatro acordeones, 33 imágenes cargadas, cero rotas, cero alt ausentes, cinco alt vacíos decorativos, cero overflow y cero errores JS/consola.
- QA-VIS-016 se confirma: medidas Torx/hex/sockets y ejemplo Ford Escape 2008–2012 no aparecen en las fuentes.
- QA-VIS-017 se confirma como discrepancia intermodular: M5 sigue la fuente p.15 sobre brillo aproximado; M3 presenta una restricción distinta.
- QA-VIS-018 se cierra como no duplicación sustantiva: M4/M5/M6 presentan contenidos complementarios.
- M5 queda cerrado en fase observacional; siguiente módulo M6, desmontaje, desinstalación y reactivación.


## 2026-12-07 — QA-VIS-075: cierre visual M6 y continuidad M7
- Renderizados PDF/HTML pp.100–108, Word Parte VII párrs.555–721 (páginas principales 22–28) y web M6 a 360/390/768/1366 px.
- Resultados: siete acordeones, dos imágenes, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow y cero errores JS/consola.
- QA-VIS-019/020 confirmados: falta método/figura del botón de pánico y umbral de un mes/condición REC. QA-VIS-021 se cierra por respaldo en PDF pp.25–28.
- M6 cerrado en fase observacional; siguiente etapa M7, señales y relés.


## 2026-12-07 — QA-VIS-076: cierre visual M7 y continuidad M8
- Se renderizaron 33 páginas HTML/PDF, 39 páginas Word (Partes III/IV/V/VI) y M7 web a 360/390/768/1366 px.
- Resultados: cinco acordeones, 53 imágenes cargadas, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow/errores, seis iframes (cuatro IDs únicos).
- Los reproductores se ven negros en las capturas automatizadas, aunque existen enlaces alternativos a YouTube; reproducción real pendiente de verificación.
- Sticky se solapa en móvil/tablet y las galerías dejan espacios verticales excesivos. Se confirma trazabilidad de modelos/relés y se cierra la brecha del relé general 12/24 V (QA-VIS-072) por imágenes en M7.
- M7 queda cerrado en fase observacional; siguiente etapa M8, configuración y diagnóstico.


## 2026-12-07 — QA-VIS-077: cierre visual M8 y continuidad M9
- Se renderizaron PDF/HTML índices109–115 (7 páginas) y M8 web a 360/390/768/1366 px.
- Resultados: cuatro acordeones, tres tablas, tres iconos de advertencia, cero imágenes rotas, cero alt ausentes, cero overflow y cero errores JS/consola.
- La tabla principal usa scroll horizontal con aviso visible; el sticky se solapa con el encabezado inicial en móvil/tablet.
- M8 coincide con el capítulo fuente X «Revisión por falla»; no se identificó DOCX específico.
- M8 queda cerrado en fase observacional; siguiente etapa M9, casos especiales.


## 2026-12-07 — QA-VIS-078: M9 cerrado y M10 iniciado
- Renderizados Word Parte VI párrs.23–75 y Parte VII párrs.555–721; PDF/HTML índices100–108 como contexto M6; web M9 a 360/390/768/1366.
- Cinco acordeones, tres iconos cargados, cero imágenes rotas, cero overflow y cero errores JS/consola. Sticky se superpone en móvil/tablet.
- 9.2 solo contiene un enunciado de caso de parabrisas térmico, sin desarrollo ni fuente Word localizada. Se registra como sección incompleta.
- 9.3 coincide sustancialmente con la lista de modelos restringidos en Word Parte VI. 9.4 y 9.5 amplían contenidos resumidos en M6; no son duplicaciones completas.
- Word Parte VII p.22–23 explica seguir el cable del botón de pánico hasta el arnés GPS; la web solo indica que puede ayudar a localizarlo. Omisión parcial registrada.
- M9 queda cerrado observacionalmente. M10 inicia con investigación de fabricantes, glosario y control documental.
- Artefactos: web 16114372972 (SHA-256 59ad863d2f36a16ad3581dc92bdf8fdd61a969d183bc4e6421729555cf5d40f3); Word 16116056979 (SHA-256 c90f361c7db155ea5e214e0ff015e7c366eb8aa1e122d3741c1fc34e73363dc6).


## 2026-12-07 — QA-VIS-079: M10 cerrado y M11 iniciado
- Renderizados índices PDF/HTML 66–73 y 94–98 como contexto (13 páginas) y web M10 en cuatro viewports.
- Cinco acordeones, cero imágenes, cero overflow y cero errores JS/consola. Sticky se superpone en móvil/tablet; el glosario ocupa 4466 px a 360 px.
- Los índices PDF renderizados corresponden a contenido M7 y no respaldan directamente M10. No se identificó DOCX/PDF específico para fabricantes, glosario o control documental.
- M10 queda cerrado con alcance limitado por ausencia de fuente directa. M11 inicia con las fuentes dedicadas GPS Tracker ST.pdf y GPS Tracker ST.docx.
- Artefacto M10 16114089500, SHA-256 69522a2e7f3aabc748fd3f2f9ef3c0dc86ead98189583f7004d837f64f519144.


## 2026-12-07 — QA-VIS-080: M11 cerrado y M12 iniciado
- Renderizados GPS Tracker ST.pdf (2 páginas) y GPS Tracker ST.docx (3 páginas, página 2 en blanco); M11 web en cuatro viewports.
- Tres acordeones, tres imágenes cargadas, cero rotas, cero overflow y cero errores JS/consola. Sticky se solapa en móvil/tablet.
- Confirmado pinout: 86 rojo +12 V constante, 85 negro GND, 30 verde y 87a azul no se utilizan. La tabla web coincide, pero el diagrama web no muestra la referencia al pin 87a azul que sí aparece en PDF.
- Coinciden prefijo R2 en IMEI/SIM, campos Serie 1/2 y pruebas con monitoreo limitadas a ubicación.
- Defecto HTML: aparece «\\n» literal antes de la primera figura. M11 queda cerrado observacionalmente; M12 inicia con Dashcam JC371.
- Artefacto 16116104021, SHA-256 91026bdfda8f54b2bcf1bed03733af82ff76abb54b24368303391958a79edf63.

## 2026-12-07 — QA-VIS-088: cierre de auditoría visual M12 y corrección del identificador de capturas
- Se renderizaron Dashcam_JC371_Manual_v2.pdf (15 páginas), Dashcam_JC371_Manual_v2.docx (16 páginas convertidas) y M12 web en 360/390/768/1366 px.
- Se expandieron 19 acordeones; 29 referencias de imagen (28 WebP únicos), 0 rotas, 0 alt ausentes/vacíos, 0 overflow horizontal, 0 errores JS/consola y 0 solicitudes fallidas.
- Se registraron QA-VIS-081–087: tabla de operación agrupada bajo accesorios, colores LED incorrectos, marcadores de paso duplicados, pares de imágenes fuente apilados, figura de comunicación celular duplicada/pixelada con texto alt repetido, encabezado 4.7 desplazado y solapamiento sticky.
- M12 queda cerrado en fase observacional. No se modificó HTML, CSS, contenido ni imágenes productivas.
- Se corrigió únicamente el auxiliar `scripts/qa/visual-m12.cjs`: nombres de captura `m11-*` pasan a `m12-*`. La lógica de navegación/captura y las rutas no cambian. Respaldo exacto previo conservado fuera del repositorio durante el cambio.
- Evidencia inicial: run 47946450268, artifact 16116716375, SHA-256 8cf1462c565f5428f786b152caf6ab5869191cb1670870ce635a00a93c400f46. Se ejecutará nuevamente el workflow tras el cambio del auxiliar.

## 2026-12-07 — QA auxiliar M12 revalidado y continuidad de backlog
- `scripts/qa/visual-m12.cjs`: dos prefijos de salida `m11-` cambiados a `m12-`; diff revisado contra respaldo temporal exacto y `node --check` PASS.
- GitHub Actions run 47948110709 SUCCESS; cuatro capturas M12, cero fallos; artifact 16116703377, SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1.
- QA-VIS-089 registra colisiones históricas de IDs 016, 023, 024 y 031 y establece alias de desambiguación sin reescribir registros previos.
- Próxima fase: consolidar/priorizar backlog correctivo sin tocar producción hasta autorización expresa.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: matriz inicial del backlog M1–M12
- Se creó `Matriz_backlog_correctivo_M1-M12.md` con grupos P1–P4, referencias QA, dependencias técnicas, fuentes no localizadas y controles Beta.
- Se mantuvo la fase en análisis/planificación: no se modificó HTML, CSS, JavaScript, contenido ni recursos productivos.
- Se registró que las decisiones técnicas de pines, alimentación, soldadura, medición de voltaje y prevalencia PDF/DOCX requieren validación autorizada antes de proponer cambios.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: lista de cambios atómicos por archivo
- Se creó `Lista_cambios_atomicos_MAN-QA-CORRECTIVO-001.md`, que desglosa los hallazgos por archivo, referencias QA, dependencias técnicas y orden sugerido de lotes.
- No se editó ningún archivo productivo. La fase permanece en análisis y planificación, pendiente de validación del responsable y autorización expresa.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: lotes y dependencias definidos
- Se documentaron lotes 0–4: decisiones técnicas; modelos/conexiones; contenido/medios; UX compartida; aceptación Beta.
- Se actualizó Tareas_activas_51.md: matriz, lista atómica y lotes propuestos completados como planificación. La ejecución de cualquier lote sigue bloqueada hasta autorización expresa.

## 2026-12-07 — QA-VIS-090 y reconciliación de tareas heredadas
- Se documentó la contradicción de ubicación de montaje JC371 (QA-VIS-090) y se incorporó a matriz, lista atómica, plan y Beta.
- Se reconciliaron planes previos: UX013/lector de pantalla, revisión manual de grupos de imágenes, privacidad de image11, estado de MAN-UX-EDT-141 y recursos OEM M10 pendientes.
- Se confirmó como cerrada la corrección MAN-UX-SAFETY-011 mediante MAN-UX-IGN-SAFE-012 y la migración segura MAN-ELECTRICAL-CONTENT-102; no reabrir tareas completadas.
- No se modificó producción.

## 2026-12-07 — MAN-QA-CORRECTIVO-002: backlog ejecutable y plan por fases
- Se creó `Backlog_ejecutable_QA_VIS_001-090.md` con paquetes de tareas atómicas, acciones, archivos, dependencias y criterios de aceptación.
- Se creó `Plan_MAN-QA-CORRECTIVO-002.md` con fases 0–7, orden de ejecución, gates y próxima tarea.
- Se creó `Tareas_activas_52.md` y se actualizó el registro maestro para apuntar a la nueva tarea vigente.
- Se distinguieron hallazgos accionables de registros de evidencia/cierre; se conservaron alias históricos de QA-VIS-016/023/024/031.
- No se modificaron archivos productivos ni fuentes Word/PDF. Próxima tarea: MAN-CORR-A02, corrección sticky/encabezados tras inspección y respaldo.

## 2026-12-07 — Ajuste de trazabilidad individual QA-VIS-001–090
- Se reemplazó la tabla de rangos por una asignación individual para cada identificador QA-VIS-001–090.
- Se preservaron alias de identificadores históricos duplicados y se separaron defectos accionables de registros de evidencia/proceso/cierre.
- Próxima tarea: MAN-CORR-A02 — inspección y corrección focalizada del sticky/encabezados en móvil/tablet.

## 2026-12-07 — Inicio MAN-CORR-A02: auditoría focalizada sticky/encabezados
- Archivos auditados: `assets/css/style.css` (línea 1, 17, 108), `assets/js/navigation.js` (navegación por hash y scrollIntoView, líneas 145–180) y estructura común de módulos 1–12.
- Causa identificada: el control sticky móvil/tablet ocupa la franja superior; los destinos internos se alinean al inicio del viewport y no reservan margen suficiente.
- Se creó `Auditoria_MAN-CORR-A02.md`, `Plan_MAN-CORR-A02.md` y `Tareas_activas_53.md`.
- No se modificó código productivo en el commit de inicio. Próximo: respaldo exacto de style.css y aplicación del offset CSS focalizado.

## 2026-12-07 — MAN-CORR-A02: offset de navegación sticky en móvil/tablet
- Archivo: `assets/css/style.css`, dentro de `@media(max-width:850px)`; añadido `scroll-margin-top:4.5rem` para encabezado del módulo, destinos con ID dentro de main y acordeones.
- Respaldo exacto SHA: `1f0e46677acdb6e7dc0b67785c6d57c8e278d8d7`. Comparación PASS: única regla añadida, 376→377 líneas.
- Code Review estático PASS. No se alteró JavaScript, HTML ni comportamiento desktop.
- Inspección visual de navegador pendiente por falta de previsualizador en el entorno; no se declara aceptación visual.
- Próxima tarea: MAN-CORR-A01 después de completar la verificación visual pendiente de A02.

## 2026-12-07 — Ajuste de offset y previsualización MAN-CORR-A02
- `assets/css/style.css`: `scroll-margin-top` ajustado a 3.5rem; combinado con el `scroll-padding-top:1rem` existente, el offset total es 4.5rem (72 px).
- Respaldo exacto de la versión previa al ajuste: SHA `2510eada9bc11e611aa96cc702240232b2c661c9`; el ajuste modifica un único valor.
- Mockup local focalizado probado con Playwright 1.57.0/Chromium 144.0.7559.96. Targets accordion/panel/heading en 360, 390, 768 y 1366 px: cero intersecciones; capturas 390 y 768 inspeccionadas.
- El mockup no representa el sitio completo. La validación integrada queda pendiente porque el navegador no pudo acceder a GitHub por falta de resolución de red.
- Próxima tarea: MAN-CORR-A01.

## 2026-12-07 — Inicio MAN-CORR-A01: sincronización de navegación activa
- Auditoría de `assets/js/navigation.js`: el estado `aria-current` depende solo del hash; no hay sincronización con scroll manual.
- Se confirmó que el índice contiene enlaces a doce módulos y subenlaces M3; la futura lógica debe filtrar pathname actual y mantener IDs dinámicos.
- Se crearon `Auditoria_MAN-CORR-A01.md`, `Plan_MAN-CORR-A01.md`, `Tareas_activas_54.md`; maestro actualizado.
- Se corrigió la documentación A02 para reflejar `scroll-margin-top:3.5rem` más `scroll-padding-top:1rem`; mockup PASS en cuatro viewports, validación integrada pendiente.
- No se modificó `navigation.js` en el checkpoint de inicio. Siguiente paso: respaldo exacto e implementación del observador.

## 2026-12-07 — MAN-CORR-A01: sincronizar enlace activo con desplazamiento
- Archivo: `assets/js/navigation.js`; se añadió observación de destinos del módulo actual con IntersectionObserver y fallback pasivo con requestAnimationFrame.
- `updateActiveLink()` ahora filtra por pathname y hash; `setActiveLink()` centraliza aria-current. No se altera hash/history durante scroll manual.
- Respaldo exacto SHA `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`; diff revisado y Code Review estático PASS.
- Mockup Playwright/Chromium: scroll a acordeones y subencabezado M3 en 390/768/1366; enlace correcto activo, otros módulos excluidos, hash intacto. Fallback probado en 390/1366. Capturas inspeccionadas.
- Integración del sitio completo pendiente por falta de red en navegador local.
- Próxima tarea: MAN-CORR-A03 — tabla eléctrica M1.

## 2026-12-07 — Inicio MAN-CORR-A03: tabla eléctrica M1 y hints
- Se auditó M1 §1.2.10 y el glosario, reglas de tabla/hint y el script común main.js.
- Se confirmó que M1 no aplica table-scroll--wide, aunque CSS ya define min-width 520 px para ese modificador; el hint actual se muestra por breakpoint, no por overflow.
- Se inspeccionaron los hints de M8, M10 y M11 y se confirmó que los doce módulos cargan main.js; el helper común debe medir el overflow real.
- Se crearon Auditoria_MAN-CORR-A03.md, Plan_MAN-CORR-A03.md, Tareas_activas_55.md; se actualizó el backlog y maestro.
- No se modificó código productivo en este commit. Próximo: respaldos exactos y corrección acotada.

## 2026-12-07 — MAN-CORR-A03: tabla eléctrica M1 y hints por overflow
- modulos/modulo1.html: agregado table-scroll--wide al wrapper de §1.2.10; no se alteró el contenido.
- assets/css/style.css: el hint queda oculto por defecto y se muestra mediante .is-visible.
- assets/js/main.js: medición scrollWidth > clientWidth con ResizeObserver, fallback MutationObserver, resize y eventos de apertura/hash.
- Respaldos exactos: modulo1.html 3bc55e4f56c87630307653dba927d1b0a593c3c5; style.css c43d771820e375175d7332d7499e9215747cc9bc; main.js e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55.
- Mockup Playwright/Chromium PASS en 320/390/575/576/700/768/851/915/1366: hint visible solo con overflow real; glosario sin hint; página sin overflow. Fallback MutationObserver PASS.
- Validación integrada del sitio completo pendiente por falta de red en navegador local.
- Próxima tarea: MAN-CORR-A04.

## 2026-12-07 — Inicio MAN-CORR-A04: propósito y economía editorial M1
- Se confirmó que la excepción de alineación izquierda fue registrada como hallazgo pendiente, no como aprobación; se aplicará la norma de texto justificado.
- Se delimitaron cambios editoriales: título 1.3 más breve, conservar referencia a módulos concretos, retirar segunda oración metatextual de 1.3 y frase final genérica de 1.4; conservar contenido técnico y cuatro párrafos del propósito.
- Se crearon Auditoria_MAN-CORR-A04.md, Plan_MAN-CORR-A04.md y Tareas_activas_56.md; se actualizó el backlog y registro maestro.
- No se modificó código productivo en este commit. Próximo: respaldos exactos e implementación focalizada.

## 2026-12-07 — MAN-CORR-A04: alineación y economía editorial M1
- modulos/modulo1.html: título 1.3 acortado; referencia concreta a módulos conservada; metatexto redundante de 1.3 y frase final genérica de 1.4 retirados.
- assets/css/style.css: #m1-introduccion ahora usa text-align:justify, según la norma y sin excepción local no aprobada.
- Respaldos exactos: modulo1.html 7fc4a477d16c1226cf6201041f414b2a82ab8208; style.css 280911fcd324d01654477f3e0ff58c43c55da2fe.
- Cuatro párrafos de propósito y siete competencias permanecen intactos; Code Review PASS.
- Mockup Playwright/Chromium en 390×844 y 1440×1000: justificación correcta y sin overflow; sitio completo no disponible por red.
- Próxima tarea: MAN-CORR-A05.

## 2026-12-07 — Inicio MAN-CORR-A05: clasificación de avisos M1/M2
- Se clasificaron por consecuencia cinco avisos: M1 ubicación no universal (rojo); M1 Add-a-Fuse (pendiente de validación); M2 rango GV300, secuencia GV58LAU y conector GV75W (rojos).
- Se identificó diferencia dimensional de M2: icono fijo 34 px frente a 75–80 px en página fuente; se definió modifier exclusivo M2 de 34–80 px.
- Se crearon Auditoria_MAN-CORR-A05.md, Plan_MAN-CORR-A05.md, Tareas_activas_57.md; maestro y backlog actualizados.
- No se modificaron archivos productivos en este commit. Próximo: respaldos exactos y cambios puntuales.

## 2026-12-07 — MAN-CORR-A05: clasificación y escala de avisos M1/M2
- M1: el aviso «Importante: la ubicación no es universal» cambia al icono rojo warning_icon1.png. Add-a-Fuse queda amarillo y sin decisión final hasta validar QA-VIS-024.
- M2: los avisos GV300, GV58LAU y GV75W permanecen rojos y reciben modifier warning-icon--m2; CSS escala de 34 a 80 px según viewport.
- Respaldos exactos: modulo1.html 524820ae2892b78d71907f0699289ae87252eb54; modulo2.html 1a394d6806492ef0d2af3e1de8a9593eabf4a647; style.css 7187a219134437cd6afdc7ff4a1f1eb8d37e9bec.
- Code Review PASS. Mockup 390/768/1366: iconos 34/61.44/80 px, sin overflow, textos legibles.
- Integración visual del sitio completo pendiente por falta de red.
- Próxima tarea: MAN-CORR-A06.

## 2026-12-07 — Inicio MAN-CORR-A06: galerías y medios M7
- Se descargaron y revisaron artefactos QA web (16113249254) y Word (16114323798), incluidos PDF/Word renderizados.
- Se confirmó duplicación de m7_bloqueo_seguros_iconos.png; se mantendrá una sola figura suplementaria y los iconos individuales Lock/Unlock.
- Se identificaron grupos dinámicos de figuras M7 con relaciones de aspecto muy distintas; se definió apilado responsive en móvil/tablet y galería horizontal en escritorio.
- Se verificaron seis iframes, cuatro IDs únicos y cinco fallbacks reconocidos por URL youtube.com; el primer iframe carece de fallback. Se añadirá el sexto. Reproducción real no validada por captura.
- Se actualizó A02 para registrar el solapamiento sticky adicional observado en M7.
- Se crearon Auditoria_MAN-CORR-A06.md, Plan_MAN-CORR-A06.md y Tareas_activas_58.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldos exactos e implementación.

## 2026-12-07 — MAN-CORR-A06: galerías y videos M7
- modulos/modulo7.html: figura compuesta Lock/Unlock duplicada reducida a una; fallback añadido al primer iframe. Se conservan iconos individuales y seis videos.
- assets/js/image-layout.js: grupos formados solo por m7-source-figure reciben image-sequence--m7.
- assets/css/style.css: M7 apila secuencias en ≤850 px, imágenes con max-height40vh y object-fit:contain; escritorio horizontal con límite 40vh.
- Respaldos exactos: modulo7.html 337fb01e4a7752602aed660ff2178c0f8ba6f0e1; style.css 756bc8018217b265f1bde4e6722e504e0f0f0331; image-layout.js e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca.
- Mockup Playwright/Chromium con relaciones de aspecto fuente a 390/768/1366: sin overflow; galerías responsive; capturas revisadas.
- Seis iframes, cuatro IDs únicos y seis fallbacks; reproducción real pendiente de validación externa.
- Sticky M7 permanece bajo MAN-CORR-A02.
- Próxima tarea: MAN-CORR-B01.

## 2026-12-07 — Inicio MAN-CORR-B01: competencias de instalación M1
- Se descargaron y cotejaron el texto extraído y las páginas renderizadas de PDF p.7 y DOCX Parte I p.8; se confirmaron las omisiones/reemplazos en las siete competencias.
- Se definió restaurar títulos y detalles fuente y mantener las aclaraciones web únicamente como complemento.
- Se crearon Auditoria_MAN-CORR-B01.md, Plan_MAN-CORR-B01.md y Tareas_activas_59.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldo exacto y edición del acordeón 1.3.

## 2026-12-07 — MAN-CORR-B01: restituir competencias de instalación M1
- modulos/modulo1.html, acordeón 1.3: restaurados los siete títulos y detalles de PDF p.7/DOCX Parte I p.8.
- Se conservaron complementos actuales de seguridad y referencia al M5; no se agregaron procedimientos, valores ni pinouts.
- Respaldo: 53991a019d890830a71643bf825087b4d9dbe52f; archivo actualizado: 445240b1d1557297855a0a066de01fd8778be8c5.
- Code Review PASS; comparación fuente PASS; mockup 390/1366 PASS sin overflow.
- Próxima tarea: MAN-CORR-B02 — glosario y terminología M1.

## 2026-12-07 — Inicio MAN-CORR-B02: glosario y terminología M1
- Se cotejaron PDF p.8 y DOCX Parte I p.9 (párrafos 166–182); se confirmaron atributos omitidos en nueve definiciones y el cambio de «Ubicación (Pooling)» a «Consulta de ubicación».
- Se definió restaurar las 14 entradas fuente y conservar GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID como complementarias.
- Se crearon Auditoria_MAN-CORR-B02.md, Plan_MAN-CORR-B02.md y Tareas_activas_60.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldo exacto y edición de la tabla.

## 2026-12-07 — MAN-CORR-B02: restaurar glosario M1
- modulos/modulo1.html: restituidos los atributos fuente de las 14 definiciones y «Ubicación (Pooling)»; siete términos GNSS/telemática complementarios conservados al final.
- Se añadió table-scroll--wide al wrapper existente para activar el desplazamiento interno en móvil; no se modificó CSS/JS.
- Respaldo 445240b1d1557297855a0a066de01fd8778be8c5; archivo actualizado 4960333488d81084d8ddc3d23bafcb2032ca8fb8.
- Code Review PASS; mockup 390/768/1366 PASS, sin overflow de página; hint visible solo cuando hay scroll.
- Próxima tarea: MAN-CORR-B03 — resolver «Triangulación»/«Trilateración».

## 2026-12-07 — MAN-CORR-B03: decisión terminológica GNSS pendiente
- QA-VIS-004/049: fuente PDF/DOCX usa «Triangulación» y coordenadas latitud/longitud/altitud; web usa «Trilateración» y omite altitud en la frase.
- Se documentó que trilateración es el término técnico preciso para el cálculo basado en distancias; se propone conservar la precisión técnica y mencionar la terminología fuente.
- La tarea queda BLOQUEADA hasta aprobación del responsable; no se modifica HTML.
- Siguiente tarea ejecutable: MAN-CORR-B04, matriz de trazabilidad de ampliaciones eléctricas M1.

## 2026-12-07 — MAN-CORR-B04: matriz de trazabilidad de M1 1.2
- Se cotejaron las diez subsecciones con PDF y DOCX I–VII, usando extracción verificable artifact 16070121595.
- Se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación respaldado/parcial/ampliación no localizada.
- Se documentó como riesgo prioritario «Use siempre Add-a-Fuse», además de PWM, 0–12V, Ley de Ohm y P=V×I sin respaldo directo.
- Se aclaró que el panel 1.2 contiene una tabla y dos avisos; la segunda tabla de M1 es el glosario 1.4.
- No se modificó código productivo. Próximo: MAN-CORR-B05, cobertura de alternador PDF/DOCX.

## 2026-12-07 — MAN-CORR-B05: cobertura del alternador PDF/DOCX
- Se verificó que el PDF consolidado no contiene alternador/regulador/sistema de carga y que DOCX Parte VII ¶1266–1291 sí desarrolla el tema.
- La web M1 1.2.5 es una síntesis conceptual compatible con DOCX VII; las normas no definen precedencia entre PDF y DOCX cuando difieren.
- Se creó Decision_Alternador_B05.md y la tarea queda BLOQUEADA hasta decisión del responsable. No se modificó código ni fuentes.
- Siguiente tarea independiente: MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.

## 2026-12-07 — Inicio MAN-CORR-C04: orden y jerarquía M2
- Se cotejó DOCX Parte I p.9–13 y artifact visual QA 16112901093.
- Se confirmó que el PNG compuesto coloca CalAmp antes de GMT100; la fuente ordena GV55/GV100 → GV300 → GMT100 → CalAmp.
- Se definió reutilizar el PNG original con dos recortes CSS, mover las cuatro capacidades al inicio de 2.2 y ordenar las galerías según la fuente.
- Se verificó que los pinouts GV300 (16), GV58LAU (6) y GV75W (4) están completos en listas; se conservan por legibilidad móvil.
- Se crearon Auditoria_MAN-CORR-C04.md y Plan_MAN-CORR-C04.md; próximo: respaldo e implementación.

## 2026-12-07 — MAN-CORR-C04: reordenar jerarquía y figuras M2
- modulos/modulo2.html: clasificación/capacidades movidas al inicio; unidades descontinuadas, galería, protocolo, unidades actuales, figuras y funcionalidades en orden fuente.
- La galería obsoleta ahora muestra GV55/GV100 + GV300, GMT100 y CalAmp. El PNG compuesto original se reutiliza mediante dos recortes CSS; no se modificó el recurso.
- assets/css/style.css: estilos scoped de recorte proporcionales al alto editorial de 260px.
- Se conservaron listas/diagramas de pinout completos: 16 pines GV300, 6 GV58LAU y 4 GV75W.
- Mockup Playwright/Chromium 390/768/1366 PASS; sin overflow de página y con scroll interno de galerías.
- Próxima tarea: MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.

## 2026-12-07 — Inicio MAN-CORR-C05: botón de pánico y periféricos M2
- Se cotejaron QA-VIS-057/060/061/066/067 y páginas fuente manual055–056 y manual084–090.
- Botón de pánico: los cuatro recursos existen; orden DOM actual difiere de fuente. Se autoriza reordenar a redondo, rectangular, empalme e instalado.
- Antena, micrófono, parlante, buzzer y sensores: figuras fuente confirmadas ausentes en M2; no hay recursos individuales equivalentes en assets/images. Los PNG disponibles son páginas completas, por lo que la extracción fiel debe resolverse antes de publicar.
- Se crearon Auditoria_MAN-CORR-C05.md, Plan_MAN-CORR-C05.md y Tareas_activas_65.md; maestro y backlog actualizados.
- No se modificó código ni recursos productivos en este commit. Próximo: respaldo exacto y corrección acotada del orden del botón de pánico.

## 2026-12-07 — MAN-CORR-C05: orden de imágenes del botón de pánico M2
- modulos/modulo2.html respaldado (SHA 47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde).
- Secuencia corregida a pulsador redondo (_2), rectangular (_1), empalme (_3) e instalado (_4), conforme a manual055–056.
- Verificación estática PASS: imágenes/alt conservados; solo reordenamiento DOM, sin cambios técnicos.
- Figuras individuales faltantes de antena, micrófono, parlante, buzzer y sensores continúan pendientes de extracción fiel desde DOCX/PDF; C05 permanece abierta.

## 2026-12-07 — MAN-CORR-C05: habilitar extracción verificable de medios fuente
- Se localizó el extractor existente scripts/extraer_medios_fuentes.py y el workflow que publica docx-media-verified (221 medios verificados por tamaño/hash) con inventario/contexto.
- .github/workflows/extraccion-fuentes.yml ahora incluye modulos/modulo2.html como ruta de disparo; el siguiente commit usa [parity-only] para evitar integradores productivos.
- No se añaden imágenes en esta fase. Próximo: inspeccionar el artefacto y mapear los medios originales de periféricos M2.

## 2026-12-08 — MAN-CORR-C05: extracción verificada de figuras originales
- Se descargaron los artefactos docx-media-verified y fuentes-texto-trazabilidad del workflow 47840500125.
- Hojas de contacto e índice contextual permitieron identificar 14 medios originales únicos de Parte I/VI/VII para antena, micrófono, parlante, buzzer y sensores.
- Parte VI image24 es duplicado exacto de Parte I image8; se reutiliza una sola copia. Parte VII image6 no aparece como medio único verificado y se mantiene fuera hasta validar su diferencia.
- Se preparó scripts/integrar_perifericos_m2.py para validar hash Git de fuentes, SHA-256, dimensiones y formato, incorporar medios y actualizar registros en un commit.
- Workflow ahora valida e invoca el integrador con marcador dedicado y [parity-only].

## 2026-12-08 — MAN-CORR-C05: corrección del integrador de medios M2
- Se ajustó el localizador del cierre de los bloques HTML 2.3.2–2.3.6 a la indentación real, evitando inserciones fuera de sección.
- Se verificó que las variables CSS utilizadas existen y que el workflow ejecuta py_compile antes de la integración.
- Próximo: ejecutar/revisar workflow dedicado y QA visual responsive.

## 2026-12-08 — MAN-CORR-C05: corrección del integrador tras QA
- El primer run extrajo y verificó los medios sin errores; la integración se detuvo en git diff --check por una línea en blanco extra al final del changelog. No se publicó ningún archivo.
- Se corrigió la terminación del changelog y se ajustó el orden de figuras de micrófono para seguir la fuente.
- Próximo: reejecutar el integrador y revisar QA visual.


## 2026-12-08 — MAN-CORR-C05: incorporación de figuras originales M2
- 14 medios originales extraídos de DOCX Partes I, VI y VII con validación de hashes y dimensiones.
- Se incorporaron figuras de antena, micrófono, pinout MICP/AGND, ubicaciones, parlante, cableado, ubicación, buzzer y sensores.
- Se añadió galería responsive en 2.3.2–2.3.6; no se modificaron textos ni datos técnicos.
- Manifiesto de trazabilidad: Manifest_medios_MAN-CORR-C05.tsv.
- QA visual integrado pendiente antes del cierre final.

## 2026-12-08 — MAN-CORR-C05: 14 figuras originales incorporadas a M2
- Commit automático verificado: 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- Workflow extracción 47971849430 finalizó SUCCESS.
- Se integraron 14 recursos fuente originales en seis galerías para antena, micrófono, parlante, buzzer y sensores; manifiesto con SHA-256 y dimensiones.
- El orden de las cuatro figuras del botón de pánico coincide con la fuente.
- Sin cambios en textos técnicos, pinouts ni documentos fuente.
- Pendiente QA visual integrado en 390/768/1366 px; C05 sigue abierta.

## 2026-12-08 — MAN-CORR-C05: triggers QA para recursos gráficos
- qa-visual-manual.yml y qa-html5-manual.yml ahora ejecutan sus verificaciones también cuando cambian assets/images/**.
- Se evita que nuevas figuras o reemplazos de recursos queden sin validación automatizada.
- Próximo: revisar el run responsive/HTML5 sobre la integración de M2.

## 2026-12-08 — MAN-CORR-C05: ajuste de configuración ESLint
- Se registró ResizeObserver como global readonly en eslint-manual.config.cjs para reconocer la API nativa usada por main.js.
- No se modificó JavaScript productivo; se corrige un falso positivo del linter para poder evaluar HTML5/JS.
- Próximo: revisar el run HTML5 y QA visual responsive.

## 2026-12-08 — MAN-CORR-C05: calibrar QA de iconos M2
- QA visual 315 confirma M2 sin overflow, imágenes rotas ni alt ausentes en ocho viewports.
- Se corrigió la aserción obsoleta 34×34 para validar triángulos 34×37 y escala responsive clamp(34px,8vw,80px).
- Incidencias restantes de M4/M7/M11 se separan de C05.
- Próximo: repetir QA visual y cerrar C05 si M2 permanece sin incidencias.

## 2026-12-08 — Cierre MAN-CORR-C05 y comienzo MAN-CORR-C06
- C05: 14 figuras originales en seis galerías M2, orden de botón de pánico correcto; QA visual de M2 PASS en 8 viewports (320–1440 px), sin overflow, imágenes rotas ni alt ausentes. Accesibilidad/navegación 230/230 PASS.
- El run global 47973710823 terminó FAIL por incidencias de otros módulos; no hay fallos M2. C05 se cierra dentro de su alcance.
- C06: cotejo Parte VI ¶236–286, Parte VII ¶4–133, Parte I ¶222–320/474–475 y Parte V ¶164–169. Auditoría y plan creados.
- Cambios a implementar: detalles fuente de antena, micrófono MICP/AGND y aislamiento, alimentación/soldadura del parlante y módulo adicional del sensor de temperatura. Buzzer y sensor de nivel conformes.
- Afirmaciones CAN/LIN/BCM no trazadas directamente quedan pendientes de aprobación; no se editarán por inferencia.
- Próximo: respaldo exacto y edición acotada de modulo2.html.

## 2026-12-08 — MAN-CORR-C06: fidelidad textual de periféricos M2
- modulos/modulo2.html: restituida información fuente de antena (GV310LAU/GV300W, 2G, conector tipo F y cuidado del cable); micrófono (rojo MICP/pin 1, dorado AGND/pin 2, soldadura y aislamiento); parlante (rojo/negro alimentación, señales 9/10 y soldadura recomendada); temperatura (módulo adicional requerido).
- Se retiró lenguaje no respaldado de representante formalmente autorizado y normativa aplicable en el bloque de micrófono.
- Respaldo exacto: 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Se conservaron seis galerías, 14 figuras, buzzer, sensor de nivel y CAN/LIN/BCM sin cambios.
- Verificación estática PASS; QA HTML5/responsive/accesibilidad pendiente.


## 2026-12-08 — MAN-CORR-C06: consistencia de leyenda de temperatura y QA focalizado
- modulos/modulo2.html: el pie de m2_sensor_temperatura.jpeg ahora indica que la integración requiere el módulo adicional, en concordancia con el párrafo principal y Parte VII ¶118–120.
- Se conservan imagen, alt, posición, galería y los demás textos.
- Se añadió scripts/qa/m2-peripherals.cjs y un job específico al workflow QA visual para revisar M2 en ocho anchos, con cuatro acordeones, seis galerías y 14 figuras.
- Resultado del job Chromium: pendiente de ejecución tras el commit.

## 2026-12-08 — MAN-CORR-C07: auditoría de trazabilidad de configuración estándar
- Se documentaron tres instrucciones y sus coincidencias parciales en Parte IV ¶155, Parte I ¶318 y Parte III ¶213/220.
- El bloque se conserva sin cambios; la implementación queda bloqueada hasta fuente técnica o aprobación escrita.


## 2026-12-08 — Cierre MAN-CORR-C06 y corrección responsive MAN-CORR-C08
- C06: QA focalizado M2 PASS en ocho anchos, seis galerías/14 figuras, 14 imágenes cargadas con alt, cero overflow y errores JS/consola. HTML5 PASS; navegación 230/230; axe M2 0 violaciones; contraste incomplete revisado manualmente.
- C08: añadido ID al encabezado 2.3.6 y scroll-margin-top específico de 4.5rem en móvil para evitar que el botón sticky «Contenido» lo cubra.
- scripts/qa/m2-peripherals.cjs ahora comprueba separación geométrica ≥8 px en móvil/tablet además de los criterios visuales previos. QA posterior al commit pendiente.


## 2026-12-08 — Cierre MAN-CORR-C08 y auditoría MAN-CORR-C09
- C08: encabezado M2 2.3.6 protegido frente al botón sticky; QA PASS 8/8, gap 31–32 px en seis anchos móviles/tablet, control oculto en escritorio.
- C09: auditoría detecta causa común de sticky en M3/M4/M7/M8/M9/M11: h2/h3/h4 sin ID no reciben scroll-margin-top. Plan de selector responsive común y QA geométrico en preparación.


## 2026-12-08 — MAN-CORR-C09: offset sticky compartido
- assets/css/style.css: scroll-margin-top de 4.5rem aplicado a h2/h3/h4 dentro de main en móvil/tablet, además de IDs y acordeones.
- El offset M2 específico queda integrado en la regla común; se conserva su ID estable.
- scripts/qa/sticky-heading-offset.cjs y job Chromium añadido para M3/M4/M7/M8/M9/M11 en 390/768 px. Resultado pendiente.


## 2026-12-08 — MAN-CORR-C09: clasificación acotada de avisos externos
- Primer QA recorrió 284 encabezados y midió gaps ≥31 px; falló por dos avisos compute-pressure de reproductores YouTube en M7.
- El test registra esos avisos como externos solo si existe iframe YouTube; no se suprimen otros errores. Repetición pendiente.


## 2026-12-08 — MAN-CORR-C10: trazabilidad gráfica ST-907
- M11: alt y pie del diagrama identifican pin 87a como cable azul, conforme a GPS Tracker ST.pdf p.1.
- Eliminado el literal `\n` entre el párrafo introductorio y la figura.
- No se cambió la advertencia de uso del pin 87a; la fuente revisada no confirma que deba permanecer sin uso. Validación técnica pendiente.


## 2026-12-08 — MAN-CORR-C09: protección de títulos h1
- Se amplió scroll-margin-top a h1 de encabezado y main, además de h2/h3/h4.
- La prueba sticky ahora recorre M1–M12 en 390/768 px y mide todos los encabezados.
- QA visual M11 ahora trata la superposición del h1 como fallo y se dispara también por cambios en CSS. Resultado pendiente.


## 2026-12-08 — cierre MAN-CORR-C09 y C10 descriptivo
- C09: offset sticky común para h1–h4; QA M1–M12 PASS en 24 páginas y 448 encabezados, gap mínimo 31 px.
- M11 render PASS en 360/390/768/1366, focus.overlap=false; tres imágenes cargadas y cero errores.
- C10: alt/caption del pin 87a y literal `\n` corregidos; estado de uso del pin 87a queda pendiente de validación técnica (BLK-006).


## 2026-12-08 — MAN-CORR-C11: estructura y figuras M12
- Reordenados encabezados 01–06 y tabla de parámetros bajo sección 03.
- Tabla LED reconstruida con patrones de color por grupo; numeración duplicada de pasos 1–3 retirada.
- Pares de imágenes de pasos 1 y 3 en grid responsive; figura celular agrupada con una sola captura sin ampliación y texto OCR retirado.
- Encabezado 4.7 colocado después de 4.6. QA Chromium pendiente.


## 2026-12-08 — MAN-CORR-C11: ajuste de selector QA
- La primera ejecución validó estructura, orden, responsive, figuras, imágenes y overflow en los tres viewports.
- Se corrigió el selector de test para leer los grupos LED desde el contenedor accesible; repetición pendiente.
# Lista de pruebas Beta — Manual Técnico GPS

**Propósito:** validar el manual desplegado en su entorno real. Esta lista es seguimiento posterior al despliegue y no bloquea la implementación, Code Review ni QA automatizado en Chromium.

## Antes de iniciar
- [ ] Confirmar URL y versión/commit desplegado.
- [ ] Registrar navegador, sistema operativo y dispositivo.
- [ ] Guardar fecha, responsable y evidencia de cada incidencia.

## Presentación y responsive
- [ ] Portada y navegación en móvil (360 y 390 px).
- [ ] Portada y navegación en tablet (768 px).
- [ ] M1–M12 en escritorio (1366 px).
- [ ] Comprobar que no exista desplazamiento horizontal inesperado.
- [ ] Revisar alineación de títulos, párrafos, tarjetas, tablas, avisos e imágenes.
- [ ] Confirmar que diagramas, formularios e infografías se puedan leer y ampliar cuando corresponda.
- [ ] Confirmar que no haya imágenes rotas, recortes ni superposiciones.
- [ ] M11: abrir el manual desplegado en un navegador real y confirmar que las dos imágenes estáticas (unidad/arnés y orden de trabajo) cargan en móvil y escritorio; comprobar zoom, proporción y ausencia de overflow horizontal.

## Navegación y operación
- [ ] Abrir cada módulo desde la portada.
- [ ] Probar índice, enlaces internos, enlaces profundos y retorno al inicio.
- [ ] Abrir/cerrar acordeones en móvil y escritorio.
- [ ] Verificar botones, enlaces y estados activos.
- [ ] Recorrer controles con teclado y comprobar foco visible.
- [ ] Revisar que el contenido no quede oculto tras el panel móvil.

## Contenido y medios
- [ ] M7: confirmar que los cuatro videos externos (Sleep Mode, bomba de combustible — método tradicional y tipo ignición, y motocicletas) cargan y reproducen el contenido esperado; registrar pantallas negras, errores o restricciones de acceso.
- [ ] Confirmar que cada imagen corresponde al paso o explicación junto a la que aparece.
- [ ] M11: confirmar que no hay visor PDF, iframe, embed, object ni enlace al PDF fuente en la interfaz.
- [ ] Revisar que los avisos críticos e importantes estén presentes y sean legibles.
- [ ] Comprobar títulos, numeración, tablas y pies de figura.
- [ ] Registrar cualquier discrepancia con módulo, sección y captura.

## Registro de resultados
- [ ] Clasificar cada hallazgo como bloqueante, importante o menor.
- [ ] Adjuntar captura y pasos para reproducir.
- [ ] No ejecutar procedimientos eléctricos del manual como parte de la prueba visual.
- [ ] Registrar resultados y crear tareas correctivas independientes.

**Criterio:** la ausencia de ejecución Beta no detiene el desarrollo. Las correcciones de seguridad que requieran fuente OEM/aprobación técnica conservan su propio estado y no bloquean tareas independientes.


## Accesibilidad manual post-despliegue
- [ ] M3: comprobar con lector de pantalla el orden de lectura de los datos de recepción, la advertencia ante discrepancias y las indicaciones Neutral/P; verificar foco y lectura de encabezados.
- [ ] M8 y M10: recorrer las tablas con teclado y lector de pantalla; comprobar asociación de encabezados, lectura de celdas y desplazamiento horizontal sin pérdida de foco.
- [ ] M7: revisar manualmente los reproductores externos que axe marca como incomplete y confirmar carga/reproducción de los cuatro videos.


## M11 — referencias visuales ST-907 sin visor PDF
- [ ] Confirmar que aparecen las dos imágenes estáticas (unidad/arnés y orden de trabajo) en móvil y escritorio.
- [ ] Ampliar las imágenes y comprobar legibilidad, proporción y ausencia de recorte.
- [ ] Confirmar que M11 no contiene visor PDF ni enlaces de apertura del PDF fuente.


## M12 — Dashcam JC371
- [ ] Revisar texto, tablas e imágenes frente al DOCX y PDF fuente.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor PDF.
- [ ] Validar ubicación de montaje antes de presentarla como definitiva.


## M12 — Dashcam JC371
- [ ] Comparar las 18 secciones HTML con el DOCX y el PDF de 15 páginas.
- [ ] Revisar las 29 figuras y sus 28 imágenes WebP únicas en el contexto correcto.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor/enlace PDF.
- [ ] Confirmar que la ubicación controvertida no se presenta como definitiva.


## MAN-SOURCE-EXTRACT-SEPARATION-001 — extracción PDF/Word
- [ ] Confirmar que ninguna página PDF completa se publique como imagen.
- [ ] Comprobar extracción textual de PDF nativo y PDF escaneado mediante OCR.
- [ ] Comprobar que diagramas, iconos y señalizaciones se extraen como figuras independientes y conservan su texto integrado.
- [ ] Verificar orden de párrafos, tablas e imágenes en DOCX frente al documento original.
- [ ] Confirmar que cada imagen aparece junto a su explicación y que no existen notas de procedencia/editoriales en el contenido visible.
- [ ] Revisar carga, proporción, nitidez y ampliación a 360/390/768/1366 px.


## Resultados automatizados — MAN-SOURCE-EXTRACT-SEPARATION-001 (2026-12-03)

| Verificación | Resultado |
|---|---|
| Extracción PDF/Word y self-test | PASS |
| Cero páginas completas en artefactos | PASS |
| Orden DOCX párrafo/tabla/imagen | PASS |
| Responsive, 71 ejecuciones | PASS, 0 fallos |
| Overflow horizontal | 0 |
| Imágenes rotas | 0 |
| Imágenes sin alt | 0 |
| Navegación y teclado | PASS |
| Axe-core WCAG | Job SUCCESS; 1 violación moderada landmark-unique en M12, corrección en curso |
| Revisión manual en dispositivos físicos | Pendiente; no simulada |

M11 ST-907: dos imágenes WebP canónicas, sin duplicados; capturas revisadas a 390 y 1366 px. M12 JC371: 29 referencias y 28 WebP únicos; diagramas con rótulos conservados y capturas revisadas a 390 y 1366 px.


## M5 — herramientas, lote 2D
- [ ] Confirmar que la indicación del cúter orienta la hoja en dirección opuesta al cuerpo y al cableado interno.
- [ ] Verificar lectura y presentación de la sección en móvil y escritorio.

- [ ] M5: verificar que las precauciones de la remachadora describen las fallas por crimpeado incorrecto y la protección frente a humedad, vibración y corrosión.

- [ ] M2: comprobar en la versión física del GV300 la numeración, colores y funciones de los pines 4, 5, 7, 12, 15 y 16 contra la etiqueta/ficha de la revisión instalada.
- [ ] M2: confirmar que la nota aclara que las entradas/salidas programables no se conectan sin validar su configuración y que los cables no utilizados quedan aislados.

- [ ] M12: comprobar con lector de pantalla que las regiones de identificación, estados LED, accesorios y especificaciones se distinguen por sus nombres accesibles.


## Resultados automatizados — extracción y QA (2026-12-04, commit b92c3dd)
| Verificación | Resultado |
|---|---|
| Extracción PDF/DOCX, mapa e integradores M3/M5/M7/M11/M12/M4 | PASS — run 47254852055 |
| Auditoría de paridad Word→HTML | PASS — run 47254852055 |
| Navegación y teclado M1–M12 | PASS — run 47254852071 |
| Responsive Chromium | PASS — run 47254852071 |
| Axe-core WCAG M1–M12 | Job SUCCESS — run 47254852071; revisar informe y resultados incomplete, no equivale a cero hallazgos |
| Beta en dispositivos físicos y lector de pantalla | Pendiente; no simulada |

Artefactos publicados: fuentes-extraidas, fuentes-texto-trazabilidad, qa-visual-manual-137, qa-navigation-manual-137 y qa-accessibility-manual-137.


## M5 — coherencia de herramientas de desmontaje
- [ ] Confirmar en móvil y escritorio que la indicación de desarmadores reserva la herramienta plana a tapas/puntos de fijación compatibles y recomienda herramientas plásticas para clips de presión.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 11, auditoría Parte II)
- Archivos documentales: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE11-PARTEII.md, Plan_MAN-ELECTRICAL-CONTENT-102-LOTE11.md, Tareas_activas_33.md, auditoría/plan global, Auditoría.md y checkpoint.md.
- Hallazgo M3: falta el criterio explícito de comunicación y registro en OT de anomalías de funciones eléctricas. Backup exacto M3 creado antes de cualquier cambio de producción.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (lote 11: implementación M3)
- Archivo modificado: modulos/modulo3.html, bloque «VI. Aspectos y funcionalidades».
- Cambio: un párrafo para revisar las funciones disponibles y comunicar/registrar anomalías en la OT.
- Imágenes, otras secciones y scripts permanecen sin cambios. Comparación/QA pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 12, auditoría Parte III)
- Archivos: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE12-PARTEIII.md, Plan_MAN-ELECTRICAL-CONTENT-102-LOTE12.md, tareas, checkpoint y registros globales.
- Hallazgo M4: falta recomendación de distribución de componentes del arnés; backup exacto de M4 creado antes de cualquier cambio de producción.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre lote 11)
- Cierre de M3 §VI «Aspectos y funcionalidades»: una inserción, cero eliminaciones; imágenes preservadas.
- QA en fc28b98: HTML5 154 informativos/0 errores/0 warnings; CSS 0 errores; responsive 136/136 PASS; navegación/teclado 200/200 PASS; axe 26 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages build/deploy SUCCESS.
- Code Review favorable.

 
## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (lote 12: implementación M4)
- Archivo modificado: modulos/modulo4.html, bloque «Distribución, tendido y protección del cableado».
- Cambio: un párrafo para evitar concentrar unidad GPS, alimentación, conexiones, relé y botón de pánico en una sola zona o detrás de un panel.
- Sin ubicaciones concretas, instrucciones de ocultamiento ni cambios de cableado. Comparación/QA pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre lote 12)
- Archivo modificado: `modulos/modulo4.html`, bloque «Distribución, tendido y protección del cableado».
- Cambio: una inserción, cero eliminaciones; respaldo M4 `384074acaf23c57fd5f9e322203ec141c1005c9f`.
- Code Review favorable. QA: HTML5 0 errores/0 warnings; CSS 0 errores; responsive 136/136; navegación/teclado 200/200; axe 0 violaciones/0 críticas-serias (REVIEW por incomplete). Jobs de Actions SUCCESS.
- No se declara despliegue Pages nuevo. main sin cambios.

## 2026-12-05 — MAN-DEV-RESOURCE-EFFICIENCY-001
- Se incorpora a `Normas_repositorio.md` un procedimiento para reducir consumo de memoria durante consultas, descargas y análisis de QA, sin omitir verificaciones ni degradar criterios de aceptación.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 13)
- Fuente: Parte IV §5.5; destino: M2 §2.3.1 «Botón de pánico».
- Hallazgo: faltan tres ubicaciones orientativas presentes en la fuente. Auditoría y plan registrados; sin cambios productivos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre auditoría lote 13)
- M2 §2.3.1 ya contiene las cuatro ubicaciones del botón de pánico de Parte IV §5.5. El hallazgo inicial se corrigió tras leer el bloque completo; no hubo cambios productivos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (inicio lote 14)
- Fuente: Parte III §2.5; destino: M4 4.1. Se registra la brecha del criterio general de selección de calibre/aislamiento. Valores específicos 16/22 y color café quedan sujetos a validación técnica; no hay cambios productivos en este commit.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (implementación lote 14)
- Archivo: `modulos/modulo4.html`, panel 4.1. Dos líneas añadidas, cero eliminadas. Backup M4: `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`.
- Cambio: criterio general de calibre según corriente/especificaciones, aislamiento adecuado y no sustitución por conductor de menor capacidad. Calibres 16/22 y color café no migrados sin validación específica. QA pendiente.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 (cierre auditoría lote 15)
- Parte IV §5.3 y §6.2–6.5 revisados. Se excluyen asignaciones de cables/pines y procedimientos de corte no validados para modelo/arnés/vehículo; M7 conserva validación OEM y métodos no invasivos. Sin cambios productivos.


## 2026-12-05 — cierre lote 14 M4
- QA HTML5, CSS, JS, responsive 136/136, navegación 200/200 y axe finalizados; responsive y navegación PASS, axe 0 violaciones/0 críticas-serias (REVIEW por incomplete). Code Review favorable.
- Backup M4 `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`; diff dos inserciones, cero eliminaciones. Pages no ejecutado.


## 2026-12-05 — hito MAN-ELECTRICAL-CONTENT-102 Partes I–IV
- Bloques cotejados de Partes I–IV: cubiertos o con exclusiones técnicas documentadas. Lotes 1–15 registrados.
- Próxima fase: Partes V–VII y medios, sin repetir auditorías cerradas.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001
- Auditoría de `main.js`, `navigation.js`, CSS y estructura de acordeones completada. Se registra la ausencia de avance automático y el diseño de preservación de navegación/ARIA. Implementación pendiente.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001
- Preparada lógica de avance automático en main.js y ampliación de navigation-manual.cjs. Backups exactos registrados. Code Review y QA pendientes.


## 2026-12-05 — MAN-UX-ACCORDION-AUTONEXT-001 (corrección de hash)
- QA detectó un caso límite de hash directo por IDs dinámicos. main.js re-sincroniza tras DOMContentLoaded mediante requestAnimationFrame; navigation.js no se modifica. QA rerun pendiente.


## 2026-12-05 — cierre MAN-UX-ACCORDION-AUTONEXT-001
- Autoavance de acordeones implementado y QA completo: navegación 213/213, responsive 136/136, axe 0 violaciones/0 críticas-serias (REVIEW por incomplete), HTML5/JS/CSS correctos. Code Review favorable. Fix de hash directo incorporado; no se modificó navigation.js ni CSS. Pages no ejecutado.


## 2026-12-05 — compactación de checkpoint
- checkpoint.md reducido de 254 a 30 registros; 224 archivados. checkpoint_historico.md queda con 938 registros. Se eliminaron solo 3 bloques exactamente duplicados; todo contenido único preservado. Backups íntegros registrados en Auditoria_checkpoint.md.


## 2026-12-05 — delimitación del archivo checkpoint
- Se añadió un marcador MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 para separar el histórico previo de los 224 registros trasladados; checkpoint activo permanece en 30.


## 2026-12-05 — inicio MAN-UX-EDITORIAL-MOCKUPS-001
- Auditoría estructural y visual inicial de M1–M12; inventario editorial y plan de prototipo registrados. Sin cambios en módulos de producción.


## 2026-12-05 — prototipo editorial M1–M12
- Creado Mockup_Editorial_M1-M12.html independiente; QA HTML5, accesibilidad y responsive/navegación ampliado. Sin cambios en módulos de producción.


## 2026-12-05 — ajuste de prueba del mockup editorial
- El escenario de autoavance ahora activa explícitamente el primer acordeón mediante cierre/reapertura antes del scroll. Sin cambios a main.js ni a módulos de producción.


## 2026-12-05 — cierre MAN-UX-EDITORIAL-MOCKUPS-001
- Prototipo editorial validado: navegación 230/230, responsive 136/136, axe 28 escaneos sin violaciones; HTML5 0 errores. Sin cambios en módulos de producción.


## 2026-12-05 — MAN-UX-CONSOLE-101
- Ampliada la trazabilidad de errores de consola en todas las rutas del harness responsive; reporte JSON/Markdown incluye ubicación y origen cuando está disponible. Sin cambios productivos.


## 2026-12-05 — fix de instrumentación M7
- Corregida la inicialización de los arreglos de errores de consola en la verificación especial de embeds M7. QA completo pendiente de repetición.


## 2026-12-05 — reejecución MAN-UX-CONSOLE-101
- Responsive Chromium 136/136 PASS, 0 incidencias; navegación 230/230; axe 28 escaneos, 0 violaciones. Se corrige el fallo de inicialización del bloque M7.
- Se añade una salida compacta de diagnósticos de consola al log CI para validar la procedencia sin descargar el artefacto visual de gran tamaño.


## 2026-12-05 — norma visual-first y cierre MAN-UX-CONSOLE-101
- Se incorpora a `Normas_repositorio.md` el flujo de implementación visual-first: inspección directa de código/contenido, mockups basados en estilos reales, revisión de proporciones/alineación/responsive y QA automatizado proporcional al riesgo, sin repetir suites completas innecesariamente ni reducir calidad.
- MAN-UX-CONSOLE-101 cerrada con run 47520500769: responsive 136/136, navegación 230/230, axe 28 escaneos/0 violaciones. El único error de consola observado en M7/768 se atribuye con evidencia al reproductor externo YouTube (línea 5163, columna 0), no al manual.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 16
- Cotejo final de Partes V–VII contra M2–M9, sin duplicar lotes 4, 6, 8 y 9 ni auditorías previas de periféricos/medios.
- M4 §4.4.2 incorpora verificación de indicadores del GPS según documentación del modelo/servicio, sin universalizar secuencias LED. Sin cambios visuales ni de estilos.
- Se documenta como pendiente operativo el detalle de fotografías Tracklink/ControlCar hasta cotejar formularios vigentes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, adenda de evidencias por servicio
- Parte VII §8.3 cotejada con la fuente primaria; M4 §4.4.7 incorpora requisitos fotográficos resumidos y diferenciados para Tracklink y ControlCar.
- Se agrega tratamiento de evidencia restringida: IMEI/SIM, formularios, ubicación precisa del GPS y del botón de pánico solo por canales internos autorizados; no se publican fotos sensibles ni plantillas no verificadas en el repositorio público.
- Inspección estática focalizada; sin cambios de CSS/JS ni suite completa innecesaria.


## Cierre de adenda fotográfica — validación puntual (2026-12-05)
- Run HTML5 `47522222484`, commit `53c1195183bddbd61fa5a035e60410cc669365e4`: Nu HTML Checker exit 0; 154 mensajes informativos, 0 errores y 0 warnings. CSS tinycss2: 0 errores.
- El job `html5-conformance` terminó SUCCESS. El alcance del validador incluyó index, M1–M12 y el mockup editorial.
- No se ejecutó una suite responsive/axe adicional para esta modificación exclusivamente textual. El workflow visual iniciado por el push no se usa como criterio de aceptación de esta adenda.
- Lote 16 queda COMPLETADO en su alcance documental y de validación HTML5; quedan aparte las pruebas físicas/Beta y las validaciones OEM de medios excluidos.
- Integridad del árbol: el commit intermedio `429b5b6` se creó con una base de árbol incorrecta y generó una instantánea incompleta. Se restauró inmediatamente con `53c1195`, usando el árbol completo de su padre. La comparación entre `7dc4b80` y `53c1195` confirma únicamente seis archivos modificados; todos los demás archivos del repositorio están presentes. La rama `main` no fue modificada.


## 2026-12-05 — MAN-SOURCE-EXTRACT-IDEMPOTENCE-004
- Se corrige el integrador ST-907 para reconocer la figura de arnés vigente en M11 y se hace consistente el modo `[parity-only]` para omitir también los integradores ST-907, Dashcam y motocicletas.
- El fallo anterior ocurrió después de extraer/inventariar fuentes sin errores y antes de cualquier commit automático; no se modificó producción.


## 2026-12-05 — cierre MAN-ELECTRICAL-CONTENT-102
- Se cierra el cotejo y migración documental general segura de Partes I–VII (lotes 1–16). Contenido general integrado sin duplicar bloques existentes; exclusiones OEM, licencias y evidencia sensible documentadas.
- Último cambio M4 §4.4.7 validado con HTML5: 154 info, 0 errores, 0 warnings; CSS 0 errores. Beta física/lector de pantalla y validaciones OEM quedan separadas.


## 2026-12-05 — cierre MAN-SOURCE-EXTRACT-IDEMPOTENCE-004
- Run 47522657129 SUCCESS: compilación Python/self-test PASS, extracción y mapeo SUCCESS, inventario 645 filas/0 errores y paridad Word→HTML de 35 bloques.
- Los integradores productivos M3/M5/M7, ST-907, Dashcam y motocicletas fueron omitidos por el modo `[parity-only]`; sin escrituras ni commits automáticos.


### QA final del cambio M4 §4.4.7 — run 47522222483
- Responsive Chromium: SUCCESS, `QA PASS: 136 ejecuciones; 0 incidencias`.
- Navegación/teclado: SUCCESS, `230/230`.
- axe-core: SUCCESS, 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios. El informe mantiene estado REVIEW por comprobaciones incomplete; no se declara certificación WCAG global.
- HTML5 run 47522222484: SUCCESS, 154 informativos, 0 errores, 0 warnings; CSS tinycss2 0 errores.
- Pages build/deploy run 47522221647: SUCCESS.
- Artefacto visual de 244,980,691 bytes no descargado; se conservaron logs compactos y resultados resumidos.


## 2026-12-05 — Beta manual M4, indicadores y evidencia fotográfica
- Se añadieron puntos de revisión física/editorial para M4 §4.4.2, §4.4.6 y §4.4.7, incluida la protección de IMEI/SIM, formularios y ubicaciones sensibles. Las pruebas permanecen pendientes; no se marcan como ejecutadas.


## 2026-12-05 — inicio MAN-UX-DASHCAM-ALT-016
- Auditoría visual individual de siete imágenes de M12 con alt genérico; se prepara corrección exclusivamente de atributos alt. No se modificarán assets ni contenido técnico.
- Se registra aparte la necesidad de confirmar si los datos visibles en el formulario de ejemplo son sintéticos; no se reproducen valores ni se alteran bytes en esta tarea.


## 2026-12-05 — MAN-UX-DASHCAM-ALT-016 (implementación)
- Se actualizan siete atributos `alt` en `modulos/modulo12.html` para describir los elementos visibles de las figuras de accesorios, cámaras, esquema de habitáculo, caja de fusibles, vehículo pesado y formulario.
- No se modifican imágenes, rutas, estructura, estilos, orden ni contenido técnico. Comparación normalizada contra el blob previo confirma que solo cambiaron atributos `alt`.
- Code Review y QA HTML5 puntual pendientes. La confirmación/anonimización del formulario queda fuera de alcance.


## 2026-12-05 — MAN-UX-DASHCAM-ALT-016, QA parcial
- HTML5 run 47523880589 SUCCESS: 154 info, 0 errores/0 warnings; JS syntax PASS; CSS 0 errores. Navegación/teclado 230/230 PASS; axe 28 escaneos, 0 violaciones/0 críticos-serios (REVIEW por incomplete); Pages run 47523880259 SUCCESS.
- Responsive run 47523880703 permanece en ejecución; no se declara PASS hasta su conclusión. Diff M12 limitado a siete atributos alt; siete assets preservados.

## 2026-12-05 — MAN-IMG-GROUPS-AUDIT-003, reauditoría M3
- Inspección visual de las imágenes 21/22 de M3 confirma que representan vistas complementarias del vehículo y deben permanecer en pareja horizontal. CSS actual conserva proporción, altura 260 px, foco, scroll interno y ayuda móvil. Sin cambios productivos.
- El inventario de secuencias del informe anterior no coincide con las clases actuales; se inicia re-inventario de bloques consecutivos en M2/M4/M5/M7.


## 2026-12-05 — inicio MAN-IMG-GROUP-ORDER-004
- Auditoría de M2 confirma que la figura marcada IMAGEN 3 aparece antes de la composición IMAGEN 1/2. El DOCX fuente y su texto extraído establecen el orden 1/2→3.
- Se autoriza únicamente mover los dos bloques de imagen en `modulos/modulo2.html`; sin cambios de contenido técnico ni assets.


## 2026-12-05 — MAN-IMG-GROUP-ORDER-004 (implementación)
- Se corrige el orden de las figuras del conector GV300 en M2 para respetar la fuente: IMAGEN 1/2 antes de IMAGEN 3. El diff se limita al movimiento de dos contenedores; sin cambios en assets ni contenido técnico.
- Code Review y QA HTML5/Chromium/Pages pendientes.


## 2026-12-05 — cierre MAN-UX-DASHCAM-ALT-016
- HTML5 SUCCESS (154 info/0 errores/0 warnings), JS PASS, CSS 0 errores; navegación 230/230; responsive 136/136 sin incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages build/deploy SUCCESS.
- Seguimientos externos: Beta físico/lector de pantalla y confirmación de que los datos visibles en el formulario son ficticios o deben anonimizarse.

## 2026-12-05 — MAN-IMG-GROUP-ORDER-004, QA inicial
- HTML5 run 47524748899 SUCCESS; Chromium responsive/navegación/axe run 47524748894 en ejecución.


## 2026-12-05 — MAN-IMG-GROUP-ORDER-004 y MAN-IMG-GROUPS-AUDIT-003
- M2 GV300: orden 1/2→3 corregido; HTML5 SUCCESS; responsive 136/136 sin incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- Revisión manual de secuencias M2/M3/M4/M5/M7 completada; grupos coherentes, sin otros cambios de CSS/JS. M3 grupo 14/15 conserva 10 px de scroll interno para preservar legibilidad.

## 2026-12-05 — MAN-UX-009 y MAN-UX-RESP-098
- TOC de portada validado en navegador: 230/230 pruebas de navegación/teclado; 12 grupos del índice y enlaces profundos verificados; Pages SUCCESS.
- Harness responsive ampliado: 136/136, 0 incidencias. Artifact de 245 MB no descargado; logs revisados y limitación documentada.


## 2026-12-05 — inicio MAN-UX-011
- Captura de portada a 360 px revela que el título ocupa tres líneas; 768 y 1366 px cumplen dos líneas centradas. Se autoriza ajuste tipográfico móvil mínimo, sin tocar HTML.


## 2026-12-05 — MAN-UX-011 implementación
- Se reduce el tamaño del H1 solo en la media query móvil para mantener «Manual de capacitación» en una línea y «Técnica» en la segunda. Diff limitado a un valor CSS; QA visual pendiente.


## 2026-12-05 — MAN-UX-011, segunda iteración
- La primera reducción de fuente no evitó que el título se dividiera en tres líneas a 360 px. Se amplió el ancho del H1 móvil 32 px, con márgenes laterales simétricos y `white-space:nowrap`; QA visual pendiente.


## 2026-12-05 — cierre visual MAN-UX-010/011
- Capturas index 360/768/1366 del artifact qa-navigation-manual-207 confirman el título en dos líneas centradas y la portada compacta; navegación/teclado 230/230 PASS.
- CSS/HTML5 SUCCESS; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS. Responsive suite global run 47526513791 sigue en curso.


## 2026-12-05 — cierre MAN-UX-011
- La segunda iteración del H1 móvil mantiene «Manual de capacitación» en una línea y «Técnica» en la segunda; capturas 360/768/1366 revisadas.
- HTML5/CSS SUCCESS; navegación 230/230; responsive 136/136, 0 incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.


## 2026-12-05 — transferencia a Beta MAN-UX-010/011 y M2
- Actualizada `Pruebas_Beta_Manual.md` con verificación de título de portada en 360/390/768/1366 y orden de figuras 1/2→3 de M2. QA automatizado de commit 3db59: HTML5/CSS/Pages SUCCESS; navegación 230/230; responsive 136/136 sin incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete). Pruebas físicas/lector de pantalla pendientes.


## 2026-12-05 — inicio ajuste de matriz MAN-UX-012
- El baseline responsive de 136 ejecuciones usa siete anchos y no cubre exactamente la matriz solicitada. Se autoriza sustituirlos por 320/360/390/430/768/850/1024/1440, total previsto 148.


## 2026-12-05 — MAN-UX-012 implementación de matriz
- `scripts/qa/visual-manual.cjs` actualizado a ocho anchos productivos 320/360/390/430/768/850/1024/1440; checks desktop ahora verifican 1440. Total esperado 148 ejecuciones; QA pendiente.


## 2026-12-05 — cierre MAN-UX-012 matriz responsive
- Harness M1–M12 actualizado a 320/360/390/430/768/850/1024/1440; run 47527518399 SUCCESS: 149 ejecuciones, 0 incidencias. Navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete).
- Artifact visual de 251,658,240 bytes no descargado; logs y resumen revisados. Beta físico/orientación/zoom/lector de pantalla pendiente.


## 2026-12-05 — inicio MAN-UX-CSS-103
- Auditoría de UX013-B detecta que tinycss2 solo valida sintaxis; falta lint semántico objetivo para la única hoja `assets/css/style.css`. Se registra integración Stylelint temporal de CI, sin reglas de formato ni cambios productivos especulativos.


## 2026-12-05 — MAN-UX-CSS-103, incidencia del primer CI
- Stylelint se ejecutó, pero emitió JSON por stderr; el parser leyó stdout vacío y falló. El workflow ocultó el fallo al salir con el código 0 del linter. Se registra como incidencia de instrumentación; el QA no se considera aprobado. Se corrige captura de ambos canales y propagación de errores.


## 2026-12-05 — cierre MAN-UX-CSS-103
- Stylelint 16 agregado a `qa-html5-manual.yml` con nueve reglas semánticas; el informe JSON se captura desde stdout/stderr y los fallos de parseo/lint detienen el job. Run 47540902420 SUCCESS: 1 CSS, 0 warnings, 0 opciones inválidas, 0 parse errors.
- Nu HTML Checker 154 info/0 errores/0 warnings; tinycss2 0 errores; JS 3/3 PASS. CSS productivo sin cambios.


## 2026-12-05 — inicio MAN-UX-JS-104
- Auditoría de UX013-B detecta que `node --check` valida sintaxis de los tres scripts, pero no lint estático. Se registra integración ESLint temporal en CI con reglas objetivas, sin autofix ni cambios de producción.


## 2026-12-05 — MAN-UX-JS-104, primer lint
- ESLint run 47541219512 detectó únicamente dos globals estándar de navegador no declaradas en config: CSS y DOMParser en navigation.js. Inspección confirma usos legítimos; sin cambios productivos. Se ajusta configuración y se repite.


## 2026-12-05 — cierre MAN-UX-JS-104
- ESLint 9 integrado en `qa-html5-manual.yml` con reglas objetivas y globals explícitas. Run 47541337201 SUCCESS: 3 archivos, 0 errores/0 warnings/0 fatales. No se modificaron scripts productivos.
- Se mantienen node --check, Stylelint, tinycss2 y Nu HTML Checker; todos PASS. CSS/JS productivos intactos.


## 2026-12-05 — inicio MAN-UX-A11Y-105
- Auditoría del harness axe detecta que el log imprime el array de escaneos como `[object Object]` y el Markdown no agrega reglas incomplete. Se registra corrección de observabilidad, sin modificar criterios ni resultados de accesibilidad.


## 2026-12-05 — MAN-UX-A11Y-105, incidencia de sintaxis
- El primer workflow run 47541663899 no llegó a ejecutar axe: SyntaxError en accessibility-manual.cjs por secuencia literal `\\n` insertada entre sentencias console.log. Se registra como defecto del harness; corregir y repetir.


## 2026-12-05 — cierre MAN-UX-A11Y-105
- El resumen axe usa `report.scans.length` y agrega reglas incomplete por ID/páginas/anchos/nodos, sin descargar artifact grande. Run 47541808858 axe SUCCESS: 28 escaneos, 0 violaciones/0 críticas-serias; color-contrast 36 nodos en M10/M12/M2/M8/editorial-mockup; frame-tested 8 nodos en M7. REVIEW conservado.
- Primer SyntaxError del harness corregido; no hay cambios productivos. Navegación SUCCESS; responsive del run aún en ejecución.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 19 / Parte V
- Archivo: `modulos/modulo7.html`, panel 7.5.
- Cambio: se amplían los criterios de lectura de alimentación de bomba (tradicional, tipo ignición y temporizada) y localización de fusibles/relés de ignición; se documenta el ejemplo Ford Territory 2025 (RY02 y F29 10 A) con alcance específico.
- No se modificaron CSS, JavaScript, otros módulos ni diagramas. No se agregaron pinouts, colores ni instrucciones de corte exploratorio.
- Medios originales inspeccionados; image5/image6 excluidas por marca de agua. La integración de image15–17 permanece pendiente.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 20 / Parte V
- M7 §7.5 amplía bloqueo de arranque y motocicletas: START frente a alimentación del switch, localización orientativa de fusilera, Kill Switch, señal Shock, EFI y precauciones de acceso.
- Se documenta Honda Africa Twin 2022 FUEL PUMP 10 A como ejemplo exclusivo del modelo/año.
- Sin pinouts, colores, procedimientos de corte ni cambios en CSS/JS/otros módulos. Imágenes pendientes de validación e integración.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 21 / Parte VII
- M9 incorpora §9.4 Desinstalación del dispositivo GPS y §9.5 Reactivación del servicio GPS.
- Se añadieron localización, identificación de accesorios, restauración de circuitos, pruebas, OT, evidencia, notificación a Monitoreo, evaluación de unidad, REC, reprogramación autorizada y cierre.
- Se actualiza la matriz de trazabilidad. IMEI/SIM y evidencia fotográfica sensible quedan restringidos a sistemas corporativos internos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 22 / Parte VII
- M4 §4.4.1 amplía las pruebas manuales con comunicación y posicionamiento GNSS, y registro por función instalada/no aplicable.
- Se aclara que los LEDs no acreditan ubicación y que la prueba manual no sustituye la validación remota de Monitoreo.
- Sin pruebas invasivas, cortes, puentes, cambios CSS/JS ni otros módulos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 23 / Parte VII
- M8 §8.4.5 añade una nota de autodescarga de 24–48 h condicionada a procedimiento de banco y autorización OEM.
- Se advierte que desconectar la batería del vehículo puede afectar módulos y memorias; la caída de tensión no es diagnóstico definitivo.
- Las tablas y comparaciones ya presentes no se duplicaron.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 24 / Parte VII
- M4 §§4.4.2–4.4.4 amplía tendido y protección del arnés, seguridad de conectores, reinstalación de paneles y comprobación de mecanismos.
- Sin cambios CSS/JS, imágenes ni diagramas; validación física pendiente.


## 2026-12-05 — reconciliación de trazabilidad Parte VII (lotes 21–24)
- Se agrega una sección de estado vigente en la matriz para pruebas manuales, documentación, Monitoreo, ocultamiento, reinstalación, desinstalación, reactivación y diagnóstico de batería.
- Se conservan los registros históricos; se separan los elementos implementados de los bloqueados por OEM y de las pruebas Beta pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 25 / Parte VII
- M4 §4.4.8 incorpora criterios de aceptación de instalación en norma; §4.4.6 aclara que una prueba obligatoria pendiente impide declarar la instalación aprobada.
- Sin cambios CSS/JS ni diagramas.


## 2026-12-05 — cierre documental lote 25
- Matriz de trazabilidad Parte VII 305–366 actualizada a implementado en M4 §§4.4.1–4.4.8.
- Lista Beta incorpora revisión del criterio de aceptación; sigue pendiente de ejecución manual.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 26 / Parte VII
- M8 §8.3 añade flujo seguro para vehículo que no arranca después de una prueba de bloqueo: detener, registrar, identificar fusible OEM, verificar de forma adecuada y escalar.
- Se excluyen pinout 87a e inversión genérica de terminales; no se permiten puentes ni fusibles de mayor capacidad.


## 2026-12-05 — reconciliación de trazabilidad lotes 25–26
- Parte VII 305–366 pasa a implementado en M4 §4.4.8.
- Parte VII 515–592 refleja el nuevo flujo seguro de no-arranque en M8 §8.3; pinout 87a e inversión genérica permanecen excluidos.
- Lista Beta actualizada; pruebas físicas pendientes.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 27 / PDF páginas 63–68
- M7 §7.5 añade flujo de localización documental del fusible/relé de bomba y relación con la caja/arnés.
- Se restringe continuidad a circuito desenergizado y procedimiento OEM; se excluyen pruebas exploratorias, colores y cortes genéricos.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 28 / PDF páginas 74–76
- M9 §9.1 concreta la restricción de GPS convencional para motocross 2T sin alimentación DC/batería adecuada y orienta al servicio GPS Móvil.
- Sin pinouts ni instrucciones de corte.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 29 / PDF páginas 97–98
- M4 §4.4.6 incorpora mensaje modelo para solicitar pruebas a Monitoreo y la referencia de ubicación/puntos cercanos para validar GNSS.
- Se mantiene la restricción de datos sensibles a canales autorizados.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102, lote 30 / PDF páginas 109–115
- M8 §§8.2–8.3 incorpora reemplazo preferente por REC, diagnóstico de señal IGN/movimiento falso, botón de pánico y causas externas al GPS.
- Se mantiene la derivación de fallas externas y la restricción de intervenir solo bajo procedimientos autorizados.


## 2026-12-05 — reconciliación de cobertura PDF páginas 63–115
- Se agrega mapa de cobertura para M7, M9, M4 y M8, con bloqueos OEM y medios pendientes identificados.
- Se actualiza el registro de tareas y Beta; pruebas físicas no ejecutadas.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-I-001 / precisión GNSS y glosario
- M1 §1.1.2 corrige la explicación de triangulación por trilateración y aclara el papel de las señales satelitales y constelaciones GNSS.
- Se precisa que A-GPS aporta datos de asistencia, sin sustituir el cálculo satelital, y se agregan términos técnicos al glosario.
- Se refuerza el manejo autorizado de IMEI e ICCID. Sin cambios CSS/JS ni cableados.

## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-001 / capacidades y seguridad de conectores
- M2 detalla cuatro grupos de capacidades de los equipos GPS y aclara que dependen de modelo, accesorios, configuración y servicio.
- Se elimina la recomendación general de suprimir el conector GV75W para empalmar directamente y se sustituye por escalamiento y repuesto/procedimiento aprobado.
- Se elimina la secuencia universal de conexión basada en color para GV58LAU; se remite a la ficha técnica de la revisión exacta.

## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-001 / multímetro digital
- M5 diferencia correctamente las condiciones para medir resistencia/continuidad y corriente.
- Se incorpora procedimiento seguro de medición de consumo en serie, límites del instrumento y advertencia contra conectar el amperímetro en paralelo con la batería.

## 2026-12-05 — MAN-MEDIA-FUEL-IGNITION-001 / trazabilidad visual
- Se identifican en los medios originales de Parte V las figuras Ford Territory 2025 (RY02 y F29 10 A) y Honda Africa Twin 2022 (FUEL PUMP 10 A).
- M7 incorpora contexto textual restringido a esos modelos/años; se mantiene pendiente la publicación de los binarios.
- La fotografía image17 queda retenida hasta confirmar su correspondencia con el esquema. No se usan recreaciones.


| 2026-12-03 | scripts/integrar_st907_sin_pdf.py, modulos/modulo11.html, assets/images/st907_referencia_arnes.webp, assets/images/st907_orden_trabajo.webp, checkpoint.md | MAN-SOURCE-MIGRATION-NO-PDF-003 | Se reemplazan figuras de página completa por medios DOCX independientes y se conserva el texto operativo en HTML. QA pendiente. |


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |


| 2026-12-03 | modulos/modulo4.html, assets/images/moto_*.webp, Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md | MAN-WORD-MIGRATION-002-PARTE-IV-MOTO | Se incorpora la configuración de relé para motocicletas con pulso negativo y dos figuras originales; aplicación condicionada al modelo. QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-05 — M7: explicación de lectura de referencias de fusibles
- Se amplía el ejemplo Ford Territory 2025 con una secuencia de lectura de RY02 y F29 (10 A), distinguiendo tabla de relés y esquema de fusibles y remitiendo a la verificación física OEM.
- Se amplía el ejemplo Honda Africa Twin 2022 para explicar la lectura de la etiqueta FUEL PUMP y el cotejo de posición/valor en documentación de la variante exacta.
- No se añaden conexiones, pinouts ni instrucciones de corte.


## 2026-12-05 — reconciliación documental MAN-MEDIA-FUEL-IGNITION-001
- Se corrigen los estados históricos de la integración de image15/image16/image31: los tres WebP ya existen en `assets/images/` y están referenciados en M7 §7.5 con alt y pie.
- Se actualizan la matriz de trazabilidad y la auditoría global. image17 permanece retenida; image5/image6 excluidas.
- La revisión fue estática; la aceptación visual Beta en navegador móvil/escritorio y dispositivos reales sigue pendiente.


## 2026-12-05 — reconciliación de verificación estática Beta M1/M2/M5/M7/M11
- Se actualizaron las listas Beta para separar verificaciones de contenido/markup observables en el repositorio de pruebas visuales o prácticas que requieren navegador y dispositivos reales.
- M1: GNSS/trilateración, GSM/LTE, A-GPS e identificadores IMEI/ICCID/canales autorizados verificados estáticamente.
- M2: capacidades dependientes de configuración, tratamiento del conector GV75W dañado y remisión del GV58LAU a ficha técnica exacta verificados estáticamente.
- M5: condiciones de resistencia/continuidad, medición de corriente en serie, límites del multímetro y devolución de punta al borne de voltaje/resistencia verificados estáticamente.
- M7/M11: se mantienen separados los checks estáticos de los de navegador real. Responsive visual, legibilidad y práctica supervisada siguen pendientes.


## 2026-12-05 — reconciliación de trazabilidad MAN-ELECTRICAL-CONTENT-102, lotes 27–30
- Se actualiza la matriz para reflejar la integración de las figuras originales image15/image16/image31 en M7 §7.5 y corregir estados históricos de binarios pendientes.
- Se registra la implementación textual ya documentada en M9 §9.1 (lote 28), M4 §4.4.6 (lote 29) y M8 §§8.2–8.3 (lote 30), sin declarar pruebas físicas.
- Se mantienen pendientes la aceptación visual real, validación OEM de pinouts/diagramas y estados LED por modelo/firmware; image17 sigue retenida y image5/image6 excluidas.


## 2026-12-05 — auditoría estática M3 §3.1.3 / aseguramiento del área
- Se localiza en el HTML el bloque de preparación del área, cinco verificaciones previas y la infografía asociada; la matriz deja de clasificar V.3 como no localizado.
- Se actualiza la lista Beta para separar presencia estática de cotejo DOCX, validación de figura, presentación responsive y práctica real, que siguen pendientes.
- No se modifica contenido productivo ni se declara paridad con la fuente sin cotejo.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-002 / unidades descontinuadas
- M2 amplía la definición de unidad descontinuada para incluir la obsolescencia de tecnología de comunicación, con el ejemplo contextual de redes 2G en zonas con apagón tecnológico.
- Se conserva el criterio de reemplazo por modelo vigente y el reporte a Central de Monitoreo y a un superior; el cambio productivo se limita a un párrafo.
- Auditoría, plan, respaldo y checks estáticos Beta registrados.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-II-003 / guía rápida GV300
- M2 indica cotejar el arnés con la infografía lateral de la unidad antes de energizar y confirmar cada asignación con etiqueta/ficha técnica de la variante y revisión exactas.
- No se modifican tablas, pinouts, colores, imágenes ni especificaciones; se mantiene el aislamiento individual de conductores no utilizados.
- Auditoría, plan, respaldo y checks estáticos Beta registrados; validación eléctrica OEM sigue pendiente.


## 2026-12-05 — reconciliación de herramientas Parte I, III / M5
- La matriz se actualiza para reflejar la cobertura existente de multímetro digital y probador de línea en M5, incluidas sus funciones y precauciones.
- Se documenta la diferencia técnica frente a la redacción imprecisa de la fuente sobre medición de corriente/resistencia: continuidad/resistencia con circuito desenergizado y corriente en serie.
- La práctica supervisada con instrumentos reales permanece pendiente; no se declara aceptación física.


## 2026-12-05 — reconciliación M3 §3.1.4 / aproximación inicial
- Se actualiza la matriz para reflejar la cobertura textual ya presente de atención en taller/domicilio, saludo, presentación, solicitud de llaves y documentos del vehículo.
- La lista Beta distingue el contenido HTML verificado del cotejo visual de la infografía y la recepción práctica, que siguen pendientes.


## 2026-12-05 — reconciliación M3 / procedimiento de encendido
- Se documenta la cobertura existente del arranque con llave mecánica, el procedimiento Smart Key dependiente del fabricante, la aplicación de freno/embrague cuando corresponda y el registro de testigos persistentes.
- Se evita generalizar una secuencia fija de pulsaciones Smart Key. La inspección del resto de V.4–V.8 y la práctica real siguen pendientes.


## 2026-12-05 — M3 / advertencia de no desconectar batería
- M3 incorpora la regla de no desconectar la batería durante la instalación, conforme a la fuente Parte III y a `Normas_repositorio.md`.
- Se documenta el riesgo condicional de testigos en determinados modelos y el caso de algunos vehículos Honda, sin generalizar ni indicar que el técnico conduzca para apagarlos.
- Se actualizan matriz, tareas y Beta; práctica con vehículo real sigue pendiente.


## 2026-12-05 — reconciliación M4 §4.4.5 / higiene y limpieza
- Se actualiza la matriz para reflejar que M4 §4.4.5 cubre los requisitos textuales de limpieza durante y después de la instalación de Parte III, párrafos 136–161.
- La lista Beta incorpora verificaciones estáticas de contenido y mantiene pendiente la inspección de entrega en un vehículo real.


## 2026-12-05 — reconciliación M5 / identificación de conductores
- Se actualiza la matriz para reflejar la cobertura existente de coaxial, fibra óptica y conductores comunes en M5, con advertencias para líneas sensibles, sensores trenzados y SRS/airbag.
- Se mantiene pendiente la inspección visual de la figura y la práctica supervisada; no se declara aceptación física.


## 2026-12-05 — reconciliación M6 / desmontaje de paneles
- Se actualiza la matriz para reflejar la cobertura de herramientas plásticas, fijaciones ocultas, fuerza gradual, desconexión segura de periféricos, almacenamiento y reporte de daños en M6 §§6.1–6.5.
- No se incorpora la sugerencia de lubricante en aerosol de la fuente sin validación de compatibilidad. Prueba práctica y revisión visual siguen pendientes.


## 2026-12-05 — auditoría M3 §3.1.3 / figura de aseguramiento del área
- Se confirmó que M3 contiene las cinco verificaciones textuales de preparación del área.
- Se documentó la referencia de la figura fuente image16.png (SHA-256 y tamaño) y la figura WebP actualmente publicada; no se afirmó equivalencia visual porque el PNG original no estaba disponible en el artefacto ligero.
- No se descargó el artefacto completo de 181 MB y no se modificó HTML ni assets de producción. Comparación visual pendiente de extracción selectiva.


## 2026-12-05 — auditoría Parte III §2.6–2.8 / configuración de relé
- Se cotejó la configuración de relé de la fuente y se identificó que la topología genérica cambia en el ejemplo Mitsubishi L200 2025.
- Se documentó la exclusión de pines, puentes y colores sin identificación de GPS/arnés, relé, variante y diagrama OEM. M7 §7.5 conserva el criterio seguro vigente.
- No se modificó código ni contenido productivo; no se ejecutaron pruebas de código.


## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102 / extracción selectiva M3 image16
- Se instrumenta el workflow existente para extraer únicamente `word/media/image16.png` del DOCX Parte II, comprobar SHA-256/tamaño y publicar un artifact independiente.
- Se evita descargar el artifact general de 181 MB; se usa `[parity-only]` para omitir integradores productivos. Sin cambios de producción.
- Comparación visual fuente→WebP pendiente de ejecución y revisión del artifact selectivo.


## 2026-12-05 — cierre de validación visual M3 image16
- Se extrajo únicamente `word/media/image16.png` mediante CI; run `47561905399` SUCCESS, artifact `15950236500`.
- SHA-256/tamaño del PNG coinciden con la fuente. El cotejo visual con el WebP de M3 confirma cinco bloques, textos, iconos, fotografías, marca y secuencia coincidentes.
- No se modificaron HTML, CSS ni assets productivos. La figura queda validada; aceptación responsive y práctica real permanecen en Beta.


## 2026-12-05 — MAN-MEDIA-FUEL-IGNITION-001 / extracción selectiva image17
- Se añade al workflow la extracción aislada de `word/media/image17.png` de Parte V DOCX, con verificación de SHA-256/tamaño y artifact dedicado.
- Se mantiene la fotografía excluida hasta comprobar la correspondencia exacta de variante con las figuras Ford Territory image15/image16. No hay cambios de producción.


## 2026-12-05 — cierre de cotejo visual image17 Parte V
- Extracción selectiva completada en run `47562251079` SUCCESS; artifact `15951310143`; integridad del PNG verificada.
- La fotografía muestra una caja de fusibles/relés y una flecha, pero no identifica de forma legible vehículo/variante o referencia de caja. El contexto textual Ford Territory 2025 no prueba correspondencia exacta con image15/image16.
- Decisión: mantener excluida. Sin cambios productivos; reabrir solo con evidencia OEM verificable.


## 2026-12-05 — inicio MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001
- Auditoría y plan para cotejar la figura original Parte II §V.4 image17.png contra el WebP de M3 §3.1.5.
- Fuente inventariada: 9,103,894 bytes; SHA-256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`.
- No se modifica producción; extracción visual pendiente.


## 2026-12-05 — instrumentación de extracción selectiva Parte II image17
- Archivo: `.github/workflows/extraccion-fuentes.yml`; se añade extracción del PNG original V.4 con verificación de SHA-256/tamaño y artifact independiente `parte-ii-image17-selectiva`.
- Respaldo: blob `4d7d188958280e90aff49ff7b6dcfdcab0fb7952`. Sin cambios productivos.


## 2026-12-05 — cierre de cotejo Parte II V.4 / M3 §3.1.5
- Workflow `47562891291` SUCCESS; artifact selectivo `15951076975`; PNG original verificado por SHA-256/tamaño.
- Comparación visual directa con el WebP publicado confirma título, objetivo, ilustración, ocho componentes, pertenencias y registro fotográfico en el mismo orden. Sin omisiones ni añadidos observables.
- El OCR TSV contenía texto de pasos de encendido de párrafos adyacentes; la imagen V.4 no contiene esa secuencia. Se conserva el procedimiento separado en §3.1.6/V.5.
- Sin cambios productivos. Cotejo de figura completado; Beta responsive/práctica pendiente.


## 2026-12-05 — inicio cotejo Parte II V.2 / identidad del vehículo
- Auditoría y plan para comparar image15.png original con la infografía M3 publicada.
- Tamaño/hash fuente inventariados; no se modifica producción antes de cotejo visual.


## 2026-12-05 — instrumentación selectiva Parte II image15
- Workflow `.github/workflows/extraccion-fuentes.yml`: extracción aislada de la figura de identidad del vehículo con validación estricta de SHA-256/tamaño y artifact dedicado.
- Sin cambios productivos; el commit de activación utiliza `[parity-only]`.


## 2026-12-05 — resultado parcial Parte II V.2 / identidad del vehículo
- Workflow `47563230602` SUCCESS; artifact `15950883092` extraído y PNG verificado por tamaño/SHA-256.
- Confirmada cobertura semántica de seis campos y regla de contraste/reportar discrepancias en M3. La comparación gráfica del WebP no pudo ejecutarse al no recuperarse su binario.
- No se modifica producción; cotejo visual permanece abierto.


### M3 §3.1.6 — procedimiento de encendido (Parte II V.5)
- [ ] Ejecutar extracción selectiva de image18–image24 y verificar tamaño/SHA-256 de cada original.
- [ ] Inspeccionar las cinco figuras del párrafo 239 y las dos del párrafo 245; convertir copias WMF/EMF solo para visualización.
- [ ] Comparar secuencia de llave mecánica, Smart Key, pedales y registro de testigos con M3.
- [ ] Revisar procedencia, marcas de agua y atribución de recursos.
- [ ] Confirmar que M3 no fija pulsaciones Smart Key ni aplica embrague a todos los vehículos.
- [ ] Revisar responsive y legibilidad en Beta real.


## 2026-12-05 — inicio Parte II V.5 / procedimiento de encendido
- Se registra auditoría/plan para cotejar siete figuras originales (image18–image24) con M3 §3.1.6.
- Se añade extracción selectiva con validación estricta de bytes/SHA-256 y artifact dedicado. Sin cambios productivos.


## 2026-12-05 — reversión de instrumentación V.5
- El workflow modificado falló antes de crear jobs; no hay artifact V.5 disponible.
- Se restaura `.github/workflows/extraccion-fuentes.yml` al blob conocido como válido `a1f2f882bcf9099e5faa67d750a9edc2c26be015`.
- Auditoría/plan V.5 permanecen abiertos; no hay cambios productivos.


## 2026-12-05 — MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001
- Archivo: `modulos/modulo2.html`, bloque GV58LAU, lista de código de colores.
- Se añade al conductor rojo el rango 8–32 V registrado en la tabla 4 de Parte I, con confirmación de etiqueta y ficha técnica de la revisión exacta.
- Diff: una frase. Respaldo previo blob `0273c2f491102fe0b8b45c172f0004f8bc6d76e1`. Se documenta discrepancia de fuente «GV50Lau»/«GV58LAU» sin corregirla por inferencia.


## 2026-12-05 — MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001
- Reconciliación de Parte II V.6–V.8 con M3: las instrucciones de inspección de testigos, revisión de funciones eléctricas y registro de anomalías ya están presentes. Sin cambios productivos.
- Se registraron hashes de medios y duplicados para evitar migración repetida. Paridad visual pendiente.



## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102-PARTEII-V5 / revisión estática
- Se inspeccionó M3 §3.1.6 y se confirmó cobertura textual de freno de estacionamiento, posición P/neutral, llave mecánica START, Smart Key según fabricante y registro de testigos persistentes.
- Una presentación derivada muestra una secuencia Smart Key concreta que difiere de la redacción conservadora de M3. No se cambia producción; resolver contra el DOCX primario y las siete figuras image18–image24.
- Se abandona la dependencia de GitHub Actions para la extracción; las ejecuciones anteriores fallaron antes de crear jobs. El cotejo visual primario sigue abierto.


## 2026-12-05 — MAN-WORD-MIGRATION-002-PARTEII-V6-V8 / revisión visual secundaria
- Se inspeccionaron las diapositivas 9–10 de la presentación derivada: panel de testigos, diagrama interior y grupos de funciones del vehículo.
- Los grupos temáticos se corresponden con el texto y referencias de M3; se mantiene pendiente el cotejo directo de los originales DOCX image25–image30. Sin cambios productivos.



## 2026-12-05 — MAN-ELECTRICAL-CONTENT-102-PARTEII-V2 / referencia secundaria
- Se inspeccionó la diapositiva 4 de la presentación derivada: marca, modelo, color, año, placa y VIN, con regla de comparación y reporte de discrepancias.
- M3 §3.1.6.1 contiene los seis campos y exige detener recepción, registrar/reportar y confirmar antes de intervenir.
- Se mantiene pendiente el cotejo primario image15 del DOCX contra el WebP M3; no se copian datos de ejemplo ni se sustituye el recurso.



## 2026-12-05 — cierre visual Parte II V.2 / M3 §3.1.6.1
- Se recuperó el artifact selectivo `15950883092` (run `47563230602`) y se verificó el PNG image15: 1,386,998 bytes, 1047 × 1203 px, SHA-256 exacto.
- Comparación visual directa con `m3_identificacion_vehiculo.webp`: seis campos, textos, iconos, vehículo, marca, regla y distribución coincidentes. Datos de ejemplo preservados como ilustrativos.
- Sin cambios de HTML ni assets; cotejo visual cerrado. Beta responsive/práctica continúa pendiente.



## 2026-12-05 — revisión visual secundaria M3 Parte II V.6–V.8
- Se inspeccionaron los recursos M3 `m1_inspeccion_de_vehiculo_12.png`, `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png`.
- Coinciden visualmente con las láminas de tablero/mandos y funciones de la presentación derivada (diapositivas 9–10). La comparación no sustituye los originales DOCX image25–image30.
- `m3_testigos_tablero_compacto.webp` no pudo visualizarse por truncamiento de la respuesta base64; se mantiene pendiente.
- Sin cambios productivos; cotejo primario y responsive siguen abiertos.



## 2026-12-05 — revisión visual secundaria M3 Parte II V.5
- Se visualizaron los siete recursos actuales de M3 §3.1.6: freno, selector, cambio manual, llave/testigos, posiciones de llave, pedal y botón Start/Stop.
- Correspondencia temática confirmada con la diapositiva 8 de la presentación derivada. La diferencia Smart Key se mantiene pendiente de resolución contra el DOCX primario; no se adopta una secuencia de pulsaciones fija.
- No se inspeccionaron los originales image18–image24 del DOCX. Sin cambios productivos; cotejo primario pendiente.



## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / incidencia confirmada
- Se auditó `assets/images/m3_testigos_tablero_compacto.webp`: GitHub reporta 5,817 bytes; la cabecera RIFF/WebP declara 9,044 bytes y el decodificador rechaza el archivo.
- M3 §3.1.6 referencia el recurso en el bloque de verificación de testigos. El texto alternativo enumera siete categorías, pero la imagen puede no mostrarse.
- Fuente de recuperación: Parte II DOCX image25.png, 148,181 bytes, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- Sin reemplazo ni cambios productivos hasta recuperar y validar la fuente original.



## 2026-12-05 — GV58LAU / inspección visual de etiqueta
- Se inspeccionó `m1_modelos_de_gps_y_sus_funciones_8.png`: la etiqueta identifica rojo/VIN y los demás conductores, pero no muestra rango numérico de alimentación.
- El rango 8–32 V procede de la tabla textual; el encabezado GV58LAU contrasta con la mención «GV50Lau» del párrafo introductorio.
- Se conserva la advertencia de confirmar ficha técnica/etiqueta de la revisión exacta. Sin cambio productivo; validación OEM pendiente.


## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación local
- Se extrajo xref125 de `Modulo 1.pdf` (página física 8 / impresa 28), JPEG 889×377, 36,320 B, SHA-256 `d2638c1b65e617ce9131689da65145745265692b3f38394ec0cca10c33ca931c`.
- Se generó WebP local 20,056 B, SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`. Siete testigos/rótulos confirmados; decodificación y RIFF PASS.
- El binario aún no se publica; el asset de rama permanece dañado. No se modificó HTML. DOCX image25 y Beta responsive pendientes.


## 2026-12-05 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación de fuente primaria
- Recuperado image25 del artifact `15933803623`: 148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- Candidato WebP local desde el PNG primario: 33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`. Validación de decodificación/RIFF PASS.
- Se recuperaron image26–image30; image27=image29 e image28=image30 son duplicados exactos. No se publicó binario; la reparación productiva y Beta siguen pendientes.


## 2026-12-05 — M3 §3.1.6 / cotejo visual primario V.5
- Se cotejaron image18–image24 del DOCX Parte II con los siete recursos visuales ya utilizados por M3.
- Se verificaron tamaños/SHA-256 y se inspeccionaron copias de WMF/EMF sin modificar originales.
- No se detectaron omisiones visuales relevantes ni se justifican duplicaciones/reemplazos. No se modificó HTML/CSS/assets.
- Se mantiene Smart Key sujeto al procedimiento OEM. Beta responsive y práctica supervisada continúan pendientes.


## 2026-12-05 — cierre de cotejo visual primario Parte II V.6–V.8
- Se recuperaron image25–image30 del DOCX original y se verificaron hashes/tamaños.
- image25 se comparó con un WebP candidato reconstruido desde el PNG primario; siete testigos y precaución preservados. image26 y los grupos duplicados image27–30 coinciden con los recursos existentes.
- No se duplican figuras ni se modifica HTML/CSS. La publicación del WebP corregido y Beta responsive siguen pendientes; no se declara reparación productiva.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-INSPECTION-001
- Cotejados los párrafos 1–49 de Parte III (§§9–12) contra M3 §3.1.7–3.1.10.
- Se confirmó cobertura de inspección interior/exterior, registro en orden de trabajo, comunicación al cliente, teléfono, firma y condición de inicio.
- Sin cambios HTML/CSS/assets; Beta responsive y práctica siguen pendientes.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-PREINSTALL-001
- M3: unificado el criterio de desconexión de batería bajo procedimiento OEM; no se aplica como regla automática y se mantienen precauciones para Honda, SRS/airbag y líneas sensibles.
- M5: añadida precaución para no identificar CAN/coaxial/fibra óptica solo por apariencia y confirmar con documentación del fabricante antes de intervenir.
- Respaldos por blob registrados en auditoría. Diff limitado a un párrafo de M3 y un elemento de lista de M5. Code Review y HTMLParser PASS; Beta física pendiente.


## 2026-12-05 — MAN-CONTENT-PARITY-PART-III-INSTALL-001
- Se cotejaron instrucciones de desmontaje de Parte III con M5 y ensamble/tendido del arnés con M4.
- M5: sustituido consejo de aerosol genérico para clips rígidos por instrucción de no forzar y confirmar compatibilidad OEM del método/producto.
- Sin cambios en diagramas, imágenes, colores, calibres o pinouts. Code Review y HTMLParser PASS; Beta práctica pendiente.


## 2026-12-06 — MAN-ELECTRICAL-CONTENT-102-LOTE31 / coherencia de relés M7
- Auditoría complementaria detectó que M7 §7.1 aún publicaba un esquema genérico de puente 30–85/activación por señal negativa en 86 y una variante Mitsubishi L200 2025 no validada, en contradicción con el criterio de §7.5 y la exclusión OEM documentada.
- M7 §7.1 sustituye las instrucciones de conexión por explicación funcional no operativa y remisión a §7.5. Se retiran las figuras de cableado no validadas asociadas a esa configuración; se conservan la descripción general de terminales y el bloque independiente de motocicletas.
- Respaldo exacto previo: blob `fe0d8b4822591b8debeb35f95d15a429a4d8b935`. Commits productivos: `a5c148f29a07292711a4c9a4cc9cfae78373017b` y `7151e761d6c3638423726c67a487f14c15828f8f`.
- Verificación estática: 32/32 etiquetas div, 63/63 párrafos y 6/6 encabezados h2; no quedan menciones L200, puentes genéricos ni referencias a las tres figuras retiradas; todas las anclas internas verificadas tienen destino.
- M4 §4.2–4.3 ya cubre empalmes y terminales por calibre/especificación. No se generalizan calibre 16/color café ni calibre 22 de la fuente.
- No se ejecutó prueba OEM, conexión física, vehículo ni Beta visual desplegada. Estas validaciones siguen pendientes.


## 2026-12-06 — MAN-SRC-007A / precisión de seguridad M7
- M7 §7.1: se sustituyó «El más seguro en carretera» por una descripción precisa: el bloqueo de arranque impide un nuevo arranque después de apagar el motor y no detiene el vehículo en marcha.
- M7 §7.3: se sustituyó «Puntee el cable sospechoso» por medición en punto de prueba autorizado mediante método no invasivo, sin perforar aislamiento ni dañar el conductor.
- Respaldo M7: blob `8ac8fe0ca9f78870658c39dcb9a04c676f84359b`; commit productivo `cf2a767fac2106e3f84c4ecfc9d7cf5e65b9d567`.
- Se mantienen sin cambios los valores ON/START y demás procedimientos pendientes de validación OEM. No se realizaron pruebas eléctricas ni Beta física.


## 2026-12-06 — conservación de contenido y depuración editorial M7
- Se añadió a NORMAS_DESARROLLO.md la regla de conservación: no eliminar contenido ni imágenes originales salvo duplicado u obsoleto demostrado y registrado.
- Se separó la trazabilidad interna de la presentación pública: M7 no debe mencionar documentos Word/PDF, nombres de archivos ni identificadores de párrafos o imágenes.
- Se depuró M7 para retirar notas editoriales internas.
- Se identificó image17.png como fotografía física de la fusilera del Ford Territory 2025. Su archivo binario original aún no está incorporado en assets/images; la integración permanece pendiente y no se presenta como completada.
- Continúa abierta la migración visual de M7.


## 2026-12-06 — corrección visual parcial Ford Territory 2025
- Se ajustó el recorte de presentación de la tabla RY02 para ocultar el margen negro sin modificar ni eliminar el recurso original.
- Se inspeccionó la fotografía física de la fusilera: está legible y no presenta el defecto. Su archivo binario aún no se ha incorporado a los assets publicados; la integración permanece pendiente.


## 2026-12-06 — migración textual M7
- Se ampliaron las consideraciones sobre relé frente a fusible y la bobina de ignición.
- Se incorporaron las variantes Push Start de señal única, doble y positiva, incluyendo el ejemplo ZNA Rich 6/Rich 7.
- Se precisaron los ejemplos de salida GPS para GV310LAU y GV58LAU.
- Se corrigió el criterio de conservación de figuras con marcas de agua: permanecen en el inventario y no se excluyen por esa sola condición.


## 2026-12-06 — migración textual BCM y bloqueo de arranque
- Se amplió la explicación sobre señales de ignición gestionadas por BCM y se restituyeron las configuraciones descritas para START y alimentación positiva del switch, con condiciones de aplicación al diagrama exacto.


## 2026-12-06 — migración textual de procedimientos de motocicletas
- Se amplió el procedimiento de identificación del Kill Switch y su cableado hacia CDI/ECU.
- Se amplió la explicación de señal de ahogador/CDI y el uso de relé de interfaz, con condiciones de comprobación segura.
- Se reforzaron los criterios de acceso y selección de circuito en motocicletas.


## 2026-12-06 — norma de fidelidad visual de imágenes fuente
- Se amplió `documentos/gestion/Normas_repositorio.md` con criterios obligatorios para conservar dimensiones de referencia, proporciones, orientación, alineación, orden y ubicación contextual de las imágenes originales.
- Se prohíbe agrupar figuras independientes en galerías/carruseles/filas horizontales cuando la fuente las presenta separadas; se exige presentación responsive sin desplazamiento horizontal ni recortes arbitrarios.
- Se registra la tarea MAN-M7-IMG-LAYOUT-002 para auditar y corregir la disposición visual de las imágenes ya migradas. La incorporación de la norma no implica que la revisión visual esté completada.


## 2026-12-06 — continuidad de migración M7: L200 y bomba de combustible
- `modulos/modulo7.html`: se restableció el orden de las dos figuras del caso Mitsubishi L200 GL 2025 para que coincida con la secuencia original (diagrama y luego fotografía). Commit 9017762629b967b446b6b2fbd0515fbd2fe8e857.
- `modulos/modulo7.html`: se ajustó el intervalo orientativo de apagado por corte de bomba de 30 segundos–4 minutos a 30 segundos–3 minutos, conforme al rango documentado. Commit 4860b9bd4ff00c0a2879ed1758abaaabb4299eaa.
- Cambios puntuales; no se eliminaron textos ni recursos gráficos. Inspección visual responsive y migración de las figuras restantes siguen pendientes.


## 2026-12-06 — migración adicional M7: alimentación temporizada de bomba
- Se conservaron diferenciados los dos intervalos originales: 30 s–3 min en la descripción del corte mediante relé y 30 s–4 min en las consideraciones generales.
- Se añadió el paso de espera de 2–3 min para permitir el reposo de módulos, volver a medir y confirmar la reactivación tras desbloquear el vehículo.
- M7 commits 34c629e73c75561661fac1fb78c03593b14808d3 y fc5790ee919747ebd1d3c559790f0b9edf1bc3e0. Revisión estática focalizada: etiquetas div/p/figure/ol/ul/li/h2–h5 balanceadas; sin contenedor de lista vacío. Revisión visual en navegador pendiente.


## 2026-12-06 — migración adicional M7: comportamientos de alimentación de bomba
- Se detalló el ciclo de la bomba tradicional: activación breve al seleccionar IGN, desactivación automática y condición de no reactivación hasta volver a arrancar.
- Se precisó el comportamiento tipo ignición: caída leve durante el arranque sin interrupción/parpadeo y ausencia de voltaje al seleccionar IGN sin arrancar.
- Se recuperó el paso de simulación de cierre del pestillo para permitir el reposo de módulos con puerta abierta, incluyendo precaución de no forzarlo y restablecerlo antes de cerrar.
- M7 commit bea0178c6391ea071c2e14595aeaa4cdce5647dd. Estructura HTML balanceada; revisión visual en navegador pendiente.


## 2026-12-06 — migración adicional M7: ejemplos BCM e ignición
- Se incorporaron las referencias de Toyota Tacoma y Buick Envision como ejemplos de intervención BCM, y Ford Territory híbrido como ejemplo de intervención en el terminal negativo de la bobina del relé de ignición.
- Se añadió aclaración de que son casos particulares y no asignaciones universales; se exige confirmar año, versión, motorización y diagrama.
- M7 commit 1deb23a7c035fe126ab6c733a18c847c4c85ec2f. Las figuras originales de BCM continúan pendientes de incorporación binaria.


## 2026-12-06 — MAN-M7-IMG-SOURCE-001 / ejemplos BCM e ignición
- Archivo: `modulos/modulo7.html`.
- Se incorporaron referencias nominales de Toyota Tacoma y Buick Envision para los casos BCM, y Ford Territory híbrido para el caso del terminal negativo de la bobina del relé de ignición.
- Se condicionan a la identificación exacta de marca, modelo, año, variante y diagrama; no se presentan como conexiones universales.
- Commit productivo: `1deb23a7c035fe126ab6c733a18c847c4c85ec2f`.
- Pendiente: integrar las figuras originales asociadas y revisar su presentación conforme a MAN-M7-IMG-LAYOUT-002. No se declara Beta visual ni validación OEM.


## 2026-12-06 — MAN-M7-IMG-LAYOUT-002 / presentación completa de RY02
- Archivo: `modulos/modulo7.html`.
- Se retiró el escalado al 132%, el desplazamiento negativo y el recorte `overflow:hidden` de la figura RY02 Ford Territory 2025.
- La figura vuelve a mostrar el recurso completo, dentro de un contenedor independiente y con proporción natural.
- Respaldo previo: blob `e93a153508d801d67eafd0d5a0418a404bf59aef`. Inspección visual real móvil/escritorio pendiente.
- La fotografía física de la fusilera continúa pendiente de integración binaria; no se añadió una referencia inexistente.


## 2026-12-06 — MAN-MIGRACION-INTEGRAL-PDF-DOCX-001
- Se formaliza la prioridad de completar primero la migración de todas las fuentes PDF/DOCX del repositorio y verificar integridad; la auditoría/editoría comparativa de contenido, imágenes y aspecto visual se ejecutará después.
- Se inventariaron 14 archivos fuente en `documentos/fuentes/` y se registraron sus SHA Git y tamaños en `Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md`.
- Se amplió el alcance para incluir PDF consolidado, PDF históricos, GPS Tracker ST y Dashcam JC371, además de las siete partes DOCX.
- No se declara terminada ninguna migración global ni se descartan fuentes históricas sin cotejo.


## 2026-12-06 — M7: integrar fotografía física Ford Territory
- Se actualizó `scripts/integrar_medios_bomba_ignicion_m7.py` para validar y convertir el medio original image17 de Parte V y agregarlo de forma idempotente después de la figura F29.
- Se incorporó la figura en `modulos/modulo7.html` junto al contexto que la anuncia, con alt y pie descriptivo.
- Respaldo previo del integrador: blob `57a140ad19ad761e1f7e8e960f9c62906eba0012`. Publicación binaria y commit automático pendientes de confirmar por el workflow.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de publicación de image17
- El workflow generó el WebP de la fotografía física Ford Territory, pero la lista explícita de `git add` omitía ese nombre; el recurso no quedó en el commit automático.
- Se corrigió `.github/workflows/extraccion-fuentes.yml` para incluir el archivo nuevo en la publicación M7. Confirmación final pendiente de la siguiente ejecución.


## 2026-12-06 — extracción selectiva de imágenes Parte V
- Se añadió al workflow la publicación de los medios originales de Parte V en el artefacto `parte-v-m7-media-selective`, separado del artefacto completo para evitar transferencias voluminosas innecesarias.
- Los binarios se copian sin transformación; la inspección y migración contextual quedan pendientes.


## 2026-12-06 — corrección de concurrencia al publicar M12
- Se identificó que `scripts/integrar_dashcam_jc371.py` hacía push directo y fallaba si la rama avanzaba durante el workflow.
- Se añadió sincronización pull --rebase y hasta tres intentos acotados de publicación. Respaldo previo del integrador: `1c1da3d559de30c356b7c03c417547aca9ce50ce`.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — M7: lote de figuras originales Parte V
- Se preparó la incorporación de 26 medios originales adicionales (image1–13 e image18–30) en M7, con hash SHA-256 verificado y copia binaria sin transformación.
- Se añadieron figuras contextuales para Push Start, bomba, ignición, Ford Territory híbrido, BCM, bloqueo de arranque y motocicletas.
- Se preservan repeticiones de image4/image13/image24, la imagen compuesta original image13 y los cuatro QR con sus enlaces decodificados.
- Publicación binaria y validación de rutas pendientes del workflow.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cierre de medios Parte V en M7
- Se publicaron 26 imágenes originales adicionales de Parte V en M7 y se verificó la cobertura de 31/31 medios fuente.
- Verificación estática: 48 referencias de imagen, 44 nombres únicos, cero referencias requeridas ausentes; repeticiones de origen y QR conservados.
- HTML5 conformance SUCCESS; extracción de fuentes SUCCESS. La paridad textual y auditoría visual global siguen abiertas.


## 2026-12-06 — corrección de extracción integral PDF/Word
- Se corrigieron los recorridos de extracción para incluir subcarpetas, incluidos los PDF históricos.
- Se corrigió el comparador para retirar marcadores `[PARRAFO N]` y analizar todos los archivos TXT PDF/DOCX, no solo bloques de Partes I y VII.
- Workflow de verificación pendiente; el reporte anterior no se considera evidencia de integridad.


## 2026-12-06 — armonización de recomendación sobre batería
- Se corrigieron M3 y M5 para alinearlos con M4 y `Normas_repositorio.md`: no recomendar desconexión general de batería durante la instalación ni como alternativa para identificar líneas.
- La excepción queda limitada a procedimientos OEM específicos que exijan aislar un circuito. Se mantienen las precauciones SRS/airbag, CAN/LIN y el caso Honda sin conducir el vehículo.
- Respaldos M3/M5: `31a1530b2c68670fc5b420b7687b8fa7fd1432db` / `d8e01bf6fb5d5a3eb582b9a4c6216fb832903d71`.


## 2026-12-06 — cierre de cobertura textual M2 Parte I
- Se verificó que M2 ya contiene los dos puntos de Parte I documentados en MAN-CONTENT-PARITY-PART-II-002 y -003: criterio de obsolescencia por red 2G y cotejo del arnés con la infografía GV300 exacta antes de energizar.
- Se cerraron ambas auditorías sin cambios productivos adicionales.


## 2026-12-06 — M12 estructura fuente y revisión PDF Dashcam
- Se preparó la restitución de encabezados fuente 01–06 y subsecciones 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento en M12.
- Se identificó un medio PDF único en página 15 (`p015_img002_xref146.png`, 7,885 bytes) que aún debe inspeccionarse. El bloque genérico `Consideraciones finales` del integrador no es una extracción comprobada del PDF.
- Se añadió al workflow un artefacto selectivo de medios PDF únicos de GPS Tracker ST y Dashcam para evitar descargar el paquete completo.


## 2026-12-06 — extracción de medios y corrección de artefacto selectivo
- La extracción recursiva y el inventario de medios completaron: 752 filas, 330 medios PDF únicos, 261 medios DOCX auditados, 156 duplicados reutilizados y cero errores.
- El artefacto selectivo de imágenes PDF ST/Dashcam falló por un delimitador TSV incorrecto; workflow corregido con `delimiter=chr(9)`.
- M8 recibió detalles textuales de PDF pp.110–115; M9 ya cubría reactivación de p.109. Verificación de publicación pendiente.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_28.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — revisión de medios PDF de dispositivos
- Se corrigió el inventario: 43 medios PDF únicos (38 Dashcam, 5 ST-907), no 14.
- M11 integra la fotografía interna del ST-907 desde un medio PDF incrustado independiente, con hash verificado; no se usan capturas de página completa.
- Se clasifican como no técnicos el logotipo y la imagen negra sin información; el formulario manuscrito se considera representado por el formulario de trabajo sin datos manuscritos.
- Los 38 medios únicos Dashcam siguen pendientes de comparación contra DOCX/M12.
- Se corrigió el integrador M12 para conservar los encabezados fuente en cada generación; publicación pendiente.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cierre de migración de fuentes de dispositivo
- Run de extracción `47674695819`: SUCCESS; publicó artefactos selectivos PDF/DOCX y trazabilidad. Integración M11 y M12 SUCCESS.
- M11 integra fotografía interna ST-907 desde PDF p.1 image1 con hash verificado; diagrama de arnés, tabla de pines, registro R2 y prueba de ubicación están presentes.
- M12: 28 imágenes técnicas únicas del PDF representadas; 29 referencias HTML. Dos logos y ocho elementos negros/transparentes se excluyen como decorativos/sin información. El texto de Consideraciones finales PDF p.15 está integrado.
- Commits de integración: M11 `0472e663a16711a89f550e21023afbfdd470a45d`; M12 `e492fe9ab3497bdeefd7510997113395890f898f`. Pages deploy run `47674857613` SUCCESS.


## 2026-12-06 — apertura cotejo de medios PDF M4/M7
- Se añadió artefacto selectivo `main-pdf-m4-m7-media` para recursos PDF únicos de páginas 41–42, 67–68 y 72–73.
- Objetivo: cotejar medios no duplicados en DOCX, conservar contexto Ford Territory 2025/Yamaha WR155 y completar M4/M7 sin universalizar diagramas o métodos de corte.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cotejo de medios PDF M4/M7
- Se revisaron 14 medios de páginas 41–42 y 67–73. Se identificaron dos posibles omisiones (diagrama de ubicaciones p.41 y fotografía de ruta p.42); los demás recursos útiles coinciden con assets actuales o son iconos duplicados.
- Cuatro imágenes aparecen negras al extraerlas. Se añadieron renders de página completa al workflow para verificar el PDF original antes de descartarlas.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — M8 diagnóstico externo PDF p.115
- Se completó la brecha textual de diagnóstico externo: batería descargada, terminales defectuosas, batería dañada, compresión y sincronización.
- La medición inicial de batería se describe en reposo sin recomendar desconexión. Revisión automatizada pendiente del commit de integración.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — migración PDF M4/M7 páginas 41–73
- modulos/modulo4.html: añadido el bloque de extensión del arnés, puntos de localización y dos figuras originales PDF.
- modulos/modulo7.html: añadidos contextos Yamaha WR155 e Italika DM150; QR recuperado y enlazado.
- Assets: m4_puntos_conexion_arnes.jpg, m4_ruta_cableado_puerta_estribo.jpg, m7_yamaha_wr155_video_qr.png. SHA-256 QR: ca644a5e30dbea1508bb4d292ba5ab089e89266ad2318d4ed554086b46edc5ce.
- Script de integración reproducible: scripts/integrar_medios_pdf_m4_m7.py.


## 2026-12-06 — corrección QR y siguiente lote histórico
- Se detectó que el primer recorte QR Yamaha tomó la fotografía en lugar del código; integrador corregido para recortar la región del QR desde el render completo de PDF p.72.
- Se añadió al workflow la publicación selectiva de 37 medios PDF únicos de los dos PDF históricos.
- QA base run 47680583399: navegación PASS; axe-core FAIL (4 violaciones); responsive FAIL (24 incidencias). Pendiente repetir tras la corrección.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección del integrador QR
- Run 47681791751: la extracción y los integradores previos completaron; el nuevo script falló al imprimir dimensiones del QR por una referencia residual a pix.width/pix.height. Corregido a qr.width/qr.height.
- El artefacto histórico quedó omitido por el fallo; se repetirá con el siguiente run.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — corrección del QR Yamaha WR155
- Se corrigió el recorte del QR de p.72; la primera ejecución había seleccionado la fotografía por un rectángulo de XObject incorrecto.
- El asset actual se obtiene del render completo de la página PDF y se conserva escaneable. SHA-256: 04bddb72e6c61806dd1e1aa7257e63a15b98662a2bc1cf116d8ab3cc7e079d84.


## 2026-12-06 — rótulo PDF Ford Territory
- M7: se añadió a la figura F29 la procedencia del manual de usuario del vehículo Ford Territory 2025.
- Se registró para auditoría la diferencia de orden de figuras PDF/Word (PDF F29→RY02; Word/M7 RY02→F29).


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — comparación cruzada de medios históricos
- Workflow ampliado para publicar 221 medios DOCX verificados, 10 medios no estándar (8 WDP y 2 WMF/EMF) y todas las imágenes referenciadas por los módulos M1–M12.
- Próximo cotejo: comparar esos recursos con los 37 medios PDF históricos para clasificar duplicados, omisiones y recursos obsoletos.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — inspección de medios PDF M4/M7
- Run extracción `47678069602` SUCCESS; artefacto selectivo de 14 medios inspeccionado.
- Se confirmaron equivalentes actuales en M4 para p.41/p.42 y en M7 para advertencia, Ford Territory, Yamaha WR155 e Italika DM150. QR Yamaha recuperado del render, decodificado y coincidente con el enlace M7.
- Pendiente: resolver posible figura exclusiva p.73 img003, contrastar cuatro recursos oscuros contra páginas completas y documentar discrepancia de orden Ford PDF/Word para la fase auditor/editor.
- Pages build/deploy run `47683786933` SUCCESS.


## 2026-12-06 — primera inspección visual de PDF históricos
- Artefacto corregido `historical-pdf-media` del run `47682674969`: 37 imágenes únicas + índice, sin colisión de nombres. Hoja de contacto revisada.
- Mapeo preliminar de figuras a M2–M7 documentado en `Auditoria_MAN-HISTORICAL-PDF-MIGRATION-001.md`.
- Sigue pendiente el cotejo exacto contra 221 medios Word y assets M1–M12, además de 8 WDP y 2 WMF/EMF. No declarar migración visual histórica cerrada.


## 2026-12-06 — preparación de comparación cruzada histórica
- Se confirmó que el workflow actual incluye publicación de 221 medios DOCX verificados, 10 medios no estándar y assets actuales M1–M12. El run anterior no ejecutó esos pasos; se añadió un marcador documental no funcional al workflow para disparar la extracción actualizada.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — hallazgo adicional PDF M7 p.73
- Se identificó una figura de relé p.73 img003 con leyenda «No es necesario cortar ningún cable» cuya equivalencia exacta no está demostrada por los diagramas M7 actuales.
- Se registró como posible omisión y se preparó su integración en M7 con validación SHA-256 y contexto específico.


## 2026-12-06 — corrección de extracción de assets con espacios
- Workflow `.github/workflows/extraccion-fuentes.yml`: decodificar URL-encoding del atributo `src` antes de resolver el nombre del asset local. Corrige el fallo `imagen%20st907_referencia_arnes2.png` sin alterar el recurso.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — hallazgos de medios PDF históricos y p.73
- Comparación SHA-256: 36/37 medios PDF históricos coinciden exactamente con assets web actuales; el único no coincidente es la foto del interruptor de encendido histórico II p.25 img001, que se integrará en M7 como referencia contextual.
- Se decidió migrar también el diagrama de relé PDF consolidado p.73 img003 por sus leyendas adicionales; no sustituye los diagramas existentes.
- Pendiente revisar 10 medios DOCX no estándar WDP/WMF/EMF y validar Beta visual.


## 2026-12-06 — implementación de dos figuras PDF exclusivas en M7
- scripts/integrar_medios_pdf_m4_m7.py: añade validación por bytes/SHA para la fotografía histórica del interruptor (p.25) y el diagrama de relé «No es necesario cortar ningún cable» (p.73).
- El integrador agrega las figuras de forma idempotente, en los apartados de identificación 12V+/ACC/IGN/START y señal Shock, respectivamente.
- modulos/modulo7.html y assets/images se actualizarán automáticamente al ejecutar el integrador.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de staging de figuras PDF M7
- Workflow: añadir validación de existencia/referencia de los dos PNG generados y agregarlos explícitamente a `git add` antes del commit de integración.
- Corrige fallo de publicación por archivos no rastreados; no altera el contenido de las figuras.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — evitar rebase sobre extracción temporal
- Workflow de extracción: eliminar `git pull --rebase` en el paso de integración, ya que el directorio `extraccion/` contiene archivos generados no rastreados y bloquea el rebase.
- El grupo de concurrencia serializa los runs; el push directo fast-forward evita sobrescrituras y fallará de forma segura si HEAD remoto cambió.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — retirar rebase en pasos de integración
- Se eliminaron ambas llamadas `git pull --rebase` de los pasos automáticos de integración; se mantiene push directo fast-forward bajo concurrencia serializada.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integración de figuras PDF adicionales en M7
- modulos/modulo7.html: añadidas fotografía del conector del interruptor de encendido (histórico II p.25) y figura de relé «No es necesario cortar ningún cable» (PDF consolidado p.73).
- assets/images: m7_interruptor_ignicion_conectores.png y m7_moto_rele_sin_corte.png; ambos recursos se validan por tamaño y SHA-256 desde el integrador.
- scripts/integrar_medios_pdf_m4_m7.py: copia e inserción idempotente de ambos recursos.


## 2026-12-06 — cierre de medios PDF y revisión de formatos Word no estándar
- M4/M7: integración de fotografía del interruptor histórico II p.25 y diagrama de relé PDF p.73 completada; hashes validados. Pages deploy SUCCESS.
- PDF históricos: 36/37 medios ya coincidían exactamente con assets web; el recurso único p.25 fue integrado. Los cuatro XObjects oscuros no aparecen en páginas completas.
- DOCX no estándar: 10 medios inspeccionados; nueve resueltos como duplicados/elementos de marca/formulario llenado; un WDP de relé gris en Parte II requiere confirmar relación OOXML.


## 2026-12-06 — auditoría de referencias OOXML para medios no estándar
- Se añade verificación por relaciones OOXML de los 10 medios WDP/WMF/EMF; se publicará artefacto pequeño con el estado real de cada archivo, incluyendo referencias en headers/footers.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — corrección de extracción OOXML no estándar
- La auditoría de relaciones detectó 11 medios WDP/WMF/EMF referenciados, pero el ZIP de inspección contenía solo 10.
- Se actualiza el workflow para copiar directamente desde los paquetes DOCX cada medio no estándar, registrar relaciones y hashes y evitar conteos fijos derivados de un inventario incompleto.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — cotejo cruzado de medios PDF históricos y DOCX
- Se documenta `Auditoria_MAN-HISTORICAL-PDF-CROSSCHECK-002.md`: los 37 medios históricos se cotejaron contra 166 assets actuales; 36 coincidencias SHA-256 y el recurso restante ya estaba integrado en M7.
- Se corrigió la lectura de estado: el lote histórico tiene cobertura gráfica completa, sin duplicados pendientes.
- Extracción DOCX no estándar confirmada en 11/11 recursos y 11/11 relaciones REFERENCED; se identificó que Parte II hdphoto2 es duplicado binario exacto de Parte I hdphoto1.
- Se mantienen pendientes cuatro relaciones con imágenes de relés/prueba eléctrica para recuperar contexto OOXML antes de decidir integración. No se declaran cerradas por mera equivalencia temática.


## 2026-12-06 — trazabilidad contextual de medios OOXML
- El workflow de extracción ahora captura el índice de párrafo y texto adyacente para cada relación WDP/WMF/EMF, además de rId, parte XML, cantidad de usos y estado.
- El TSV ampliado permitirá resolver la ubicación real de las imágenes pendientes sin asumir equivalencias por tema.


## 2026-12-06 — publicación segura del integrador Dashcam
- `scripts/integrar_dashcam_jc371.py`: se elimina `git pull --rebase` interno, que había causado conflicto con CHANGESLOG.md durante el run 47695257183.
- Se mantiene push fast-forward directo; ante avance concurrente, el integrador detiene el paso de forma segura y permite repetir el workflow desde el HEAD actual.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — instrumentar integración contextual WDP en M7
- Se crea `scripts/integrar_medios_wdp_m7.py` para integrar tres imágenes únicas de relés y comprobación eléctrica desde los DOCX, validando SHA-256 de los originales y convirtiendo con ImageMagick.
- El workflow instala la dependencia, compila el script y ejecuta el paso al finalizar las integraciones M4/M7.


## 2026-12-06 — corregir trigger YAML del integrador WDP
- Se corrige una secuencia `\\n` literal que impedía interpretar el workflow; se añade el script WDP a la validación `py_compile`.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — reforzar verificación del integrador WDP
- El integrador WDP ahora registra por separado referencias HTML y assets faltantes; evita considerar completa la integración si existe una referencia sin archivo o un archivo sin referencia.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.


## 2026-12-06 — diagnóstico de staging de medios WDP
- El integrador WDP añade staging forzado y reportes de referencias HTML, tamaño de assets, estado Git y diff staged; no permite terminar en éxito si los medios siguen ausentes y no hay cambios registrados.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.


## 2026-12-06 — integración WDP de relés y prueba eléctrica
- M7 recibe tres figuras exclusivas recuperadas de los DOCX: relé de carcasa sellada, probador de línea con brillo alto y dos relés ProLink con marcados.
- Integración reproducible con validación SHA-256 de los WDP fuente; commit `132b79470bdb1d3b5b3c5785f6e8a31a8eee472a`.
- Workflow `47697403455` SUCCESS; referencias y assets confirmados en el HEAD remoto.


## 2026-12-06 — completar término de glosario de Parte I
- M10 incorpora «19. Datos de instalación», omitido en la versión web y diferenciado de «Datos de Orden de Trabajo».
- Se documenta el triage dirigido de candidatos de Parte I y se dejan pendientes las discrepancias de identificación GV50Lau/GV58LAU y la descripción del probador digital LED.


## 2026-12-06 — instrumentar integración de calibres y empalmes de Parte III
- Se incorpora `scripts/integrar_medios_parte_iii_m4.py` al workflow para verificar SHA-256, migrar dos imágenes originales y registrar el contenido de calibres en M4.


## 2026-12-06 — corrección preventiva de YAML para integrador M4
- Se corrige el salto de línea de la ruta `scripts/integrar_medios_parte_iii_m4.py` en el trigger para mantener YAML válido.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.


## 2026-12-06 — corregir publicación del integrador de cables
- Se corrige el import `os` faltante en `integrar_medios_parte_iii_m4.py` y se asegura que el commit final añada una actualización nueva al checkpoint y registros de Beta.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.

## 2026-12-06 — migrar calibres de cable y empalmes escalonados
- M4 incorpora los calibres y advertencias documentados en Parte III, además de dos imágenes originales con hashes verificados.


## 2026-12-06 — cierre de lote de medios DOCX no estándar y contenido M4/M7/M12
- Extracción OOXML corregida y verificada: 11/11 recursos no estándar, con contexto de párrafo y relación.
- M7 recibe tres imágenes WDP seleccionadas por contexto; se documentan las exclusiones por duplicidad, equivalencia o datos manuscritos.
- M4 recibe contenido y figuras de calibres/empalmes de Parte III; M12 recibe el módulo de Dashcam JC371.
- La validación final de Pages y Beta queda pendiente de los commits más recientes; la paridad textual de las 14 fuentes continúa abierta.


## 2026-12-06 — migrar criterios de viabilidad del bloqueo remoto a M4
- Se añade una sección que distingue la instalación de ubicación GPS de la función de bloqueo, con criterios de exclusión para vehículos eléctricos, arquitecturas avanzadas y modelos sin método validado.
- Se evita recomendar conexiones directas a batería como regla general.


## 2026-12-06 — triage de periféricos de Parte VII
- Se verificó cobertura equivalente de micrófono, parlante, buzzer y sensor de temperatura en M2, y de criterios generales de instalación en M4.
- La recomendación fuente de empalme tipo «cola de rata» queda pendiente de validación por discrepancia con el estándar mecánico automotriz vigente del manual.


## 2026-12-06 — robustecer prueba de teclado para paneles largos
- La prueba PageDown deja de asumir que un panel M4 cabe en ocho páginas; recorre hasta 24 y verifica el avance del scroll sin modificar el comportamiento de la interfaz.


## 2026-12-06 — correcciones de accesibilidad semántica M7/M12
- Se reubican figuras dentro de sus elementos de lista en M7 para cumplir estructura HTML válida.
- Se corrige la jerarquía de encabezados de M12, evitando saltos de h1 a h3.


## 2026-12-06 — completar preparación y aislamiento del micrófono en M2
- M2 §2.3.3 incorpora la preparación previa del micrófono unido al arnés y el aislamiento individual de las uniones.
- Se preservan las técnicas mencionadas en la fuente como referencias condicionadas; no se convierten en métodos universales ni sustituyen el estándar mecánico automotriz vigente de M4.
- Cambio limitado a un párrafo; sin modificaciones de imágenes, estructura externa, CSS o JavaScript.


## 2026-12-06 — completar ubicación y fijación del parlante en M2
- M2 §2.3.4 especifica el bastidor o soporte metálico fijo del tablero como estructura de fijación cuando el diseño del vehículo lo permita.
- Se conserva la propagación del sonido y se excluyen paneles plásticos móviles/desmontables.
- Cambio limitado a un párrafo; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar ejemplo funcional del buzzer en M2
- M2 §2.3.5 incorpora alerta audible por superar una velocidad máxima previamente configurada, condicionada a disponibilidad y habilitación del equipo/servicio.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar finalidad del sensor de temperatura en M2
- M2 §2.3.6 especifica registro en tiempo real y supervisión de variaciones de temperatura que puedan afectar la conservación de la carga.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar verificación y aislamiento de conexiones del parlante
- M2 §2.3.4 exige comprobar la correspondencia conductor-pin con el diagrama exacto y aislar cada unión para evitar contactos entre circuitos/falsos contactos.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar alcance del sensor de nivel de combustible en M2
- M2 §2.3.6 precisa compatibilidad documentada para GV300W/GV310LAU, condicionada a revisión exacta, uso poco frecuente y variabilidad de instalación/calibración.
- No se añaden pinouts ni parámetros genéricos.


## 2026-12-06 — preparación previa del arnés del parlante
- M2 §2.3.4 incorpora la preparación previa de los conductores de señal para trabajos fuera del taller, condicionada al método de unión aprobado.
- No se universaliza la soldadura; se mantienen pinouts y contenido existente.


## 2026-12-06 — completar el primer paso de recepción del vehículo en M3
- M3 §3.1.3 incorpora saludo cordial y presentación profesional antes de la inspección y el registro.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar precaución de desmontaje en M5
- M5 prohíbe explícitamente el uso de cinceles y herramientas de impacto al desmontar paneles o clips, además de evitar el uso excesivo del desarmador como palanca.
- Cambio textual acotado; sin modificaciones de imágenes, CSS o JavaScript.


## 2026-12-06 — completar distribución y sujeción del arnés en M4
- M4 especifica el uso de fajillas o sujetadores adecuados y completa la condición de que la unidad GPS, alimentación, conexiones, relé y botón de pánico no queden visibles ni fácilmente accesibles.
- Cambio textual acotado a una viñeta y un párrafo; sin modificaciones de imágenes, estilos ni scripts.


## 2026-12-06 — completar planificación de funciones del arnés en M4
- M4 explicita la selección previa del modelo GPS, las funciones de bloqueo/apertura y los accesorios requeridos antes de integrar físicamente el arnés.
- Cambio limitado a un párrafo; sin cambios de imágenes, estilos o scripts.


## 2026-12-06 — completar identificación del conductor del relé en M7
- M7 incorpora el marcado de un único conductor, preferentemente pin 30, después de retirar parcialmente el aislante para distinguir líneas switch/arranque en la configuración específica documentada.
- Cambio limitado a una frase; sin cambios de diagramas, imágenes, estilos o scripts.


## 2026-12-06 — acceso al conector Push Start en M7
- Se añadió advertencia de que acceder al conector puede requerir desmontar paneles interiores y referencia a las técnicas de M5.
- Cambio de una oración; sin cambios de imágenes, estilos, scripts ni configuraciones eléctricas.


## 2026-12-06 — conservar hebras al remachar terminales en M4
- Se añadió que no deben cortarse hebras para forzar dos conductores en un terminal y que debe utilizarse uno dimensionado para cantidad/calibre.
- Cambio de una oración; sin cambios de imágenes, estilos o scripts.


## 2026-12-06 — señal CDI AC/pulsante en M7
- Se añadió advertencia de que algunas señales CDI–bobina de alta son AC pulsantes y varían con RPM; no deben tratarse como DC constante ni conectarse con interfaces genéricas sin validar compatibilidad.
- Cambio de un párrafo; sin modificaciones de diagramas, estilos o scripts.


## 2026-12-06 — checklist de reinstalación de paneles en M6
- Se añadió una lista para reinstalar paneles y fijaciones, proteger el arnés, reconectar periféricos y revisar daños visibles.
- La limpieza remite a 6.4; no se renumeraron acordeones.


## 2026-12-06 — diagnóstico de zumbido/vibración del relé en M7
- Se añadió en §7.1 la explicación del ciclo repetitivo cuando la bobina depende del circuito que el relé conmuta, junto con pasos de revisión y criterios de verificación.
- La corrección de conexiones quedó condicionada al diagrama del vehículo y a la configuración real; no se estableció inversión universal de terminales.
- Archivo: `modulos/modulo7.html`; comparación contra respaldo PASS; sin cambios en diagramas, imágenes, estilos o scripts.


## 2026-12-06 — diagnóstico de no arranque y fusibles en M7
- Se añadió un procedimiento para revisar el circuito intervenido, identificar fusibles y comprobarlos con instrumento adecuado.
- Se incorporaron criterios de interpretación de tensión, reemplazo por mismo tipo/amperaje y suspensión si el fusible vuelve a abrirse.
- Se mantienen las precauciones de no medir continuidad en circuito energizado, no puentear fusibles y no recomendar desconexión de batería.
- Archivo: `modulos/modulo7.html`; comparación contra respaldo PASS; M8 sin cambios.


## 2026-12-06 — prueba temporal de alimentación por ignición en M8
- Se añadió en §8.4.4 una prueba temporal y opcional para evaluar el comportamiento del GPS durante el estacionamiento.
- Se condicionó al modelo/firmware y autorización, con coordinación de Monitoreo, advertencia de funciones que pueden dejar de operar y restauración/verificación al finalizar.
- Archivo: `modulos/modulo8.html`; comparación contra respaldo PASS; sin cambios de cableado, pines, imágenes, estilos o scripts.


## 2026-12-06 — MAN-PARTE-VII-PARKING-AREA-CLEANUP-001
- Se abre una migración acotada desde Parte VII, párrafos 536–539, para explicitar la limpieza del área donde estuvo estacionado el vehículo y retirar restos de cable.
- Auditoría y plan creados; implementación pendiente en M4 §4.4.5. No se modifica ningún procedimiento eléctrico.


## 2026-12-06 — implementación MAN-PARTE-VII-PARKING-AREA-CLEANUP-001
- M4 §4.4.5 ahora incluye la revisión del área donde estuvo estacionado el vehículo y el retiro de recortes/restos de cable.
- Cambio aditivo de una línea, sin eliminaciones; backup exacto y Code Review focalizado PASS.
- Beta visual/operativa pendiente.


## 2026-12-06 — trazabilidad y apertura MAN-PARTE-VII-GPS-STARTUP-001
- Se registra el commit `03a4fd57398948f9e80a6e35375fdfddea5ebb83` de limpieza del área de estacionamiento en M4.
- Se abre la migración de la secuencia de puesta en marcha del GPS desde Parte VII, párrafos 264–279, hacia M4 §4.4.2. Auditoría y plan creados; implementación pendiente.


## 2026-12-06 — implementación MAN-PARTE-VII-GPS-STARTUP-001
- M4 §4.4.2 ahora documenta la secuencia de puesta en marcha después de conectar el arnés, con indicadores condicionados al modelo y servicio.
- Se excluye la secuencia de colores como regla universal y no se recomienda desconectar la batería.
- Diff aditivo de un párrafo; backup exacto y Code Review focalizado PASS.
- Beta visual pendiente.


## 2026-12-06 — trazabilidad y apertura MAN-PDF-BLOCK-ACTIVE-LOCK-001
- Se registra el commit `967e12dcde21b4acd4ab3d4726b74efcef181ae0` de puesta en marcha del GPS en M4; HTML5 conformance PASS y QA responsive en ejecución.
- Se abre la migración del contexto de bloqueo activo del PDF consolidado, bloque 627, hacia M8 §8.1.2. Auditoría y plan creados; implementación pendiente.


## 2026-12-06 — implementación MAN-PDF-BLOCK-ACTIVE-LOCK-001
- M8 §8.1.2 conserva el contexto de solicitudes de bloqueo vigentes de usuarios/terceros autorizados, con entidad financiera condicionada al contrato.
- Se mantiene la verificación con Monitoreo y no se añaden instrucciones para eludir el bloqueo o intervenir relés/fusibles.
- Cambio limitado a una celda; backup exacto y Code Review focalizado PASS.
- Beta de tabla móvil/escritorio pendiente.


## 2026-12-06 — apertura MAN-PARTE-VII-FUSE-FORMATS-001 y auditoría de medios
- Se abre la migración de los formatos físicos de fusibles desde Parte VII, imagen 23, hacia M7. La tabla de colores/amperajes de la imagen 22 queda excluida como regla universal.
- Se registra el cotejo inicial de 221 imágenes Word frente a 170 recursos actuales: 18 coincidencias exactas, 133 perceptuales preliminares y 88 candidatos pendientes de revisión contextual.
- El commit `6d99740d90377e58338dde17261284bbb8ca301b` implementa el contexto de bloqueo activo en M8; HTML5 conformance PASS y QA responsive en ejecución.


## 2026-12-06 — implementación MAN-PARTE-VII-FUSE-FORMATS-001
- M7 incorpora la lista de formatos físicos comunes de fusibles y la advertencia de verificar formato, amperaje y especificación OEM.
- Se excluye la tabla de colores/amperajes como regla universal.
- Cambio aditivo, backup exacto y Code Review focalizado PASS.
- Beta de lectura móvil/escritorio pendiente.


## 2026-12-06 — apertura MAN-PARTE-VII-FUSE-TEST-001
- Se abre la migración del procedimiento de inspección visual y comprobación de fusibles desde las imágenes 20–21 de Parte VII hacia M7.
- La implementación condicionará posición de llave, tierra de referencia y uso de instrumentos al procedimiento OEM; continuidad solo con circuito desenergizado.
- Se registra el commit `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220` de formatos físicos de fusibles (HTML5 PASS; QA responsive en ejecución).


## 2026-12-06 — implementación MAN-PARTE-VII-FUSE-TEST-001
- M7 incorpora la inspección visual y comprobación de fusibles con instrumentos adecuados según OEM.
- La continuidad solo se verifica con el circuito desenergizado; la sustitución exige el mismo formato y capacidad.
- No se permiten puentes, adaptaciones ni fusibles de mayor amperaje.
- Cambio aditivo, backup exacto y Code Review focalizado PASS; Beta pendiente.


## 2026-12-06 — precisión de seguridad MAN-PARTE-VII-FUSE-TEST-001
- M7 ahora indica apagar el vehículo antes de retirar/sustituir el fusible, revisar conexiones antes de reiniciar y suspender pruebas si el fusible vuelve a fundirse.
- Se conserva la instrucción de no desconectar la batería como paso general.

## 2026-12-06 — cierre técnico MAN-PARTE-VII-FUSE-TEST-001
- Commits `f1374f98d475370a39e2f7f198b66e2e134fc611` y `bfa45b632714221fcd2bbb4db4f44107542c41bf` incorporan comprobación de fusibles y verificaciones antes de reiniciar el vehículo.


## 2026-12-06 — cotejo de medios Parte VII (lote A1)
- Se revisaron y clasificaron 20 imágenes fuente; 3 contenidos se migraron en texto a M7, una tabla de colores se excluyó como universal y varios recursos quedaron sujetos a validación de modelo o privacidad.
- El siguiente lote del cotejo visual es Parte VI.


## 2026-12-06 — hallazgo pendiente GV50LAU
- Se detecta contenido fuente específico del GV50LAU (bloques 54–56) ausente de M2.
- No se migra todavía: requiere confirmar vigencia operativa, variante exacta y pinout OEM.


## 2026-12-06 — triage textual Parte VII, lote 1
- Se revisaron los primeros 60/231 candidatos; 59 tienen cobertura equivalente o migración previa y 1 queda retenido por privacidad (instrucción de ocultamiento del micrófono).
- El siguiente lote comprende los candidatos 61–120.


## 2026-12-06 — triage textual Parte VII, lote 2
- Se revisaron los candidatos 61–120; todos tienen cobertura equivalente o están integrados en M1–M9.
- Acumulado: 120/231 revisados, 119 cubiertos/migrados y 1 retenido por privacidad; 111 pendientes.


## 2026-12-06 — triage textual Parte VII, lote 3
- Se revisaron los candidatos 121–180; todos tienen cobertura equivalente en los módulos actuales.
- Acumulado: 180/231 revisados, 179 cubiertos/migrados y 1 retenido por privacidad; 51 pendientes.


## 2026-12-06 — cierre de triage textual Parte VII
- Se revisaron y clasificaron los 231 candidatos automáticos de Parte VII: 230 cubiertos/migrados o condicionados por modelo; 1 retenido por privacidad/aviso.
- No se migra la instrucción de ocultamiento del micrófono.


## 2026-12-06 — cierre de triage Parte I
- Se revisaron los 52 candidatos vigentes de Parte I; una omisión ya migrada a M10, 48 cubiertos/no técnicos y dos validaciones técnicas abiertas (GV50LAU y diodo LED de probador).
- Se corrige el conteo anterior de 53, que provenía de una extracción previa.


## 2026-12-06 — validación pendiente de probador digital LED
- Se abre revisión de la afirmación de Parte I sobre la función interna del diodo LED en probadores digitales. No se incorporará como característica universal sin identificar el modelo exacto y su ficha técnica.
- La discrepancia GV50Lau/GV50LAU se agrupa con la validación de modelo ya abierta.


## 2026-12-06 — MAN-PARTE-III-M6-DISASSEMBLY-001 (auditoría)
- Se identifican omisiones puntuales en M6: localización de fijaciones alrededor de manijas/portavasos y registro de orientación/posición/fotografías de piezas durante el desmontaje.
- Se registra la discrepancia sobre lubricante en aerosol para clips rígidos; se mantiene la precaución actual de no usar lubricantes genéricos.


## 2026-12-06 — MAN-PARTE-III-M6-DISASSEMBLY-001 (implementación)
- Archivo: `modulos/modulo6.html`, §§6.2 y 6.5.
- Se precisó la localización de fijaciones alrededor de manijas/portavasos y el registro de orientación/posición/fotografías para el reensamble.
- Comparación contra backup: dos reemplazos de texto; sin cambios estructurales, visuales ni funcionales.
- Code Review focalizado PASS; Beta visual pendiente.


## 2026-12-06 — MAN-PARTE-III-M3-TACHOMETER-001 (auditoría)
- Se detecta que M3 no menciona expresamente el tacómetro como posible ubicación del indicador de voltaje; se registra una ampliación puntual, manteniendo la confirmación con multímetro.


## 2026-12-06 — MAN-PARTE-III-M3-TACHOMETER-001 (implementación)
- M3 conserva la referencia al indicador de voltaje en el tacómetro cuando el vehículo dispone de esa función.
- Se mantiene la lectura como referencia y la confirmación con multímetro; no se usa el brillo del probador como medición.
- Una sustitución de frase; Code Review focalizado PASS; Beta visual pendiente.


## 2026-12-06 — cierre de triage textual Parte III
- Se revisaron los 91 candidatos del cotejo Word→HTML: 85 cubiertos/sin contenido independiente, cuatro migrados y dos retenidos por conflicto técnico.
- Queda pendiente el cotejo visual de 13 medios originales de Parte III.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (preparación)
- Se añade extracción selectiva de los medios originales de Parte III, con verificación de SHA-256 y contexto de párrafos, evitando descargar el artefacto completo de 255 MB.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (corrección de workflow)
- Se corrige el orden del paso selectivo: ahora se ejecuta después de crear `inventario_medios_fuentes.tsv`.
- El run previo falló por secuenciación; no se detectó corrupción de medios ni discrepancia del hash del DOCX.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (clasificación visual)
- Se inspeccionaron los 13 candidatos de Parte III sin coincidencia perceptual cercana: 11 figuras independientes para integrar y 2 equivalentes visuales ya representados (coaxial/fibra y guantes).
- Se preparó un script idempotente con validación SHA-256 para integrar las 11 imágenes originales en M2, M3 y M7.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (ejecución preparada)
- Se preparó un integrador idempotente que valida el DOCX y los 11 medios, añade figuras a M2/M3/M7 y actualiza registros.
- La ejecución se aislará mediante las etiquetas `[parity-only][part-iii-media-only]`.


## 2026-12-06 — corrección de sintaxis del workflow de medios Parte III
- Se corrige la ruta de script concatenada y se incluye el integrador visual en py_compile.


## 2026-12-06 — integración visual Parte III
- Se integraron 11 imágenes originales en M2, M3 y M7 con SHA-256 verificado.
- Dos figuras se clasificaron como equivalentes visuales existentes y no se duplicaron.
- Se mantiene pendiente la validación Beta visual.


## 2026-12-06 — MAN-PARTE-III-MEDIA-001 (integración verificada)
- Commit `6c3e22b9a7f8c396059b6075209b9791570941b0`; workflow run `47740334163` success.
- 11 imágenes originales integradas en M2/M3/M7; 2 equivalentes visuales no duplicadas.
- Referencias de imágenes verificadas automáticamente; Beta visual pendiente.


## 2026-12-07 — MAN-DOCX-NONSTANDARD-OOXML-003
- Se actualiza `Tareas_activas.md` para resolver la referencia WDP pendiente de Parte II mediante el contexto OOXML recuperado.
- Se confirma la integración de tres medios WDP únicos en M7 y la exclusión justificada de duplicados/formularios; Beta visual continúa pendiente.


## 2026-12-07 — MAN-PARTE-IV-IGNITION-CUT-001 (auditoría inicial)
- Se registran dos brechas textuales en M7: distancia de 20 cm desde el conector y ejemplo Ford Escape 2013–2019.
- Se identifican dos figuras originales de Parte IV por tamaño y SHA-256; su inspección visual queda pendiente.
- No se modifica M4 ni M7 durante esta fase.


## 2026-12-07 — extracción selectiva de figuras Parte IV
- Workflow actualizado para extraer solo image34.png e image36.png, con validación del DOCX, bytes, SHA-256 y contexto de párrafo.
- El artefacto de revisión es independiente del ZIP completo de fuentes.


| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |



## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.

## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.

## 2026-12-06 — migrar calibres de cable y empalmes escalonados
- M4 incorpora los calibres y advertencias documentados en Parte III, además de dos imágenes originales con hashes verificados.


## 2026-12-07 — MAN-PARTE-IV-IGNITION-CUT-001 (integración)
- Commit `ad25f49796738d7ad1d10f79ad5502b66960cb71`; workflow run `47813044576` SUCCESS.
- M7 incorpora la distancia mínima de 20 cm, las ubicaciones alternativas y el caso específico Ford Escape 2013–2019.
- Se integran los dos PNG originales image34/image36, sin recorte ni transformación; SHA-256 y referencias verificados.
- Beta visual móvil/escritorio permanece pendiente.


## 2026-12-07 — MAN-PARTE-IV-MOTO-RELAY-001
- M7 completa la configuración específica de pulso negativo en motocicletas: terminal 87a sin uso, sin corte del conductor original y referencia negativa recomendada.
- Se mantiene validación obligatoria del esquema exacto; no se generaliza la configuración.


## 2026-12-07 — MAN-PARIDAD-PARTE-IV-001
- Triage 20/20 de candidatos POSIBLE_OMISION de Parte IV: 11 cubiertos, cinco migrados, una referencia obsoleta y tres excluidos/bloqueados.
- Se mantienen pendientes los candidatos REVISAR_PARAFRASIS y PROBABLEMENTE_PRESENTE.


## 2026-12-07 — MAN-PARTE-IV-CUT-SAFETY-001
- M7 incorpora la precaución de separar y aislar los extremos cuando un procedimiento autorizado requiera interrumpir un conductor, y restaurar la continuidad con un conector/terminal aprobado si la identificación es incorrecta.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (auditoría inicial)
- Se identifica image35.png como figura original adicional de Parte IV relacionada con identificación de extremos; extracción/inspección pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (preparación)
- Inspeccionada image35: fotografía de probador de línea sobre conductor del arnés (1280 × 572 px); bytes y SHA-256 coinciden con el DOCX.
- Preparada integración contextual en M7, excluyendo el mapeo universal +12 V/30/87a.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (integrador preparado)
- Se incorpora integrador idempotente para publicar el PNG original image35 en M7, con controles de blob fuente/M7 y SHA-256.
- El workflow incluye compilación del script y ejecución selectiva, sin activar otros integradores.

## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (integración)
- M7 incorpora la fotografía original image35 de un probador de línea aplicado al arnés, con alt y pie que condicionan su interpretación al diagrama OEM y al procedimiento autorizado.
- PNG conservado sin transformación; tamaño y SHA-256 verificados.
- No se publica el mapeo genérico +12 V/30/87a de la fuente.
- Beta visual móvil/escritorio pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (cierre técnico)
- Commit de integración `5b92e5cd2633f968f70fc9daf2266583ef69dcb2`; workflow run `47826251466` SUCCESS.
- Diff y referencia única de M7 revisados; CSS existente conserva proporción y adaptación responsive.
- Code Review focalizado PASS; Beta visual móvil/escritorio pendiente.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (paso textual de identificación)
- M7 añade la identificación de cada extremo con diagrama OEM e instrumento compatible después de la separación/aislamiento.
- Se excluyen asignaciones genéricas de terminales y criterios por color/posición.


## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (corrección de HTML)
- Se corrige un salto de línea literal introducido en M7 durante la adición del paso de identificación; no cambia el texto ni la estructura de figuras.


## 2026-12-07 — MAN-PARIDAD-PARTE-IV-001 (cierre textual)
- Se revisan los 36 candidatos REVISAR_PARAFRASIS y 26 PROBABLEMENTE_PRESENTE restantes.
- Se confirma cobertura en M1/M2/M4/M7; se mantienen las exclusiones técnicas registradas.
- La paridad textual de Parte IV queda cerrada; revisión visual global sigue aplazada hasta completar las 14 fuentes.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (inicio de auditoría)
- Se registra el triage de Parte V: 124 bloques, con 24 candidatos POSIBLE_OMISION para revisión prioritaria.
- Se documentan destinos M1/M2/M3/M4/M7 y riesgos de procedimientos de bomba, Push Start, BCM y motocicletas.


## 2026-12-07 — QA responsive M7 (run 47827519079)
- HTML5 conformance, axe-core WCAG y navegación/teclado finalizaron correctamente.
- Chromium responsive falló: 149 ejecuciones, 32 incidencias; el log resumido no incluye detalle individual.
- Se registra el resultado sin atribuirlo a image35; revisar reporte de forma selectiva antes de proponer correcciones.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (image28)
- Se inspecciona image28 de Yamaha WR155 y se confirma equivalencia visual con `m7_moto_kill_switch_arnes.png` existente en M7.
- Se evita duplicar el recurso; se mantiene la referencia contextual vigente.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (contraste HTML/image28)
- Se registró cobertura existente para varios candidatos POSIBLE_OMISION.
- image28 se confirmó equivalente a la fotografía Yamaha WR155 ya publicada; no se añadió un duplicado.
- No se modificó código, contenido de módulos ni assets.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (cierre POSIBLE_OMISION)
- Se clasificaron 24/24 candidatos frente a M1/M2/M3/M4/M7.
- No se confirmó omisión textual que requiera cambio HTML; image28 se clasificó como equivalente visual a la imagen Yamaha WR155 existente.
- Se documentaron restricciones para no generalizar cortes, selección de fusibles/relés ni fuentes informales.


## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (REVISAR_PARAFRASIS lote 1)
- Contraste de bloques Push Start, bomba, patrones de alimentación, tiempo de apagado y selección de fuentes.
- Confirmada cobertura funcional existente en M7/M4; se mantienen excluidas pruebas activas y conexiones universales por color/pin.
- Sin cambios productivos.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (REVISAR_PARAFRASIS, lote 2)
- Se contrastaron los 35 candidatos restantes de Parte V sobre fusibles/relés, BCM, bloqueo de arranque y motocicletas.
- Se confirmó cobertura condicionada al modelo y se mantuvieron fuera instrucciones de intervención genéricas o pruebas de apagado exploratorias.
- Resultado acumulado: 70/70 candidatos REVISAR_PARAFRASIS revisados; sin cambios HTML por este lote.



## 2026-12-07 — MAN-PARIDAD-PARTE-V-001 (cierre de triage textual)
- Se revisaron 28 candidatos PROBABLEMENTE_PRESENTE y 2 EXACTO.
- Resultado acumulado: 124/124 bloques clasificados; no se detectó omisión textual adicional.
- Próximo: revisar medios visuales retenidos de Parte V conforme a la matriz, sin integrar imágenes sin procedencia/contexto técnico suficiente.




## 2026-12-07 — MAN-PARTE-VI-MEDIA-001 (inicio de auditoría)
- Se registra el inventario de 30 referencias visuales de Parte VI, con 25 medios propios únicos y reutilizaciones entre fuentes.
- Se respalda el workflow de extracción y se prepara la extracción selectiva con verificación de integridad y contexto.



## 2026-12-07 — MAN-PARTE-VI-MEDIA-001 (extractor selectivo)
- Se añade un extractor de medios originales de Parte VI con validación de SHA Git, tamaño y SHA-256.
- Se actualiza el workflow para publicar un artefacto de 25 medios únicos y su contexto bajo etiqueta aislada; no se modifican módulos ni assets.


## 2026-12-07 — MAN-PARTE-V-MEDIA-RECONCILE-001
- Revisión de 31 medios originales Parte V contra inventario, assets y M7.
- image29 QR decodificado al video de motocicletas ya enlazado; image28 duplicado visual confirmado.
- Detectada discrepancia entre matriz y HTML para image5 (marca de agua ManualsLib); queda pendiente de procedencia/derechos.
- CSS M7 revisado estáticamente; Beta real pendiente.


## 2026-12-07 — corrección de auditoría de image6 Parte V
- Confirmado que image6 ya estaba integrada en M7 entre image5 e image7; no se añade duplicado ni se modifica el HTML.
- Se corrige el estado anterior de la matriz y auditoría.



## 2026-12-07 — MAN-PARTE-V-MEDIA-RECONCILE-001 (resolución de derechos)
- Se identificaron marcas de agua ManualsLib y RustyAutos en dos figuras de M7.
- Se decide retirar ambas referencias y archivos publicados; image7 permanece con alcance Kia explícito.


## 2026-12-07 — cierre corregido de medios Parte V
- Reconciliados 31/31 medios con contexto OOXML y HTML M7.
- Corregidos estados provisionales: image6 e image17 ya estaban integradas; image20/21/30 tienen SHA-256 exacto; image13 aparece en dos contextos fuente; image29 QR enlaza al video ya integrado.
- Sin cambios productivos; Beta visual pendiente.


## 2026-12-07 — MAN-HISTORICAL-PDF-MIGRATION-001
- Comparados por SHA-256 los 37 medios raster de los PDF históricos contra inventario DOCX y assets vigentes.
- 37/37 coincidencias exactas; sin recursos históricos exclusivos ni cambios productivos.
- Se mantiene pendiente el análisis de formatos Word no estándar y páginas vectoriales.


## 2026-12-07 — MAN-PARTE-VI-MEDIA-001
- Extractor selectivo reforzado con detección de colisiones de nombres de archivo antes de escribir medios OOXML.
- Respaldo exacto del script previo: blob `b7126644a9b33c36d882c1a191365ded8b9b4f7d`.
- Pendiente ejecutar extracción aislada y comparar 25 medios/30 referencias.


## 2026-12-07 — MAN-PARTE-VI-MEDIA-001
- Se corrigió el extractor selectivo de Parte VI para aplicar el workaround CRC ya utilizado por el extractor general; se mantuvieron las verificaciones de tamaño y SHA-256.
- Workflow 47840500125 SUCCESS: 25 medios únicos y 30 referencias contextuales en el artefacto 16068333613.
- Triage visual preliminar: image2/image3/image9 coinciden por SHA-256 con assets M7; image24 es pixel-idéntica a un asset M1. Los otros 21 medios quedan pendientes de cotejo individual.
- Sin cambios de HTML, CSS ni assets productivos.


## 2026-12-07 — MAN-M7-QR-VIDEO-EMBED-001
- `modulos/modulo7.html`: cinco apariciones QR sustituidas por reproductores en su contexto; los reproductores de bomba tradicional/ignición se reubicaron junto a sus explicaciones y se añadieron los contextos de alimentación temporizada y Yamaha WR155.
- Se mantienen seis reproductores en M7 para cuatro IDs únicos, con enlaces alternativos de YouTube. Se eliminaron las referencias HTML a QR; los archivos fuente permanecen en assets.
- Se reutiliza el CSS responsive existente; no se modifican estilos.
- Verificación estática: seis iframes, cuatro IDs únicos, seis bloques y cero referencias QR. Reproducción manual y revisión Beta responsive pendientes.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-001 y reorganización documental
- Se creó una única auditoría activa para comparar el PDF y las siete partes DOCX: `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`. Incluye hallazgos, evidencia, correcciones propuestas y plan de continuación; no se modificó código productivo.
- Se consolidó el backlog en `Tareas_activas_38.md`; el registro raíz anterior se preservó íntegro como `Tareas_activas_historico_2026-12-07.md` y `Tareas_activas.md` pasó a ser índice.
- Se compactó `checkpoint.md`: 240 registros antiguos trasladados a `checkpoint_historico.md`; se conservan 29 recientes y se añade el checkpoint de esta etapa (30 entradas activas).
- Inventario de auditorías: 173 archivos `Auditoria*.md` más el registro acumulado `Auditoría.md`; los históricos se conservan. Esta revisión tiene un único archivo activo.
- QA responsive run 47846422017: 149 ejecuciones, 34 incidencias; axe-core y navegación/teclado SUCCESS; responsive FAILURE.
- No se realizaron cambios en HTML, CSS, JavaScript ni assets. La auditoría y validación manual siguen abiertas.

- Addendum MAN-QA-VISUAL-FUNCIONAL-001: se registró la diferencia de orden de las figuras Ford Territory 2025 (PDF F29→RY02; M7 RY02→F29); la secuencia DOCX debe confirmarse antes de corregir.

- Addendum de auditoría: Parte II image15 coincide visualmente con la infografía M3 de identificación del vehículo; Parte IV image34/image36 coinciden con los recursos web de M7 y conservan composición/contexto. La escala renderizada continúa pendiente.

- Addendum de auditoría Parte V: image24 es un icono de advertencia amarillo que M7 presenta en dos figuras de ancho completo; image14 coincide con Check Engine pero hereda 260 px; image13 es una cuadrícula de iconos recortados en Word y M7 conserva dos iconos individuales Lock/Unlock. Se registraron F-017 a F-019; sin cambios de código.

- Addendum de clasificación de medios Parte V/VI: QR de Parte V sustituidos por players; imagen13/image9 de candados tratada como recorte de iconos; image14 Check Engine; image24/image3 triángulo amarillo; tablas/fusilera Ford Territory presentes; imágenes con marca de agua excluidas y diagramas/pinouts Parte VI retenidos por validación OEM/derechos.

- Addendum de auditoría: inventario actual de 66 acordeones en M1–M12, cero activos al cargar; el avance automático previo no cubre la apertura inicial. Se registró F-020. README.txt mantiene 18 secciones con todas las casillas [x] pese a tareas abiertas; se registró F-021.

- Se formalizó el plan de fase `Plan_MAN-QA-VISUAL-FUNCIONAL-001.md`; el único archivo de auditoría continúa siendo `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`. No se modifica código.

- Addendum de estado heredado: se incorporó a la auditoría y al registro maestro el resumen de triage textual de Partes I–VII. Se distingue expresamente el cierre textual de la paridad visual, que continúa abierta.


## 2026-12-07 — MAN-CP-DOCS-CLEANUP-TASKS-001
- Se contrastó el estado remoto de la rama `redesign/manual-ux-2026-11-30` con el registro maestro y el checkpoint.
- Auditorías: 174 archivos identificados en la raíz de gestión; la revisión visual/funcional actual usa un único informe activo. Los informes anteriores se mantienen como históricos para preservar trazabilidad y referencias.
- Tareas: `Tareas_activas_38.md` ya centraliza las tareas vigentes; `Tareas_activas.md` es el índice y los registros previos se conservan como históricos. Se detectó que falta el archivo numerado `Tareas_activas_30.md` dentro de la secuencia descrita por el índice; queda pendiente verificar su destino histórico.
- No se eliminó ningún archivo ni se modificó código productivo. Esta actividad confirma el trabajo de limpieza/consolidación que ya estaba aplicado en HEAD.


## 2026-12-07 — MAN-CP-DOCS-AUDIT-RESET-002
- Por orden directa del responsable se eliminaron 175 archivos de auditoría antiguos, incluidas copias en respaldos y el mockup de auditoría.
- Se creó `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md` como único registro de la nueva auditoría visual/funcional. Comienza desde cero; no se copiaron hallazgos ni conclusiones previas.
- Se actualizaron el registro maestro de tareas, su índice y checkpoint. Los registros históricos de tareas se conservaron.
- No se modificó código productivo ni la rama protegida `main`.

- Corrección documental posterior al reset: se actualizaron referencias residuales en `Tareas_activas_38.md` para que apunten exclusivamente al nuevo archivo de auditoría; los antecedentes de tareas quedaron expresamente sujetos a revalidación.


## 2026-12-07 — MAN-CP-CLEANUP-AUDIT-COPIES-003
- Eliminadas 13 copias residuales de informes `Auditoría.md` ubicadas dentro de respaldos históricos.
- Conservados los respaldos de código, planes de implementación, scripts auxiliares y registros históricos de tareas.
- Normalizados saltos de línea y referencia de auditoría vigente en `Tareas_activas_38.md`.
- No se modificó código productivo.

## 2026-12-07 — MAN-CP-TASK-HISTORY-RECONCILE-004
- Corregido el índice de tareas para no afirmar que existe `Tareas_activas_30.md`; se verificó su ausencia en el árbol actual y en el árbol histórico consultado.
- Se conserva todo el historial de tareas disponible sin reconstrucciones especulativas.
- Cierre de limpieza documental: informes antiguos eliminados, un único archivo de auditoría nuevo y referencias vigentes actualizadas.

## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo textual M1
- Se cotejó M1 con PDF pp. 5–8 y DOCX Parte I, párrafos 109–182, usando el extracto textual de fuentes y el contexto de medios disponible; el blob DOCX de Parte I se mantiene identificado en la rama.
- La introducción coincide con la fuente; el bloque de presaberes conserva el contenido principal. No se identificaron imágenes fuente en los pasajes de M1 cotejados.
- Se registraron QA-VIS-002 (condensación de competencias), QA-VIS-003 (definiciones del glosario abreviadas y cambio de «Ubicación (Pooling)») y QA-VIS-004 (diferencia «Triangulación/Trilateración» pendiente de validación técnica).
- Se confirma que el glosario al final de M1 es la ubicación editorial correcta. No se modificó código ni recursos productivos; Beta responsive sigue pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo textual M2
- Cotejados PDF pp. 9–13 y DOCX Parte I, párrafos 199–395: clasificación de unidades, modelos GV300, GV58LAU, GV75W y tablas de pines.
- Se registran QA-VIS-005 a QA-VIS-009: precauciones GV58LAU incompletas; contradicción fuente/web en conexión GV75W; afirmaciones IP67/maquinaria pesada sin respaldo en el pasaje; punto de tierra pin 6 incompleto; diferencia de versiones GV58LAU omitida.
- Se mantiene como conforme la advertencia que distingue 8–36 V en texto fuente de 8–32 V en etiquetas GV300, condicionada a la revisión exacta.
- Figuras y etiquetas requieren cotejo visual individual; periféricos y CAN/LIN deben cotejarse con sus fuentes respectivas. No se modificó código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M3
- Cotejados PDF pp. 20–35 y DOCX Parte II, párrafos 154–245: preparación, OT, recepción, inspección y comienzo de preinstalación.
- Se registran QA-VIS-010 (orden de recepción reordenado y saludo duplicado), QA-VIS-011 (fuente inconsistente en secuencia Smart Key; web remite al OEM) y QA-VIS-012 (diferencia sobre usar brillo del probador de línea para estimar voltaje).
- Verificación visual de tres figuras fuente: image15, image16 e image17 coinciden con las imágenes web de identificación del vehículo, aseguramiento del área e inspección visual interior.
- Resto de imágenes, formulario OT, responsive y navegación quedan pendientes. Sin cambios de código ni assets productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M4
- Cotejados DOCX Parte III/IV: arnés, conexiones, calibres 16/22, tendido, empalmes, encintado y terminales. La correspondencia textual se conserva en los puntos revisados.
- Verificadas visualmente cuatro figuras fuente (image39–42): puntos de conexión, recorrido del arnés, calibres de cable y empalmes escalonados; coinciden con los recursos web.
- Se registran QA-VIS-013 (contradicción de soldadura en micrófono), QA-VIS-014 (detalles de conexión/ubicación de micrófono omitidos) y QA-VIS-015 («Norma Técnica» sin referencia identificada).
- Quedan pendientes imágenes de empalmes/terminales/relés/periféricos, pruebas, aceptación y responsive. Sin cambios de código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M5
- Cotejados PDF pp. 14–20 y DOCX Parte II, párrafos 1–165: multímetro, probador de línea, desarmadores, cúter, pelacables, remachadora, otras herramientas y materiales.
- Se registran QA-VIS-016 (medidas de desarmadores/cubos añadidas sin respaldo en el pasaje), QA-VIS-017 (criterios contradictorios M3/M5 sobre brillo del probador) y QA-VIS-018 (duplicación coaxial/fibra entre M4/M5 y desmontaje entre M5/M6).
- Imágenes fuente de herramientas y seguridad pendientes de cotejo visual individual; responsive pendiente. Sin cambios de código ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M6
- Cotejados PDF pp. 100–108 y DOCX Parte VII: reinstalación, limpieza, desinstalación y reactivación.
- Se registran QA-VIS-019 (falta método/figura de localización por botón de pánico), QA-VIS-020 (falta umbral de un mes y condiciones de reemplazo con unidad REC) y QA-VIS-021 (contenido adicional de desmontaje/almacenamiento sin fuente directa identificada en los pasajes).
- Figuras y responsive pendientes. Sin cambios de código ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / inspección preliminar M7
- Inventario estático de `modulos/modulo7.html`: cinco acordeones principales, seis instancias de video con cuatro IDs únicos y recursos de relés, señales, Push Start, bomba, BCM y motocicletas.
- QA-VIS-022: el mismo recurso compuesto `m7_bloqueo_seguros_iconos.png` aparece dos veces en 7.2.2; la pertinencia de la repetición queda pendiente de cotejo con la fuente.
- Check Engine requiere confirmar escala en navegador; no se declara defecto sin evidencia.
- No se completó aún el cotejo PDF/DOCX de M7, ni las pruebas responsive o de reproducción real. No se modificó código ni assets.
- Se registró la aclaración estructural del responsable: glosario al final; introducción breve en panel lateral y completa al inicio de M1; navegación lateral propia en sustitución de la tabla de contenido del PDF.

## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA estático complementario M7
- Verificadas 53 referencias de imagen: todas las rutas locales existen en el árbol del repositorio.
- Verificados seis iframes y cuatro IDs únicos; cero anclas locales rotas y cero IDs HTML duplicados.
- Se identificaron cuatro recursos gráficos referenciados dos veces; las repeticiones quedan pendientes de cotejo contextual y no se consideran errores automáticos.
- Sin workflows push asociados al commit documental. La comprobación no sustituye pruebas en navegador ni reproducción audiovisual real.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / control secuencial M1–M12
- Se revisó el estado real del informe: los cotejos textuales M1–M6 existen en orden, pero no representan cierres integrales; M7 cuenta únicamente con inventario estructural y QA estático, sin cotejo completo PDF/DOCX.
- Se agregó a la auditoría una matriz explícita M1–M12 y una regla de avance por puertas: terminar todas las secciones, medios, estructura, interacción y responsive del módulo actual antes de pasar al siguiente.
- La reanudación vuelve a M1 para completar su cobertura visual/funcional pendiente; no se repiten ni eliminan los hallazgos textuales QA-VIS-002 a QA-VIS-021. M7 se mantiene preliminar y M8–M10 no iniciados.
- No se modificó código, CSS, JavaScript ni recursos productivos. No se declara ningún módulo cerrado ni prueba visual/Beta aprobada por esta actualización documental.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / M1, cobertura de sección 1.2
- La inspección completa del HTML de M1 identificó diez subsecciones de fundamentos eléctricos sin trazabilidad PDF/DOCX en el cotejo M1 registrado (PDF pp.5–8; DOCX Parte I párrs.109–182). Se registra QA-VIS-023 como pendiente de evidencia, no como omisión confirmada.
- Inventario estático: cuatro acordeones, dos tablas en 1.2, tabla de glosario, dos iconos de advertencia; sin formularios ni reproductores. La presentación responsive y la correspondencia visual de iconos/tablas siguen pendientes.
- M1 permanece abierto y bloquea el avance a M2. Sin cambios en código, estilos ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / trazabilidad de M1 1.2 con las siete fuentes
- Se inspeccionó el artefacto textual del run 47842603679 (artifact 16070121595; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19) y se verificaron los blobs actuales del PDF y siete DOCX.
- La sección web M1 1.2 agrupa temas distribuidos entre Partes III, VI y VII, no una sección equivalente de Parte I. QA-VIS-023 detalla correspondencias por subapartado y contenido que no se localizó en las fuentes principales.
- No se localizaron Ley de Ohm, P=V×I, PWM ni clasificación analógica/digital en las siete partes principales/PDF. Se excluyen manuales complementarios como evidencia para el manual principal.
- Se documenta una diferencia PDF/DOCX en alternador: DOCX Parte VII párrs.1266–1291 desarrolla diagnóstico del sistema de carga; el PDF extraído no contiene el término.
- M1 sigue abierto; sin cambios productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-024 y QA-VIS-025
- QA-VIS-024 registra conceptos de M1 1.2.1–1.2.3 (Ley de Ohm, P=V×I, PWM, clasificación analógica/digital y sentido de electrones) sin correspondencia directa localizada en las siete fuentes principales/PDF; queda pendiente aprobación técnica.
- QA-VIS-025 registra diferencia entre fuentes: DOCX Parte VII párrs.1266–1291 contiene diagnóstico del sistema de carga/alternador, mientras que el PDF consolidado no contiene ese bloque en su extracción textual.
- M1 sigue abierto; no se modificó código ni recursos productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / inventario visual M1
- DOCX Parte I párrs.109–182 y PDF pp.5–8 no contienen figuras didácticas en los bloques M1 cotejados.
- Los dos usos web de warning_icon.png se inspeccionaron como iconos de advertencia (triángulo amarillo/exclamación), no como figuras; CSS 34×34 px.
- Las tablas M1 están envueltas en .table-scroll; se mantiene pendiente prueba visual responsive y teclado. Sin cambios productivos.


## 2026-12-07 — mantenimiento del checkpoint
- Se trasladaron los siete registros más antiguos de checkpoint.md a checkpoint_historico.md, conservando el contenido íntegro y manteniendo exactamente 30 registros recientes en checkpoint.md.
- Histórico commit b066d343d3698c54d03ff16be8204652d649347a; checkpoint actualizado commit bc895f66d5ff490d587a1f0c607479ff3e2ed7fb.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-026
- Se registró el requisito de evaluar la cobertura introductoria de electrónica vehicular y sistemas modernos de encendido en M1 1.2. La diferencia respecto del PDF/DOCX no se considera defecto por sí sola cuando se trata de ampliaciones didácticas correctas incorporadas después de la migración.
- Se incluyeron como criterios DC/AC, magnitudes eléctricas, polaridad, sistemas nominales de 12/24 V, batería, alternador, regulación, distribución/protección y una explicación breve de encendido por llave, botón/Smart Key, tarjeta y arranque sin botón mediante autorización electrónica y pedal de freno.
- La solicitud queda registrada para evaluación; no se modificó contenido productivo ni se implementaron todavía estas ampliaciones.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / matriz individual de M1 1.2
- Se amplió QA-VIS-023 con trazabilidad individual de los diez subapartados: PDF p.7 y pp.32–33; DOCX Partes III, VI y VII con párrafos específicos para voltaje/baterías, ignición, fusibles, relés, masa y ubicaciones.
- Se clasificaron correspondencias parciales, ampliaciones didácticas y diferencia documental del alternador. No se trató la ausencia en PDF/DOCX como defecto automático.
- QA-VIS-024 incluye validaciones técnicas pendientes sobre corriente convencional/electrones, referencia 12/24 V, rango analógico 0–12 V, afirmación PWM y regla universal Add-a-Fuse.
- QA-VIS-025 mantiene la diferencia PDF/DOCX sobre alternador; QA-VIS-026 conserva el requisito de electrónica básica y tipos modernos de encendido sin implementar cambios de contenido.
- Sin cambios productivos ni pruebas visuales de navegador; M1 continúa abierto y bloquea M2.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / cotejo M1 1.3 y glosario
- Cotejados 1.3 contra PDF p.7 y DOCX Parte I párrs.140–163; se registran diferencias en detalles de competencias que QA-VIS-002 ya identificaba.
- Cotejado glosario contra PDF p.8 y DOCX Parte I párrs.166–182; QA-VIS-003 mantiene omisiones de precisión y diferencia terminológica «Ubicación (Pooling)».
- Se confirma que las entradas complementarias de telemática no desplazan el glosario fuente y que su ubicación al final de M1 es correcta.
- No hubo cambios productivos. No se ejecutó navegador ni investigación externa; se registra como limitación, no como prueba aprobada.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA estructural estático M1
- Inspeccionados modulos/modulo1.html, assets/css/style.css, assets/js/main.js, assets/js/navigation.js y referencias locales.
- Sin IDs duplicados ni enlaces internos rotos en M1; dos tablas están contenidas en wrappers de scroll horizontal; dos iconos de advertencia usan escala CSS 34×34 px.
- Los breakpoints y reglas focus-visible existen, pero no prueban el renderizado real. No se ejecutó navegador; QA visual móvil/escritorio permanece pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-027
- **Archivos:** `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambios:** registro de cotejo de introducción y presaberes M1 (PDF pp.5–6; DOCX Parte I párrs.109–138), correspondencias y ampliaciones que requieren validación de alcance.
- **Resultado:** sin cambios en HTML, CSS, JavaScript ni recursos. M1 permanece abierto; QA visual y consulta técnica externa no ejecutados por falta de herramientas disponibles.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-028
- **Archivos:** auditoría única, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambios:** cotejo de tablas/avisos M1 y revisión estática de acordeones, navegación, búsqueda, accesibilidad y CSS responsive.
- **Resultado:** sin cambios productivos. No se ejecutó prueba visual real: Chromium headless agotó el tiempo de espera al cargar el sitio remoto. M1 permanece abierto.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-029
- **Archivos:** auditoría única, `Tareas_activas_38.md`, `Plan_MAN-QA-VISUAL-FUNCIONAL-002.md`, `checkpoint.md`.
- **Cambio:** registro de excepción local de alineación izquierda en `#m1-introduccion` frente a norma de texto justificado.
- **Resultado:** hallazgo pendiente; no se modificó CSS ni contenido productivo.


## 2026-12-07 — Aclaración de alcance MAN-QA-VISUAL-FUNCIONAL-002
- Se formaliza que la fase actual es exclusivamente auditoría visual comparativa web vs PDF/Word.
- Se prohíbe modificar código, estilos, recursos, imágenes, estructura o contenido del manual y aplicar correcciones durante la auditoría.
- Los hallazgos se registran en el archivo único. La inspección estática no se contabiliza como comparación visual; sin renderizado real, el control visual queda pendiente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / norma de auditoría y QA-VIS-030
- **Norma:** añadida a `documentos/gestion/Normas_repositorio.md` la regla de auditoría exclusivamente visual/comparativa, prohibiendo modificaciones del manual durante la fase.
- **Auditoría:** registrado QA-VIS-030 para PDF pp.5–8, Word Parte I párrs.109–182 y M1 web.
- **Resultado:** el cotejo visual lado a lado queda pendiente por falta de vistas renderizadas. No se modificó el manual productivo.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-031 — evidencia CI M1
- Se recuperó el artefacto Chromium/Playwright del run 47858867300 con capturas reales de M1 en ocho anchos de 320 a 1440 px.
- Las ocho pruebas de M1 reportan HTTP 200, sin overflow horizontal, dos imágenes cargadas, cero rotas/sin alt y cero errores JS/consola.
- Se actualizó la auditoría única para reemplazar la limitación anterior de falta de captura web: ahora queda pendiente únicamente conseguir renders de las páginas PDF/Word correspondientes para la comparación lado a lado.
- Se confirmó que los commits posteriores al render solo cambiaron documentación de gestión/históricos; no hubo cambios en código o assets productivos. Sin modificaciones al manual.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-032 y recuperación de fuente M1
- Se registró que los avisos «REGLA DE FUSIBLES» e «Importante: la ubicación no es universal» comparten el mismo icono de advertencia; queda pendiente confirmar su clasificación frente a la convención general del manual.
- Se inspeccionaron los artefactos Pages y de extracción, además de la biblioteca de archivos: no se recuperaron los renders fuente PDF pp.5–8 ni páginas Word Parte I 109–182.
- Se mantiene la comparación visual fuente-web pendiente sin sustituir las fuentes por presentaciones. No se modificó el manual ni los documentos fuente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-033 — tabla M1 móvil
- Se confirmó que la tabla 1.2.10 se comprime en 320/390 px, con fragmentación excesiva de palabras y filas altas. El hint de scroll aparece sin overflow horizontal real.
- Causa observada en la estructura actual: el wrapper no usa la variante `.table-scroll--wide` a la que CSS aplica ancho mínimo de 520 px.
- Se registra el hallazgo sin corregir código. La tabla es complemento web; no existe en los pasajes fuente M1 cotejados.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / confirmación visual QA-VIS-029
- Las capturas Chromium M1 confirman alineación izquierda del bloque «Propósito del manual» a 390 y 1440 px, frente a la norma de texto justificado.
- La tabla de glosario se revisó en 320/390 px sin recorte lateral aparente; se mantiene observación de legibilidad sin nuevo hallazgo independiente.
- No se modificó CSS ni contenido productivo.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / requisitos ampliados y QA-VIS-034
- Se ampliaron en la norma los controles de imágenes, iconos funcionales en línea, dimensiones, relaciones de aspecto, ajuste de texto, alineación, navegación, economía del lenguaje y metatexto editorial.
- Se registró el título extenso de M1 1.3 y dos frases metatextuales al cierre de 1.3/1.4 para revisión editorial futura.
- Se distinguieron las referencias internas concretas útiles de las frases que describen la estructura del manual. No se modificó contenido productivo.


## 2026-12-07 — corrección de trazabilidad de fuentes M1
- Confirmado que el PDF consolidado y Word Parte I sí están versionados en el repositorio. Se corrigió el registro para distinguir la búsqueda fallida en Library de la disponibilidad real en GitHub.
- Sigue pendiente obtener render de las páginas fuente M1 para cotejo visual; no se modificaron fuentes ni manual.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / criterios editoriales e iconográficos adicionales
- Se precisó que rótulos como «Imágenes para referencia visual» no deben aparecer en el manual web; todas las imágenes ya cumplen esa función. Se deben registrar las apariciones y retirarlas únicamente en una fase de corrección autorizada, sin retirar imágenes ni pies técnicos útiles.
- Se incorporó la semántica de triángulos: amarillo para nota importante que requiere atención; rojo para advertencia cuyo incumplimiento puede dañar el sistema eléctrico del vehículo.
- Se identificaron los recursos `warning_icon.png` (amarillo) y `warning_icon1.png` (segundo triángulo, categoría roja según el criterio del responsable), además de iconos independientes `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png` para Lock y Unlock.
- Se actualizaron normas, auditoría única, tareas, plan y checkpoint. Solo cambios de gestión documental; no se modificaron módulos, código, estilos ni assets.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-036
- Se hizo un inventario estático preliminar de rótulos de referencia visual, triángulos de advertencia y Lock/Unlock en M1–M12.
- No se encontró el rótulo literal «Imágenes para referencia visual»; se separaron pies descriptivos útiles de metatexto genérico que deberá revisarse.
- Se identificó uso de triángulo amarillo en M1/M3 y rojo en M2–M9; la clasificación final requiere leer cada aviso por su consecuencia técnica.
- Se confirmó en M7 el uso de recursos distintos para Lock y Unlock. No se modificaron archivos productivos.

 
## 2026-12-07 — prioridad de comparación visual / workflow de renders M1
- Se estableció la comparación visual directa PDF/Word contra el manual web como prioridad general obligatoria de auditoría.
- Se documentó la obligación de resolver impedimentos técnicos en la misma sesión y dejar un procedimiento reproducible en auditoría/checkpoint.
- Se agregó el workflow auxiliar `.github/workflows/qa-source-visual-m1.yml` para renderizar PDF pp.5–8 y páginas Word asociadas a párrafos 109–182. Ejecución #47890510692 en curso.
- No se modificaron módulos, estilos, imágenes ni contenido fuente.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / diagnóstico QA-VIS-038
- Se inspeccionó el log del run 47890510692: la etapa DOCX falló por CRC defectuoso en `word/media/image5.png` al validar el paquete completo con python-docx; no se publicó artefacto.
- Se confirmó que HEAD c63ba8b ya contiene lectura XML directa de `word/document.xml` con zipfile/lxml para evitar validar medios ajenos al texto. Se ajustó el disparador del workflow para ejecutar esta versión al actualizar checkpoint.
- Sin cambios al manual productivo ni a las fuentes. La comparación visual queda pendiente del nuevo artefacto.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-039, primer cotejo visual M1 completado
- Se resolvió el renderizado de Word mediante lectura XML directa y conversión LibreOffice; run 47893102337 SUCCESS, artifact 16091319603.
- Se compararon PDF pp.5–8, Word Parte I páginas 6–9 y capturas web M1 desktop 1440/móvil 390. No hay figuras didácticas fuente en el tramo; introducción, presaberes, competencias y glosario están presentes. Se mantienen diferencias de texto/definiciones ya registradas en QA-VIS-002/003/004/034.
- Próxima etapa: cotejo visual de M1 1.2.1–1.2.10 con PDF pp.7,32–33 y DOCX Partes III/VI/VII. M1 abierto; M2 bloqueado. Sin cambios productivos.


## 2026-12-07 — consolidación del workflow de renders M1
- El flujo independiente de fuentes eléctricas no generó ejecución en su primer push; se integró como segundo job del workflow M1 ya registrado para asegurar ejecución y trazabilidad.
- Se añadieron los DOCX Partes III/VI/VII a los filtros y se preparó el render PDF pp.32–33 y párrafos mapeados de 1.2. Se eliminará el workflow duplicado no ejecutado.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-040, render de fuentes M1 1.2
- Run 47894752310 SUCCESS; artifact 16094590575 con PDF pp.32–33 y páginas relevantes de DOCX Partes III/VI/VII.
- Se clasificaron figuras de baterías, arneses, empalmes, ignición, fusibles, relés y alternador por su contexto operativo; no son imágenes que deban duplicarse en el bloque introductorio M1 1.2.
- La tabla de ubicaciones 1.2.10 confirma compresión excesiva a 390 px (QA-VIS-033); el glosario móvil queda como observación de legibilidad. M1 sigue abierto; M2 bloqueado.


## 2026-12-07 — ajuste de disparadores QA visual M1
- Se limitaron los eventos push a cambios en los PDF/DOCX fuente que afectan la evidencia; los commits de gestión documental ya no repiten la conversión y render. Se conserva ejecución manual por workflow_dispatch.


## 2026-12-07 — verificación final de estado del repositorio
- GitHub API confirma rama de trabajo HEAD 6f663e3753f88c700d8604d3a40f6f6f4aa3742b y main HEAD 9371492ebe968f9b4f6913d1d6f5e319c5e063e9; main no fue modificada.
- La API reporta `protected=false` para ambas ramas; se deja constancia sin alterar configuración. El README de raíz disponible es `README.txt`, no `README.md`.


## 2026-12-07 — MAN-DEV-BLOCKER-LOG-001 y continuidad M1
- Se creó Registro_bloqueos_y_metodos_resolucion.md con procedimientos reproducibles e incidentes BLK-001 a BLK-004.
- Se incorporó a Normas_repositorio.md la regla de continuidad ante fallas de conexión, comunicación, herramientas y permisos. NORMAS_DESARROLLO.md no se modificó por su prohibición expresa.
- Se continuó M1 inspeccionando los dos avisos triangulares de modulo1.html; QA-VIS-041 registra clasificación contextual pendiente. Sin cambios productivos.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / continuidad M1 tras registro de bloqueos
- Se inspeccionaron los dos avisos triangulares de modulo1.html; ambos usan warning_icon.png amarillo. QA-VIS-041 mantiene pendiente la clasificación contextual; Add-a-Fuse sigue cuestionado en QA-VIS-024.
- Sin cambios productivos. M1 abierto; M2 bloqueado.


## 2026-12-07 — QA-VIS-041, avisos triangulares M1
- Se registró que los dos avisos de M1 1.2 utilizan el triángulo amarillo. La clasificación final queda pendiente según consecuencia técnica; Add-a-Fuse sigue cuestionado por QA-VIS-024. No se modificó código productivo.


## 2026-12-07 — ampliación de pruebas Beta M1
- Se añadieron verificaciones específicas de tabla 1.2.10, glosario, acordeones, navegación por hash, sincronización del panel y triángulos. Permanecen pendientes de ejecución en navegador real.
- Inspección estática de main.js/navigation.js/CSS confirma estructura y lógica declarada, pero no sustituye la prueba interactiva. QA-VIS-033 sigue abierto.


## 2026-12-07 — actualización del plan MAN-QA-VISUAL-FUNCIONAL-002
- Se incorporó el nuevo registro de bloqueos y el procedimiento de continuidad; QA-VIS-041 y los controles Beta M1 quedan reflejados en el plan. Sin cambios productivos.


## 2026-12-07 — continuación M1 QA-VIS-042 a QA-VIS-044
- Se inspeccionaron renders fuente PDF p.33, Word Parte III p.4 y Word Parte VII p.56 desde el artefacto 16094590575. Se documentó la composición de las figuras de batería, el alcance de diagnóstico de alternador y la clasificación contextual del aviso de ubicación.
- QA-VIS-042/043/044 agregados a la auditoría única; pruebas Beta y plan actualizados. Sin cambios a código, recursos o fuentes.


## 2026-12-07 — QA-VIS-045, automatización de navegación M1
- Se descargó y revisó el artefacto 16076068382 del run 47858867300. report.md confirma 230/230 PASS, incluidos deep links, acordeón, retorno al índice, teclado y autoavance contextual M1.
- QA-VIS-045 agregado al informe único; Pruebas Beta y plan separan los controles automatizados de los pendientes manuales. QA-VIS-001 sigue abierto. Sin cambios productivos.


## 2026-12-07 — QA-VIS-046 y actualización responsive M1
- Se descargó y analizó el artefacto responsive 16077667877. El reporte marca FAIL (149 ejecuciones, 34 incidencias), sin errores de consola. M1 no tiene fallos de carga ni overflow global en ocho viewports; QA-VIS-033 sigue confirmado por compresión visual de tabla y mensaje de scroll sin scroll interno.
- Se separaron señales automatizadas de defectos confirmados en M4/M7/M11; todos requieren cotejo directo con las fuentes antes de cambios.


## 2026-12-07 — QA-VIS-047, accesibilidad automatizada M1
- Se descargó y revisó artifact 16077167032 del run 47858867300. M1 obtuvo cero violaciones axe-core e incomplete en 390/1366 px. El job general queda REVIEW por hallazgos en otros módulos; no se atribuyen a M1.
- QA-VIS-047, Beta y checkpoint actualizados. Sin cambios productivos.


## 2026-12-07 — QA-VIS-048, cotejo visual de competencias y glosario M1
- Comparados los renders PDF pp.7–8 y Word Parte I pp.8–9 con capturas web M1 390/1440. Se documentó la estructura visual de 1.3 y 1.4 y se confirmó visualmente el contexto de QA-VIS-002/003.
- Se reutilizaron artefactos existentes; no se modificaron fuentes ni código productivo.


## 2026-12-07 — QA-VIS-049, cotejo visual de presaberes M1
- Comparados PDF p.6, Word Parte I p.7 y capturas web 390/1440. Se confirma visualmente la ampliación y diferencia terminológica de 1.1.2 ya registrada en QA-VIS-004.
- No se modificó código ni fuentes.


## 2026-12-07 — QA-VIS-050, cotejo visual M1 1.2.1–1.2.10
- Se inspeccionaron directamente los renders PNG de PDF pp.32–33 y Word Partes III, VI y VII, además de la captura Chromium móvil 390 px completa por tramos y referencia de escritorio 1440 px.
- Se documentó qué material fuente pertenece a preinstalación, arnés, fusibles, relés y diagnóstico, evitando clasificar como omisiones de M1 figuras de otros contextos.
- Se confirmó visualmente la deficiencia responsive de la tabla 1.2.10 ya registrada en QA-VIS-033. Add-a-Fuse queda pendiente de validación técnica.
- Se actualizaron informe único, tareas, Beta, plan y checkpoint. Sin cambios productivos ni modificaciones a main.


## 2026-12-07 — QA-VIS-051, cotejo visual de la introducción general M1
- Comparados PDF p.5, Word Parte I p.6 y capturas web M1 390/1440 px.
- Se confirma conservación de los cuatro párrafos y su orden, junto con fragmentación de palabras mediante guiones en cortes de línea en la web, especialmente móvil.
- Hallazgo incorporado al informe único, checkpoint, tareas, Beta y plan. No se realizaron cambios productivos.


- Se amplió QA-VIS-051 mediante inspección de las capturas M1 a 320/360/390/430/768/1024/1440 px; el patrón de fragmentación aparece en los siete anchos, más evidente en 320/360 px. Sin cambios productivos.


## 2026-12-07 — QA-VIS-052, incorporación de fuente HTML original del PDF
- Localizado `documentos/fuentes/manual/manual.html` en `documentos/fuentes/manual/`, con 115 páginas y PNG asociados. Verificada la combinación de imagen de página y texto HTML posicionado.
- Se inspeccionaron visualmente portada y páginas 9–10; se comprobó que páginas 5–8 tienen contenido textual en HTML aunque su PNG sea blanco. Se documentó método alternativo para consultar páginas/imágenes ante fallas de render.
- La fuente se utilizará solo como referencia visual/contenido; no se copiará su diseño ni se sustituirá el manual web actual. Sin cambios productivos.


## 2026-12-07 — QA-VIS-053, diferencia de jerarquía y numeración de M1
- El HTML fuente convertido presenta presaberes 1.1–1.4 en p.6, competencias bajo 2.1 en p.7 y glosario como capítulo 3 en p.8; la web reorganiza estos contenidos como 1.1.1–1.1.4, 1.3 y 1.4.
- Se registró diferencia de jerarquía/numeración y se dejó pendiente determinar prevalencia con PDF/Word vigentes. Se comprobó que p.5–8 no contienen imágenes de contenido y que p.9 sí contiene cuatro GPS rotulados (Parte II).
- Sin cambios productivos; auditoría observacional.


## 2026-12-07 — QA-VIS-053, control cruzado de rutas del PDF
- Se verificó que `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` apuntan al mismo blob SHA; no son versiones distintas.
- QA-VIS-049 confirma que PDF p.6 y Word Parte I p.7 contienen los cuatro temas en el mismo orden, pero su registro no explicita la numeración individual. Se mantiene abierta la diferencia observada entre HTML convertido y web sin atribuir prevalencia ni afirmar divergencia PDF/Word.
- Auditoría observacional; sin cambios productivos. M1 sigue abierto y M2 bloqueado.


## 2026-12-07 — MAN-QA-VISUAL-FUNCIONAL-002 / QA-VIS-054
- Se amplió el cotejo de M1 1.2.8–1.2.10 con las páginas 5–9 del HTML fuente convertido y el marcado/CSS vigente.
- Se clasificaron las tres subsecciones como ampliaciones web sin figuras equivalentes en páginas fuente 5–8; la p.9 inicia Parte II y sus imágenes no deben trasladarse a M1.
- Se mantuvieron abiertos QA-VIS-033 (tabla sin scroll interno real), QA-VIS-024 (Add-a-Fuse) y QA-VIS-044 (clasificación roja del aviso de ubicación). Sin cambios productivos ni pruebas de navegador nuevas.


## 2026-12-07 — QA-VIS-055 / QA-VIS-056: cierre visual M1 e inicio M2
- Se registró QA-VIS-055: M1 cerrado como auditoría visual tras completar cotejos de introducción, presaberes, competencias, glosario, fundamentos eléctricos y referencia HTML. Las incidencias existentes permanecen abiertas para una fase independiente de corrección.
- Se registró QA-VIS-056: comparación visual inicial de páginas fuente 9–13 y recursos de imagen de M2. Se anotaron agrupación/orden de unidades descontinuadas, diferencia de acercamiento de etiquetas GV300 y correspondencias de conectores, mapa de pines, GV58 B1 y GV75W.
- Las imágenes fuente manual011.png–manual013.png ya están disponibles y fueron inspeccionadas. No se dispone de captura Chromium M2; posición web y responsive siguen pendientes. Sin cambios productivos.


## 2026-12-07 — QA-VIS-057: auditoría visual de periféricos M2
- Se compararon las imágenes fuente manual055/056 y manual084–090 con el inventario visual de M2.
- Se confirmó que los cuatro sujetos del botón de pánico están presentes, pero el orden DOM de los tres primeros difiere de la secuencia fuente.
- Se registraron omisiones de imágenes/diagramas en antena externa, micrófono, parlante, buzzer y sensores de temperatura/combustible. No se modificó el HTML ni se incorporaron recursos.
- La posición responsive de M2 queda pendiente por falta de captura Chromium renderizada.


## 2026-12-07 — QA-VIS-058: refinamiento de recursos GV300/GV58 en M2
- Se confirmó que las dos vistas de etiquetas GV300W/GV300LAU están presentes como recursos web separados; se corrige la sospecha provisional de QA-VIS-056.
- Se identificó que las imágenes de arnés GV300/GV58 corresponden a la sección fuente de ensamble de arnés (p.40), aunque aparecen dentro del bloque de modelos M2.
- Se registró la ambigüedad visual del arnés GV58 con portafusible 5A junto al texto fuente de ausencia de fusible aéreo. Sin cambios productivos.


## 2026-12-07 — QA-VIS-059: jerarquía y tablas de M2
- Se registró la diferencia entre la jerarquía de fuente p.9 y la distribución web en acordeones 2.1/2.2.
- Se compararon las tablas fuente de p.11–13 con listas/diagramas web; se verificó que los pines 1–16 GV300 aparecen enumerados, por lo que el hallazgo se limita a cambio de formato/jerarquía.
- Sin captura Chromium M2; no se evaluó maquetación responsive. Sin cambios productivos.


## 2026-12-07 — QA-VIS-060: cotejo detallado de periféricos M2
- Se inspeccionaron visualmente las páginas fuente manual084–manual090 y se compararon con M2 2.3.2–2.3.6.
- Se registraron diferencias textuales de antena, micrófono (asignación rojo→pin 1 MICP y dorado→pin 2 AGND), parlante y sensor de temperatura, además de contenido CAN/BCM añadido en el apartado de sensor de combustible sin correspondencia en ese pasaje fuente.
- Se documentaron las fotografías, diagramas y triángulos amarillos ausentes de los bloques web. Sin cambios productivos ni captura Chromium.


## 2026-12-07 — QA-VIS-061/062: botón de pánico y modelos/pines M2
- Se cotejó el texto de botón de pánico con páginas 55–57 y se registraron condensaciones y referencia de color naranja añadida.
- Se confirmó diferencia de color en pin 10 GV300 (fuente morado/línea blanca; web morado/línea negra) y omisión de los puntos de conexión del pin 6.
- Se registraron omisiones de precauciones GV58 y discrepancia entre fuente y web sobre empalmes del conector GV75W. Pendiente validación técnica independiente; sin cambios productivos.


## 2026-12-07 — QA-VIS-063: escala de triángulos amarillos M2
- Se cotejaron los marcadores de precaución de las páginas fuente 12–13 con los avisos GV58/GV75W de M2.
- El CSS web fija `.warning-icon` en 34×34 px; los triángulos fuente ocupan aproximadamente 75–80 px sobre página de 918 px y aparecen junto a marcos horizontales. Se registró diferencia estática de escala/tratamiento; sin captura Chromium ni cambios de CSS.


## 2026-12-07 — QA-VIS-064: trazabilidad del bloque de configuración estándar M2
- Se buscó el contenido de «Configuración de instalación estándar» en todo el HTML fuente convertido; no se encontraron coincidencias de las indicaciones de medidas, corte diagonal o longitud de reserva.
- Se registró como contenido añadido sin trazabilidad localizada, pendiente de cotejo DOCX. No se modificó el bloque.


## 2026-12-07 — QA-VIS-065: cotejo de micrófono y parlante M2
- Se compararon las páginas fuente 10–14 con M2 2.3.3–2.3.4. Se registró omisión de la asignación de micrófono rojo→MICP pin 1 y dorado→AGND pin 2, diferencia en el requisito de ocultamiento y ampliación de la redacción de autorización/confidencialidad.
- Se confirmó que M2 conserva las asignaciones fuente del parlante (rojo/positivo, negro/GND, blanco/pin 9, azul/pin 10) y los criterios principales de ubicación.
- No se modificó código ni recursos.


## 2026-12-07 — QA-VIS-066: figuras de periféricos M2
- Comparadas páginas fuente 14–15 con M2 2.3.4–2.3.6. Se identificaron cuatro figuras sin referencia web: ubicación del parlante, buzzer, conjunto de sensor de temperatura y sensor de nivel de combustible.
- Se precisó la diferencia entre ilustración didáctica y fotografías de componentes. No se modificaron recursos ni HTML.


## 2026-12-07 — QA-VIS-067: buzzer y sensores M2
- Se cotejaron las secciones 2.3.5–2.3.6 con fuente p.15. Se confirmó conservación del pinout de buzzer, módulo/configuración de temperatura y compatibilidad/variabilidad del sensor de combustible.
- No se detectaron omisiones textuales sustantivas en estos apartados; las figuras ausentes siguen registradas en QA-VIS-066. Sin cambios productivos.


## 2026-12-07 — QA-VIS-068: secuencia de figuras de modelos GPS M2
- Se compararon las figuras fuente p.9–10 con los recursos web de identificación de modelos. Se registró inversión del orden visual CalAmp/GMT100 en p.9; los cuatro modelos de p.10 están representados.
- Sin cambios de HTML ni recursos.


## 2026-12-07 — QA-VIS-069: cotejo DOCX de configuración estándar M2
- Revisadas las extracciones textuales de las siete partes DOCX originales (artefacto run 47842603679; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19).
- No se localizaron las instrucciones generales de medir antes de cortar, cortar en diagonal conductores no utilizados ni conservar longitud de reserva.
- La coincidencia de Parte IV, párrafo 155, se limita al cable del botón de pánico y no respalda el bloque general.
- Sin cambios productivos.


## 2026-12-07 — QA-VIS-070: cierre de inspección visual renderizada M2
- Se renderizaron 15 páginas del HTML convertido del PDF (índices 9–13, 55–57 y 84–90) con Chromium a 918×1188 px, y Word Parte I páginas 10–15 a 1102×1426 px mediante LibreOffice/PyMuPDF.
- Se capturó M2 web a 390×844, 768×1024 y 1366×900. Los cuatro acordeones quedaron expandidos; 21 imágenes cargaron; no hubo imágenes rotas, alt ausentes, overflow horizontal ni errores JS/consola.
- Se confirmó solapamiento del botón sticky «Contenido» con el encabezado 2.3.6 en móvil y tablet. Se mantienen los hallazgos de orden CalAmp/GMT100, tablas de pines, botón de pánico y ausencia de figuras periféricas ya trazados.
- Se registró que 2.4 CAN/LIN no tiene sección fuente equivalente identificada; la fuente solo contiene menciones aisladas de CAN/BCM en otros contextos.
- Artefactos: run 47936007594; web ID 16112901093 (SHA-256 b6ea22f2a0f6e6485bb699a22c8eb6e645f7756ed009159613704b49e46ccfed); Word ID 16111492718 (SHA-256 7d69d53b6188fc4ce9fb08e245c7d6a4945586aec7daef0e778e5f03510f6a84).
- M2 queda cerrado en fase observacional. No se modificó código, contenido ni recursos productivos; las correcciones quedan para fase posterior autorizada.


## 2026-12-07 — QA-VIS-071: evidencia renderizada inicial de M3
- Se renderizaron 16 páginas del HTML convertido del PDF (pp.20–35) y Word Parte II (párrafos 155–259, páginas Word 6–15).
- Se capturó M3 web a 360, 390, 768 y 1366 px. Los 38 recursos de imagen cargaron, sin errores JS/consola ni overflow; tres alt vacíos son iconos decorativos de advertencia.
- Se confirmó que las fotografías reales de baterías están presentes en una imagen compuesta; se cierra la ausencia reportada en QA-VIS-013. Se mantiene QA-VIS-042 por el orden distinto de fotografías y diagramas.
- Se registraron el solapamiento sticky con 3.1.6.1, las tarjetas de procedimiento estrechas en móvil y diferencias de secuencia/voltaje/Smart Key.
- Workflow run 47937089125; web ID 16111408977, SHA-256 bcd047a033bfba4dae30569e7733071d1d2855d9ef2528695ab0b99923b9f5c5; Word ID 16112502131, SHA-256 159541c9bc6ddbe3c2aa2724d7784dbbcfbd70e8dce6f6440e4162277642dda6.
- M3 permanece en curso; no se modificó código, contenido ni recursos productivos.


## 2026-12-07 — QA-VIS-072: cierre visual M3 y continuidad M4
- M3 queda cerrado en la fase observacional tras renderizar PDF/HTML pp.20–35, Word Parte II párrs.155–259 y web a 360/390/768/1366 px.
- Se confirmó que las fotos reales de baterías están presentes en la imagen compuesta; QA-VIS-013 se cierra. QA-VIS-042 permanece por el orden distinto de fotos/diagramas.
- Se verificó que las imágenes de ratchet/llaves métricas/palanca y cable coaxial/fibra óptica están representadas en M5; no son omisiones globales. La imagen del relé general 12/24 V no se localizó en M3/M4/M5 y queda pendiente.
- Se mantienen diferencias técnicas de Smart Key/voltaje y de secuencia de procedimiento, documentadas en QA-VIS-010/011/012.
- Siguiente etapa: M4, arnés, conexiones, empalmes, terminales y periféricos. No se modificó el manual web.


## 2026-12-07 — QA-VIS-073: cierre visual M4 y continuidad M5
- Se renderizaron 26 páginas HTML/PDF (índices 10–12, 35–50 y 84–90), 14 páginas Word (Parte III párrs.194–236 y Parte IV párrs.21–138) y M4 web a 360/390/768/1366 px.
- Resultados web: cinco acordeones expandidos, 24 imágenes cargadas, cero rotas, cero alt ausentes, cuatro alt vacíos decorativos, cero overflow y cero errores JS/consola.
- Se confirma solapamiento sticky en el encabezado de distribución/tendido en móvil/tablet.
- QA-VIS-014/015/016 se revalidan: contradicción de soldadura para micrófono, sección 4.5 sin imágenes/pinouts/ubicación de periféricos y afirmación «Norma Técnica» Western Union sin referencia.
- M4 queda cerrado en fase observacional; no se modificó el manual web.
- Siguiente etapa: M5, seguridad y herramientas; revalidar QA-VIS-016/017/018.


## 2026-12-07 — QA-VIS-074: cierre visual M5 y continuidad M6
- Se renderizaron PDF/HTML pp.14–20 (7 páginas), Word Parte II párrs.1–151 (páginas 1–5) y M5 web a 360/390/768/1366 px.
- Resultados: cuatro acordeones, 33 imágenes cargadas, cero rotas, cero alt ausentes, cinco alt vacíos decorativos, cero overflow y cero errores JS/consola.
- QA-VIS-016 se confirma: medidas Torx/hex/sockets y ejemplo Ford Escape 2008–2012 no aparecen en las fuentes.
- QA-VIS-017 se confirma como discrepancia intermodular: M5 sigue la fuente p.15 sobre brillo aproximado; M3 presenta una restricción distinta.
- QA-VIS-018 se cierra como no duplicación sustantiva: M4/M5/M6 presentan contenidos complementarios.
- M5 queda cerrado en fase observacional; siguiente módulo M6, desmontaje, desinstalación y reactivación.


## 2026-12-07 — QA-VIS-075: cierre visual M6 y continuidad M7
- Renderizados PDF/HTML pp.100–108, Word Parte VII párrs.555–721 (páginas principales 22–28) y web M6 a 360/390/768/1366 px.
- Resultados: siete acordeones, dos imágenes, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow y cero errores JS/consola.
- QA-VIS-019/020 confirmados: falta método/figura del botón de pánico y umbral de un mes/condición REC. QA-VIS-021 se cierra por respaldo en PDF pp.25–28.
- M6 cerrado en fase observacional; siguiente etapa M7, señales y relés.


## 2026-12-07 — QA-VIS-076: cierre visual M7 y continuidad M8
- Se renderizaron 33 páginas HTML/PDF, 39 páginas Word (Partes III/IV/V/VI) y M7 web a 360/390/768/1366 px.
- Resultados: cinco acordeones, 53 imágenes cargadas, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow/errores, seis iframes (cuatro IDs únicos).
- Los reproductores se ven negros en las capturas automatizadas, aunque existen enlaces alternativos a YouTube; reproducción real pendiente de verificación.
- Sticky se solapa en móvil/tablet y las galerías dejan espacios verticales excesivos. Se confirma trazabilidad de modelos/relés y se cierra la brecha del relé general 12/24 V (QA-VIS-072) por imágenes en M7.
- M7 queda cerrado en fase observacional; siguiente etapa M8, configuración y diagnóstico.


## 2026-12-07 — QA-VIS-077: cierre visual M8 y continuidad M9
- Se renderizaron PDF/HTML índices109–115 (7 páginas) y M8 web a 360/390/768/1366 px.
- Resultados: cuatro acordeones, tres tablas, tres iconos de advertencia, cero imágenes rotas, cero alt ausentes, cero overflow y cero errores JS/consola.
- La tabla principal usa scroll horizontal con aviso visible; el sticky se solapa con el encabezado inicial en móvil/tablet.
- M8 coincide con el capítulo fuente X «Revisión por falla»; no se identificó DOCX específico.
- M8 queda cerrado en fase observacional; siguiente etapa M9, casos especiales.


## 2026-12-07 — QA-VIS-078: M9 cerrado y M10 iniciado
- Renderizados Word Parte VI párrs.23–75 y Parte VII párrs.555–721; PDF/HTML índices100–108 como contexto M6; web M9 a 360/390/768/1366.
- Cinco acordeones, tres iconos cargados, cero imágenes rotas, cero overflow y cero errores JS/consola. Sticky se superpone en móvil/tablet.
- 9.2 solo contiene un enunciado de caso de parabrisas térmico, sin desarrollo ni fuente Word localizada. Se registra como sección incompleta.
- 9.3 coincide sustancialmente con la lista de modelos restringidos en Word Parte VI. 9.4 y 9.5 amplían contenidos resumidos en M6; no son duplicaciones completas.
- Word Parte VII p.22–23 explica seguir el cable del botón de pánico hasta el arnés GPS; la web solo indica que puede ayudar a localizarlo. Omisión parcial registrada.
- M9 queda cerrado observacionalmente. M10 inicia con investigación de fabricantes, glosario y control documental.
- Artefactos: web 16114372972 (SHA-256 59ad863d2f36a16ad3581dc92bdf8fdd61a969d183bc4e6421729555cf5d40f3); Word 16116056979 (SHA-256 c90f361c7db155ea5e214e0ff015e7c366eb8aa1e122d3741c1fc34e73363dc6).


## 2026-12-07 — QA-VIS-079: M10 cerrado y M11 iniciado
- Renderizados índices PDF/HTML 66–73 y 94–98 como contexto (13 páginas) y web M10 en cuatro viewports.
- Cinco acordeones, cero imágenes, cero overflow y cero errores JS/consola. Sticky se superpone en móvil/tablet; el glosario ocupa 4466 px a 360 px.
- Los índices PDF renderizados corresponden a contenido M7 y no respaldan directamente M10. No se identificó DOCX/PDF específico para fabricantes, glosario o control documental.
- M10 queda cerrado con alcance limitado por ausencia de fuente directa. M11 inicia con las fuentes dedicadas GPS Tracker ST.pdf y GPS Tracker ST.docx.
- Artefacto M10 16114089500, SHA-256 69522a2e7f3aabc748fd3f2f9ef3c0dc86ead98189583f7004d837f64f519144.


## 2026-12-07 — QA-VIS-080: M11 cerrado y M12 iniciado
- Renderizados GPS Tracker ST.pdf (2 páginas) y GPS Tracker ST.docx (3 páginas, página 2 en blanco); M11 web en cuatro viewports.
- Tres acordeones, tres imágenes cargadas, cero rotas, cero overflow y cero errores JS/consola. Sticky se solapa en móvil/tablet.
- Confirmado pinout: 86 rojo +12 V constante, 85 negro GND, 30 verde y 87a azul no se utilizan. La tabla web coincide, pero el diagrama web no muestra la referencia al pin 87a azul que sí aparece en PDF.
- Coinciden prefijo R2 en IMEI/SIM, campos Serie 1/2 y pruebas con monitoreo limitadas a ubicación.
- Defecto HTML: aparece «\\n» literal antes de la primera figura. M11 queda cerrado observacionalmente; M12 inicia con Dashcam JC371.
- Artefacto 16116104021, SHA-256 91026bdfda8f54b2bcf1bed03733af82ff76abb54b24368303391958a79edf63.

## 2026-12-07 — QA-VIS-088: cierre de auditoría visual M12 y corrección del identificador de capturas
- Se renderizaron Dashcam_JC371_Manual_v2.pdf (15 páginas), Dashcam_JC371_Manual_v2.docx (16 páginas convertidas) y M12 web en 360/390/768/1366 px.
- Se expandieron 19 acordeones; 29 referencias de imagen (28 WebP únicos), 0 rotas, 0 alt ausentes/vacíos, 0 overflow horizontal, 0 errores JS/consola y 0 solicitudes fallidas.
- Se registraron QA-VIS-081–087: tabla de operación agrupada bajo accesorios, colores LED incorrectos, marcadores de paso duplicados, pares de imágenes fuente apilados, figura de comunicación celular duplicada/pixelada con texto alt repetido, encabezado 4.7 desplazado y solapamiento sticky.
- M12 queda cerrado en fase observacional. No se modificó HTML, CSS, contenido ni imágenes productivas.
- Se corrigió únicamente el auxiliar `scripts/qa/visual-m12.cjs`: nombres de captura `m11-*` pasan a `m12-*`. La lógica de navegación/captura y las rutas no cambian. Respaldo exacto previo conservado fuera del repositorio durante el cambio.
- Evidencia inicial: run 47946450268, artifact 16116716375, SHA-256 8cf1462c565f5428f786b152caf6ab5869191cb1670870ce635a00a93c400f46. Se ejecutará nuevamente el workflow tras el cambio del auxiliar.

## 2026-12-07 — QA auxiliar M12 revalidado y continuidad de backlog
- `scripts/qa/visual-m12.cjs`: dos prefijos de salida `m11-` cambiados a `m12-`; diff revisado contra respaldo temporal exacto y `node --check` PASS.
- GitHub Actions run 47948110709 SUCCESS; cuatro capturas M12, cero fallos; artifact 16116703377, SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1.
- QA-VIS-089 registra colisiones históricas de IDs 016, 023, 024 y 031 y establece alias de desambiguación sin reescribir registros previos.
- Próxima fase: consolidar/priorizar backlog correctivo sin tocar producción hasta autorización expresa.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: matriz inicial del backlog M1–M12
- Se creó `Matriz_backlog_correctivo_M1-M12.md` con grupos P1–P4, referencias QA, dependencias técnicas, fuentes no localizadas y controles Beta.
- Se mantuvo la fase en análisis/planificación: no se modificó HTML, CSS, JavaScript, contenido ni recursos productivos.
- Se registró que las decisiones técnicas de pines, alimentación, soldadura, medición de voltaje y prevalencia PDF/DOCX requieren validación autorizada antes de proponer cambios.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: lista de cambios atómicos por archivo
- Se creó `Lista_cambios_atomicos_MAN-QA-CORRECTIVO-001.md`, que desglosa los hallazgos por archivo, referencias QA, dependencias técnicas y orden sugerido de lotes.
- No se editó ningún archivo productivo. La fase permanece en análisis y planificación, pendiente de validación del responsable y autorización expresa.

## 2026-12-07 — MAN-QA-CORRECTIVO-001: lotes y dependencias definidos
- Se documentaron lotes 0–4: decisiones técnicas; modelos/conexiones; contenido/medios; UX compartida; aceptación Beta.
- Se actualizó Tareas_activas_51.md: matriz, lista atómica y lotes propuestos completados como planificación. La ejecución de cualquier lote sigue bloqueada hasta autorización expresa.

## 2026-12-07 — QA-VIS-090 y reconciliación de tareas heredadas
- Se documentó la contradicción de ubicación de montaje JC371 (QA-VIS-090) y se incorporó a matriz, lista atómica, plan y Beta.
- Se reconciliaron planes previos: UX013/lector de pantalla, revisión manual de grupos de imágenes, privacidad de image11, estado de MAN-UX-EDT-141 y recursos OEM M10 pendientes.
- Se confirmó como cerrada la corrección MAN-UX-SAFETY-011 mediante MAN-UX-IGN-SAFE-012 y la migración segura MAN-ELECTRICAL-CONTENT-102; no reabrir tareas completadas.
- No se modificó producción.

## 2026-12-07 — MAN-QA-CORRECTIVO-002: backlog ejecutable y plan por fases
- Se creó `Backlog_ejecutable_QA_VIS_001-090.md` con paquetes de tareas atómicas, acciones, archivos, dependencias y criterios de aceptación.
- Se creó `Plan_MAN-QA-CORRECTIVO-002.md` con fases 0–7, orden de ejecución, gates y próxima tarea.
- Se creó `Tareas_activas_52.md` y se actualizó el registro maestro para apuntar a la nueva tarea vigente.
- Se distinguieron hallazgos accionables de registros de evidencia/cierre; se conservaron alias históricos de QA-VIS-016/023/024/031.
- No se modificaron archivos productivos ni fuentes Word/PDF. Próxima tarea: MAN-CORR-A02, corrección sticky/encabezados tras inspección y respaldo.

## 2026-12-07 — Ajuste de trazabilidad individual QA-VIS-001–090
- Se reemplazó la tabla de rangos por una asignación individual para cada identificador QA-VIS-001–090.
- Se preservaron alias de identificadores históricos duplicados y se separaron defectos accionables de registros de evidencia/proceso/cierre.
- Próxima tarea: MAN-CORR-A02 — inspección y corrección focalizada del sticky/encabezados en móvil/tablet.

## 2026-12-07 — Inicio MAN-CORR-A02: auditoría focalizada sticky/encabezados
- Archivos auditados: `assets/css/style.css` (línea 1, 17, 108), `assets/js/navigation.js` (navegación por hash y scrollIntoView, líneas 145–180) y estructura común de módulos 1–12.
- Causa identificada: el control sticky móvil/tablet ocupa la franja superior; los destinos internos se alinean al inicio del viewport y no reservan margen suficiente.
- Se creó `Auditoria_MAN-CORR-A02.md`, `Plan_MAN-CORR-A02.md` y `Tareas_activas_53.md`.
- No se modificó código productivo en el commit de inicio. Próximo: respaldo exacto de style.css y aplicación del offset CSS focalizado.

## 2026-12-07 — MAN-CORR-A02: offset de navegación sticky en móvil/tablet
- Archivo: `assets/css/style.css`, dentro de `@media(max-width:850px)`; añadido `scroll-margin-top:4.5rem` para encabezado del módulo, destinos con ID dentro de main y acordeones.
- Respaldo exacto SHA: `1f0e46677acdb6e7dc0b67785c6d57c8e278d8d7`. Comparación PASS: única regla añadida, 376→377 líneas.
- Code Review estático PASS. No se alteró JavaScript, HTML ni comportamiento desktop.
- Inspección visual de navegador pendiente por falta de previsualizador en el entorno; no se declara aceptación visual.
- Próxima tarea: MAN-CORR-A01 después de completar la verificación visual pendiente de A02.

## 2026-12-07 — Ajuste de offset y previsualización MAN-CORR-A02
- `assets/css/style.css`: `scroll-margin-top` ajustado a 3.5rem; combinado con el `scroll-padding-top:1rem` existente, el offset total es 4.5rem (72 px).
- Respaldo exacto de la versión previa al ajuste: SHA `2510eada9bc11e611aa96cc702240232b2c661c9`; el ajuste modifica un único valor.
- Mockup local focalizado probado con Playwright 1.57.0/Chromium 144.0.7559.96. Targets accordion/panel/heading en 360, 390, 768 y 1366 px: cero intersecciones; capturas 390 y 768 inspeccionadas.
- El mockup no representa el sitio completo. La validación integrada queda pendiente porque el navegador no pudo acceder a GitHub por falta de resolución de red.
- Próxima tarea: MAN-CORR-A01.

## 2026-12-07 — Inicio MAN-CORR-A01: sincronización de navegación activa
- Auditoría de `assets/js/navigation.js`: el estado `aria-current` depende solo del hash; no hay sincronización con scroll manual.
- Se confirmó que el índice contiene enlaces a doce módulos y subenlaces M3; la futura lógica debe filtrar pathname actual y mantener IDs dinámicos.
- Se crearon `Auditoria_MAN-CORR-A01.md`, `Plan_MAN-CORR-A01.md`, `Tareas_activas_54.md`; maestro actualizado.
- Se corrigió la documentación A02 para reflejar `scroll-margin-top:3.5rem` más `scroll-padding-top:1rem`; mockup PASS en cuatro viewports, validación integrada pendiente.
- No se modificó `navigation.js` en el checkpoint de inicio. Siguiente paso: respaldo exacto e implementación del observador.

## 2026-12-07 — MAN-CORR-A01: sincronizar enlace activo con desplazamiento
- Archivo: `assets/js/navigation.js`; se añadió observación de destinos del módulo actual con IntersectionObserver y fallback pasivo con requestAnimationFrame.
- `updateActiveLink()` ahora filtra por pathname y hash; `setActiveLink()` centraliza aria-current. No se altera hash/history durante scroll manual.
- Respaldo exacto SHA `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`; diff revisado y Code Review estático PASS.
- Mockup Playwright/Chromium: scroll a acordeones y subencabezado M3 en 390/768/1366; enlace correcto activo, otros módulos excluidos, hash intacto. Fallback probado en 390/1366. Capturas inspeccionadas.
- Integración del sitio completo pendiente por falta de red en navegador local.
- Próxima tarea: MAN-CORR-A03 — tabla eléctrica M1.

## 2026-12-07 — Inicio MAN-CORR-A03: tabla eléctrica M1 y hints
- Se auditó M1 §1.2.10 y el glosario, reglas de tabla/hint y el script común main.js.
- Se confirmó que M1 no aplica table-scroll--wide, aunque CSS ya define min-width 520 px para ese modificador; el hint actual se muestra por breakpoint, no por overflow.
- Se inspeccionaron los hints de M8, M10 y M11 y se confirmó que los doce módulos cargan main.js; el helper común debe medir el overflow real.
- Se crearon Auditoria_MAN-CORR-A03.md, Plan_MAN-CORR-A03.md, Tareas_activas_55.md; se actualizó el backlog y maestro.
- No se modificó código productivo en este commit. Próximo: respaldos exactos y corrección acotada.

## 2026-12-07 — MAN-CORR-A03: tabla eléctrica M1 y hints por overflow
- modulos/modulo1.html: agregado table-scroll--wide al wrapper de §1.2.10; no se alteró el contenido.
- assets/css/style.css: el hint queda oculto por defecto y se muestra mediante .is-visible.
- assets/js/main.js: medición scrollWidth > clientWidth con ResizeObserver, fallback MutationObserver, resize y eventos de apertura/hash.
- Respaldos exactos: modulo1.html 3bc55e4f56c87630307653dba927d1b0a593c3c5; style.css c43d771820e375175d7332d7499e9215747cc9bc; main.js e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55.
- Mockup Playwright/Chromium PASS en 320/390/575/576/700/768/851/915/1366: hint visible solo con overflow real; glosario sin hint; página sin overflow. Fallback MutationObserver PASS.
- Validación integrada del sitio completo pendiente por falta de red en navegador local.
- Próxima tarea: MAN-CORR-A04.

## 2026-12-07 — Inicio MAN-CORR-A04: propósito y economía editorial M1
- Se confirmó que la excepción de alineación izquierda fue registrada como hallazgo pendiente, no como aprobación; se aplicará la norma de texto justificado.
- Se delimitaron cambios editoriales: título 1.3 más breve, conservar referencia a módulos concretos, retirar segunda oración metatextual de 1.3 y frase final genérica de 1.4; conservar contenido técnico y cuatro párrafos del propósito.
- Se crearon Auditoria_MAN-CORR-A04.md, Plan_MAN-CORR-A04.md y Tareas_activas_56.md; se actualizó el backlog y registro maestro.
- No se modificó código productivo en este commit. Próximo: respaldos exactos e implementación focalizada.

## 2026-12-07 — MAN-CORR-A04: alineación y economía editorial M1
- modulos/modulo1.html: título 1.3 acortado; referencia concreta a módulos conservada; metatexto redundante de 1.3 y frase final genérica de 1.4 retirados.
- assets/css/style.css: #m1-introduccion ahora usa text-align:justify, según la norma y sin excepción local no aprobada.
- Respaldos exactos: modulo1.html 7fc4a477d16c1226cf6201041f414b2a82ab8208; style.css 280911fcd324d01654477f3e0ff58c43c55da2fe.
- Cuatro párrafos de propósito y siete competencias permanecen intactos; Code Review PASS.
- Mockup Playwright/Chromium en 390×844 y 1440×1000: justificación correcta y sin overflow; sitio completo no disponible por red.
- Próxima tarea: MAN-CORR-A05.

## 2026-12-07 — Inicio MAN-CORR-A05: clasificación de avisos M1/M2
- Se clasificaron por consecuencia cinco avisos: M1 ubicación no universal (rojo); M1 Add-a-Fuse (pendiente de validación); M2 rango GV300, secuencia GV58LAU y conector GV75W (rojos).
- Se identificó diferencia dimensional de M2: icono fijo 34 px frente a 75–80 px en página fuente; se definió modifier exclusivo M2 de 34–80 px.
- Se crearon Auditoria_MAN-CORR-A05.md, Plan_MAN-CORR-A05.md, Tareas_activas_57.md; maestro y backlog actualizados.
- No se modificaron archivos productivos en este commit. Próximo: respaldos exactos y cambios puntuales.

## 2026-12-07 — MAN-CORR-A05: clasificación y escala de avisos M1/M2
- M1: el aviso «Importante: la ubicación no es universal» cambia al icono rojo warning_icon1.png. Add-a-Fuse queda amarillo y sin decisión final hasta validar QA-VIS-024.
- M2: los avisos GV300, GV58LAU y GV75W permanecen rojos y reciben modifier warning-icon--m2; CSS escala de 34 a 80 px según viewport.
- Respaldos exactos: modulo1.html 524820ae2892b78d71907f0699289ae87252eb54; modulo2.html 1a394d6806492ef0d2af3e1de8a9593eabf4a647; style.css 7187a219134437cd6afdc7ff4a1f1eb8d37e9bec.
- Code Review PASS. Mockup 390/768/1366: iconos 34/61.44/80 px, sin overflow, textos legibles.
- Integración visual del sitio completo pendiente por falta de red.
- Próxima tarea: MAN-CORR-A06.

## 2026-12-07 — Inicio MAN-CORR-A06: galerías y medios M7
- Se descargaron y revisaron artefactos QA web (16113249254) y Word (16114323798), incluidos PDF/Word renderizados.
- Se confirmó duplicación de m7_bloqueo_seguros_iconos.png; se mantendrá una sola figura suplementaria y los iconos individuales Lock/Unlock.
- Se identificaron grupos dinámicos de figuras M7 con relaciones de aspecto muy distintas; se definió apilado responsive en móvil/tablet y galería horizontal en escritorio.
- Se verificaron seis iframes, cuatro IDs únicos y cinco fallbacks reconocidos por URL youtube.com; el primer iframe carece de fallback. Se añadirá el sexto. Reproducción real no validada por captura.
- Se actualizó A02 para registrar el solapamiento sticky adicional observado en M7.
- Se crearon Auditoria_MAN-CORR-A06.md, Plan_MAN-CORR-A06.md y Tareas_activas_58.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldos exactos e implementación.

## 2026-12-07 — MAN-CORR-A06: galerías y videos M7
- modulos/modulo7.html: figura compuesta Lock/Unlock duplicada reducida a una; fallback añadido al primer iframe. Se conservan iconos individuales y seis videos.
- assets/js/image-layout.js: grupos formados solo por m7-source-figure reciben image-sequence--m7.
- assets/css/style.css: M7 apila secuencias en ≤850 px, imágenes con max-height40vh y object-fit:contain; escritorio horizontal con límite 40vh.
- Respaldos exactos: modulo7.html 337fb01e4a7752602aed660ff2178c0f8ba6f0e1; style.css 756bc8018217b265f1bde4e6722e504e0f0f0331; image-layout.js e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca.
- Mockup Playwright/Chromium con relaciones de aspecto fuente a 390/768/1366: sin overflow; galerías responsive; capturas revisadas.
- Seis iframes, cuatro IDs únicos y seis fallbacks; reproducción real pendiente de validación externa.
- Sticky M7 permanece bajo MAN-CORR-A02.
- Próxima tarea: MAN-CORR-B01.

## 2026-12-07 — Inicio MAN-CORR-B01: competencias de instalación M1
- Se descargaron y cotejaron el texto extraído y las páginas renderizadas de PDF p.7 y DOCX Parte I p.8; se confirmaron las omisiones/reemplazos en las siete competencias.
- Se definió restaurar títulos y detalles fuente y mantener las aclaraciones web únicamente como complemento.
- Se crearon Auditoria_MAN-CORR-B01.md, Plan_MAN-CORR-B01.md y Tareas_activas_59.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldo exacto y edición del acordeón 1.3.

## 2026-12-07 — MAN-CORR-B01: restituir competencias de instalación M1
- modulos/modulo1.html, acordeón 1.3: restaurados los siete títulos y detalles de PDF p.7/DOCX Parte I p.8.
- Se conservaron complementos actuales de seguridad y referencia al M5; no se agregaron procedimientos, valores ni pinouts.
- Respaldo: 53991a019d890830a71643bf825087b4d9dbe52f; archivo actualizado: 445240b1d1557297855a0a066de01fd8778be8c5.
- Code Review PASS; comparación fuente PASS; mockup 390/1366 PASS sin overflow.
- Próxima tarea: MAN-CORR-B02 — glosario y terminología M1.

## 2026-12-07 — Inicio MAN-CORR-B02: glosario y terminología M1
- Se cotejaron PDF p.8 y DOCX Parte I p.9 (párrafos 166–182); se confirmaron atributos omitidos en nueve definiciones y el cambio de «Ubicación (Pooling)» a «Consulta de ubicación».
- Se definió restaurar las 14 entradas fuente y conservar GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID como complementarias.
- Se crearon Auditoria_MAN-CORR-B02.md, Plan_MAN-CORR-B02.md y Tareas_activas_60.md; backlog y maestro actualizados.
- No se modificó código productivo en este commit. Próximo: respaldo exacto y edición de la tabla.

## 2026-12-07 — MAN-CORR-B02: restaurar glosario M1
- modulos/modulo1.html: restituidos los atributos fuente de las 14 definiciones y «Ubicación (Pooling)»; siete términos GNSS/telemática complementarios conservados al final.
- Se añadió table-scroll--wide al wrapper existente para activar el desplazamiento interno en móvil; no se modificó CSS/JS.
- Respaldo 445240b1d1557297855a0a066de01fd8778be8c5; archivo actualizado 4960333488d81084d8ddc3d23bafcb2032ca8fb8.
- Code Review PASS; mockup 390/768/1366 PASS, sin overflow de página; hint visible solo cuando hay scroll.
- Próxima tarea: MAN-CORR-B03 — resolver «Triangulación»/«Trilateración».

## 2026-12-07 — MAN-CORR-B03: decisión terminológica GNSS pendiente
- QA-VIS-004/049: fuente PDF/DOCX usa «Triangulación» y coordenadas latitud/longitud/altitud; web usa «Trilateración» y omite altitud en la frase.
- Se documentó que trilateración es el término técnico preciso para el cálculo basado en distancias; se propone conservar la precisión técnica y mencionar la terminología fuente.
- La tarea queda BLOQUEADA hasta aprobación del responsable; no se modifica HTML.
- Siguiente tarea ejecutable: MAN-CORR-B04, matriz de trazabilidad de ampliaciones eléctricas M1.

## 2026-12-07 — MAN-CORR-B04: matriz de trazabilidad de M1 1.2
- Se cotejaron las diez subsecciones con PDF y DOCX I–VII, usando extracción verificable artifact 16070121595.
- Se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación respaldado/parcial/ampliación no localizada.
- Se documentó como riesgo prioritario «Use siempre Add-a-Fuse», además de PWM, 0–12V, Ley de Ohm y P=V×I sin respaldo directo.
- Se aclaró que el panel 1.2 contiene una tabla y dos avisos; la segunda tabla de M1 es el glosario 1.4.
- No se modificó código productivo. Próximo: MAN-CORR-B05, cobertura de alternador PDF/DOCX.

## 2026-12-07 — MAN-CORR-B05: cobertura del alternador PDF/DOCX
- Se verificó que el PDF consolidado no contiene alternador/regulador/sistema de carga y que DOCX Parte VII ¶1266–1291 sí desarrolla el tema.
- La web M1 1.2.5 es una síntesis conceptual compatible con DOCX VII; las normas no definen precedencia entre PDF y DOCX cuando difieren.
- Se creó Decision_Alternador_B05.md y la tarea queda BLOQUEADA hasta decisión del responsable. No se modificó código ni fuentes.
- Siguiente tarea independiente: MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.

## 2026-12-07 — Inicio MAN-CORR-C04: orden y jerarquía M2
- Se cotejó DOCX Parte I p.9–13 y artifact visual QA 16112901093.
- Se confirmó que el PNG compuesto coloca CalAmp antes de GMT100; la fuente ordena GV55/GV100 → GV300 → GMT100 → CalAmp.
- Se definió reutilizar el PNG original con dos recortes CSS, mover las cuatro capacidades al inicio de 2.2 y ordenar las galerías según la fuente.
- Se verificó que los pinouts GV300 (16), GV58LAU (6) y GV75W (4) están completos en listas; se conservan por legibilidad móvil.
- Se crearon Auditoria_MAN-CORR-C04.md y Plan_MAN-CORR-C04.md; próximo: respaldo e implementación.

## 2026-12-07 — MAN-CORR-C04: reordenar jerarquía y figuras M2
- modulos/modulo2.html: clasificación/capacidades movidas al inicio; unidades descontinuadas, galería, protocolo, unidades actuales, figuras y funcionalidades en orden fuente.
- La galería obsoleta ahora muestra GV55/GV100 + GV300, GMT100 y CalAmp. El PNG compuesto original se reutiliza mediante dos recortes CSS; no se modificó el recurso.
- assets/css/style.css: estilos scoped de recorte proporcionales al alto editorial de 260px.
- Se conservaron listas/diagramas de pinout completos: 16 pines GV300, 6 GV58LAU y 4 GV75W.
- Mockup Playwright/Chromium 390/768/1366 PASS; sin overflow de página y con scroll interno de galerías.
- Próxima tarea: MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.

## 2026-12-07 — Inicio MAN-CORR-C05: botón de pánico y periféricos M2
- Se cotejaron QA-VIS-057/060/061/066/067 y páginas fuente manual055–056 y manual084–090.
- Botón de pánico: los cuatro recursos existen; orden DOM actual difiere de fuente. Se autoriza reordenar a redondo, rectangular, empalme e instalado.
- Antena, micrófono, parlante, buzzer y sensores: figuras fuente confirmadas ausentes en M2; no hay recursos individuales equivalentes en assets/images. Los PNG disponibles son páginas completas, por lo que la extracción fiel debe resolverse antes de publicar.
- Se crearon Auditoria_MAN-CORR-C05.md, Plan_MAN-CORR-C05.md y Tareas_activas_65.md; maestro y backlog actualizados.
- No se modificó código ni recursos productivos en este commit. Próximo: respaldo exacto y corrección acotada del orden del botón de pánico.

## 2026-12-07 — MAN-CORR-C05: orden de imágenes del botón de pánico M2
- modulos/modulo2.html respaldado (SHA 47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde).
- Secuencia corregida a pulsador redondo (_2), rectangular (_1), empalme (_3) e instalado (_4), conforme a manual055–056.
- Verificación estática PASS: imágenes/alt conservados; solo reordenamiento DOM, sin cambios técnicos.
- Figuras individuales faltantes de antena, micrófono, parlante, buzzer y sensores continúan pendientes de extracción fiel desde DOCX/PDF; C05 permanece abierta.

## 2026-12-07 — MAN-CORR-C05: habilitar extracción verificable de medios fuente
- Se localizó el extractor existente scripts/extraer_medios_fuentes.py y el workflow que publica docx-media-verified (221 medios verificados por tamaño/hash) con inventario/contexto.
- .github/workflows/extraccion-fuentes.yml ahora incluye modulos/modulo2.html como ruta de disparo; el siguiente commit usa [parity-only] para evitar integradores productivos.
- No se añaden imágenes en esta fase. Próximo: inspeccionar el artefacto y mapear los medios originales de periféricos M2.

## 2026-12-08 — MAN-CORR-C05: extracción verificada de figuras originales
- Se descargaron los artefactos docx-media-verified y fuentes-texto-trazabilidad del workflow 47840500125.
- Hojas de contacto e índice contextual permitieron identificar 14 medios originales únicos de Parte I/VI/VII para antena, micrófono, parlante, buzzer y sensores.
- Parte VI image24 es duplicado exacto de Parte I image8; se reutiliza una sola copia. Parte VII image6 no aparece como medio único verificado y se mantiene fuera hasta validar su diferencia.
- Se preparó scripts/integrar_perifericos_m2.py para validar hash Git de fuentes, SHA-256, dimensiones y formato, incorporar medios y actualizar registros en un commit.
- Workflow ahora valida e invoca el integrador con marcador dedicado y [parity-only].

## 2026-12-08 — MAN-CORR-C05: corrección del integrador de medios M2
- Se ajustó el localizador del cierre de los bloques HTML 2.3.2–2.3.6 a la indentación real, evitando inserciones fuera de sección.
- Se verificó que las variables CSS utilizadas existen y que el workflow ejecuta py_compile antes de la integración.
- Próximo: ejecutar/revisar workflow dedicado y QA visual responsive.

## 2026-12-08 — MAN-CORR-C05: corrección del integrador tras QA
- El primer run extrajo y verificó los medios sin errores; la integración se detuvo en git diff --check por una línea en blanco extra al final del changelog. No se publicó ningún archivo.
- Se corrigió la terminación del changelog y se ajustó el orden de figuras de micrófono para seguir la fuente.
- Próximo: reejecutar el integrador y revisar QA visual.


## 2026-12-08 — MAN-CORR-C05: incorporación de figuras originales M2
- 14 medios originales extraídos de DOCX Partes I, VI y VII con validación de hashes y dimensiones.
- Se incorporaron figuras de antena, micrófono, pinout MICP/AGND, ubicaciones, parlante, cableado, ubicación, buzzer y sensores.
- Se añadió galería responsive en 2.3.2–2.3.6; no se modificaron textos ni datos técnicos.
- Manifiesto de trazabilidad: Manifest_medios_MAN-CORR-C05.tsv.
- QA visual integrado pendiente antes del cierre final.

## 2026-12-08 — MAN-CORR-C05: 14 figuras originales incorporadas a M2
- Commit automático verificado: 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- Workflow extracción 47971849430 finalizó SUCCESS.
- Se integraron 14 recursos fuente originales en seis galerías para antena, micrófono, parlante, buzzer y sensores; manifiesto con SHA-256 y dimensiones.
- El orden de las cuatro figuras del botón de pánico coincide con la fuente.
- Sin cambios en textos técnicos, pinouts ni documentos fuente.
- Pendiente QA visual integrado en 390/768/1366 px; C05 sigue abierta.

## 2026-12-08 — MAN-CORR-C05: triggers QA para recursos gráficos
- qa-visual-manual.yml y qa-html5-manual.yml ahora ejecutan sus verificaciones también cuando cambian assets/images/**.
- Se evita que nuevas figuras o reemplazos de recursos queden sin validación automatizada.
- Próximo: revisar el run responsive/HTML5 sobre la integración de M2.

## 2026-12-08 — MAN-CORR-C05: ajuste de configuración ESLint
- Se registró ResizeObserver como global readonly en eslint-manual.config.cjs para reconocer la API nativa usada por main.js.
- No se modificó JavaScript productivo; se corrige un falso positivo del linter para poder evaluar HTML5/JS.
- Próximo: revisar el run HTML5 y QA visual responsive.

## 2026-12-08 — MAN-CORR-C05: calibrar QA de iconos M2
- QA visual 315 confirma M2 sin overflow, imágenes rotas ni alt ausentes en ocho viewports.
- Se corrigió la aserción obsoleta 34×34 para validar triángulos 34×37 y escala responsive clamp(34px,8vw,80px).
- Incidencias restantes de M4/M7/M11 se separan de C05.
- Próximo: repetir QA visual y cerrar C05 si M2 permanece sin incidencias.

## 2026-12-08 — Cierre MAN-CORR-C05 y comienzo MAN-CORR-C06
- C05: 14 figuras originales en seis galerías M2, orden de botón de pánico correcto; QA visual de M2 PASS en 8 viewports (320–1440 px), sin overflow, imágenes rotas ni alt ausentes. Accesibilidad/navegación 230/230 PASS.
- El run global 47973710823 terminó FAIL por incidencias de otros módulos; no hay fallos M2. C05 se cierra dentro de su alcance.
- C06: cotejo Parte VI ¶236–286, Parte VII ¶4–133, Parte I ¶222–320/474–475 y Parte V ¶164–169. Auditoría y plan creados.
- Cambios a implementar: detalles fuente de antena, micrófono MICP/AGND y aislamiento, alimentación/soldadura del parlante y módulo adicional del sensor de temperatura. Buzzer y sensor de nivel conformes.
- Afirmaciones CAN/LIN/BCM no trazadas directamente quedan pendientes de aprobación; no se editarán por inferencia.
- Próximo: respaldo exacto y edición acotada de modulo2.html.

## 2026-12-08 — MAN-CORR-C06: fidelidad textual de periféricos M2
- modulos/modulo2.html: restituida información fuente de antena (GV310LAU/GV300W, 2G, conector tipo F y cuidado del cable); micrófono (rojo MICP/pin 1, dorado AGND/pin 2, soldadura y aislamiento); parlante (rojo/negro alimentación, señales 9/10 y soldadura recomendada); temperatura (módulo adicional requerido).
- Se retiró lenguaje no respaldado de representante formalmente autorizado y normativa aplicable en el bloque de micrófono.
- Respaldo exacto: 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Se conservaron seis galerías, 14 figuras, buzzer, sensor de nivel y CAN/LIN/BCM sin cambios.
- Verificación estática PASS; QA HTML5/responsive/accesibilidad pendiente.


## 2026-12-08 — MAN-CORR-C06: consistencia de leyenda de temperatura y QA focalizado
- modulos/modulo2.html: el pie de m2_sensor_temperatura.jpeg ahora indica que la integración requiere el módulo adicional, en concordancia con el párrafo principal y Parte VII ¶118–120.
- Se conservan imagen, alt, posición, galería y los demás textos.
- Se añadió scripts/qa/m2-peripherals.cjs y un job específico al workflow QA visual para revisar M2 en ocho anchos, con cuatro acordeones, seis galerías y 14 figuras.
- Resultado del job Chromium: pendiente de ejecución tras el commit.

## 2026-12-08 — MAN-CORR-C07: auditoría de trazabilidad de configuración estándar
- Se documentaron tres instrucciones y sus coincidencias parciales en Parte IV ¶155, Parte I ¶318 y Parte III ¶213/220.
- El bloque se conserva sin cambios; la implementación queda bloqueada hasta fuente técnica o aprobación escrita.


## 2026-12-08 — Cierre MAN-CORR-C06 y corrección responsive MAN-CORR-C08
- C06: QA focalizado M2 PASS en ocho anchos, seis galerías/14 figuras, 14 imágenes cargadas con alt, cero overflow y errores JS/consola. HTML5 PASS; navegación 230/230; axe M2 0 violaciones; contraste incomplete revisado manualmente.
- C08: añadido ID al encabezado 2.3.6 y scroll-margin-top específico de 4.5rem en móvil para evitar que el botón sticky «Contenido» lo cubra.
- scripts/qa/m2-peripherals.cjs ahora comprueba separación geométrica ≥8 px en móvil/tablet además de los criterios visuales previos. QA posterior al commit pendiente.


## 2026-12-08 — Cierre MAN-CORR-C08 y auditoría MAN-CORR-C09
- C08: encabezado M2 2.3.6 protegido frente al botón sticky; QA PASS 8/8, gap 31–32 px en seis anchos móviles/tablet, control oculto en escritorio.
- C09: auditoría detecta causa común de sticky en M3/M4/M7/M8/M9/M11: h2/h3/h4 sin ID no reciben scroll-margin-top. Plan de selector responsive común y QA geométrico en preparación.


## 2026-12-08 — MAN-CORR-C09: offset sticky compartido
- assets/css/style.css: scroll-margin-top de 4.5rem aplicado a h2/h3/h4 dentro de main en móvil/tablet, además de IDs y acordeones.
- El offset M2 específico queda integrado en la regla común; se conserva su ID estable.
- scripts/qa/sticky-heading-offset.cjs y job Chromium añadido para M3/M4/M7/M8/M9/M11 en 390/768 px. Resultado pendiente.


## 2026-12-08 — MAN-CORR-C09: clasificación acotada de avisos externos
- Primer QA recorrió 284 encabezados y midió gaps ≥31 px; falló por dos avisos compute-pressure de reproductores YouTube en M7.
- El test registra esos avisos como externos solo si existe iframe YouTube; no se suprimen otros errores. Repetición pendiente.


## 2026-12-08 — MAN-CORR-C10: trazabilidad gráfica ST-907
- M11: alt y pie del diagrama identifican pin 87a como cable azul, conforme a GPS Tracker ST.pdf p.1.
- Eliminado el literal `\n` entre el párrafo introductorio y la figura.
- No se cambió la advertencia de uso del pin 87a; la fuente revisada no confirma que deba permanecer sin uso. Validación técnica pendiente.


## 2026-12-08 — MAN-CORR-C09: protección de títulos h1
- Se amplió scroll-margin-top a h1 de encabezado y main, además de h2/h3/h4.
- La prueba sticky ahora recorre M1–M12 en 390/768 px y mide todos los encabezados.
- QA visual M11 ahora trata la superposición del h1 como fallo y se dispara también por cambios en CSS. Resultado pendiente.


## 2026-12-08 — cierre MAN-CORR-C09 y C10 descriptivo
- C09: offset sticky común para h1–h4; QA M1–M12 PASS en 24 páginas y 448 encabezados, gap mínimo 31 px.
- M11 render PASS en 360/390/768/1366, focus.overlap=false; tres imágenes cargadas y cero errores.
- C10: alt/caption del pin 87a y literal `\n` corregidos; estado de uso del pin 87a queda pendiente de validación técnica (BLK-006).


## 2026-12-08 — MAN-CORR-C11: estructura y figuras M12
- Reordenados encabezados 01–06 y tabla de parámetros bajo sección 03.
- Tabla LED reconstruida con patrones de color por grupo; numeración duplicada de pasos 1–3 retirada.
- Pares de imágenes de pasos 1 y 3 en grid responsive; figura celular agrupada con una sola captura sin ampliación y texto OCR retirado.
- Encabezado 4.7 colocado después de 4.6. QA Chromium pendiente.


## 2026-12-08 — MAN-CORR-C11: ajuste de selector QA
- La primera ejecución validó estructura, orden, responsive, figuras, imágenes y overflow en los tres viewports.
- Se corrigió el selector de test para leer los grupos LED desde el contenedor accesible; repetición pendiente.


## 2026-12-08 — MAN-CORR-C11: legibilidad de tabla LED
- La revisión de la captura móvil detectó compresión de columnas; se fijó min-width 760 px dentro del contenedor horizontal desplazable.
- QA ahora verifica scroll interno a 390/768 y ancho mínimo; repetición pendiente.


## 2026-12-08 — MAN-CORR-C11: accesibilidad M12
- Secciones principales 01–06 elevadas a h2; caption del teléfono en color claro sobre fondo oscuro.
- Patrones LED decorativos pasan a aria-hidden; se elimina aria-label no soportado en span genérico.
- Verde LED ajustado para contraste; repetición axe/Chromium pendiente.


## 2026-12-08 — MAN-CORR-C11: verificación explícita del scroll LED
- Se incorpora al reporte el ancho real de tabla/wrapper y una aserción de scroll interno en 390/768 px; QA repetido pendiente.

## 2026-12-08 — reestructuración documental de gestión
- Se creó `Registro_maestro_tareas_planes.md` como registro operativo unificado y se convirtió `Tareas_activas.md` en índice único.
- Se desmarcaron las casillas completadas de `Pruebas_Beta_Manual.md`; los resultados históricos quedan como evidencia pendiente de revalidación.
- Se contrastó HEAD `1bc634a44fe08e6534dcec28cd1efcc4741e617c` con checkpoint C12 previo y se registró el avance M3 sin QA confirmado.
- Los documentos históricos se conservan para trazabilidad. La migración exhaustiva de todos los planes y tareas heredados queda expresamente pendiente.
- Solo documentación; sin cambios a código ni a `main`.

## 2026-12-08 — registro de QA posterior a C12
- C12 M3: run 47987599617/job 147211756054 FAIL, tres incidencias en 390/768/1366; artifact 16135162528 pendiente de inspección detallada.
- QA visual global del mismo run FAIL. M2 focalizado, navegación/teclado, M12, sticky y axe-core SUCCESS; HTML5/CSS SUCCESS; render M11 SUCCESS.
- No se modificó código; el siguiente paso es revisar el artifact y registrar las aserciones fallidas.


## 2026-12-08 — aclaración de prioridad de ejecución
- Se concreta la secuencia operativa del plan: primero migración completa de contenido; después verificación de imágenes módulo por módulo.
- Los QR se resuelven durante la revisión del módulo donde aparecen; los QR de YouTube deben convertirse en reproductores integrados y reproducibles en contexto.
- La auditoría visual global comparativa permanece como última fase.
- Checkpoint actualizado en el mismo commit.


## 2026-12-08 — MAN-M3-RECEPTION-CONTENT-001: completar migración textual de inspección interior
- M3 §3.1.7 ahora expresa los ocho grupos de componentes interiores requeridos por las fuentes: tablero, paneles, empaques de puertas, asientos/alfombrado, consola, techo, palanca y parabrisas.
- Se añadió el registro de pertenencias, daños preexistentes y evidencia inicial con autorización del cliente y cuidado de datos personales.
- Cambio limitado a texto; imágenes y referencias permanecen intactas. Evidencia: `Auditoria_MAN-M3-RECEPTION-CONTENT-001.md`.
- Checkpoint único actualizado en el mismo commit.


## 2026-12-08 — ajuste de MAN-M3-RECEPTION-CONTENT-001 para evitar duplicación
- El cotejo confirmó que M3 §3.1.5 ya contiene los ocho grupos de inspección interior, pertenencias y evidencia fotográfica.
- §3.1.7 se ajustó para remitir a §3.1.5 y conservar únicamente el complemento de herramientas y llanta de repuesto de Parte III.
- Las imágenes y referencias gráficas permanecen intactas. Auditoría: `Auditoria_MAN-M3-RECEPTION-CONTENT-001.md`.
- Checkpoint único actualizado en el mismo commit.


## 2026-12-08 — MAN-IMG-M1-001: revisión de imágenes M1
- M1 contiene dos iconos de aviso; se verificaron identidad, color, uso semántico y referencias.
- Se detectó deformación leve por regla cuadrada 34×34 px; se añadió `.warning-icon--m1` con altura automática para preservar proporción 1798×1963.
- Páginas 5–8 del HTML fuente son marcadores repetidos y no permiten cotejo visual de figuras; M1 no contiene figuras técnicas de contenido.
- Auditoría: `Auditoria_imagenes_M1_MAN-IMG-M1-001.md`. Checkpoint actualizado.


## 2026-12-08 — MAN-IMG-M2-001: revisión de imágenes M2
- Se cotejaron visualmente las páginas fuente 9–13 con los recursos de modelos y conectores de M2.
- Se inspeccionaron los recursos de botón de pánico, antena, micrófono, parlante, buzzer y sensores; las rutas existen y los textos alternativos describen los contenidos.
- Las dos apariciones de `m1_modelos_de_gps_y_sus_funciones_1.png` son recortes front/rear intencionales del mismo compuesto; no se eliminaron.
- QA Chromium focalizado de M2: PASS. Ubicaciones de micrófono quedan sujetas a validación OEM por airbags y privacidad de audio.
- Auditoría: `Auditoria_imagenes_M2_MAN-IMG-M2-001.md`. Checkpoint actualizado.


## 2026-12-08 — corrección de QA M3 para iconos decorativos
- El test de secuencia de baterías marcaba tres iconos de advertencia con `alt=""` como texto alternativo ausente.
- Se ajustó la validación: `alt=""` es válido únicamente para los elementos `.warning-icon`; el resto de imágenes informativas sigue requiriendo texto alternativo no vacío.
- El reporte previo mostraba orden serie/paralelo, captions, columnas responsive y carga de imágenes correctos; el fallo era un falso positivo de accesibilidad.
- Checkpoint actualizado en el mismo commit.


## 2026-12-08 — MAN-IMG-M3-001: revisión de imágenes M3
- 38 elementos img / 37 rutas únicas; todas las referencias existen.
- Se cotejaron páginas 20–36 del PDF y presentaciones de recepción/inspección. Identificación, área, inspección, encendido, testigos, batería, tensión y relés tienen correspondencia temática.
- QA de baterías M3 PASS a 390/768/1366 px; el test fue corregido para reconocer iconos decorativos con `alt=""`.
- Hallazgos abiertos: infografía de recepción web de cuatro pasos vs dos fotos de fuente; falta la muestra de orden completada (se conserva el formato en blanco).
- No hay QR en M3. Auditoría: `Auditoria_imagenes_M3_MAN-IMG-M3-001.md`.


## 2026-12-08 — MAN-IMG-M4-001: revisión de imágenes M4
- 24 elementos img / 21 rutas únicas; todas las rutas existen.
- Se cotejaron puntos de conexión, recorrido del arnés, calibres 16/22, kill switch, relé de motocicleta, empalmes, encintado y terminales con las páginas fuente 40–52.
- Coaxial/fibra óptica se encuentra en M5; diagramas de relé cortacorriente se encuentran en M7, de acuerdo con la distribución temática.
- No hay QR en M4. Auditoría: `Auditoria_imagenes_M4_MAN-IMG-M4-001.md`.


## 2026-12-08 — MAN-IMG-M5-001 / reubicación de imágenes de desmontaje
- Se verificó M5: herramientas, materiales, prevención y figura coaxial/fibra óptica de página 36.
- Se detectaron cuatro imágenes de desmontaje (páginas 38–39) bajo «Otros materiales utilizados» en M5.
- Se reubicaron a M6, junto a los pasos de desmontaje: detalle de moldura, retiro de cubierta, panel de fusibles/conectores y secuencia de tablero.
- M5 queda con 29 img / 26 rutas únicas; M6 con seis img. Auditorías M5 y M6 registradas; checkpoint actualizado.


## 2026-12-08 — QA responsive y cotejo de imágenes M5/M6
- M5: 29 imágenes cargadas, sin imágenes rotas, alt ausentes ni overflow en ocho anchos; prueba del multímetro/leyenda PASS.
- M6: seis imágenes cargadas, sin roturas, alt ausentes ni overflow en ocho anchos; secuencia cotejada con páginas visuales 38–39.
- Hallazgo dimensional abierto: cinco iconos M5 y uno M6 están en 34×34 px pese a la proporción original 1798×1963; no se corrigieron durante la auditoría.
- Evidencia: artefacto 16167643432 del run 48062029944. Auditorías M5/M6 ampliadas y checkpoint actualizado.


## 2026-12-08 — inicio de auditoría de imágenes M7
- Inventario estático: 52 elementos img; 0 rutas inexistentes; identificados Lock/Unlock y recursos de indicadores.
- Fuentes visuales: cuatro QR en páginas 65 (dos), 66 (uno) y 72 (uno). M7 contiene seis iframes con cuatro IDs únicos; dos IDs repetidos en contextos distintos. Decodificación individual pendiente.
- Auditoría en curso; sin cambios de código. Evidencia: `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`.


## 2026-12-08 — rectificación del inventario QR de M7
- Se corrigió el conteo preliminar: son cinco apariciones QR en cinco contextos, con cuatro IDs únicos; el sexto iframe es el reproductor Sleep Mode preexistente.
- La auditoría histórica MAN-M7-QR-VIDEO-EMBED-001 documenta el cotejo de destinos y la conservación de duplicados contextuales. Reproducción real en Beta pendiente.
- El test que espera cuatro iframes exactos no refleja el estado aceptado de seis reproductores; no se modifica código durante la auditoría.


## 2026-12-08 — suplemento de auditoría M7
- QA Chromium: 52 imágenes cargadas, sin roturas/alt ausentes/overflow global en ocho anchos; páginas fuente 63–74 inspeccionadas.
- Dos grupos mixtos de §7.1 requieren revisión móvil: 2692/2934 px de scrollWidth en 390 px y diferencia vertical de 11 px entre filas (BLK-008).
- Icono rojo 34×34 distorsionado respecto de la proporción original 1798×1963 (ampliación BLK-007).
- QR: cinco contextos convertidos más Sleep Mode preexistente; seis iframes, cuatro IDs. Playback Beta pendiente.


## 2026-12-08 — hallazgos M7 EPC y expectativa QA de videos
- M7: la fuente p.66 muestra EPC junto al testigo de motor; la web solo incluye el texto EPC y la imagen del testigo motor. Posible omisión gráfica registrada como BLK-009.
- El test de videos espera cuatro iframes, pero M7 conserva seis contextos válidos (cinco QR + Sleep Mode) y cuatro IDs únicos. Registrar corrección de la expectativa del test (BLK-010); no eliminar reproductores.


## 2026-12-08 — continuidad de auditoría visual M7
- Se registró evidencia de render directo de las páginas fuente PDF 63–74 y sus SHA en `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`.
- Se confirmó la brecha gráfica EPC en M7: el recurso `EPC_CHECK.png` existe, pero no está referenciado en `modulo7.html`; se mantiene M7-IMG-003.
- Se agregó M7-IMG-005 por posible omisión del triángulo amarillo de p.70; requiere cotejo Word y captura web antes de cualquier corrección.
- Se verificaron a nivel de archivo la fotografía de cable mecánico y el diagrama de relé de p.70. No se certificó presentación renderizada del sitio.
- Sin cambios productivos. Checkpoint incluido en este commit.


## 2026-12-08 — ampliación del cotejo de imágenes M7
- Se registraron correspondencias de contenido entre fuentes PDF p.63–65, p.67 y p.70–74 y los recursos web asociados, con SHA de cada recurso en la auditoría M7.
- Se añadieron tres candidatos de omisión sujetos a verificación DOCX: figuras de fusilera Volvo p.63 (M7-IMG-006), fusilera con relés p.68 (M7-IMG-007) y bobina de alta Italika Z125 p.74 (M7-IMG-008).
- Se conserva la distinción de modelos: la figura Italika DM150 de M7 no sustituye la figura Z125 de la fuente.
- Sin cambios HTML/CSS/JS ni recursos. Checkpoint incluido en este commit.


## 2026-12-08 — Continuidad M7 y verificación de HEAD

- Archivo: `documentos/gestion/checkpoint.md`.
- Referencia: HEAD previo `30f02df1b90f7fd6e43e475f5193aeefb084797b`, rama `redesign/manual-ux-2026-11-30`.
- Se actualiza la referencia de continuidad y se registra el alcance de la revisión documental y las comprobaciones pendientes de M7. No se modificó contenido productivo.


## 2026-12-08 — BLK-011, evidencia visual pendiente de M7

- Archivos: `documentos/gestion/Registro_bloqueos_y_metodos_resolucion.md`, `documentos/gestion/checkpoint.md`.
- Se registran los intentos fallidos de descarga del DOCX por DNS, la indisponibilidad de captura de navegador en esta sesión y la decisión de no descargar el artefacto QA de 387 MB. No se realizaron cambios productivos ni se declaró paridad visual.


## 2026-12-08 — rectificación de fuente prioritaria para auditoría M7
- Se identificó `documentos/fuentes/manual/manual.html`, HTML del mismo manual PDF, con páginas 63–74 para M7 y sus imágenes de página.
- Se ajustó el método: cotejar primero el HTML fuente con `modulos/modulo7.html`; no exigir render PDF/Word si la referencia HTML ya contiene la información.
- Se aclaró que la estructura del Manual web es independiente y no debe copiar la maquetación del HTML fuente.
- BLK-011 se marcó superado como bloqueo de acceso a la fuente; M7 permanece abierto por cotejo detallado. Sin cambios productivos.


## 2026-12-08 — cotejo HTML fuente confirma brechas gráficas M7
- M7-IMG-006: dos figuras de fusilera Volvo presentes en HTML fuente p.63 y ausentes del inventario gráfico de M7.
- M7-IMG-007: fotografía de fusilera con varios relés presente en HTML fuente p.68 y no representada en M7.
- M7-IMG-008: figura compuesta de bobina de alta Italika Z125 presente en HTML fuente p.74 y no representada en M7; la imagen DM150/ahogador no es equivalente.
- Los tres hallazgos pasan de candidatos pendientes de DOCX a brechas fuente confirmadas mediante el HTML. Sin cambios productivos.


## 2026-12-08 — ampliación de auditoría semántica M7 (solo documentación)

- **Archivo:** `documentos/gestion/Auditoria_imagenes_M7_MAN-IMG-M7-001.md`.
- **Cambio:** se precisó el contexto de destino para M7-IMG-006 y M7-IMG-007; M7-IMG-008 se amplió como brecha de contenido e imagen al confirmarse que falta la subsección independiente de corte a la alimentación de la bobina de alta de p.74. Se añadió verificación estática de iconos locks/unlocks, testigo de motor y ausencia del recurso EPC independiente.
- **Archivo:** `documentos/gestion/checkpoint.md`.
- **Cambio:** se registró el avance y el siguiente paso de cotejo integral M7.
- **Alcance:** únicamente registros de gestión. Sin cambios en `modulos/modulo7.html`, CSS, JS ni recursos productivos.


## 2026-12-08 — matriz visual de cobertura M7 y hallazgo Ford Territory
- Auditoría: inspeccionadas visualmente las páginas fuente 63–74 y contrastadas con las referencias del módulo 7; se añadió matriz de cobertura en `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`.
- Se confirman las brechas M7-IMG-006/007/008 y se registra M7-IMG-009: la composición Ford Territory con RY02, F29 y esquema de fusilera es una sola imagen PNG; el módulo la divide en dos WEBP y la distribuye como figuras separadas.
- Se identifica la ubicación funcional correcta de la composición: dentro del ejemplo Ford Territory 2025, junto al texto que explica conjuntamente RY02 y F29, antes de la fotografía física de la fusilera.
- Run Chromium 48062029944: responsive FAIL (149 ejecuciones, 99 incidencias globales). Evidencia anterior de M7: 52 imágenes cargadas y sin roturas/alt ausentes/overflow global en ocho anchos; persisten galerías extensas/desalineadas y deformación del triángulo rojo.
- No se descargó el artefacto visual de 387 MB. La inspección de capturas renderizadas del DOM web escritorio/móvil sigue pendiente; no se declara M7 cerrado. Sin cambios en HTML/CSS/JS ni recursos productivos.
- HEAD de partida: 36e636722c033d6b1a69974cbc31d5960e829e58; commit documental únicamente; rama protegida `main` sin cambios.


## 2026-12-08 — recuperación de figuras fuente y contenido M7
- Se recuperaron y añadieron las figuras Volvo, la fotografía de fusilera con relés y la composición Italika Z125 desde las fuentes Word/PDF.
- Se incorporó el ejemplo Volvo al bloque de identificación de fusibles/relés, la fotografía de fusilera al apartado «Relé frente a fusible» y la subsección independiente de corte a la bobina de alta Z125, separada del método de ahogador (Shock).
- Se mantuvieron los recursos originales sin sustituirlos por imágenes de otros modelos; la inspección renderizada posterior sigue siendo obligatoria.








## 2026-12-08 — MAN-UX-CONT-089: completar criterios de vehículos especiales en M9
- Fuente: `documentos/fuentes/manual/manual.html`, sección 6.5.6, páginas 75–76.
- `modulos/modulo9.html`: se incorporaron los límites de bloqueo para sistemas de accesorios superiores a 36 V, la evaluación separada de ubicación GPS con circuito compatible 12–36 V, las cautelas para arquitecturas de alta gama y encendido avanzado.
- Se exige validar ficha del GPS y procedimiento OEM; el rango de tensión no implica compatibilidad automática. Sin pinouts ni conexiones universales.
- Auditoría y plan: `Auditoria_MAN-UX-CONT-089_M9.md` y `Plan_MAN-UX-CONT-089_M9.md`.
- Revisión estática realizada; QA visual/responsive no ejecutado y permanece para la fase posterior. Checkpoint incluido en el commit.


## 2026-12-08 — MAN-UX-CONT-089: completar causas de falla de instalación en M8
- Fuente: `documentos/fuentes/manual/manual.html`, páginas 112–113.
- `modulos/modulo8.html`: se incorporaron los casos de terminales de relé defectuosas y circuito expuesto/corto a tierra por aislamiento dañado o contacto con chasis.
- La redacción conserva inspección inicial, suspensión y escalamiento; no añade procedimientos invasivos ni conexiones genéricas.
- Auditoría y plan: `Auditoria_MAN-UX-CONT-089_M8.md` y `Plan_MAN-UX-CONT-089_M8.md`.
- Revisión estática; QA visual/responsive queda para la fase posterior. Checkpoint incluido en el commit.


## 2026-12-08 — MAN-UX-CONT-089: completar localización y reactivación en M6
- Fuente: `documentos/fuentes/manual/manual.html`, páginas 104 y 108.
- `modulos/modulo6.html`: se añadió el método de localización mediante botón de pánico instalado y se precisó la reactivación de un mes o más, preferencia REC y excepción autorizada de sustitución.
- La figura de localización no se sustituyó por una imagen aproximada; la correspondencia de los medios Parte VI sigue pendiente.
- Auditoría y plan: `Auditoria_MAN-UX-CONT-089_M6.md` y `Plan_MAN-UX-CONT-089_M6.md`.
- Revisión estática; sin navegador ni QA visual. Checkpoint incluido en el commit.


## 2026-12-08 — QA-VIS-016-M4/M5: precisión de empalmes y herramientas
- M4: la recomendación Western Union dejó de presentarse como «Norma Técnica» universal; se añadió criterio de selección según aplicación y procedimiento aprobado.
- M5: se retiraron medidas de cubos y asociación Ford Escape 2008–2012 sin respaldo localizado; se conserva la selección por fijación real.
- Auditoría y plan: `Auditoria_QA-VIS-016_M4-M5.md`, `Plan_QA-VIS-016_M4-M5.md`.
- Revisión estática; sin cambios de comportamiento ni QA visual. Checkpoint incluido en el commit.


## 2026-12-08 — Consolidación acumulativa M1–M3
- M1: reestructuración de presaberes GPS/GNSS, distinción GPS de navegación frente a GPS Tracker, comunicación celular/LBS y sistemas de encendido; ampliación del glosario con Unidad PRO/ST-907, JC371, custodia, unidades recuperadas/obsoletas y servicios Roadlink/Transtack/Roadlink Pro.
- M1: Fundamentos de Electrónica Vehicular comienza por arquitectura y recorrido de energía, batería/carga, masa/chasis, distribución, fusibles, relés y señales; se evita repetir conceptos básicos.
- M2: clasificación separada de localización, telemetría/sensores, control/seguridad y audio; botón SOS, inmovilizador/paro y apertura remota con conceptos propios. Icono GND junto a Pin 6; galerías en columna; retirada de frase del buzzer indicada por el responsable.
- M3: formularios y registro OT en acordeones independientes, mapa conceptual, nota de seguridad manual reubicada y acordeones individuales para secciones principales; navegación preserva contexto lateral y abre paneles antecesores.
- Revisión estática. Las pruebas de navegador/responsive y aceptación Beta quedan separadas y pendientes.


## 2026-12-08 — CAN Bus en Presaberes y orden de figuras del botón de pánico
- M1: se incorporó una explicación conceptual de CAN Bus y BCM en Presaberes, sin publicar pinouts, valores o instrucciones de conexión no respaldadas. Se añadió el término al glosario.
- M2: se retiró el acordeón CAN/LIN de la sección de periféricos y se conservaron las cuatro figuras de botón de pánico en orden fuente con captions individuales y disposición vertical.
- Revisión estática; QA visual y responsive se reservan para la etapa final.


## 2026-12-08 — Corrección de sintaxis de navigation.js
- CI detectó secuencias de salto de línea literales en la restauración del panel lateral. Se corrigió la sintaxis antes de repetir pruebas.
- Se registran como incidencias independientes el salto de jerarquía de encabezados en M6 y el archivo de tareas M11 ausente que bloquea el integrador ST-907.


## 2026-12-08 — MAN-SRC-090: preparar extracción trazable de fuentes
- Se añadió una nota documental no funcional a `scripts/extraer_texto_fuentes.py` para disparar el workflow de extracción en modo `[parity-only]`.
- Objetivo: extraer texto/tablas/medios de Partes I–VII para cotejar el checklist 8.8 y los recursos pendientes de M6.
- Sin cambios en HTML productivo ni en fuentes originales; checkpoint incluido.


## 2026-12-08 — Corrección de CI y jerarquía semántica M6
- Se corrigió el destino obsoleto Tareas_activas_36.md del integrador ST-907: cuando falta el archivo histórico, la anotación se incorpora al registro maestro consolidado. El workflow ahora incluye ese registro en el commit automático.
- M6: el encabezado de reinstalación pasa a h2 para corregir el salto de jerarquía h1→h3 detectado por Nu HTML Checker.
- La ejecución previa también detectó y motivó la corrección de sintaxis en navigation.js.


## 2026-12-08 — Complemento de Fundamentos de Electrónica Vehicular M1
- Se eliminó la duplicación de la explicación de arquitectura/recorrido eléctrico.
- Se añadieron formatos físicos de fusibles sin asignar amperajes, colores o funciones de circuito universales.
- Se amplió la explicación de la tensión variable en sistemas de carga inteligente sin fijar valores de referencia no respaldados.
- Se mantiene pendiente CONS-022 sobre Add-a-Fuse.


## 2026-12-08 — Ajuste de compatibilidad ESLint en navegación
- Se calificó el almacenamiento de sesión mediante window.sessionStorage para respetar el entorno global declarado por ESLint. La persistencia de contexto permanece protegida por try/catch.


## 2026-12-08 — Reorganización de identificación de voltaje y baterías M3
- Se reestructuró el bloque de voltaje de operación en encabezados y listas semánticas, separando inspección de baterías, conexión serie/paralelo, verificación en cabina y selección del relé.
- Los diagramas de serie/paralelo se apilan verticalmente en todos los anchos, conservando el orden fuente y la figura fotográfica posterior.
- Se mantienen las advertencias de seguridad de batería, SRS y no conducir el vehículo para apagar testigos.
- Revisión estática; QA responsive pendiente de la etapa de implementación y verificación correspondiente.


## 2026-12-08 — Ajuste de agrupación de acordeones M3
- main.js ahora agrupa junto a cada acordeón M3 las imágenes y avisos hermanos asociados, deteniéndose ante el siguiente encabezado principal.
- Se mantiene el acceso por anclas y los acordeones de formularios/OT.
- Validación funcional en Chromium pendiente.


## 2026-12-08 — MAN-SRC-097: incorporar checklist 8.8 en M4
- Fuente Word Parte VII §8.8 verificada: cinco bloques, 27 puntos (6/6/5/5/5).
- Se incorporó el checklist único después de las fotos de certificación en M4 §4.4; no se duplicó en M3/M6/M8.
- Ajustes editoriales: ubicación GPS conforme a procedimiento aprobado; relés instalados/protegidos/asegurados, sin recomendar ocultamiento universal.
- Matriz UX035 y registro maestro actualizados; auditoría/plan registrados.
- Revisión estática y conteo PASS; sin QA visual en esta fase. Checkpoint incluido en el commit.


## 2026-12-08 — Índice lateral M3
- Se corrigió la composición del índice M3 para listar una sola vez, en orden de documento, los temas de recepción, formularios, OT y secciones con acordeones dinámicos.
- Los enlaces de subtema conservan IDs y expanden paneles antecesores.


## 2026-12-08 — IDs de navegación de acordeones
- navigation.js asigna en el documento visible los IDs secuenciales que el índice genera al analizar cada módulo, evitando enlaces hash sin destino.
- Los subtemas M3 continúan apuntando a encabezados/paneles con IDs estables.


## 2026-12-08 — Separación vertical de fotografías de baterías M3
- La composición de dos fotografías (serie/paralelo) se dividió visualmente en dos figuras mediante recorte CSS de la imagen original, presentadas una encima de la otra y con alt/caption específicos.
- Los diagramas de conexión se mantienen en una columna.
- Pendiente comprobar que los recortes incluyan completamente cada batería y su etiqueta en los viewports responsive.


## 2026-12-08 — Destinos reales de enlaces del índice M3
- Los enlaces a acordeones anidados utilizan el ID del panel real, evitando hashes que solo existían en la copia DOMParser usada para construir el índice.


## 2026-12-08 — MAN-SRC-097: completar criterios eléctricos generales M4/M5
- M4: punto de tierra aprobado, superficie limpia/conductora, firmeza y sin tensión mecánica; aislamiento individual de empalmes y prevención de contacto accidental.
- M5: criterios de suspensión ante falta de diagrama, circuito desconocido, método no autorizado o riesgo de intervenir redes/sistemas críticos/alta tensión.
- Auditoría y plan: `Auditoria_MAN-SRC-097_M4-M5-CIRCUITOS.md`, `Plan_MAN-SRC-097_M4-M5-CIRCUITOS.md`.
- Revisión estática; sin QA visual. Checkpoint incluido en el commit.


## 2026-12-08 — MAN-SRC-097: corregir contenido de antena GPS en M2
- Se distinguió recepción GNSS de comunicación móvil y se retiró la asociación de red 2G con necesidad de antena GPS externa.
- Se condicionó compatibilidad/obligatoriedad y conector a ficha OEM exacta; se mantienen criterios generales de recepción y cuidado del cable.
- Auditoría y plan: `Auditoria_MAN-SRC-097_M2-ANTENA.md`, `Plan_MAN-SRC-097_M2-ANTENA.md`.
- Matriz y registro maestro actualizados; sin QA visual. Checkpoint incluido.


## 2026-12-08 — MAN-SRC-097: documentar discrepancia de montaje JC371
- La fuente OEM JC371 presenta dos ubicaciones distintas para la unidad; M12 ahora exige confirmación de Jimi IoT para la variante exacta antes de fijar base y cerrar cableado.
- No se eligió una ubicación universal; se mantiene la protección del campo de visión.
- Auditoría/plan: `Auditoria_MAN-SRC-097_M12-UBICACION-JC371.md`, `Plan_MAN-SRC-097_M12-UBICACION-JC371.md`.
- Matriz y registro maestro actualizados; revisión estática, sin QA visual. Checkpoint incluido.


## 2026-12-08 — MAN-NAV-001: restaurar índice lateral de M3
- Archivo: `assets/js/main.js`, línea 3.
- Se corrigió el escape de la expresión regular que identifica `modulo3.html`; ahora reconoce la ruta real del módulo y permite ejecutar la creación de acordeones para sus subsecciones.
- No se modificaron `assets/js/navigation.js`, CSS, HTML ni rutas de módulos.
- Respaldo comparativo: blob anterior `4be023a978254f4b0e8b0b6b6dd73dcd76efd3ae`; el diff contiene únicamente la sustitución de la expresión regular.
- Verificación estática de ruta: patrón corregido coincide con `/modulos/modulo3.html`; patrón defectuoso no coincide. No se ejecutó navegador/Chromium, prueba responsive ni Beta.
- Auditoría/plan: `Auditoria_MAN-NAV-001_INDICE-LATERAL.md`.


## 2026-12-08 — MAN-M2-PERIF-QA-001: corregir conteo del test focalizado
- El test de periféricos M2 ahora espera 7 galerías y 18 figuras, correspondientes al inventario real del HTML vigente.
- Se conserva la verificación de carga de todas las imágenes, alt, acordeones, overflow, caption del sensor de temperatura, offset sticky y errores JS/consola.
- Cambio limitado a `scripts/qa/m2-peripherals.cjs`; no se modificó contenido productivo.
- Auditoría/plan: `Auditoria_MAN-M2-PERIF-QA-001.md`, `Plan_MAN-M2-PERIF-QA-001.md`.
- Respaldo del script: `ea16adabbc96cff6ee73634cfe300a743d175944`.
- Resultado Chromium pendiente.


## 2026-12-08 — MAN-M3-BATTERY-QA-001: alinear test con diseño vigente
- El test ahora verifica una sola columna para los diagramas de baterías en móvil, tablet y escritorio, tal como define el CSS.
- Se validan por separado los pies de las fotografías de instalación en serie y en paralelo; ya no se exige que un solo pie describa ambas.
- No se modificó HTML, CSS ni recursos productivos.
- Auditoría/plan: `Auditoria_MAN-M3-BATTERY-QA-001.md`, `Plan_MAN-M3-BATTERY-QA-001.md`.
- Respaldo: `eff3e26ffe881c61b52bbe429991046a8e0cf8c4`. Resultado Chromium pendiente.


## 2026-12-08 — MAN-NAV-QA-001: abrir acordeón interno en prueba M3
- El test de navegación abre ahora el acordeón hijo `m3-formularios-recepcion` después del padre, que es donde realmente se encuentra el enlace de ampliación.
- Se mantienen las validaciones de seguridad y accesibilidad del enlace. No se modificó el HTML ni el diseño del módulo.
- Auditoría/plan: `Auditoria_MAN-NAV-QA-001.md`, `Plan_MAN-NAV-QA-001.md`.
- Respaldo del script: `9930f89e44ee33858ed3e18c26a2c9c09e0d8569`. Chromium pendiente.


## 2026-12-08 — MAN-M2-PERIF-QA-001: alinear conteo de acordeones
- La jerarquía actual de M2 contiene tres acordeones principales (2.1, 2.2 y 2.3); el test ahora exige 3/3 expandidos.
- La ejecución anterior confirmó 18 imágenes cargadas con alt, 7 galerías, cero overflow, caption/offset correctos y cero errores JS/consola en ocho viewports; el único fallo fue la expectativa antigua de cuatro acordeones.
- No se modificó el HTML ni el diseño productivo.


## 2026-12-08 — MAN-M3-BATTERY-QA-001: corregir referencia del test
- Se reemplazó la referencia obsoleta `photos` por `seriesPhoto` en la comprobación de orden diagrama paralelo→fotografías. El fallo previo era un ReferenceError dentro del test, no del manual.
- Se mantienen la columna única y los captions independientes. Sin cambios productivos.


## 2026-12-08 — MAN-M2-PRIVACY-001: ajustar alcance de confidencialidad del micrófono
- Se alineó la frase de privacidad de M2 §2.3.3 con la fuente HTML p.87: la reserva aplica a terceros/personas ajenas al servicio y a información sobre la instalación del micrófono.
- Se conserva comunicación únicamente con el titular del contrato, de forma privada y sin terceros. No se añadieron restricciones ni referencias normativas nuevas.
- Auditoría/plan: `Auditoria_Plan_MAN-M2-PRIVACY-001.md`. QA M2 posterior pendiente.


## 2026-12-08 — MAN-NAV-002: recuperar subtemas anidados de M3
- El constructor del índice ahora incorpora todos los encabezados `h2[id^='m3-']` dentro del panel raíz M3, incluidos los que se encuentran dentro de paneles secundarios.
- Se mantiene el orden documental y los enlaces a acordeones; sin cambios de HTML/CSS.
- Auditoría/plan: `Auditoria_Plan_MAN-NAV-002.md`. QA Chromium pendiente.


## 2026-12-08 — MAN-NAV-003

- Conectada la persistencia del contexto temático del panel lateral: enlace activo, href/hash, módulo y posición del drawer.
- La reapertura restaura la ubicación temática visible y el foco; la selección desde TOC y búsqueda guarda el destino antes de navegar.
- QA de navegación ampliado para persistencia, reapertura y recarga. Resultado pendiente de CI.


## 2026-12-08 — MAN-M4-UX-CHECKLIST-001

- Eliminada la duplicación de cinco puntos de limpieza al remitir al checklist post-instalación único.
- Corregido el lenguaje de ubicación para no exigir ocultamiento universal de unidad GPS y relés.
- Pendiente QA Chromium; la recomendación de soldadura específica de micrófono sigue sujeta a cotejo de fuente.


## 2026-12-08 — MAN-IMG-M5/M6-QA-002

- Corregida la deformación de seis triángulos de advertencia: cinco en M5 y uno en M6, con clase específica y altura automática.
- Pendiente ejecutar QA responsive de los módulos afectados.


## 2026-12-08 — MAN-M3-IMG-016-017

- Integrada en M3 la infografía del protocolo de inspección visual interior que estaba disponible en assets pero no se mostraba en el módulo.
- Se conserva la infografía de aseguramiento del área ya integrada; ambas quedan en su contexto y con alt descriptivo.
- QA Chromium pendiente.


## 2026-12-08 — MAN-NAV-003, refinamiento

- Se mantiene el buscador como primer foco del drawer; el enlace contextual se restaura destacado y visible, sin exigir que el usuario vuelva a buscarlo.


## 2026-12-08 — MAN-M3-RECEPTION-SEQ-002

- Reordenada la recepción M3 conforme a páginas fuente 23–28: aproximación, identidad, área, inspección visual y encendido.
- Añadida confirmación de marca/modelo/color/año/placa/VIN y manejo de discrepancias antes de intervenir.
- Reubicadas las infografías de identidad e inspección visual; Smart Key condicionado a OEM.
- Sub-TOC M3 actualizado a 15 enlaces. QA Chromium pendiente.


## 2026-12-08 — MAN-M4-SOLDER-SCOPE-001

- Delimitado el alcance de la advertencia de soldadura en M4: no es prohibición absoluta y reconoce el procedimiento específico de micrófono de M2 §2.3.3, con soldadura recomendada, aislamiento individual y alternativa condicionada de cola de rata.
- Sin extrapolar el método a otros circuitos. QA pendiente.


## 2026-12-08 — MAN-NAV-003, restauración explícita

- Corregido el caso en que el enlace recordado no recibía `aria-current` al reabrir después de una recarga. El panel ahora reactiva el tema guardado antes de restaurar su visibilidad.
- El buscador mantiene el foco inicial.


## 2026-12-08 — MAN-M3-RECEPTION-SEQ-002, precisión editorial

- Renombrada la sección de herramientas/llanta como revisión complementaria y corregida la referencia cruzada a §3.1.6.


## 2026-12-08 — MAN-M3-RECEPTION-SEQ-002, accesibilidad

- Ampliado el alt de la infografía interior para describir los ocho componentes y el registro de pertenencias/evidencia.


## 2026-12-08 — MAN-NAV-003, prioridad de hash

- La restauración del panel prioriza el hash actual de la página antes del href/hash guardado, para respetar historial y recargas.
- QA pendiente.


## 2026-12-08 — MAN-NAV-003, aislamiento entre módulos

- Evitada la restauración de un tema anterior cuando el usuario entra a un módulo distinto sin hash. El contexto guardado se aplica solo dentro del mismo módulo.
- QA pendiente.


## 2026-12-08 — QA MAN-M3/M4

- Añadidas aserciones de contenido y orden de recepción M3, así como integridad del checklist y alcance de soldadura M4.
- Ejecutar Chromium en los viewports de la batería responsive.


## 2026-12-08 — QA MAN-M3, ajuste de aserción

- Simplificada la validación de remisión OEM para Smart Key; se evita una regex innecesaria.


## 2026-12-08 — MAN-M3-VISUAL-001 / auditoría visual

- Registrada auditoría visual de M3 frente a las páginas fuente 23–35; se documentaron correspondencias y diferencias de figuras, secuencia, numeración y distribución entre módulos.
- Identificados siete recursos de encendido existentes que no estaban referenciados en el HTML productivo.
- No se modificó contenido productivo durante la fase de auditoría.
- Plan y tareas derivados registrados; correcciones autorizadas para la fase siguiente.


## 2026-12-08 — MAN-M3-VISUAL-001 / implementación

- `modulos/modulo3.html`: mapa conceptual convertido en flujo de ocho nodos con Inicio, seis etapas y Fin; integradas las siete figuras del procedimiento de encendido y la tabla de posiciones de llave; bloque de preinstalación trasladado después del inicio de instalación; corregida numeración de subtítulos.
- `assets/css/style.css`: conectores del flujo, adaptación vertical para tablet/móvil, composición responsive de figuras de encendido y tabla de posiciones.
- `scripts/qa/m3-battery-sequence.cjs`: añadidas aserciones de flujo, imágenes, tabla y orden de secciones.
- QA Chromium pendiente de ejecución y revisión visual de capturas.


## 2026-12-08 — corrección de integridad documental MAN-M3-VISUAL-001

- Restaurado `documentos/gestion/checkpoint.md` desde el blob íntegro previo y separado correctamente de `Auditoria_MAN-M3-VISUAL-001.md`.
- Se conserva el historial del checkpoint; no se modificó el código productivo durante esta corrección documental.


## 2026-12-08 — refinamiento responsive MAN-M3-VISUAL-001

- Ajustado el tamaño del badge INICIO/FIN para evitar salto de línea en móvil.
- Corregido el breakpoint móvil de las tarjetas del procedimiento de encendido: texto e imágenes se apilan en una columna; la prueba QA ahora verifica la estructura y el desbordamiento.
- Re-test Chromium pendiente.

## 2026-12-08 — MAN-M2-M3-IMG-001 / auditoría inicial

- Revisadas las imágenes y reglas de presentación de M2/M3. M2 conserva su inventario y galerías previamente auditados.
- Registrados tres hallazgos M3: figuras 1–3 con altura editorial genérica, EPC dentro de un contenedor de cuadrícula y figuras 14–15 sin ancho completo específico.
- Se documentaron requisitos, dependencias, respaldos Git y criterios de aceptación antes de modificar código.
- Implementación y verificación visual responsive pendientes.

## 2026-12-08 — MAN-M2-M3-IMG-001 / implementación M3

- `modulos/modulo3.html`: aplicadas clases específicas a las imágenes 1–3 y 14–15; EPC_CHECK.png ahora se muestra inline en el texto que lo menciona.
- `assets/css/style.css`: reglas específicas para reducir altura de materiales, presentar las figuras 14–15 a ancho completo en filas independientes y limitar EPC a la altura de la línea.
- Se retiró la cuadrícula independiente de EPC. M2 y las reglas globales de imagen permanecen sin cambios.
- Revisión estructural completada; captura visual Chromium responsive pendiente.

## 2026-12-08 — corrección de markup detectada por QA MAN-M2-M3-IMG-001

- El primer Chromium focalizado detectó comillas de cierre ausentes en los atributos `class` de los cinco contenedores M3 añadidos para las imágenes 1–3 y 14–15.
- Corregidos los cinco atributos. El reporte también confirmó cero overflow horizontal en siete viewports y el icono EPC correctamente inline, cargado y más bajo que la altura de línea.
- Pendiente re-ejecutar el job tras la corrección.

## 2026-12-08 — corrección del agrupamiento automático MAN-M2-M3-IMG-001

- Chromium detectó que `image-layout.js` convertía las secuencias de imágenes consecutivas en galerías horizontales, anulando el apilado solicitado en M3.
- Incorporado `data-image-layout="static"` como exclusión explícita del agrupamiento automático; aplicado a imágenes 1–3 y 14–15.
- EPC ya pasaba y no se detectó overflow horizontal. Re-test focalizado pendiente.

## 2026-12-08 — cierre MAN-M2-M3-IMG-001

- Corregida la agrupación automática en `image-layout.js` mediante el opt-out `data-image-layout="static"` para las cinco imágenes M3 solicitadas.
- Chromium M3 PASS en siete anchos: materiales 1–3 apilados, figuras 14–15 a ancho completo en filas separadas, EPC inline; cero overflow, imágenes rotas, alt ausentes o errores JS/consola.
- Chromium M2 PASS en ocho anchos: siete galerías, 18 figuras, cero overflow.
- Capturas móvil 390 px y escritorio 1440 px revisadas.
- HTML5 conformance y GitHub Pages deployment PASS.

## 2026-12-08 — MAN-NAV-REG-001 / corrección de aserciones Chromium

- Actualizado el test del sub-TOC M3 para aceptar los 14 encabezados fuente etiquetados y los dos acordeones actuales, sin fijar un conteo obsoleto.
- Corregida la sincronización de la prueba de reapertura del drawer: espera TOC listo, buscador habilitado y foco aplicado tras requestAnimationFrame.
- No se modifica el comportamiento productivo de `navigation.js`; re-test pendiente.

## 2026-12-08 — MAN-M4-VISUAL-001

- Recuperadas en M4 las dos fotografías del arnés GV58LAU y el diagrama GV300 de la página 40 que faltaban en el HTML.
- Las fotografías se muestran en una secuencia horizontal accesible; el diagrama ocupa una fila independiente a ancho disponible.
- Los iconos de advertencia conservan su relación de aspecto natural mediante altura automática.
- Agregado QA Chromium M4 en siete viewports con capturas e informe.

## 2026-12-08 — cierre MAN-M4-VISUAL-001 y MAN-NAV-REG-001

- M4: QA Chromium PASS en siete anchos; 27 imágenes cargadas, sin rotas, alt ausentes ni overflow; dos fotos y diagrama GV300 recuperados de página 40; advertencias sin deformación.
- Navegación: Chromium PASS 233/233; conteos M3 derivados del HTML y foco medido tras el ciclo requestAnimationFrame.

## 2026-12-08 — MAN-M6-VISUAL-001

- Recuperada en M6 la figura del botón de pánico de página 104, reutilizando `m2_boton_de_panico_5.png` después del texto de localización del arnés.
- Añadido QA Chromium focalizado en siete viewports para verificar ubicación, inventario, carga, alt, advertencias y overflow.
- La corrección global de iconos mantiene la proporción natural de advertencias en M5/M6.

## 2026-12-08 — cierre MAN-M6-VISUAL-001 (QA responsive)

- QA Chromium PASS en siete viewports (320–1440 px), run `48131318690`, artifact `qa-m6-visual-430` ID `16199247726`.
- Figura del botón de pánico presente una vez y correctamente ubicada; siete imágenes cargadas, cero rotas/alt ausentes/overflow/errores.
- Icono de advertencia conserva su proporción natural. Capturas 390 y 1440 px revisadas.
- Se cierra la recuperación puntual de la figura; la auditoría general M6 sigue abierta.

## 2026-12-08 — cierre MAN-M6-VISUAL-001

- Añadida y verificada la figura del botón de pánico de página 104 en M6.
- Chromium PASS en siete viewports; siete imágenes, cero rotas/alt ausentes/overflow; capturas móvil y escritorio revisadas.

## 2026-12-08 — MAN-M7-VISUAL-001 / QA geométrico

- Capturas M7 de ocho viewports; 59 imágenes, cero rotas/alt ausentes/overflow.
- Añadidas aserciones al workflow para verificar tres grupos de figuras (4/2/4), horizontal en escritorio y vertical en móvil/tablet, orden y hint responsive.
- Se conserva sin decisión la posible duplicación entre PNG y WEBP de fusilera Ford; no se eliminan recursos sin cotejo visual.

## 2026-12-08 — actualización QA visual general

- Corregidas aserciones obsoletas de M3: cuatro pasos reales, seis imágenes de paso, diagrama aparte, EPC inline y búsqueda de manual OEM en el bloque completo.
- Ajustada medición de tablas sin wrapper para no marcar como overflow una tabla que cabe en su contenedor.
- Añadidas excepciones explícitas de escala para figuras M3/M4, manteniendo sus pruebas focalizadas.
- Registrado hallazgo M11: faltan dos imágenes estáticas accesibles del ST-907, pendiente de comparación con Parte XI.

## 2026-12-08 — M7-IMG-001 / secuencias responsive verificadas

- Chromium PASS en ocho viewports; tres secuencias 4/2/4, apiladas en móvil/tablet y horizontales en escritorio, orden conservado.
- 59 imágenes, cero rotas/alt ausentes/overflow; warning icon proporcional.
- Artifact `qa-rendered-m7-432`, ID `16198883476`, run `48132452293`.
- Queda abierta la comparación visual de fotografías Ford PNG/WEBP y el cotejo integral de la fuente.

## 2026-12-08 — cierre MAN-M7-VISUAL-001

- Validada la geometría de cuatro secuencias de imágenes de M7 en móvil y escritorio.
- 59 imágenes cargadas, cero rotas/alt ausentes/overflow; grupos accesibles.
- Se conserva la variante PNG/WebP de Ford por falta de evidencia de equivalencia.

## 2026-12-08 — MAN-M8-VISUAL-001

- Revisadas visualmente las páginas fuente 109–115 y el HTML de M8.
- Confirmados tres bloques de advertencia; no se replica el rectángulo azul vacío de la fuente.
- Se añadió QA Chromium en siete viewports para validar iconos, proporción, carga y overflow.

## 2026-12-08 — corrección QA M8

- Se corrigió el script M8 para expandir los cuatro acordeones antes de medir iconos; el artifact previo no se acepta como prueba visual porque registraba dimensiones 0×0.

## 2026-12-08 — MAN-M9-VISUAL-001

- Comparadas páginas fuente 075–076; no hay imágenes técnicas que trasladar.
- Añadido QA Chromium en siete viewports para verificar las tres advertencias rojas y su composición responsive.

## 2026-12-08 — MAN-M10-VISUAL-001

- Iniciada auditoría de M10 frente a las páginas fuente 66–73 y 94–98.
- Documentada la brecha entre el HTML sin imágenes y las páginas fuente con figuras; la correspondencia de varias imágenes con M10/M6/M7 sigue por confirmar.
- El workflow de renderizado M10 ahora se activa al actualizar la auditoría/plan.

## 2026-12-08 — MAN-M11-VISUAL-001

- Corregida la clasificación semántica de la captura de orden de trabajo ST-907 para que no se cuente como una tercera figura del equipo.
- Se conservaron las dos imágenes hardware y la imagen del formulario; QA general pendiente.

## 2026-12-08 — continuidad de auditoría M2/M3/M4

- Verificado el estado actual de M2 y M3 en la rama de trabajo: M2 conserva QA responsive PASS (36 imágenes/33 rutas; ocho anchos) y mantiene pendiente la validación OEM de las ubicaciones del micrófono; M3 conserva QA Chromium PASS en 390/768/1366 px y mantiene abiertos VIS-005 (contraste Word Parte III) y VIS-009 (decisión técnica del probador de línea).
- Revalidado M4: 27 imágenes, correspondencia de figuras de página 40 y QA Chromium PASS en siete viewports; las capturas 390/1440 px ya están revisadas y el HTML/CSS del módulo no cambió después del commit probado.
- Registrado MAN-M4-EDIT-001 por metatexto sobre el documento/fuente en `modulos/modulo4.html` líneas 81, 138, 495, 542, 548 y 591. No se modificó HTML/CSS/JS/assets; la corrección queda para una fase autorizada.
- Actualizados `Auditoria_imagenes_M4_MAN-IMG-M4-001.md`, `Tareas_activas.md` y `checkpoint.md`.

## 2026-12-08 — MAN-M10-VISUAL-001 resultado parcial

- Renderizado técnico M10 PASS en cuatro viewports; cinco acordeones, sin overflow/errores.
- Detectado que el conjunto de páginas fuente de la prueba contiene figuras de M4/M6/M7; queda pendiente mapear páginas correctas de M10 y no duplicar imágenes.

## 2026-12-08 — cierre QA visual M8/M9/M11

- M8 y M9: Chromium PASS en siete viewports; iconos visibles con proporción natural, acordeones expandidos, sin overflow.
- M11: Chromium PASS en cuatro viewports; tres imágenes cargadas, dos de hardware y una de formulario diferenciada; tabla de pines y registro R2 validados.

## 2026-12-08 — auditoría M5

- Revisión M5 contra manual.html páginas 20 y 36–39.
- Confirmado inventario de 29 elementos img / 26 rutas únicas y correspondencia de herramientas y figura coaxial/fibra óptica.
- Registrado MAN-M5-CONT-001: texto de desmontaje de páginas 38–39 permanece en M5 mientras las imágenes de procedimiento fueron reubicadas en M6; el texto no se encontró en M6.
- QA responsive general falló en workflow 48130173808 (149 ejecuciones, 84 incidencias); no se declara cierre de QA M5.
- Actualizados auditoría M5, tareas activas y checkpoint. No se modificó contenido productivo.

## 2026-12-08 — auditoría visual M5/M6

- M5: inventario visual revisado; se precisó que el bloque de desmontaje en M5 duplica conceptualmente la versión reorganizada en M6. Se registró además metatexto «Este manual no recomienda…».
- M6: revisión directa de manual038.png y manual039.png; cinco figuras de desmontaje en orden lógico. Se registró diferencia entre la composición escalonada de la fuente y la disposición apilada web, además de ausencia del triángulo amarillo junto a la nota de daños accidentales en §6.5.
- Se mantiene el icono rojo de §6.6 por riesgo eléctrico. QA técnico M6 MAN-M6-VISUAL-001 PASS; auditoría visual general sigue abierta.
- Actualizados registros de auditoría, tareas activas y checkpoint. Sin cambios productivos.

## 2026-12-08 — auditoría M7, páginas fuente 44–46

- Inspección visual directa de manual044.png, manual045.png y manual046.png.
- Registrado MAN-M7-VISUAL-011: las tres fotografías GV58LAU aparecen en orden inverso y sin agrupación común respecto de la página fuente 45.
- Registrado MAN-M7-EDIT-001: metatexto en captions y referencias genéricas a la fuente/manual.
- QA focalizado M7 previo PASS en ocho viewports y 59 imágenes; auditoría integral y prueba Beta de reproducción QR/video continúan abiertas.
- Actualizados registro M7, tareas activas y checkpoint. Sin cambios productivos.

## 2026-12-08 — auditoría M8

- Cotejo de páginas fuente 109–115 completado para figuras y advertencias; no se detectaron figuras técnicas faltantes.
- QA visual focalizado MAN-M8-VISUAL-001 PASS en siete viewports, cuatro acordeones expandidos y triángulos rojos a 34×37.11 px.
- Run global 48134449441: Chromium M8 y chromium-responsive success.
- Registrado MAN-M8-EDIT-001 por dos referencias editoriales al propio manual/fuente. La corrección queda para fase autorizada.
- Actualizados auditoría, tareas activas y checkpoint; sin cambios productivos.

## 2026-12-08 — auditoría M9

- Cotejo visual de páginas fuente 75–76: no contienen figuras técnicas; no se añadieron recursos no respaldados.
- QA visual MAN-M9-VISUAL-001 PASS en siete viewports, tres iconos rojos 34×37.11 px, cinco acordeones expandidos, cero rotas/alt ausentes/overflow/errores JS.
- Registrado MAN-M9-EDIT-001 por referencias editoriales a la fuente y al propio manual.
- Actualizados auditoría, tareas activas y checkpoint; sin cambios productivos.

## 2026-12-08 — auditoría M10

- M10: cinco acordeones, cero imágenes; QA visual responsive PASS en 360/390/768/1366 px, sin imágenes rotas, overflow, errores JS ni solapamiento de navegación.
- Se detectó mapeo de páginas fuente incorrecto en la prueba M10 (66–73 y 94–98 corresponden a contenido de otros módulos).
- Glosario web de 19 entradas frente a 14 en p.8; falta entrada independiente «Pruebas de Plataforma» y existen ampliaciones pendientes de validar.
- Registrado metacontenido 10.5 «Control documental y versiones» para revisión editorial.
- Actualizados auditoría, tareas activas y checkpoint; sin cambios productivos.

## 2026-12-08 — auditoría M11

- QA visual MAN-M11-VISUAL-001 PASS en cuatro viewports; tres recursos cargados, cero rotas/alt ausentes/overflow/errores JS; tabla de pines, R2 y alcance «solo la ubicación» validados.
- La fuente HTML base no contiene referencias ST-907/CrediQ/R2; se registró la trazabilidad documental pendiente.
- Registrado metatexto estructural y referencia a la fuente en el contenido ST-907.
- Actualizados auditoría, tareas activas y checkpoint; sin cambios productivos.

## 2026-12-08 — auditoría M12

- M12 Dashcam JC371: inventario de 28 imágenes; no se encontró la guía OEM en `manual.html`, por lo que la equivalencia de origen queda pendiente.
- Registrados 10 alt genéricos/insuficientes, alt largos duplicados en pasos 5 y 7, y logotipo Tracklink con alt incorrecto.
- Run 48134449441: estructura/figuras M12 y chromium-responsive success; la prueba no reemplaza el cotejo visual OEM.
- Actualizados auditoría M12, tareas activas y checkpoint. Sin cambios productivos.

## 2026-12-08 — rectificación final M1/M5

- M1: se actualizó el inventario de dos a tres iconos (dos amarillos y uno rojo); responsive global PASS en run 48134449441.
- M5: se actualizó el estado de QA global tras el run 48134449441; responsive general PASS, con cotejo geométrico focalizado pendiente.
- Se conservan los hallazgos de contenido/editorial M1 y M5 como tareas abiertas.


## 2026-12-08 — inicio MAN-IMPL-M2-M12-001

- Se abrió la fase de implementación para M2–M12, en el orden M2, M3 y luego M4–M12.
- Se estableció como criterio obligatorio mantener el mismo orden visual de procedimientos, texto e imágenes que en la fuente PDF/Word o `manual.html`.
- Se documentó revisión manual inicial de M2/M3. No se modificó código productivo: M2 requiere validación OEM específica para ubicaciones del micrófono y M3 requiere contraste de Word Parte III para recepción y decisión técnica aprobada sobre el probador de línea.
- Se evitó alterar instrucciones técnicas sin fuente suficiente. La implementación productiva continuará al desbloquear esas dependencias.
- Plan: `Plan_IMPLEMENTACION_CORRECCIONES_M2-M12_001.md`.
- Commits: plan `78d94555f845935d306442428a724e32e0dbd5b4`; tareas `d693cf4785a4ae0fdcaa260b502ecc8dd59f767a`; checkpoint `5f1b02d87e944ed92d5867e59f19ec5c6ca2000f`.

## 2026-12-08 — implementación productiva M2 y M3 (MAN-IMPL-M2-M3-001)

- M2: se añadió advertencia de seguridad en §2.3.3 para validar por OEM la ubicación y el recorrido del micrófono respecto a airbags. Se mantuvo el orden de las seis imágenes de la galería. Commit `50e0cb5f33cc95a709a8c61f95ea39f1907babe8`.
- M3: se explicitó la verificación de testigos en posición de ignición antes del arranque, conservando la remisión OEM de Smart Key y el registro posterior de testigos persistentes. Commit `e5589b846747cef739171e12287e8e6087763524`.
- Code review manual focalizado: posiciones de inserción, referencias de imágenes, orden de figuras y secuencia textual comprobados. Sin ejecución de suites largas ni afirmación de PASS automatizado.
- Registro detallado: `Implementacion_MAN-IMPL-M2-M3-001.md`.

## 2026-12-08 — implementación productiva M4–M6 (MAN-IMPL-M4-M6-001)

- M4: se eliminaron metatextos y se aclararon criterios de ubicación y acceso de componentes, sin mover figuras. Commit `71905757058015822ca736404d8ed2ff4b0d2a73`.
- M5: se retiró el texto duplicado del procedimiento de desmontaje, conservando las figuras de herramientas; se consolidó la advertencia de batería. Commit `f9006f5ce216500c87890d5e06c8efa640162d10`.
- M6: se añadió almacenamiento ordenado de piezas y la nota de daños accidentales con triángulo amarillo, manteniendo el triángulo rojo eléctrico y el orden de figuras. Commit `fe4bbaf898eb88a83258ad29d249d9b6acbe6812`.
- Inspección manual focalizada de código e imágenes; no se ejecutaron suites largas ni se afirma PASS automatizado nuevo.
- Registro: `Implementacion_MAN-IMPL-M4-M6-001.md`.

## 2026-12-08 — implementación productiva M7–M12 (MAN-IMPL-M7-M12-001)

- M7: orden de vistas GV58LAU corregido a conjunto→lateral→inferior y agrupado en secuencia accesible. Commit `20c3d95ef7651d9a2c0868ee0277187040d26b6f`.
- M8: metatexto de medición puntual reemplazado por redacción directa. Commit `0e8131e23dc947ebc54bcccb323e4a87427f019d`.
- M9: corregido cierre de acordeón, estructura div balanceada y referencias editoriales retiradas. Commit `f464b2630bbd595e2eaf4b57cc10efb9410fdd9e`.
- M10: historial de versiones trasladado a gestión; sección 10.5 retirada del módulo formativo. Commit `9fad5aca2d5ed5e15ec29ffed88ba2530cb26bad`.
- M11: alcance de pruebas ST-907 aclarado como verificación de ubicación únicamente. Commit `a400b39a451a3c0868d189e1b40d6c3a6ddcf711`.
- M12: alt del logotipo corregido y metatexto reformulado. Commit `3dc231551c52e43ebcf60f9a709eaa3aba0d4fb2`.
- Revisión manual focalizada de HTML, orden visual de imágenes y estructura. Sin suites largas ni nuevo PASS automatizado.
- Registro: `Implementacion_MAN-IMPL-M7-M12-001.md`.


## 2026-12-08 — implementación MAN-IMPL-M1-M12-002

- M1: cotejo de páginas fuente 5–8 completado. Se confirmó la presencia de los 14 términos originales, las siete competencias y los temas de presaberes; no se requirió modificar el módulo. La afirmación «Use siempre Add-a-Fuse» no se encuentra en los módulos actuales.
- M6: composición de las figuras de páginas fuente 38–39 corregida para recuperar alineación y contexto por paso. Se conservaron las ocho imágenes y el orden de las cinco figuras intervenidas.
- Archivos: `modulos/modulo6.html`, `assets/css/style.css`.
- Commits M6: HTML `15d3ddaf359050a45ba05ab781d3b416eb61d022`; CSS `cbeae0058ccb6a57c0b8cf8010a696c0d51c2db6`.
- Revisión estática: referencias de imágenes, balance de 54 elementos li y 25 div, y reglas responsive hasta 850 px comprobados. No se ejecutaron suites automatizadas ni se declara PASS de renderizado; queda pendiente la inspección visual web en móvil/escritorio.
- Registro: `Implementacion_MAN-IMPL-M1-M12-002.md`; tareas adicionales en `Tareas_activas_2.md`.
- Rama `main` sin modificaciones.


## 2026-12-08 — continuación M3, M10 y M12 (MAN-IMPL-M1-M12-002)

- M3: se reemplazó la infografía de recepción por dos recortes SVG independientes de las fotografías originales de PDF p.23; se alineó el texto con los dos pasos fuente y se retiraron pasos adicionales no presentes en esa página. HTML `93201e0b078f20527d7f69f38d84ac078b19ef91`; CSS `c4cd2a860d40a3814eef9276d5ba5083796aa22e`.
- M10: se retiró el glosario duplicado de 19 entradas; los 14 términos fuente permanecen en M1. Commit `7fa73d98fc333d155f296b3704acb4fa1fe92aae`.
- M12: 18 alts actualizados; advertencia roja añadida al diagrama identificado como JC450 dentro de la guía JC371. Se registraron para validación la figura de limpiaparabrisas y los datos visibles de la orden de trabajo. Commit `8b9a0288e5332da11c6daa9f2929ba06dbf64a62`.
- M7: la secuencia GV58LAU coincide con p.45; comparación Ford PNG/WEBP sigue abierta por imposibilidad de recuperar el PNG completo desde el conector.
- Revisión estática: M3 54 li/64 div balanceados; M10 3 paneles y 9 div balanceados; M12 29 img/29 alt, cero alt duplicados no vacíos y 57 div balanceados.
- QA visual renderizado M3 pendiente; no se declara PASS de recortes. No se ejecutaron suites automatizadas.
- Auditorías y registro de bloqueos actualizados; nuevas tareas en `Tareas_activas_3.md`.
- `main` sin modificaciones.


## 2026-12-08 — fuentes OEM M2/M11/M12 y resolución M3 VIS-009 (MAN-IMPL-M1-M12-003)

- M2: cotejadas Partes VI/VII. Se confirmó compatibilidad/cableado del micrófono, las dos ubicaciones fuente y las imágenes originales; tarea cerrada. Auditoría `Auditoria_MAN-M2-PERIF-001.md`.
- M3: se alineó el brillo del probador con PDF p.34 y Word Parte III; se recuperaron dos fotos comparativas mediante SVG recortados. HTML `896eef681d7eb57bce037af85e8b7c3d8c945c2a`; CSS `c175b59325192a674cf1c9d27d1147dd5caaa003`.
- M11: pinout ST-907 corregido según fuente OEM: pin 85 no se utiliza; pines 30/87a no tienen función descrita en el texto. Se retiró del HTML el diagrama web con asignaciones incorrectas y se añadió advertencia roja. El recurso gráfico permanece en assets.
- M12: fuente OEM JC371 cotejada; figura de limpiaparabrisas confirmada como parte de la fuente; diagrama JC450 también pertenece a la guía JC371 y conserva advertencia de verificación del arnés/variante. Privacidad del formulario sigue pendiente.
- M10: Parte V/VI confirman referencias Audi/VW/Mercedes/BMW/Porsche; Toyota/Lexus y Mini no se encontraron en el texto de las partes I–VII. La trazabilidad queda parcial.
- QA visual renderizado M3 y M11 pendiente; no se declara PASS tras los cambios recientes. M7 Ford PNG/WEBP sigue abierto.
- Auditorías y tareas actualizadas; checkpoint siguiente: `MAN-IMPL-M1-M12-004`.
- `main` permanece intacta.


## 2026-12-08 — M7 recuperación segmentada de PNG

- Se recuperó el PNG completo en base64 (5.48 MB, 1068×1658), pero el visor no acepta el data URI completo y no hay materialización local. El WebP mide 755×947; no se puede asumir equivalencia.
- No se modificó el PNG ni se reemplazó por el WebP; ambos recursos se conservan.
- Auditoría y registro de bloqueos actualizados (BLK-017). Comparación visual pendiente.


## 2026-12-08 — M12 formulario de orden de trabajo: mitigación parcial de privacidad

- La vista web ahora muestra el formulario mediante SVG con valores personales, vehiculares y de identificación ocultos; se mantienen etiquetas, campos y recuadros de SIM/IMEI.
- Se retiró el bloque duplicado de «Consideraciones finales» del panel de registro y se trasladó el logotipo al acordeón final.
- El WebP original se conserva intacto en assets y sigue accesible por ruta directa; por ello la tarea de privacidad permanece PARCIAL hasta una sustitución/retirada binaria segura o confirmación de datos ficticios.
- Commits: HTML `de3077661876f0669c2fef7c8e2c2376a5bc22d4`, `92ff112ceea10c1243088cf091c48d1282003ca4`; CSS `10eaa60f4a96f77a4fe44345513c0315e21e283d`.


## 2026-12-08 — M6 validación estática y M10 alcance de fabricantes

- M6: los ocho recursos referenciados existen; icono amarillo acompaña «Importante» y rojo «PRECAUCIÓN». Los alt vacíos son intencionales porque el texto adyacente comunica el significado. QA render pendiente.
- M10: la introducción aclara que los apartados son advertencias generales y no procedimientos específicos por fabricante/modelo. Toyota/Lexus y Mini siguen sin respaldo textual localizado en Partes I–VII.
- Commit M10: `35f2699a5cabd420101d40821574b56b69ce6aee`.


## 2026-12-08 — MAN-M2-IMG-003 / MAN-M2-IMG-004

- M2: agrupadas las imágenes del conector GV300 y pinout GV310LAU (m1_modelos_de_gps_y_sus_funciones_5.png y _6.png) en dos columnas sin scroll horizontal, manteniendo orden y posición antes de la explicación de pines.
- M2: reducido ligeramente el segundo grupo de modelos GPS (_3.png/_4.png) mediante límite de altura de 220 px, conservando proporción.
- Archivos: modulos/modulo2.html, assets/css/style.css. Backups: HTML acad51b33026b1ca87dc638201157a8812ec5ed0; CSS 4cbe029fe3d43c2589e2fbdc526e89f807207246.
- Revisión visual renderizada comparativa pendiente; no se declara aprobada.


## 2026-12-08 — MAN-M2-SOURCE-VIS-001: fidelidad de figuras páginas 9–11
- Fuente HTML/PDF cotejada visualmente. Página 10: `_3/_4` pasa de dos columnas a flujo vertical (grupo GV300W/GV310LAU/GV58LAU y GV75W debajo), con tamaño reducido proporcional. Página 11: `_5/_6` se mueve junto al párrafo explicativo de pines, antes del bloque adicional de etiquetas.
- Página 9: queda registrada discrepancia de orden porque `_1.png` integra GV55, GV300 y CalAmp, mientras GMT100 está en `_2.png`; extracción de medios originales de DOCX Parte II pendiente para resolver sin recortar/recrear por suposición.
- Archivos productivos: `modulos/modulo2.html`, `assets/css/style.css`; auditoría y tareas actualizadas. Sin eliminación ni sustitución de imágenes.


## 2026-12-08 — Corrección geométrica pendiente de revalidación M2
- Se corrige la restricción simultánea de ancho porcentual y altura máxima de GV75W que deformaba la imagen a 768/850/1440 px. Se cambia a dimensiones automáticas con límites máximos y object-fit:contain.
- No se considera cierre visual del módulo: sigue pendiente corregir la composición de modelos descontinuados de la página 9 y completar cotejo integral con fuentes.


## 2026-12-08 — MAN-M2-IMG-RESTART-001 / MAN-M2-IMG-ORDER-001
- Los grupos de modelos obsoletos y actuales se adaptan a una sola fila horizontal sin scroll, con imágenes proporcionales y reglas compactas para móvil.
- El orden de modelos obsoletos se corrige según la página 9: GV55/GV100 → GV300/GV300N/GV300L → GMT100 → CalAmp. Se conservan los recursos originales _1 y _2; el recurso compuesto _1 se muestra en dos ventanas CSS no destructivas para ubicar GMT100 antes de CalAmp, sin generar ni reemplazar archivos de imagen.
- Archivos productivos: `modulos/modulo2.html` y `assets/css/style.css`. Commits: HTML `ba0504098497c1ee40c0dec38cdad717aa5d2aa6`, CSS `12a322402078d99cae6f0364fcafea30fa03d0ba`.
- QA anterior del layout de modelos: PASS en ocho viewports, cero overflow y proporciones preservadas; corresponde al estado anterior a la separación CSS del recurso _1. Repetir QA para esta última modificación antes de aprobarla.
- Checkpoint: `8558fce38c0770af8614f43f720ca2b451ff6e20`. Auditoría fuente 9–13: `f5daacb69c301e2fa6bebcf3329452dd0f699628`.


## 2026-12-08 — MAN-M2-IMG-ORDER-002 / MAN-M2-SOURCE-VIS-003
- Se eliminó la duplicación de la etiqueta `img` del recurso _1: el segmento CalAmp se representa mediante pseudo-elemento CSS con el mismo recurso de fondo y etiqueta accesible. HTML/CSS: `e94bd26a7515992f1f1291607534e99d8d5c1996`, `9c41c20ee9c26aaeda0f71e7dd8decf8321f2fb7`.
- Se reubicaron las advertencias GV58LAU y GV75W después de sus figuras correspondientes para seguir la secuencia visual de las páginas fuente 12–13. HTML: `11c13746b45c564e02bd02b3ea5658b7d5cbd7a0`.
- QA inicial del recorte detectó únicamente duplicación DOM (16 incidencias en ocho anchos); el ajuste está aplicado y pendiente de nueva validación Chromium.


## 2026-12-08 — MAN-M2-SOURCE-VIS-004
- Se retiraron dos fotografías suplementarias del arnés GV58LAU y un párrafo asociado que no aparecen en la estructura de la fuente PDF/HTML de M2. Se conservó la imagen compuesta _8 y la advertencia quedó debajo de ella, como en la fuente.
- HTML: `c36df390910c19597d04a1cf4c27bedffd921fd0`. QA focalizado pendiente de repetir tras el retiro.


## 2026-12-08 — Cierre visual M2
- M2 aprobado tras cotejo de páginas fuente 9–13 y QA Chromium PASS en ocho anchos. Se corrigió la secuencia de modelos obsoletos, los grupos actuales se mantuvieron en una fila, se ajustaron las posiciones de advertencias y se retiraron dos figuras suplementarias ausentes de la fuente.
- Resultado QA: 34/34 imágenes cargadas, cero overflow, 7 galerías y 18 figuras; artifact `qa-m2-peripherals-503`, run `48189679494`.
- Auditoría: `d3064b17cde7d875392f231a2ed4ea34fe6fd219`; tareas: `659d1c5b55c945dc888326a8e7a4f445f8bba9d0`.
- Siguiente etapa: M3.


## 2026-12-08 — MAN-M3-VIS-010
- p.30: cuatro imágenes de inspección interior agrupadas en 2×2; p.31: vistas exteriores en orden vertical; p.33: diagramas de batería juntos y foto compuesta _8 sin duplicar; p.34: tablero → adaptador → toma → probador.
- M3 HTML/CSS commits `0d851abdcddc71ebb08cbee1dd1a6c14b3aee9c2` y `556a2391b9d6652488d362dd29d193aed8c45874`.
- Se corrige extractor M3 para aceptar tres capas CSS legítimas, commit `512203920cf30989f407cbc295bfc3b500a42d7e`.
- QA responsive y extracción de medios originales pendientes.


## 2026-12-08 — Refinamiento M3 y extractor
- Se habilitó carga diferida y decodificación asíncrona para seis figuras de inspección interior/exterior.
- El script de integración M3 ahora admite tres capas CSS previstas y valida el alt descriptivo vigente de la infografía image17, evitando bloqueos por expectativas obsoletas.
- HTML `cb917bb8e89a647b91d9a451e2bd77d882866dbd`; script `512203920cf30989f407cbc295bfc3b500a42d7e` y `2260f82018fbce2219a2ac61facd39e2859b4400`.


## 2026-12-08 — MAN-M3-VIS-011
- QA de baterías actualizado para reflejar la fuente: diagramas juntos, fotografía compuesta _8 una sola vez, vistas exteriores verticales, interior 2×2 y secuencia de voltaje. Se registró que el fallo anterior era por aserciones obsoletas.
- Se corrigió el alt del relé para describir tensiones nominales distintas y se actualizó el extractor para validar alts por términos semánticos.
- Commits: QA `08bae8a9f5649037e8b2d9a4a4b725374ac988a0`, HTML `8f82e7d129a699e98399cb4e97ef592c2ff436b9` / `5a4c958809926e00476c360d0ad75d3c04771be7`, extractor `a116844a166a14973a5fad72e90e921b6a5f4e78`.
- Nuevas pruebas Chromium y extracción de fuentes pendientes.


## 2026-12-08 — MAN-M3-VIS-012
- Diagramas de baterías, adaptador/toma y probadores se presentan en pares horizontales también en móvil, con gaps compactos y sin scroll horizontal.
- QA actualizado para verificar la disposición en todos los viewports; aria-label de la secuencia de voltaje mejorado.
- CSS `5525587bd8dc6d1caf256a46012e44fd4a6f35cf`; QA `a6d5580077aaf2117c4f4da16a2c9e1d22f2c773`; HTML `afdc38c16526434859a9e29e3ade3b9b87ee66f7`.


## 2026-12-08 — MAN-M3-VIS-013
- El extractor M3 ahora identifica infografías por ruta de recurso y evita duplicarlas cuando sus etiquetas incluyen atributos lazy/decoding. Se añade etiqueta accesible al contenedor de aseguramiento del área.
- Script `5a9070e7933e57700e714b47d046ca07f442e8db`; HTML `47b539609cc717948aaad59426d01cc7141a5ffa`.

- QA de imágenes M3 ahora valida probadores en una misma fila también en móvil; el grupo de probadores recibe etiqueta accesible. Commits `9403388e7e98dcd01c5554ebcc4c39080e25f73f` y `38317466bdf1db3191e305ea18b39ef86bc3b721`.


## 2026-12-08 — MAN-M3-VIS-014
- Se corrigió el script de integración de las infografías de recepción e identidad para utilizar anclas actuales y evitar duplicar image15 ya presente.
- Script `9f9f51cf60f0e6704546343d7c1f9d3cb789f9a6`; HTML aria-label `f585cfe28a2848dd8da02814c66deba50a33994a`.
- Nuevo QA y extracción pendientes.


## 2026-12-08 — MAN-M3-ORIGINAL-TESTER-001
- Preparada integración de las fotos originales Word Parte III del probador de línea: image19 (luz tenue) e image18 (luz intensa), con validación de integridad SHA-256/dimensiones y sustitución de recortes SVG de PDF p.34.
- Integrador `a1b2b0c9525645bfb99d8bbf4a988de983eacb7c`; QA `8710043396435d925cc5ae397d9eb100b43970bd`; workflow `599e8a37b848d16cc339a256736d51243fe79cb0`; activación `9e901124293d55f81774e1bb4db2155da167865f`.
- Resultado de integración/QA pendiente.


## 2026-12-08 — MAN-M2-PERIF-002
- Se reordenó el apartado 2.3 para respetar la secuencia de periféricos de la sección 6.10 del manual: antena GPS externa, micrófono, parlante y buzzer. El botón de pánico y los sensores existentes permanecen después como contenido adicional, sin eliminarse.
- Se renombró el encabezado a «2.3. Periféricos adicionales» y se limpiaron referencias editoriales a partes/archivos fuente en el texto visible.
- HTML: `42d89d67faea423e2bd958328dfce43a49803fa8` y `cb842835c6b05c1061c9064dd2bc05a224747824`.
- QA visual responsive y cotejo completo de las figuras pendientes; no declarar M2 cerrado hasta finalizar.

- QA focalizado inicial M2 run `48194875533`: falló por dos expectativas obsoletas del script (selector del micrófono aún apuntaba a 2.3.3). Se actualizó el test para comprobar el orden completo y el encabezado 2.3.2; también se alinearon los aria-labels. Nueva ejecución QA run `48195173669` en cola al registrar este cambio.


## 2026-12-08 — MAN-M3-ORIGINAL-TESTER-002
- Sustituidos los dos recortes SVG del probador de p.34 por PNG originales de Word Parte III, image19 (tenue) e image18 (intensa), en ese orden. Los archivos se conservan sin recomprimir y se validaron por hash/dimensiones.
- Workflow run `48195018781`; assets blobs `718db5d2b7ee8c56851086a07c0836124656233d` y `31b736f81c47c7cf89495bba79455f5c1972cd07`.
- Se corrigieron rutas de registro antiguas del integrador de recepción/identidad, script `4ff4e51f777c9d0a7d07765cf629ad166668a042`; reintento en curso.

- Cotejo ampliado del orden fuente: botón de pánico aparece antes del apartado 6.10 (capítulo 5, páginas 56–57); 6.10 continúa con antena GPS externa, micrófono, parlante y buzzer. Se corrigió el orden web definitivo a botón de pánico → antena → micrófono → parlante → buzzer → sensores. HTML `645805d744b8bd194e12c1c24c796bfdbffc2fc0`; QA `e4378dc6251eb74d04fc097f29ef16c81ef1f245`.

- Se completó el bloque del botón de pánico según páginas 55–57: pulso negativo momentáneo, conexión a entrada de pánico y negativo constante, criterio de colores, botón oculto/accesible y cuatro ubicaciones (incluido debajo del volante). Se retiró «Configuración de instalación estándar», bloque ausente de la fuente y no correspondiente al botón. Se limpiaron referencias editoriales del texto de micrófono y parlante. HTML `bb30bd2042a770bf37151cf735f9ab09cdb52a05`, `74410e800a29e08aba8ad4f53fd425bc8f68f6fc`, `cfb8abcf884951a0bed67ff7e8d46c954a18146f`; QA ampliado `ce63592376dcd733190d79cdba02ca7c13862196`.

- Validación HTML5: PASS en workflow run `48195867266` (commit `74410e800a29e08aba8ad4f53fd425bc8f68f6fc`). QA visual responsive focalizado de M2 permanece en cola (`48195944196`, commit `cfb8abcf884951a0bed67ff7e8d46c954a18146f`); no cerrar hasta obtener resultado y revisar capturas.


## 2026-12-09 — MAN-SEQ-M2-M4-001

- Archivos: `modulos/modulo2.html`, `modulos/modulo4.html`, `scripts/qa/m2-peripherals.cjs`, `scripts/qa/m4-visual-layout.cjs` y registros de gestión.
- M2 §2.3 recupera «Extensión del arnés» y sus cuatro puntos; la figura asociada se reubica aquí desde M4.
- M4 incorpora el botón de pánico después de terminales remachables; los periféricos completos quedan antes de calidad/entrega. Calidad se renumera de 4.4 a 4.5.
- Se conservan las ampliaciones técnicas y las figuras; QA responsive actualizado, ejecución pendiente.


## 2026-12-09 — MAN-SEQ-M2-M4-001 — ajuste QA M2

- `scripts/qa/m2-peripherals.cjs`: la validación distingue el atributo `alt` ausente de `alt=""` válido para imágenes decorativas. Se conserva la validación de carga, dimensiones y proporción de todas las imágenes.
- QA Chromium M4: PASS, 7 viewports (320, 360, 390, 430, 768, 1024 y 1440 px), 0 incidencias.
- QA Chromium M2 inicial: FAIL por la aserción incorrecta de texto alternativo no vacío en tres apariciones del icono decorativo `warning_icon1.png`; no se detectaron imágenes rotas ni overflow. Reejecución pendiente tras corregir la aserción.


## 2026-12-09 — MAN-SEQ-M2-M4-001 — ubicación final de periféricos en M7

- `modulos/modulo4.html`: se conserva botón de pánico después de terminales remachables; el bloque de calidad/entrega pasa a 4.4 y sus subsecciones se renumeran.
- `modulos/modulo7.html`: se incorpora como 7.6 el bloque completo de periféricos correspondiente a la fuente §6.10, después del contenido de señales y relés.
- Se preservan las 16 imágenes y las explicaciones ampliadas del bloque trasladado.
- QA M4 verifica ausencia de procedimientos completos de periféricos; nuevo `scripts/qa/m7-peripherals.cjs` valida orden, texto, imágenes y responsive en ocho anchos. Workflow `.github/workflows/qa-visual-manual.yml` incorpora el nuevo QA.


## 2026-12-09 — MAN-SEQ-M2-M4-001 — QA M2/M4 y corrección del test M7

- QA M2: PASS en 8 viewports tras permitir `alt=""` en iconos decorativos con atributo presente.
- QA M4: PASS en 7 viewports tras reubicar los periféricos; se valida el botón de pánico en M4, 30 imágenes, ausencia de procedimientos completos de periféricos y sin overflow.
- QA M7: la captura/renderización recorrió 8 viewports sin errores de navegador ni overflow. La nueva aserción falló por una referencia no declarada a `expected` en el script; se corrige el harness y se reejecuta.


## 2026-12-09 — MAN-SEQ-M2-M4-001 — clasificación de aviso YouTube en QA M7

- La validación M7 comprobó contenido, orden, 16 imágenes, proporciones y overflow en ocho anchos. El único FAIL fue el mensaje externo del reproductor YouTube sobre `compute-pressure`.
- `scripts/qa/m7-peripherals.cjs` ahora registra ese aviso como externo únicamente si la ubicación de consola pertenece a `youtube.com` o `youtube-nocookie.com`. Los errores locales, errores de página y cualquier otro mensaje de consola continúan siendo bloqueantes.
- Reejecutar y revisar capturas antes del cierre.


## 2026-12-09 — MAN-SEQ-M2-M4-001 / ajuste final de fidelidad

- M2 §2.3: se restituyen los detalles completos de los cuatro puntos de conexión según p.41–42.
- M4 §4.1: se elimina el resumen duplicado de extensión y se presenta la nota de distribución con el icono amarillo de Importante.
- M4 §4.3: se agrupan las cinco imágenes del botón de pánico con su procedimiento.
- M4 §4.4 conserva calidad/entrega; M7 §7.6 contiene los periféricos después de la identificación de cables/señales.
- QA responsive del commit `8f5c87243118ae0b8e6b1872f2ebd313796881ea` pendiente.


## 2026-12-09 — MAN-SEQ-M2-M4-001 — ajuste de navegación M7

- Suite de navegación: 232/233; único fallo por expectativa obsoleta de 5 acordeones en M7 tras agregar 7.6. Se verificaron 6 IDs únicos y cero incidencias ARIA.
- `scripts/qa/navigation-manual.cjs` actualiza el conteo esperado a 6. Repetir suite de navegación/teclado.


## 2026-12-09 — cierre MAN-SEQ-M2-M4-001

- QA focalizado M2: PASS, 8 viewports, 0 incidencias (run 48202370441, job 147957667000).
- QA focalizado M4: PASS, 7 viewports, 0 incidencias (job 147957666903).
- QA focalizado M7 periféricos: PASS, 8 viewports, 0 incidencias (job 147957666843).
- CSS conformance PASS (run 48202370403) y HTML5 conformance PASS (run 48202370477).
- Se revisaron capturas móviles y de escritorio de M2/M4/M7; se corrigió la composición de galerías a una columna en móvil y dos en escritorio, se eliminaron referencias editoriales a la fuente y se verificó el orden visual.
- Tarea completada. La suite global responsive run 48202370441 permanecía en ejecución al momento del registro.


## 2026-12-09 — ajuste tipográfico de M4
- `modulos/modulo4.html`: se separa el rótulo «Importante:» del texto de la nota de distribución. Corrección tipográfica sin cambio funcional.

## 2026-12-09 — MAN-M2-GPS-PIN-003
- `modulos/modulo2.html`: se añadió «Guía de conexión rápida» en §2.2 con la información de la fuente sobre funciones nativas no utilizadas, entradas/salidas programables, aislamiento de conductores y configuración adicional.
- Se conservaron las imágenes existentes y no se modificaron M4 ni M7.
- Commit: `96baddfcbedc271cd5059104d00c4608f8cbfc87`. QA posterior pendiente.

## 2026-12-09 — QA final MAN-M2-GPS-PIN-003
- QA Chromium focalizado M2 PASS (run `48204610295`, job `147965213456`) en ocho viewports; 16/16 imágenes cargadas por viewport; cero overflow y errores de navegador.
- HTML5 conformance PASS (run `48204610189`).
- Capturas 390/1440 px revisadas; diff limitado al encabezado y tres párrafos añadidos en M2 §2.2.
- Tarea MAN-M2-GPS-PIN-003 completada.

 
## 2026-12-09 — corrección de duplicaciones de botón de pánico y periféricos

- M4: eliminado del resumen general del arnés el renglón redundante de Pin 13; la conexión se explica en el apartado específico del botón de pánico.
- M7: las explicaciones de micrófono y parlante remiten al pinout GV300 de M2 para evitar repetir números de pin y colores del arnés GPS. Se conserva la información propia de los accesorios y sus procedimientos.
- M2 conserva la mención funcional del SOS y la tabla de asignación de pines que corresponde a la sección fuente.
- No se eliminaron imágenes ni procedimientos completos.
- Commits: M7 `ebc8c99b19ccf6b92ca460652594bea6a8b6401a`; M4 `34e34da1a9354cd9e57a770b2c3f2eedefbe95ad`.
- QA focalizado posterior pendiente.


## 2026-12-09 — MAN-M2-SOURCE-ORDER-003
- `modulos/modulo2.html`: se retiró el acordeón «2.3. Extensión del arnés» y la figura asociada porque la fuente lo ubica en la página 41, fuera de la sección M2 «Modelos de GPS y sus funciones» (páginas 9–13).
- Se conserva el contenido para reubicarlo en el módulo correcto; M2 queda abierto para cotejo completo de texto e imágenes.
- Commit: `9e398e8b487c8f3354448db1d595863a84acfedd`.


## 2026-12-09 — reubicación de extensión del arnés
- `modulos/modulo2.html`: retirado el bloque de extensión del arnés por pertenecer a otra sección fuente.
- `modulos/modulo4.html`: incorporado el bloque completo en §4.1, conservando cuatro puntos de conexión y la figura `m4_puntos_conexion_arnes.jpg`.
- Commit M4: `0d4725259978ce0273cbc91742a4274869ee01f6`.
- QA visual y verificación de ausencia de duplicados pendientes.


## 2026-12-09 — alineación del inicio de M2 con la fuente
- `modulos/modulo2.html`: retirado el acordeón genérico «Introducción Técnica» y renombrado el bloque principal a «2.1. Modelos de GPS y sus funciones» para iniciar el módulo en la secuencia de la sección fuente.
- Commit: `809bbd092518cd2e43eb2f1ced74d2244dfa4343`.
- Cotejo integral y QA renderizado de M2 pendientes.


## 2026-12-09 — numeración de subsecciones M2
- `modulos/modulo2.html`: numeración alineada con el índice fuente para las subsecciones 1.1 (unidades obsoletas), 2.2 (guía de conexión rápida) y 2.3 (pines utilizados comúnmente). Sin cambios en las asignaciones ni en las imágenes.
- Commit: `b54f9e82272a1bb519518fe640661c7ece7506e3`.


## 2026-12-09 — distribución de modelos GPS según página fuente 10
- `assets/css/style.css`: el grupo GV300W/GV310LAU/GV58LAU y GV75W vuelve a una distribución vertical; GV75W queda debajo de la composición superior en móvil y escritorio.
- `scripts/qa/m2-peripherals.cjs`: nueva aserción de posición vertical y proporción de ambas figuras.
- Commits: CSS `27754d132ba88437f26f49761aee68712a755d52`; QA `70ce1dd0cd4e22f5b3636d9f1483651d80b3fc6c`.


## 2026-12-09 — QA intermedio M2/M4
- M2: QA Chromium PASS en 8 viewports, 0 incidencias (run `48206987637`), antes del ajuste final de distribución vertical de página 10.
- M4: QA Chromium PASS en 7 viewports, 0 incidencias (run `48206938767`), con el bloque de extensión del arnés reubicado.
- El ajuste posterior de CSS M2 requiere QA adicional.


## 2026-12-09 — cotejo de contenido M2 y ubicación de imagen M3
- M2: cotejadas las páginas fuente 9–13 con `modulos/modulo2.html`; no se detectaron temas o bloques de información faltantes. No se modificó el módulo.
- M3: movido el contenedor de `m1_inspeccion_de_vehiculo_23.png` desde después de 3.1.11 al final de 3.1.10, después de la confirmación y firma del cliente. Recurso, alt y demás contenido sin cambios.
- Respaldo previo de `modulos/modulo3.html`: blob `26c94f02a4b305f84cb2bbf4fe77ce1cfbb28693`.
- Inspección estática completada; QA renderizado responsive pendiente.


## 2026-12-09 — MAN-M3-SOURCE-SEQ-004 — cotejo y correcciones M3

- `modulos/modulo3.html`: añadida la solicitud de documentos del vehículo en la aproximación inicial.
- Reubicado el bloque «Registro de la Orden de Trabajo» después del inicio del procedimiento de instalación; conservado su contenido.
- Añadidos encabezados para verificación de testigos, funciones eléctricas y aspectos/funcionalidades; restaurados los detalles fuente de inspección física interior.
- Alineada la numeración de inspección interior/exterior, comunicación de resultados, inicio de instalación y subsecciones de preinstalación.
- Confirmado que los tipos de cables de páginas 35–36 están desarrollados en M5 y la higiene/limpieza de página 37 en M6; no se duplicaron.
- Referencias de imagen: 40 usos, 39 recursos únicos, cero rutas inexistentes; cero IDs duplicados. La imagen del técnico con el cliente permanece dentro de comunicación de resultados.
- Respaldos: `2c4eb83d75e6a5868de55e1e4e1fdaf427280851`, `9d91617695afc9544d39e71fc1656d4506a86d1b`.
- Commits: `77dbbcad59d9a5ae8417fab9936347b1aec0b6c2`, `8df0fdc2d7b0e3b35a3473c167f52527eead740f`, `58dceeedb2667a280dd58dfcf397b84f8ea73a59`.
- QA visual pendiente. Se registra la contradicción de la fuente sobre Smart Key (una pulsación en texto y dos en la secuencia ilustrada) para confirmación.


## 2026-12-08 — MAN-M3-VISUAL-003 — fidelidad visual de imágenes

- `assets/css/style.css`: se ajustó la distribución alternada de imágenes del procedimiento de encendido; se reprodujo la secuencia diagonal de inspección interior; se limitaron las vistas exteriores; se alineó a la derecha la fotografía de comunicación y la referencia del relé; se diferenciaron dimensiones de diagramas de baterías, tablero, adaptadores y fotografías del probador. Se ampliaron los límites de las láminas de identificación, aseguramiento, inspección y funciones.
- `modulos/modulo3.html`: los formularios, infografías y testigos se marcaron para evitar el redimensionamiento dinámico global; se añadieron clases específicas a la fotografía de comunicación y a la figura del relé.
- Se conservaron recursos, orden y contenido textual. No se modificaron botones, acordeones ni panel lateral.
- Respaldos: HTML blob `f1492f184fdc7ab57fc635c148e3cff74fd6c8b2`; CSS blob `81470f1b1602f8550ff8e1d8522c35bf33ebe3f8`.
- Commits: CSS `aee4880eec2871802446066c9c4a33c2472c0aba`; HTML `eddac2c7f5f601e9024aadb61351a3bb626313b2`.
- QA visual de navegador móvil/escritorio pendiente; no declarar PASS hasta inspeccionar capturas renderizadas.


## 2026-12-08 — MAN-M3-VISUAL-003 — refinamiento responsive tras QA

- Se fijaron filas explícitas para la galería interior escalonada, se mantuvieron dos columnas en móvil para la galería y los diagramas de baterías, y se corrigió el breakpoint de los pasos de encendido para tablet.
- CSS commits: `46acbda12d3d5bd27e9b84a8daa46df21db88ecd`, `62b82858a1a09668491fc0866ea9ca6aa5ec33d1`, `6fb8081b265f4e73b9d9d7885d0766197858999c`.
- El primer QA de baterías (`48210569119`) falló en tres viewports; la causa fue una expectativa de dos columnas que no coincidía con la primera regla responsive. Retest posterior pendiente; no declarar aprobado.


## 2026-12-08 — MAN-M3-VISUAL-003 — ajuste fino de escala por contexto

- Se aproximaron a la escala fuente las fotografías de recepción (410 px), comunicación (320 px) y relé (240 px); se amplió al 48 % la columna de medios de los pasos dobles de encendido y se mantuvo el límite de 270 px para figuras individuales.
- CSS commit: `ba85b4e7ad8088af2954512cd3bab93ef5e47626`.
- QA renderizado de la versión final pendiente.


## 2026-12-08 — MAN-M3-VISUAL-003 — limpieza de referencias editoriales

- `modulos/modulo3.html`: se retiraron de los pies de imagen las menciones a Word Parte III y del texto/aria-label las referencias editoriales a «la fuente». Se eliminó el comentario de cotejo interno; la trazabilidad se conserva en auditoría y checkpoint.
- Se conservaron los pies técnicos de intensidad de luz, el significado del párrafo y todas las imágenes.
- Commit HTML: `8a6bc6e0b2a92d4fc3e743324868094978c24bb3`.


## 2026-12-08 — MAN-M3-VISUAL-003 — QA focalizado aprobado

- QA de imágenes M3: PASS en 7 viewports, 0 incidencias (`48211545664`, job `147988749063`).
- QA de orden y composición: PASS en 390/768/1366 px, 0 incidencias (`48211545664`, job `147988750499`).
- 40 imágenes cargadas, 0 rotas, 0 alt ausentes, 0 overflow horizontal y 0 errores JS/consola. Capturas de escritorio y móvil revisadas.
- CSS parser, HTML5 conformance y axe-core WCAG: PASS.
- La suite general responsive seguía en ejecución al registrar esta entrada.


## 2026-12-08 — MAN-M3-VISUAL-003 — consolidación de reglas CSS

- Se consolidaron los límites de tamaño de las infografías de M3 en las reglas CSS ya existentes, eliminando una cuarta declaración duplicada de los selectores de aseguramiento y protocolo interior.
- Se conserva el límite de 780 px y la respuesta móvil. Conteo estático: 3 ocurrencias por selector.
- CSS commit: `d09cf2a90c052a99249710964aa27ce90183c962`.
- CSS parser/grammar PASS (`48212190295`). Extracción y QA visual focalizado pendientes de reejecución sobre el estado consolidado.


## 2026-12-08 — MAN-M3-VISUAL-003 — revalidación final M3

- Se consolidaron los selectores CSS de las infografías para cumplir el límite de tres capas; CSS commit `d09cf2a90c052a99249710964aa27ce90183c962`.
- Se precisó el nombre accesible de la pareja de fotografías exteriores; HTML commit `19ac0d41957163871f179d2d8389c111e8457f41`.
- Integración de infografías, recepción, seguridad y recursos vectoriales M3: validaciones PASS.
- QA de imágenes M3: PASS en 7 viewports (`48212333108`, job `147991426294`); QA de secuencia/composición: PASS en 390/768/1366 px (`48212333108`, job `147991426147`).
- 40 imágenes cargadas; 0 rotas; 0 alt ausentes; 0 overflow horizontal; 0 errores JS/consola. CSS parser y HTML5 conformance PASS.
- La extracción global falló posteriormente en el paso de M11 ST-907; se documenta por separado y no invalida los pasos M3 PASS.


## 2026-12-08 — MAN-M3-PAPER-FORMS-001 — órdenes en tamaño tipo hoja

- HTML M3: clases independientes para orden de instalación y orden de trabajo; enlace de ampliación en ambas hojas.
- CSS: marco de papel blanco con borde/sombra discretos, ancho máximo 780 px, adaptación al ancho de móvil, imagen a ancho completo con altura natural y sin límite vertical.
- Recursos originales conservados sin modificación.
- Commits: HTML `ec214d4c375b3b1a38d003d200efbb0760fad41b`; CSS `40c6efc915ba8d93597e21b440fca943dbf2f07e`.
- QA renderizado y comparación de diff pendientes.


## 2026-12-09 — MAN-M3-PAPER-FORMS-001 — QA y cierre

- Revisión visual de las dos hojas en capturas de escritorio (1440 px) y móvil (390 px).
- QA focalizado M3 PASS en 7 viewports, 0 fallos; sin imágenes rotas, alt ausentes, overflow horizontal ni errores JS/consola.
- CSS conformance, HTML5 conformance y QA de secuencia de baterías M3 PASS.
- Tarea de presentación tipo hoja completada. Se conserva pendiente independiente la consulta Smart Key de p.27 y el resultado final de las suites globales que seguían ejecutándose.


## 2026-12-09 — MAN-M3-IGNITION-CLARIFICATION-001 — aclaración de sistemas Push to Start

- Se amplió el texto del paso «Encendido del vehículo» en `modulos/modulo3.html` para explicar las tres variantes confirmadas: dos pulsaciones, una pulsación o modo de ignición que solo se activa al arrancar el motor.
- Se indicó seguir el procedimiento del fabricante para la variante exacta y verificar el estado en el tablero; cuando el estado solo se activa con el motor en marcha, comprobar los testigos en esa condición.
- Cambio limitado al texto del procedimiento. No se modificaron imágenes, CSS, botones, acordeones ni panel lateral.
- Respaldo HTML previo: blob `aac6e22c683e518904590b4479176799750d4f4f`.
- Estado: implementación aplicada; revisión focalizada de diff y estructura registrada en el checkpoint.


#### Verificación posterior — 2026-12-09
- Commit de implementación: `113b1365a755ebd4cff615dae95c073ce6601229`.
- Revisión estática del párrafo publicado: PASS. Se verificó presencia única de los tres escenarios (dos pulsaciones, una pulsación y activación solo con motor en marcha), referencia al procedimiento del fabricante para la variante exacta y comprobación de testigos.
- Integridad del módulo: PASS. Se conservaron los tres acordeones existentes, el panel lateral y la figura Smart Key; no se modificaron CSS, imágenes ni estructura de controles.
- No se ejecutó una nueva captura visual ni una suite de navegador: el cambio es exclusivamente textual y no altera la presentación. El QA visual M3 anterior sigue siendo válido para los elementos visuales sin cambios.
- Estado: DISCREPANCIA SMART KEY CERRADA. MAN-M3-IGNITION-CLARIFICATION-001 COMPLETADA.


## 2026-12-09 — MAN-M3-IGNITION-FLOW-001 — flujo visual de encendido

- `modulos/modulo3.html`: sección 3.1.7 organizada como flujo vertical de cuatro etapas numeradas; imágenes relacionadas inmediatamente con cada paso; se conservan recursos y texto Smart Key.
- `assets/css/style.css`: estilos específicos para conectores, tarjetas, alternativas de transmisión y presentación ampliada de la composición de llave/testigos; imagen Smart Key independiente.
- Respaldos previos: HTML blob `4d7ba1595f6e19c935944e68f2f09ec9c9c26ba2`; CSS blob `9e77a05b57cc3c4d1129d9836e2f7d0505ac18ca`.
- QA de estructura y diff en curso; revisión visual de navegador pendiente de evidencia.


#### Verificación MAN-M3-IGNITION-FLOW-001 — 2026-12-09
- QA estático PASS: cuatro pasos, recursos gráficos conservados, etiquetas estructurales balanceadas, CSS con llaves balanceadas y reglas responsive acotadas.
- En móvil, el par de transmisión se apila para mantener escala de lectura. La composición de llave/testigos se presenta en una fila amplia; Smart Key en figura independiente.
- Tres acordeones, panel lateral y texto Smart Key conservados.
- No se ejecutó navegador ni captura renderizada; la validación visual de navegador queda explícitamente pendiente.


#### Integridad del árbol Git — 2026-12-09
- Se detectó y corrigió una omisión del HTML al consolidar el commit documental: el árbol final se reconstruyó desde el árbol base previo y no incluía la edición HTML aunque sí mantenía el CSS.
- Se restauró `modulos/modulo3.html` con el flujo secuencial y se registró la corrección en checkpoint. Verificación del commit final pendiente.


#### 2026-12-09 — MAN-M3-IGNITION-FLOW-002
- Ajuste de `assets/css/style.css`: altura uniforme de 180 px para todas las imágenes del flujo 3.1.7; ancho automático, contención proporcional y sin recorte.
- Se conserva el ancho diferenciado de la figura compuesta y la figura Smart Key independiente.



## 2026-12-09 — MAN-M3-IGNITION-EDITORIAL-003 — corrección del flujo y redacción
- `modulos/modulo3.html`: paso 4 limitado a posición de ignición y comprobación de testigos; imagen compuesta asociada a esa etapa.
- Se crea paso 5 «Arranque del motor» con la acción explícita de girar la llave hasta Start o presionar el botón de encendido.
- La explicación y fotografía Smart Key/Push to Start se trasladan a un apartado independiente, fuera del contenedor del paso 5.
- Se elimina la introducción metatextual, se precisa la acción de los pedales y se corrige la nota posterior al arranque.
- Respaldo HTML: blob `c4480db6d7e539ebe9a786a5a721dc5cdfc84730`; nuevo HTML: blob `9cba064a20b49cea2378472623020858be64d528`.
- QA estático PASS en contenido, secuencia, referencias y estructura. QA visual de navegador pendiente.



## 2026-12-09 — MAN-M3-IGNITION-IMAGES-004 — imágenes independientes en el paso 4
- `modulos/modulo3.html`: imagen de llave `m3_giro_llave_y_testigos1.jpg` después de la instrucción de ignición; imagen de odómetro `m3_giro_llave_y_testigos2.jpg` después de la comprobación de testigos.
- `assets/css/style.css`: figuras centradas con máximo de 340 px e imágenes de 180 px de alto, ancho proporcional y sin recorte.
- La composición antigua deja de usarse en el paso 4. Paso 5 y apartado Smart Key sin cambios.
- Respaldos: HTML `9cba064a20b49cea2378472623020858be64d528`; CSS `dcde8b51a27e3e53e2c7894f6ad841cbfc246585`.
- QA estático PASS; QA visual responsive pendiente.

- Revisión de formato del HTML: separación entre los pasos 4 y 5 normalizada; contenido y estilos sin cambios adicionales.


## 2026-12-09 — MAN-M3-TESTIGOS-WEBP-005 — restauración del recurso de testigos
- `assets/images/m3_testigos_tablero_compacto.webp`: restaurada una versión histórica del mismo recurso porque el blob anterior tenía un tamaño RIFF declarado superior a los bytes almacenados.
- Se conserva la ruta, nombre, referencia HTML y presentación CSS; no se recreó ni sustituyó la imagen.
- Respaldo previo: `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`; fuente recuperada: commit `4ea9075e4526c013d906962ad38e29384a91d086`.
- QA estático de cabecera y referencia: PASS. Captura renderizada de navegador pendiente.


## 2026-12-09 — MAN-M4-VISUAL-002 — corrección de secuencia y ubicación

- `modulos/modulo4.html`: el bloque de conexiones GV300 se coloca después de las figuras de arnés; la advertencia de distribución precede a la extensión; el bloque de distribución/tendido y su figura se colocan antes de la selección de calibres.
- La figura de empalmes escalonados se ubica junto a la selección de cables y se añade el triángulo amarillo a la advertencia de calibre 22, conforme a la página fuente 43.
- Se reordenan las figuras de empalme tipo T (p.49) y encintado (p.50).
- El título 4.4.5 se normaliza a «Higiene y limpieza»; las referencias de orden/recogida de herramientas permanecen porque están en la fuente. El contenido de selección y uso de herramientas permanece en M5.
- Respaldo HTML previo: blob `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55`.
- Pendiente: localizar el recurso original de la secuencia de encintado de la página 51 y ejecutar QA de navegador.


## 2026-12-09 — MAN-M4-VISUAL-002 — ajuste de layout y QA

- Se marca data-image-layout="static" en las figuras de calibre/empalme escalonado y en las tres imágenes de encintado para evitar que image-layout.js las convierta en una galería horizontal.
- scripts/qa/m4-visual-layout.cjs: conteo esperado actualizado de 32 a 33 por el nuevo triángulo amarillo; se añaden aserciones de orden de imágenes, bloque GV300, advertencia de distribución, aviso de calibre y figuras estáticas.
- Run inicial 48311976262: HTTP 200 en 7 viewports; 0 imágenes rotas, 0 alt ausentes y el único fallo fue el conteo esperado desactualizado (32 vs. 33). Re-test tras el ajuste.
- Respaldos: HTML deae01b8aa70acb92b86186d3003e64b535300f4; test 27963484f2764f66695edf0e6e222bbd21f1695b.


## 2026-12-09 — MAN-M4-SOURCE-FIDELITY-003 — encabezado del checklist
- `modulos/modulo4.html`: el bloque 5 del checklist post-instalación pasa de «Herramientas y limpieza» a «Higiene y limpieza», alineado con §4.4 de la fuente.
- Se mantienen las comprobaciones de recogida de herramientas y residuos. El uso técnico de herramientas permanece en M5.
- Sin cambios en imágenes, CSS, JavaScript, botones, acordeones o panel lateral.
- Respaldo previo en `documentos/gestion/backups/modulo4_pre_MAN-M4-SOURCE-FIDELITY-003.html`.


## 2026-12-09 — MAN-M4-CONTENT-ORDER-004 — auditoría y plan de reorganización
- Se verificó el HEAD `dd781c19df8c40d09aab257d8a27c42f1608d71a` en `redesign/manual-ux-2026-11-30` y se creó respaldo exacto del HTML M4 (blob `de65747b6334a4585d38b3d936344957140cc891`).
- Se registró la discrepancia de secuencia: la identificación de voltaje/relé y tipos de cables (fuente pp. 32–36) aparecen después del ensamble en el HTML.
- Se planificó ubicar el uso del probador de línea dentro del procedimiento de identificación de voltaje y separar las advertencias de batería y circuitos sensibles.
- Sin cambios de producción en este commit documental.

| 2026-12-09 | modulos/modulo4.html, documentos/gestion/Auditoria_MAN-M4-CONTENT-ORDER-004.md, documentos/gestion/Plan_MAN-M4-CONTENT-ORDER-004.md, documentos/gestion/Tareas_activas_5.md, documentos/gestion/checkpoint.md | MAN-M4-CONTENT-ORDER-004 | Se reubica el procedimiento de higiene y limpieza (fuente p.37) antes del ensamble del arnés, conservando el checklist final y los cuatro acordeones. QA estático de orden DOM PASS; sin nueva captura de navegador. Recurso de p.51 continúa como pendiente visual independiente. |
| 2026-12-09 | modulos/modulo4.html, documentos/gestion/checkpoint.md | MAN-M4-CONTENT-ORDER-004-QA | Se restaura el contenedor de texto alrededor del ensamble después de mover la sección de higiene; conteos estructurales de div y controles coinciden con la base. |
| 2026-12-09 | modulos/modulo4.html, documentos/gestion/checkpoint.md | MAN-M4-VISUAL-WARNING-001 | Se mueve «POR QUÉ EVITAR LA SOLDADURA EN AUTOMOTRIZ» desde fuera de main al interior del panel central 4.2, después de las técnicas de encintado y antes del retorno al inicio. QA estático PASS. |
| 2026-12-09 | modulos/modulo5.html, assets/css/style.css, documentos/gestion/Auditoria_MAN-M5-VISUAL-004.md, documentos/gestion/Plan_MAN-M5-VISUAL-004.md, documentos/gestion/Tareas_activas.md, documentos/gestion/checkpoint.md | MAN-M5-VISUAL-004 | Se corrige el orden de figuras p.36, icono amarillo de nota, redacción sin metatexto, se retira duplicación de herramientas de desmontaje ya cubierta en M6 y se adapta el grid de imágenes M5 a móvil/escritorio sin scroll horizontal. QA estático PASS; Chromium pendiente. |


## 2026-12-09 — MAN-M3-TOOLS-MIGRATION-001

- Migrado el catálogo de herramientas desde el antiguo M5 §5.1 a M3 §3.1, siguiendo la sección III de la fuente (páginas 14–20).
- M3: nuevo orden 3.1 herramientas, 3.1.1 preparación logística, 3.2 recepción/preparación y 3.3 consideraciones de preinstalación.
- M5: retirado catálogo general y lista duplicada; medidas de seguridad conservadas y renumeradas 5.1–5.3.
- Imágenes reordenadas según fuente; recurso de pelacables corregido; CSS responsive limitado a figuras de M3.
- QA estático PASS; captura renderizada móvil/escritorio pendiente. Se registran dos discrepancias gráficas de fuente: figura de remachadora p.19 y recurso independiente de relé p.20.
- Detalle: `Auditoria_MAN-M3-TOOLS-MIGRATION-001.md`; plan: `Plan_MAN-M3-TOOLS-MIGRATION-001.md`.
- Commit de implementación: `c4cb0180e5380a36ac4b0a2759d6d79e9a164c80`.


## 2026-12-09 — MAN-M3-TOOLS-MIGRATION-001 — QA y pruebas

- QA Chromium de imágenes M3 PASS en 7 viewports (320–1440 px); capturas móvil/escritorio revisadas.
- Actualizado el test de baterías para comprobar las dos imágenes separadas del encendido que sustituyeron a la imagen conjunta en una tarea previa.
- Añadidas aserciones responsive de las siete figuras de herramientas: orden, carga, alt, límites de tamaño y apilado vertical.
- Pendiente reejecutar workflow y resolver la extracción exacta de la figura de relé de página 20.

- Añadida asociación accesible entre el control del nuevo acordeón 3.1 y su panel. Tests actualizados en commit `58358d71f2885a6f9cf4daf5fcbc092f579871ac`.

- Ajustado auto-layout: las siete figuras de herramientas se presentan individualmente y el collage se limita a 560 px; QA ampliado para validar tamaño del contenedor y atributo static.

- Actualizado el verificador de extracción M3 para comprobar las dos imágenes JPEG separadas del paso 4 y no exigir el WebP conjunto retirado.

- Actualizada la prueba visual M4 para validar el título y la posición fuente del bloque de higiene/limpieza (p.37), en lugar del antiguo número 4.4.5.

- Alineado el integrador heredado de herramientas: valida M3 y la ausencia del catálogo en M5; el workflow deja de describirlo como integración en M5.

- Corregida la prueba de navegación M3: abre el nuevo acordeón de herramientas por ID y después recepción, sin asumir que recepción sigue siendo el primer acordeón.
- QA focalizado M4 PASS tras corregir la expectativa obsoleta del título de higiene.

- Corregido el parser del validador de migración: ahora lee `data-image-layout=static` desde el contenedor de cada figura y verifica la pertenencia al panel M3.
- Backup del validador: `92befe8f09679e857fc3ce1139bd1df7b3f006dd`.


## 2026-12-09 — MAN-M1-TOOLS-RELOCATION-002

- Reubicado el catálogo de herramientas desde M3 al apartado 1.4 de M1, después de los presaberes/contenidos introductorios, por instrucción expresa del responsable. La numeración de la fuente no determina la arquitectura web.
- M3 se reorganiza como 3.1 recepción y 3.2 consideraciones de preinstalación; se conserva el contenido y las figuras de ambos apartados.
- Se mantiene íntegro el catálogo, sus advertencias, checklist y figuras; se conserva el orden gráfico cotejado con la fuente.
- Estilos responsive trasladados a M1; test Chromium e integrador de migración actualizados para validar el nuevo destino.
- Validación estática PASS: siete figuras de herramientas, tres de materiales, numeración continua M3, estructura HTML balanceada.
- QA renderizado M1/M3, inspección de capturas e índice lateral pendientes; no se declara QA visual PASS.
- Commit de implementación: `8fa6edd46c79cdad5aaa9576559e8c1fe41f8e05`.


- Corrección de revisión post-commit: actualizado el H1 de M3 a «3. Recepción y preparación para la instalación» y retirado el wrapper heredado `m3-tools-module`, ya que el catálogo está en M1. No cambia el contenido técnico.


- Ajuste responsive MAN-M1-TOOLS-RELOCATION-002: actualizado el selector de las tres imágenes de materiales de `.img-m3-materials` a `.img-m1-materials` para conservar su altura máxima de 140 px después del traslado a M1.


- QA de la reubicación: el test Chromium ahora fuerza carga eager de las imágenes M1 antes de validar sus dimensiones y capturas, evitando falsos fallos por lazy loading.


## 2026-12-09 — cierre MAN-M5-VISUAL-004
- M5 completado: estructura 3/3, 17 imágenes/16 rutas, grids responsive sin scroll, subtítulos/listas, advertencias y trazabilidad revisadas. QA M5 y navegación PASS en run 48349571762; Pages build 48349569224 PASS.
- Se actualizan auditoría, plan, matriz y listas de tareas. Las fallas separadas de M7/Dashcam quedan documentadas sin atribuirlas a M5.
