# Tareas activas — continuación 33

Repositorio: infogpstech/Manual  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: main (NO MODIFICAR).  
Fecha: 2026-12-04.

## MAN-UX-DASHCAM-LOGO-ALT-013 — corregir texto alternativo del logotipo M12
- **Fase:** corrección editorial/accesibilidad puntual.
- **Estado:** COMPLETADA para corrección y QA automatizado; lector de pantalla manual pendiente en Beta.
- **Hallazgo:** `modulos/modulo12.html`, línea 117, publica `dashcam_f13fc07518582860.webp` (logotipo TRACKLINK) con un alt que copia texto de «Consideraciones finales».
- **Requisito:** cambiar únicamente el atributo `alt` a «Logotipo Tracklink.».
- **Restricciones:** conservar la imagen y su ruta; no sustituirla por image33, cuya variante oficial no está confirmada.
- **Auditoría:** `Auditoria_MAN-UX-DASHCAM-LOGO-ALT-013.md`.
- **Plan:** `Plan_MAN-UX-DASHCAM-LOGO-ALT-013.md`.
- **Respaldo exacto de M12:** blob `3b8b18632e4621cbaebe9a1a3ca3a4046a946c4e`.
- **Aceptación:** diff de M12 limitado al alt; comparación inversa, revisión de HTML/atributos y Code Review favorable; responsive, navegación, axe y Pages revisados.
- **Commit de auditoría/plan:** `f04af6f4bf53ab89bbc8a32ded8455fce2c665f5`.
- **Commit funcional:** `43c806bf43d6afc613acce30a753679831f988e6`.
- **QA:** run `47360317030` SUCCESS; responsive 84/84, navegación 156/156, axe 26 escaneos/0 violaciones/0 críticos-serios. REVIEW global por incomplete en otros módulos y M12 móvil; sin violación axe.
- **Code Review:** favorable. Diff productivo limitado al atributo alt.
- **Pendiente externo:** prueba manual de lector de pantalla en Beta. Pages no tuvo workflow asociado confirmado.


## MAN-UX-DASHCAM-AI-010 — revisión ampliada y alt de ilustración
- **Fase:** cotejo visual/procedencia y corrección editorial puntual.
- **Estado:** COMPLETADA para corrección, Code Review y QA automatizado; lector de pantalla manual pendiente en Beta.
- **Evidencia:** artefactos de medios 15802034200 y trazabilidad 15801679217; 33 medios raster revisados en hoja de contacto y 11 inspeccionados individualmente.
- **Hallazgo corregido:** image27/image29 es una ilustración pixelada de carretera, duplicada por SHA; M12 conserva una sola referencia y el alt ahora la identifica como ilustración.
- **Figuras técnicas retenidas:** image9, image13, image14, image15, image23 e image30 tienen advertencia IA en el alt de origen y carecen de validación OEM independiente. No usarlas como autoridad técnica ni eliminarlas/sustituirlas sin una fuente aprobada.
- **Logotipo:** image32 ya corregido por MAN-UX-DASHCAM-LOGO-ALT-013; image33 variante no confirmada, no usar.
- **Auditoría:** `Auditoria_MAN-UX-DASHCAM-AI-010.md`; **Plan:** `Plan_MAN-UX-DASHCAM-AI-010.md`.
- **Respaldo exacto M12:** blob `0bc2931355a29cf754bd3b92e165fa17cc261a54`.
- **Implementación:** cambio exclusivo del alt a «Ilustración de una carretera sinuosa entre árboles y montañas.»; referencia única y asset preservados.
- **QA:** run `47361529170` SUCCESS; responsive 84/84, navegación 156/156, axe 26 escaneos/0 violaciones/0 hallazgos fatales; estado REVIEW por 7 escaneos con comprobaciones incomplete no confirmadas (M2, M7, M8, M10 y M12).
- **Code Review:** favorable; diff productivo limitado al atributo alt.
- **Pendiente:** validación técnica/procedencia OEM de seis figuras; prueba manual de lector de pantalla en Beta.


## MAN-UX-ST907-IMG-014 — corregir correspondencia de imagen del arnés M11
- **Fase:** corrección visual/editorial puntual.
- **Estado:** COMPLETADA para implementación, Code Review y QA automatizado.
- **Hallazgo:** la figura anterior mostraba la unidad ST-907, pero su alt y pie describían unidad y arnés. El diagrama existente `assets/images/imagen st907_referencia_arnes2.png` representa el conector y sus conductores, por lo que corresponde a la sección 11.2.
- **Alcance aplicado:** cambio de `src`, alt y pie de la figura, y separación del cuadro flex para permitir escala completa en móvil. Se conservan texto y tabla de pines; no se añaden ni modifican assets.
- **QA:** run `47365727349` SUCCESS; responsive 84/84, navegación 156/156, axe 26 escaneos/0 violaciones/0 fatales; M11 sin incomplete. Pages build/deploy SUCCESS.
- **Code Review:** favorable; diff de producción limitado a la figura y su presentación.
- **Respaldo M11:** blob `582d4efd6328fbd3798a626bc1bced54266d6ec9`.
- **Auditoría:** `Auditoria_MAN-UX-ST907-IMG-014.md`; **Plan:** `Plan_MAN-UX-ST907-IMG-014.md`.


## MAN-UX-DASHCAM-ALT-015 — normalizar alt de figuras M12
- **Fase:** accesibilidad editorial.
- **Estado:** COMPLETADA para implementación, Code Review y QA automatizado; prueba manual con lector de pantalla pendiente en Beta.
- **Alcance:** corregir exclusivamente los alt de image9, image13, image14, image15 e image23; image30 ya tiene una descripción adecuada y no se modifica.
- **Criterio:** descripciones visuales breves, específicas y sin duplicar el texto técnico contiguo.
- **Resultado:** diff de M12 limitado a cinco atributos alt; assets y rutas preservados.
- **QA:** run `47365406208` SUCCESS; responsive 84/84, navegación 156/156, axe 26 escaneos/0 violaciones/0 fatales; REVIEW por 7 incomplete en M2/M7/M8/M10/M12. Pages build/deploy SUCCESS.
- **Code Review:** favorable. Prueba manual con lector de pantalla pendiente en Beta.
- **Auditoría:** `Auditoria_MAN-UX-DASHCAM-ALT-015.md`; **Plan:** `Plan_MAN-UX-DASHCAM-ALT-015.md`.


## MAN-ELECTRICAL-CONTENT-102 — migración prioritaria de electrónica vehicular y procedimientos
- **Fase:** migración documental prioritaria, antes de la auditoría editorial final.
- **Estado:** COMPLETADA para el cotejo y migración documental general segura de las Partes I–VII (lotes 1–16, 2026-12-05). Las exclusiones OEM, licencias de medios y pruebas Beta físicas/lector de pantalla se mantienen como seguimientos independientes.
- **Requisitos iniciales:** ampliar fundamentos de corriente continua, voltajes habituales, batería, fusileras, fusibles, relés, alimentación, masa, ignición y componentes relevantes; explicar función y ubicación habitual. Migrar contenido faltante de PDF/DOCX, especialmente identificación de líneas y tipos de corte documentados.
- **Requisitos derivados:** cotejo por párrafo/figura; no duplicar contenido; preservar diagramas y orden de fuente; no universalizar colores/pines/ubicaciones; mantener procedimientos vigentes y recomendación de no desconectar batería; respetar compatibilidad y validación OEM.
- **Cobertura final:** Partes I–IV revisadas por lotes 1–15; Partes V–VII reconciliadas en lote 16 contra M2–M9. La paridad se resolvió por contenido aplicable, cobertura existente, paráfrasis válida o exclusión técnica justificada; los candidatos automáticos no se trataron como omisiones sin cotejo.
- **Auditoría:** `Auditoria_MAN-ELECTRICAL-CONTENT-102.md`; **Plan:** `Plan_MAN-ELECTRICAL-CONTENT-102.md`.
- **Orden de ejecución:** fundamentos eléctricos → procedimientos faltantes y diagramas → disposición responsive de imágenes → acordeón automático → mockups editoriales M1–M12 → auditoría integral final.
- **Lotes completados:** M1 fundamentos; M8 diagnóstico de consumo/carga; M4 función de apertura GV300; M7 criterios de corte de bomba/ignición/motocicletas; M12 deduplicación. Todos con QA y Code Review documentados.
- **Lotes 1–16:** completados en el alcance documental seguro; medios de Parte V y VII revisados y las exclusiones OEM/licencias registradas.
- **Seguimientos independientes:** validación OEM de diagramas/figuras retenidas, comprobación de derechos/procedencia de medios y Beta física/lector de pantalla. No reabrir los lotes cerrados sin nueva evidencia.

 
### Cierre de lote 6 M7 — localización documental (2026-12-05)
- **Estado:** COMPLETADO para implementación, Code Review y QA automatizado.
- **Commit funcional:** `14544adec5bac61812c6ccf1cd8e8f96ee9dd407`.
- **Alcance:** M7 7.5 incorpora consulta de manual del propietario y diagramas OEM para localizar fusibles/relés de bomba e ignición, reconocer nomenclaturas Fuel Pump/FUEL PMP, IGN/IG1/IG2/Main Relay y documentar señales BCM/cierre centralizado.
- **Code Review:** favorable. La comparación automática del HTML actual contra el respaldo confirmó una única inserción contigua de 3,448 caracteres; cero líneas eliminadas y ninguna modificación fuera del bloque añadido.
- **Respaldo:** SHA del archivo previo `a3cfc2318fa0132293890ccdcc6fd75bf946122f`; coincide exactamente con `modulos/modulo7.html` en el HEAD de inicio `a9e3a86d78e9bf2ed08ec0bd0684eefba8a653b3`.
- **QA:** HTML5 0 errores/0 warnings; CSS tinycss2 0 errores; Chromium responsive 136/136 PASS, 0 incidencias; navegación/teclado PASS; axe 26 escaneos, 0 violaciones y 0 hallazgos críticos/serios. M7 conserva 1 incomplete por viewport por iframe externo preexistente; el informe global mantiene REVIEW por incomplete en M2, M7, M8, M10 y M12. No se declara conformidad WCAG global.
- **Evidencias:** HTML5 run `47453984053`; visual run `47453984087`; artifacts `qa-visual-manual-186` y `qa-accessibility-manual-186`.
- **Siguiente fase:** auditoría visual y de procedencia de los medios de Parte V, sin insertar figuras hasta validar precisión OEM, correspondencia de modelo y derechos.

### Lote 7 — auditoría de medios de Parte V (inicio 2026-12-05)
- **Fase:** auditoría visual/documental; producción sin cambios.
- **Inventario:** 31 archivos de imagen únicos, 34 contextos de inserción y 3 referencias repetidas (`image4.png`, `image13.png`, `image24.png`). El inventario global contiene 645 registros de medios y la matriz de contexto 296 referencias.
- **Revisión preliminar:** hoja de contacto de los 31 medios y revisión individual en alta resolución de `image15.png`, `image16.png`, `image19.png`, `image20.jpg`, `image21.jpg` y `image31.png`.
- **Hallazgos:** hay códigos QR que deben tratarse como enlaces audiovisuales, imágenes con advertencia de generación IA, diagramas sin procedencia confirmada y ejemplos específicos de Ford Territory 2025/híbrido, Toyota Tacoma, Buick Envision, Yamaha WR155, Italika DM150 y Honda Africa Twin 2022.
- **Criterio:** no publicar imágenes con advertencia IA como autoridad técnica; no generalizar diagramas/fotos de un modelo a otros; no añadir imágenes sin validar fuente OEM, variante, legibilidad, derechos y correspondencia con el texto. Las tres referencias repetidas se mantienen sin deduplicar hasta confirmar su función contextual.
- **Pendiente:** construir la matriz individual de decisión de los 31 medios y cotejar los ejemplos de fusileras/BCM/relés con documentación OEM verificable. No se modifica HTML, CSS, JS ni assets en esta fase.


### Cierre lote 7 — auditoría visual de medios Parte V (2026-12-05)
- **Estado:** COMPLETADO para inventario, trazabilidad y decisión de publicación; sin cambios de producción.
- Se verificó la matriz existente `Matriz_imagenes_Parte_V.md`, que documenta los 31 medios únicos, sus 34 contextos, las tres referencias repetidas y las decisiones individuales.
- Se confirma: image13 se excluye como lámina compuesta y se conservan los iconos lock/unlock individuales; image14 ya está integrada como `m7_testigo_motor.webp`; image24 reutiliza `warning_icon.png`; los cuatro QR están integrados como embeds, con HTTP 200/frame cargado/playerReady, pero sin certificar reproducción completa.
- Las demás figuras específicas de vehículos, diagramas con advertencia IA, medios sin procedencia/licencia confirmada y ejemplos sin validación OEM permanecen retenidos. No duplicar ni sustituir assets existentes.
- **Resultado:** la auditoría de medios de Parte V no bloquea la siguiente fase textual. La matriz conserva sus restricciones de publicación.

### Lote 8 — paridad textual de documentos Word/PDF (inicio 2026-12-05)
- **Fase:** cotejo textual actualizado contra el HEAD real, priorizando Parte V y sus destinos M2/M4/M7, seguido por las partes y módulos restantes.
- El archivo `word_html_parity.tsv` del artefacto `fuentes-texto-trazabilidad` fue generado antes de los cambios recientes y sus estados POSIBLE_OMISION/REVISAR_PARAFRASIS son candidatos, no omisiones confirmadas.
- **Criterio:** volver a comprobar cada bloque contra el HTML actual; conservar procedimientos y términos fuente; no duplicar; no trasladar pruebas exploratorias de corte ni asignaciones de pines/colores sin validación OEM; documentar diferencias ambiguas en vez de completarlas por suposición.
- **Siguiente paso:** revisar los bloques de Parte V por sección, comparar contra M2/M4/M7 y registrar omisiones reales, paráfrasis correctas, contenido obsoleto o contenido que requiere confirmación técnica.


### Lote 8 — auditoría textual Parte V/VI y destinos M2/M4/M7 (2026-12-05)
- M7 7.2.2 ya cubre apertura con vehículo apagado/encendido, no unir señales directamente y usar relé conmutador cuando corresponda. Falta precisar tipos de señal, ubicaciones documentales orientativas y compatibilidad con salida UNLOCK de alarma postventa.
- M2 2.4 describe el BCM como «Fuente ideal de señales de seguros», afirmación demasiado general. Se corregirá: algunos BCM gestionan cierre centralizado, pero no son punto de conexión universal ni deben intervenirse sus alimentaciones o líneas de datos.
- M7 7.5 ya contiene nomenclaturas de bomba/ignición, temporización y criterios no invasivos. Se ampliará con el criterio relé de mando vs circuito de potencia, diferencia entre señal BCM y alimentación del módulo, y variantes Push Start.
- Se excluyen pruebas de corte exploratorias, aplicar señales a conductores desconocidos, probar CDI/BCM con motor en marcha, desconectar sensores/forzar pestillos y asignaciones de color/pin sin documentación OEM.
- Backups previos: M2 SHA `4f835def9349abb5af26a8db0d4ab90b5cd5ceb3`; M7 SHA `4f108d2c9cff31db47c40350a25ce4f1532ab2e6`, guardados como `modulo2_lote8.html.bak` y `modulo7_lote8.html.bak`.
- Siguiente: implementar aclaraciones acotadas, comparar contra backups y ejecutar QA completo.


### Lote 8 — implementación puntual M2/M7 (2026-12-05)
- M2 2.4: se elimina la afirmación universal de que el BCM es «fuente ideal» de señales de seguros y se aclara su gestión condicional del cierre, con consulta OEM y exclusión de CAN/LIN/alimentación general.
- M7 7.2.2: se documentan señales negativas, positivas, resistivas y multiplexadas; ubicaciones documentales orientativas; compatibilidad de alarma postventa mediante salida UNLOCK dedicada y documentada.
- M7 7.5: se incorpora criterio conceptual de mando de relé vs potencia, advertencia de fusibles/relés compartidos y diferencia entre señal de control BCM y alimentación general. Push Start explicita variantes de uno o varios conductores sin pruebas por aplicación de tensión.
- Backups exactos previos: M2 `4f835def9349abb5af26a8db0d4ab90b5cd5ceb3`; M7 `4f108d2c9cff31db47c40350a25ce4f1532ab2e6`.
- Blobs modificados: M2 `114b1b08eaabbf52754737103224598bab58ec37`; M7 `d1b7ef798978879a17c8c863e2d85d8d0c896bfc`.
- **Estado:** implementación preparada; Code Review y QA pendientes.


### Cierre lote 8 — M2/M7 (2026-12-05)
- Estado: COMPLETADO. Commit funcional `130e6fd37fa5860778535e197dd990ac0ad96f0e`.
- M2 2.4 corrige la afirmación universal sobre BCM; M7 7.2.2 amplía señales y ubicaciones de apertura y salida UNLOCK postventa; M7 7.5 precisa relé/fusible, BCM y Push Start.
- Backups exactos previos: M2 `4f835def9349abb5af26a8db0d4ab90b5cd5ceb3`; M7 `4f108d2c9cff31db47c40350a25ce4f1532ab2e6`. Code Review favorable.
- QA: HTML5 0 errores/0 warnings (154 info); CSS 0 errores; responsive 136/136 PASS, 0 incidencias; navegación/teclado PASS; axe 26 escaneos, 0 violaciones y 0 críticos/serios. Incomplete en leyendas M2 e iframes M7, además de M8/M10/M12. Estado global axe REVIEW, no certificación WCAG. Pages build SUCCESS.
- **Siguiente:** lote 9, cotejo Parte VI 6.5.6–6.10.

### Lote 9 — auditoría Parte VI (inicio 2026-12-05)
- 6.5.6: restricciones de vehículos especiales ya cubiertas por M9 9.1/9.3.
- 6.6: terminales remachables y empalmes tipo T cubiertos por M4.
- 6.7: positivo constante/Sleep Mode cubiertos por M7 7.2.1. No migrar la cifra fija «10 A o superior» sin validar equipo, calibre y protección.
- 6.8: M7 cubre ACC/IGN/START, pero falta aclarar que la entrada IGN del GPS debe ser independiente del circuito interrumpido por el bloqueo y no desaparecer al activarlo.
- 6.9: apertura actualizada en lote 8; 6.10: antena y micrófono cubiertos por M2 2.3.2/2.3.3.
- Próximo cambio: añadir en M7 7.2.1 dimensionamiento de protección según fabricante y en 7.2.3 independencia de la entrada IGN.

 
### Lote 9 — implementación M7, Parte VI 6.7–6.8 (2026-12-05)
- **Auditoría:** M7 7.2.1 localiza alimentación positiva constante, pero no expresa el criterio de dimensionamiento del fusible según especificación del GPS y capacidad del conductor. M7 7.2.3 define IGN del vehículo, pero no separa expresamente la entrada IGN del GPS del tramo que se interrumpe mediante el bloqueo.
- **Requisito:** proteger la alimentación según fabricante/equipo y conductor, sin universalizar 10 A; dejar claro que la referencia IGN del GPS debe ser independiente del circuito de bloqueo y no perderse por la activación de este.
- **Alcance:** solo M7 7.2.1 y 7.2.3; conservar pasos y restricciones existentes. Sin asignar pines, colores, amperajes universales ni procedimientos de corte.
- **Respaldo exacto previo M7:** blob `d1b7ef798978879a17c8c863e2d85d8d0c896bfc`.
- **Estado:** implementación preparada; comparación, Code Review y QA pendientes.

 
- **Ampliación de auditoría lote 9:** Parte VI 6.8 incluye ubicaciones orientativas de IGN (tablero/odómetro, posapié del conductor, fusilera interna y arnés de infoentretenimiento) que no estaban descritas en M7. Se añade una lista breve como referencias no universales, condicionadas a diagrama OEM. Backup M7 previo a esta ampliación: blob `48386a484baf2c82f9b4015d03371945ea77b7a7`. QA de la primera implementación sigue en curso; ejecutar nuevamente tras este commit.

 
### Cierre de lote 9 — M7, Parte VI 6.7–6.8 (2026-12-05)
- **Estado:** COMPLETADO para implementación, Code Review y QA automatizado.
- **Commits funcionales/documentales:** `517dc0e93970afcbbbdcfa08ba057e3cc660ebad` (protección de alimentación e IGN independiente) y `4c01551198939f8a82161fdee448ca3f83666c5a` (ubicaciones orientativas de IGN).
- **Alcance:** M7 7.2.1 aclara dimensionamiento de fusible según especificación del GPS y capacidad del conductor, sin amperaje universal. M7 7.2.3 aclara que la entrada IGN del GPS debe ser independiente del circuito interrumpido por el bloqueo y añade ubicaciones orientativas sujetas al diagrama OEM.
- **Backups exactos:** M7 antes de lote 9 `d1b7ef798978879a17c8c863e2d85d8d0c896bfc`; M7 antes del addendum de ubicaciones `48386a484baf2c82f9b4015d03371945ea77b7a7`. Comparación de commits: solo tres párrafos añadidos en los dos bloques; sin eliminaciones ni cambios de procedimientos.
- **Code Review:** favorable; no se añaden pines, colores, calibres universales ni pasos de corte; no se recomienda desconectar batería.
- **QA final HEAD 4c01551:** HTML5 run `47457787409` SUCCESS, 154 informativos, 0 errores/0 warnings; CSS tinycss2 0 errores; responsive run `47457787462` SUCCESS, 136/136 PASS y 0 incidencias; navegación/teclado 200/200 PASS; axe 26 escaneos, 0 violaciones y 0 críticos/serios. Estado axe REVIEW por 7 incomplete en M2, M7, M8, M10 y M12 (M7 por iframe externo); no equivale a certificación WCAG global. Pages run `47457786533` SUCCESS.
- **Beta:** las verificaciones físicas y de lector de pantalla continúan pendientes según `Pruebas_Beta_Manual.md`; no bloquean este lote.
- **Siguiente:** continuar el cotejo textual global de los bloques aún no verificados de Partes I–IV, sin reabrir integraciones ya auditadas ni trasladar procedimientos/pinouts que requieren validación OEM.


### Lote 10 — Parte I §II.1.1–1.2: protocolo ante unidades obsoletas (2026-12-05)
- Estado: AUDITORÍA COMPLETADA; implementación pendiente.
- Hallazgo: M2 «Unidades Descontinuadas» solo define equipos retirados del catálogo. Falta el procedimiento de Parte I §II.1.2 para reportar a Central de Monitoreo y a un superior los equipos descontinuados con fallas de comunicación, reinicios constantes o daños físicos y gestionar su reemplazo por un modelo vigente.
- Alcance: un párrafo en M2 inmediatamente después de la definición existente. Sin agregar condiciones de garantía, responsables nominales, tiempos ni excepciones no documentadas.
- Cobertura revisada: M1 ya cubre presaberes, competencias, glosario y consulta de ubicación (equivalente editorial a «Ubicación (Pooling)»); M2 cubre modelos vigentes, funcionalidades, conexiones y pines con cautelas por variante. «Pooling» se conserva como ambigüedad terminológica de la fuente y no se fuerza.
- Auditoría: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE10-PARTEI.md; Plan: Plan_MAN-ELECTRICAL-CONTENT-102-LOTE10.md.
- Backup M2 previo: blob 114b1b08eaabbf52754737103224598bab58ec37, idéntico a M2 en HEAD a6e78b40a311dec379b512660ae2dff0f10a0132.
- Siguiente: insertar el párrafo acotado, comparar contra backup, Code Review y QA automatizado completo.

- **Implementación lote 10:** M2 incorpora el protocolo de reporte a Central de Monitoreo y a un superior y reemplazo por modelo vigente ante los síntomas especificados en Parte I §II.1.2. Diff y QA pendientes.

 
### Cierre lote 10 — Parte I / M2 (2026-12-05)
- Estado: **COMPLETADO** (implementación, Code Review y QA automatizado).
- Cambio: un párrafo en M2 «Unidades Descontinuadas» con reporte a Central de Monitoreo/superior y reemplazo por modelo vigente ante fallas de comunicación, reinicios constantes o daños físicos.
- Diff: 1 inserción, 0 eliminaciones. Backup M2: `114b1b08eaabbf52754737103224598bab58ec37`.
- QA HEAD `beef7a4`: HTML5 154 informativos/0 errores/0 warnings; CSS 0 errores; responsive 136/136; navegación 200/200; axe 0 violaciones/0 críticas-serias y 7 incomplete documentados; Pages SUCCESS.
- Beta físico/lector de pantalla siguen pendientes.
- **Siguiente:** retomar el cotejo de fuente en Partes I–IV para bloques sin auditoría previa.


### Lote 11 — Parte II §7–8: verificación de funciones eléctricas en M3 (2026-12-05)
- Estado: AUDITORÍA COMPLETADA; implementación pendiente.
- Hallazgo: M3 contiene las dos láminas con ejemplos de funciones, pero falta explicitar que las anomalías encontradas deben comunicarse al cliente, a un superior o al encargado y registrarse en la OT, conforme a Parte II §7.
- Alcance: un párrafo en «VI. Aspectos y funcionalidades», sin convertir los ejemplos en equipamiento universal ni añadir reparaciones/diagnósticos.
- Backup M3 previo: 31a34c1272da78ceb85c32c813a76628cc1856f4; SHA auditado 31a34c1272da78ceb85c32c813a76628cc1856f4.
- Auditoría/plan: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE11-PARTEII.md y Plan_MAN-ELECTRICAL-CONTENT-102-LOTE11.md.
- Siguiente: insertar párrafo, comparar backup, Code Review y QA.

- **Implementación lote 11:** M3 incorpora la instrucción de revisar las funciones eléctricas disponibles y comunicar/registrar anomalías en la OT. Diff y QA pendientes.


### Lote 12 — Parte III §2.2–2.3: distribución del arnés en M4 (2026-12-05)
- Estado: AUDITORÍA COMPLETADA; implementación pendiente.
- Hallazgo: M4 cubre tendido ordenado y ubicación de GPS, pero no la recomendación de planificar la distribución para evitar concentrar unidad, alimentación, conexiones, relé y botón de pánico en un único punto.
- Alcance: una nota breve en tendido/distribución, sin instrucciones de ocultamiento encubierto ni ubicaciones concretas.
- Backup M4: 384074acaf23c57fd5f9e322203ec141c1005c9f; SHA auditado 384074acaf23c57fd5f9e322203ec141c1005c9f.
- Auditoría/plan: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE12-PARTEIII.md y Plan_MAN-ELECTRICAL-CONTENT-102-LOTE12.md.

 
### Cierre lote 11 — Parte II / M3 (2026-12-05)
- Estado: **COMPLETADO** (implementación, Code Review y QA automatizado).
- Cambio: un párrafo en «VI. Aspectos y funcionalidades» con instrucción de revisar funciones disponibles, comunicar anomalías y registrarlas en OT.
- Diff: 1 inserción, 0 eliminaciones; backup M3 31a34c1272da78ceb85c32c813a76628cc1856f4.
- QA commit fc28b98: HTML5 154 informativos/0 errores/0 warnings; CSS 0 errores; responsive 136/136; navegación 200/200; axe 26 escaneos/0 violaciones/0 críticas-serias, REVIEW por incomplete; Pages SUCCESS.
- Siguiente: lote 12 M4 distribución del arnés, auditoría ya registrada en 8d19ac4.

- **Implementación lote 12:** M4 incorpora una nota de planificación para evitar concentrar unidad GPS, alimentación, conexiones, relé y botón de pánico en una sola zona o detrás de un panel. Diff y QA pendientes.


### Cierre MAN-ELECTRICAL-CONTENT-102 — lote 12 M4 (2026-12-05)
- **Estado:** COMPLETADO para implementación y QA automatizado.
- **Cambio:** una nota en «Distribución, tendido y protección del cableado» para evitar concentrar unidad GPS, alimentación, conexiones, relé y botón de pánico en una sola zona.
- **Backup exacto:** M4 `384074acaf23c57fd5f9e322203ec141c1005c9f`; blob final `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`.
- **Comparación:** una inserción, cero eliminaciones. Code Review favorable.
- **QA HEAD 76a2794:** HTML5 154 informativos/0 errores/0 warnings; CSS 0 errores; responsive 136/136; navegación/teclado 200/200; axe 26 escaneos/0 violaciones/0 críticas-serias, REVIEW por incomplete. Los jobs de Actions finalizaron SUCCESS.
- **Limitación:** no se ejecutó Pages en este commit; Beta física y lector de pantalla siguen pendientes.
- **Siguiente:** continuar auditoría de paridad textual de las Partes I–IV en bloques todavía no revisados.

## MAN-DEV-RESOURCE-EFFICIENCY-001 — reducir consumo de memoria durante el desarrollo
- **Fase:** mejora de proceso documental.
- **Estado:** norma incorporada; verificar su aplicación en sesiones posteriores.
- **Requisito:** minimizar descargas y procesamiento simultáneo de archivos y artefactos sin reducir cobertura ni calidad de QA.
- **Criterios:** consultas por ruta/rango; un archivo grande por vez; no descargar ZIP/artefactos voluminosos si bastan logs, resúmenes o metadatos; filtrar resultados antes de mostrarlos; limitar concurrencia a respuestas pequeñas; evitar repetir descargas de contenido sin cambios; procesar datos en bloques acotados.
- **Restricción:** no omitir pruebas ni declarar PASS sin evidencia. No cambiar el tamaño/retención de artefactos ni los workflows sin auditoría independiente.
- **Norma relacionada:** `Normas_repositorio.md`, sección «Gestión eficiente de memoria y artefactos».


### Lote 13 — Parte IV §5.5: ubicaciones del botón de pánico en M2 (2026-12-05)
- **Estado:** AUDITORÍA COMPLETADA — contenido ya cubierto; sin cambios productivos.
- **Resultado:** M2 §2.3.1 ya incluye las cuatro ubicaciones de Parte IV §5.5: debajo del volante, detrás de tapa/panel desmontable, base/lateral del asiento y consola central.
- **Causa del falso positivo inicial:** la lista está dividida en dos bloques `<ol>` separados por imágenes; la primera lectura solo abarcó el primer bloque.
- No crear backup ni editar M2. No se requiere Code Review ni QA de implementación.
- **Auditoría:** `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE13-PARTEIV.md`; **Plan:** `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE13.md`.
- **Siguiente:** continuar el cotejo de bloques todavía no verificados de Partes I–IV, sin reabrir secciones ya cubiertas.

### Lote 14 — Parte III §2.5: selección de cables y terminales en M4 (2026-12-05)
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- **Hallazgo:** M4 4.1 no explicita el criterio general de seleccionar el calibre del conductor según la corriente requerida ni el aislamiento adecuado. M4 4.3 y M5 ya cubren la compatibilidad del terminal y la selección de cavidad de herramienta.
- **Alcance:** un párrafo general en M4 4.1; no migrar calibres 16/22 ni color café como valores universales por falta de datos técnicos de carga, longitud, aislamiento y variante.
- **Backup M4:** pendiente de creación inmediatamente antes de editar.
- **Auditoría:** `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE14-PARTEIII.md`; **Plan:** `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE14.md`.
- **Siguiente:** crear backup, implementar párrafo, comparar, Code Review y QA.


- **Implementación lote 14:** M4 4.1 incorpora el criterio general de selección del calibre según corriente/especificaciones y aislamiento adecuado. No se migran los valores 16/22 ni color café sin validación técnica. Backup M4 `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`; diff preparado de dos líneas añadidas, cero eliminadas. Code Review/QA pendientes.


### Lote 15 — Parte IV §5.3 y §6.2–6.5: conexiones de relé y corte de ignición (2026-12-05)
- **Estado:** AUDITORÍA COMPLETADA; sin cambios productivos.
- **Hallazgo:** la fuente contiene asignaciones específicas de cables blanco/café a pines 85/30 sin identificar de forma suficiente modelo, variante de arnés, relé o diagrama OEM. También describe pruebas y cortes de ignición que no deben trasladarse como procedimiento general.
- **Decisión:** no migrar esos pasos hasta disponer de validación técnica específica. Mantener M7 7.2.3: confirmación documental y métodos no invasivos autorizados; no realizar cortes de prueba.
- **Auditoría:** `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE15-PARTEIV.md`; **Plan:** `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE15.md`.
- **Siguiente:** continuar el cotejo de bloques fuente aún no auditados, priorizando contenido que pueda trasladarse sin crear reglas eléctricas universales.


- **Cierre lote 14 (2026-12-05):** COMPLETADO para implementación, comparación, Code Review y QA automatizado. M4 4.1: 2 inserciones/0 eliminaciones; backup `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`. HTML5 154 info/0 errores/0 warnings; CSS 0; JS 3/3; responsive 136/136; navegación 200/200; axe 0 violaciones/0 críticas-serias (REVIEW por incomplete). Pages no ejecutado. Calibres 16/22 y color café no se universalizan.


### Hito de cotejo Partes I–IV (2026-12-05)
- Bloques revisados en Partes I–IV: cubiertos, completados o documentados como exclusiones técnicas justificadas. Lotes 1–15 mantienen trazabilidad.
- No reabrir los lotes cerrados ni duplicar contenido.
- **Siguiente etapa:** continuar cotejo de Partes V–VII y medios, contrastando con auditorías/lotes 4, 6, 8 y 9 ya registrados.


## MAN-UX-ACCORDION-AUTONEXT-001 — apertura progresiva de acordeones (2026-12-05)
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- **Hallazgo:** `main.js` solo alterna manualmente cada panel; no existe apertura automática del siguiente tema al alcanzar el final del panel actual.
- **Estructura:** 64 acordeones en M1–M12, todos emparejados con un panel adyacente; no se detectaron acordeones anidados.
- **Alcance:** implementar en `assets/js/main.js` el avance automático tras desplazamiento descendente del usuario y proximidad real al final del panel activo. Mantener apertura manual, paneles anteriores, foco, hash, historial, menú lateral y ARIA.
- **QA:** ampliar `scripts/qa/navigation-manual.cjs` con pruebas de no apertura prematura, avance al final, scroll ascendente, cierre manual, teclado, hash y móvil/escritorio.
- **Auditoría:** `Auditoria_MAN-UX-ACCORDION-AUTONEXT-001.md`; **Plan:** `Plan_MAN-UX-ACCORDION-AUTONEXT-001.md`.


- MAN-UX-ACCORDION-AUTONEXT-001 — implementación preparada: backups exactos main.js 86320c08cb439c053dff8c8008c7a2b435e1d559 y navigation-manual.cjs ef486ce9b2154f17c2c8f1bf0814e9a63753173f. Main.js y QA ampliados; no se modifica navigation.js/CSS. Code Review y QA pendientes.


- **MAN-UX-ACCORDION-AUTONEXT-001 — corrección:** QA detectó timeout solo en autoavance después de hash directo; la causa fue la generación asíncrona de IDs en navigation.js. main.js ahora re-sincroniza activeAccordion con requestAnimationFrame después de DOMContentLoaded. Backup 581d395838f54f126907b8beee23ee1f98d5afe1; QA rerun pendiente.


- **MAN-UX-ACCORDION-AUTONEXT-001 — COMPLETADA (2026-12-05):** autoavance al final del panel con intención de scroll descendente; preserva panel anterior, foco, hash, historial, navegación manual y ARIA. Code Review favorable. HTML5/JS/CSS SUCCESS; navegación 213/213; responsive 136/136; axe 26 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete). Sin despliegue Pages.


### MAN-CP-CHECKPOINT-ROLLING-2026-12-05 — compactación checkpoint (COMPLETADA)
- **Estado:** COMPLETADA conforme a Normas_repositorio.md (máximo 30 registros activos).
- Antes: checkpoint 254 registros (1 duplicado exacto); histórico 716 (2 duplicados exactos); cero solapamientos exactos entre ambos.
- Después: checkpoint 30 registros (29 recientes + 1 registro de mantenimiento); histórico 938 registros únicos; se trasladaron 224 registros y se preservaron las notas previas.
- Backups exactos: checkpoint 26a85923c77e975b0e8d747209a2c0544727c4a2; histórico 3dca831eaad5c36f50a73e66b938e7bf9fa934a5.
- Repeticiones de identificador MAN-CP con contenido diferente se conservan porque representan hitos distintos; solo se eliminaron bloques idénticos.
- **Siguiente etapa:** auditoría editorial/visual de M1–M12 conforme al plan del rediseño; pruebas Beta físicas siguen pendientes.


- **Ajuste del histórico (2026-12-05):** se añadió marcador MAN-CP-CHECKPOINT-ARCHIVE-2026-12-05 para delimitar el lote trasladado sin extender el último registro anterior. Activo: 30; histórico: 938 registros de trabajo + 1 marcador.


## MAN-UX-EDITORIAL-MOCKUPS-001 — patrón editorial M1–M12
- **Estado:** AUDITORÍA COMPLETADA; prototipo pendiente.
- **Alcance:** definir un patrón editorial compartido para los doce módulos sin reescribir contenido ni modificar todavía HTML de producción.
- **Hallazgos:** 12 H1, 55 H2, 93 H3, 22 H4, 154 IMG, 11 tablas, 99 listas y 64 acordeones. El CSS ya ofrece una base neutral y componentes reutilizables; las jerarquías varían por tema y no deben forzarse a conteos iguales.
- **Próximo:** crear mockup independiente en documentos/gestion/mockups/Mockup_Editorial_M1-M12.html y probar 390/768/1366, teclado, ARIA y overflow.
- **Documentos:** Auditoria_MAN-UX-EDITORIAL-MOCKUPS-001.md, Plan_MAN-UX-EDITORIAL-MOCKUPS-001.md y Matriz_editorial_M1-M12.md.


- **MAN-UX-EDITORIAL-MOCKUPS-001 — prototipo creado:** documentos/gestion/mockups/Mockup_Editorial_M1-M12.html. Sin cambios en módulos de producción. QA HTML5, axe y responsive/navegación preparado; ejecución pendiente.


- **MAN-UX-EDITORIAL-MOCKUPS-001 — ajuste QA:** la primera ejecución HTML5 pasó; navegación falló en el autoavance del prototipo. Se modificó el test para cerrar/reabrir el panel inicial y armar el estado activo por interacción real. Repetir QA; no se modificó lógica de producción.


- **MAN-UX-EDITORIAL-MOCKUPS-001 — COMPLETADA (2026-12-05):** prototipo independiente validado. QA run 47488536686: navegación 230/230, responsive 136/136, axe 28 escaneos/0 violaciones/0 críticas-serias. HTML5 run 47488083869: 0 errores. Comparación M1/M3/M8/M12 completada. Sin cambios productivos; Beta manual sigue pendiente.
- **Siguiente tarea:** MAN-UX-CONSOLE-101 — completar QA de trazabilidad de errores de consola en scripts/qa/visual-manual.cjs, inspeccionar artefacto y actualizar registros.


- **MAN-UX-CONSOLE-101 — instrumentación corregida:** todos los listeners responsive guardan texto/tipo/URL/línea/columna; incluye M1–M12, M5, mockups, presentaciones y embeds. Reporte JSON/Markdown clasifica el origen solo cuando la URL lo permite y verifica consistencia. Backup `94378a487cf0d1276518d47830455f197d0659a8`; nuevo blob `da877eb9152b07b767d2f25d2622b02a53797199`. QA pendiente.


- **MAN-UX-CONSOLE-101 — corrección de primer QA:** run 47518416195; navegación 230/230 y axe 28 escaneos/0 violaciones. Responsive terminó con `ReferenceError: consoleErrors is not defined` en el bloque de embeds M7. Se inicializaron los arreglos y se añadió listener con ubicación. Backup `da877eb9152b07b767d2f25d2622b02a53797199`; nuevo blob `2781b985cc6b0502ff0312c9c5774778d3b69d73`. Artefacto visual 243.8 MB no descargado; logs suficientes. QA rerun pendiente.


### MAN-UX-CONSOLE-101 — reejecución CI tras corrección M7 (2026-12-05)
- Run `47519066150`: responsive Chromium SUCCESS (136 ejecuciones, 0 incidencias); navegación/teclado SUCCESS (230/230); axe SUCCESS (28 escaneos, 0 violaciones/0 críticas-serias).
- Se elimina el ReferenceError del bloque especial M7. Artefacto visual (243,878,393 bytes) conservado en Actions, sin descarga local por eficiencia de memoria.
- Para completar aceptación de trazabilidad, se añade salida compacta de `consoleDiagnostics` al log CI y se repetirá el workflow; la clasificación del evento compute-pressure aún no se declara verificada.


### MAN-UX-CONSOLE-101 — CERRADA (2026-12-05)
- Run final `47520500769`: responsive 136 ejecuciones/0 incidencias; navegación/teclado 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias. Los tres jobs SUCCESS.
- Diagnóstico confirmado: único error console en producción M7/768, URL del reproductor externo `youtube-nocookie.com/.../player_embed_tcl.../base.js`, línea 5163, columna 0. Origen externo/otro; no es un error emitido por el documento local.
- Instrumentación de texto/tipo/URL/línea/columna disponible en todas las rutas del harness. Sin supresión de mensajes ni modificación del criterio de bloqueo. Sin cambios productivos.
- No se descargó el artefacto de ~244 MB: el log compacto contiene el diagnóstico necesario.
- **Siguiente:** continuar MAN-ELECTRICAL-CONTENT-102 con cotejo de Partes V–VII y medios, comparando primero los lotes 4, 6, 8 y 9 para evitar auditorías duplicadas.


### MAN-ELECTRICAL-CONTENT-102 — Lote 16 (2026-12-05)
- Cotejo de cierre de Partes V–VII contra M2–M9; reconciliados lotes 4, 6, 8 y 9 y auditorías de periféricos/medios para evitar duplicidad.
- Implementado en M4 §4.4.2 un criterio de verificación de indicadores del GPS según documentación del modelo y configuración del servicio. No se trasladan colores, tiempos ni secuencias LED universales.
- Las listas de fotografías Tracklink/ControlCar requieren cotejo con formularios/proceso operativo vigente antes de convertirse en obligación común.
- Auditoría: `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE16-PARTES-V-VII.md`; plan: `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE16.md`.
- Estado: cambio implementado; revisión estática favorable. No se repiten suites completas para esta inserción textual; validación automatizada selectiva pendiente.


### MAN-ELECTRICAL-CONTENT-102 — Lote 16, adenda fotográfica (2026-12-05)
- Confirmada en Parte VII §8.3 la lista diferenciada de evidencias Tracklink y ControlCar mediante el texto fuente extraído del artifact `15739955147`.
- Añadido M4 §4.4.7 con requisitos resumidos por servicio y protección de evidencia sensible. No se inventa el formulario ControlCar ni se publican identificadores, fotos o ubicaciones precisas.
- El repositorio es público: evidencia de IMEI/SIM, formularios y ubicación precisa del GPS/botón de pánico debe permanecer en canales internos autorizados y con acceso restringido.
- Estado: cambio implementado y revisado estáticamente; QA HTML5 puntual pendiente del workflow de este commit. No se ejecuta suite completa responsive/axe por una inserción textual.


### Cierre Lote 16 — MAN-ELECTRICAL-CONTENT-102 (2026-12-05)
- Parte VII §8.3 cotejada con la fuente primaria y resumida en M4 §4.4.7 para Tracklink y ControlCar; se protege la evidencia con identificadores, formularios y ubicación sensible debido a que el repositorio es público.
- HTML5 run `47522222484` SUCCESS: Nu HTML Checker 154 informativos, 0 errores/0 warnings; CSS tinycss2 0 errores.
- Lote 16 COMPLETADO para cotejo documental e implementación. Beta física/lector de pantalla y validaciones OEM de medios excluidos siguen pendientes de forma independiente. Artefacto visual ~245 MB no descargado.
- Integridad de rama: `53c1195` restauró el árbol completo tras detectar el error de base_tree en el commit intermedio `429b5b6`. Compare `7dc4b80...53c1195`: solo seis archivos modificados; `main` sin cambios.


## MAN-SOURCE-EXTRACT-IDEMPOTENCE-004 — corrección de integradores de extracción
- **Hallazgo:** run 47522222504 completó extracción e inventario (645 registros; 0 errores) pero falló en `integrar_st907_sin_pdf.py` porque el script esperaba una figura antigua que M11 ya no utiliza.
- **Corrección:** el integrador reconoce y conserva la figura de arnés actual `imagen st907_referencia_arnes2.png`; el workflow aplica el modo `[parity-only]` a ST-907, Dashcam y motocicletas para que una extracción de paridad no modifique módulos.
- **Auditoría:** `Auditoria_MAN-SOURCE-EXTRACT-IDEMPOTENCE-004.md`; **Plan:** `Plan_MAN-SOURCE-EXTRACT-IDEMPOTENCE-004.md`.
- **Estado:** COMPLETADA (2026-12-05). Run 47522657129 SUCCESS: py_compile/self-test PASS; extracción y mapeo SUCCESS; inventario 645 filas, 0 errores; paridad Word→HTML 35 bloques. Todos los integradores productivos SKIPPED en modo [parity-only], sin commits automáticos.


### Cierre global MAN-ELECTRICAL-CONTENT-102 — 2026-12-05
- Partes I–IV: lotes 1–15 completados. Partes V–VII: lote 16 completado y adenda fotográfica implementada en M4 §4.4.7.
- QA final: responsive run 47522222483 136/136 sin incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); HTML5 run 47522222484 154 info/0 errores/0 warnings; CSS 0 errores; Pages run 47522221647 SUCCESS.
- La migración general segura queda COMPLETADA. Los pinouts/cortes/diagramas específicos sin validación OEM, medios sin licencia/procedencia confirmada y pruebas Beta físicas/lector de pantalla quedan como seguimientos separados.
