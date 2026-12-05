# Checkpoint de continuidad — Manual

## Estado actual — 2026-12-05
- Repositorio: infogpstech/Manual.
- Rama de trabajo: redesign/manual-ux-2026-11-30. Rama protegida main sin modificaciones.
- Último HEAD verificado: `e8e5e15de9d8fd07cfe538b6a4f6c79411fac5d5`; `main` permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`. Prioridad vigente: implementar el contenido Word/PDF pendiente; pruebas locales limitadas a mockups e inspección manual, sin depender de GitHub Actions. Lote 17 M4 §4.5 micrófono implementado; Beta M11 mantiene aceptación manual pendiente.
- MAN-UX-ACCORDION-AUTONEXT-001 completado; autoavance, navegación 213/213, responsive 136/136 y axe sin violaciones críticas/serias.
- MAN-ELECTRICAL-CONTENT-102: migración documental general segura de Partes I–VII completada; las integraciones selectivas posteriores añaden medios y aclaraciones sin publicar procedimientos universales dependientes de modelo.
- Pruebas Beta físicas y validaciones con dispositivos reales siguen pendientes; no se declaran como ejecutadas por CI.
- Retención normativa: máximo 30 registros recientes en este archivo; registros anteriores preservados en checkpoint_historico.md.
- Estrategia de trabajo: priorizar implementación y trazabilidad de brechas reales de Word/PDF; pruebas locales solo con mockups e inspección manual focalizada. No esperar GitHub Actions. Lote 17: M4 §4.5, micrófono coordinado solo con titular/contratante; no divulgar el servicio a terceros ajenos al contrato. Estrategia RAM: leer rangos concretos, evitar artefactos grandes y eliminar temporales.

## MAN-CP-MAN-UX-ACCORDION-AUTONEXT-001 — inicio de fase 5 (2026-12-05)
- HEAD de inicio: `e8c903023671374a07e01e852f340e03ebdd8839`.
- `main.js` SHA `86320c08cb439c053dff8c8008c7a2b435e1d559`: toggles manuales, sin avance automático.
- `navigation.js` SHA `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`: TOC, hash, historial y foco; conservar.
- CSS SHA `92ea3ae1f91dc11f5332fb890a6c32c83a61618d`: paneles con overflow visible y scroll de documento.
- Conteo verificado: 64 acordeones en M1–M12, 64 paneles adyacentes, 0 anidados.
- Próximo: implementar avance automático solo tras intención de desplazamiento descendente del usuario y al aproximarse al final del panel activo; no abrir al hacer clic ni durante navegación hash programática.
- Preservar ARIA, teclado, hash/historial, panel lateral, apertura/cierre manual y posibilidad de dejar paneles anteriores abiertos. QA de navegación deberá comprobar todos los casos antes de cerrar.


## MAN-CP-MAN-UX-ACCORDION-AUTONEXT-001 — implementación (2026-12-05)
- HEAD auditado: 1797a57c5dae64f4ef1c8e282e0bdb907ddd638f.
- Backups exactos: main.js 86320c08cb439c053dff8c8008c7a2b435e1d559; navigation-manual.cjs ef486ce9b2154f17c2c8f1bf0814e9a63753173f.
- Main.js nuevo blob 581d395838f54f126907b8beee23ee1f98d5afe1; QA script nuevo blob 16575dedbcba958de622195913b01f3a254f74bc.
- Lógica preparada: autoavance por scroll descendente explícito, umbral cerca del final, sin apertura prematura, sin cascada, conserva panel anterior/foco/hash/history/ARIA y manual toggle.
- Pruebas añadidas a navigation-manual.cjs: no apertura al click, avance al final, foco/hash, no cascada, scroll ascendente, cierre manual, hash programático y PageDown.
- Próximo: commit de implementación con checkpoint, Code Review y QA completo.


## MAN-CP-MAN-UX-ACCORDION-AUTONEXT-001 — corrección de hash (2026-12-05)
- Primera QA run 47485332914: job de navegación falló en el caso de autoavance tras hash directo; el timeout ocurrió en la espera del segundo panel.
- Causa: IDs tema-mN-X creados de forma asíncrona por navigation.js después de la primera sincronización de main.js.
- Fix: segunda llamada requestAnimationFrame(activateFromHash) tras DOMContentLoaded. navigation.js permanece sin cambios.
- Backup main.js previo: 581d395838f54f126907b8beee23ee1f98d5afe1; nuevo blob: e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55.
- Próximo: commit con checkpoint y repetir los tres jobs QA; revisar cualquier nuevo fallo.


## MAN-CP-MAN-UX-ACCORDION-AUTONEXT-001 — cierre de fase 5 (2026-12-05)
- Commit de implementación: 8e444a9d1c9f1459f81c0d9532044a19bca98e31; corrección de hash: 4c8484958c338dd66a895e7657965647e4232a17.
- Code Review favorable. main.js original respaldado (86320c08cb439c053dff8c8008c7a2b435e1d559); backup previo al fix 581d395838f54f126907b8beee23ee1f98d5afe1. navigation-manual.cjs respaldado (ef486ce9b2154f17c2c8f1bf0814e9a63753173f).
- QA final: HTML5 154 informativos/0 errores; JS syntax PASS; CSS 0 errores; navegación 213/213; responsive 136/136, 0 incidencias; axe 26 escaneos, 0 violaciones/0 críticas-serias, REVIEW por incomplete.
- Primera falla de hash directo corregida mediante sincronización RAF después de IDs dinámicos; navigation.js/CSS sin cambios.
- Tarea MAN-UX-ACCORDION-AUTONEXT-001 COMPLETADA. Pages no ejecutado.
- **Siguiente tarea:** auditoría/mantenimiento de checkpoint.md según Plan_checkpoint.md y límites normativos de retención; conservar el histórico sin duplicados y mantener checkpoint compacto.


## MAN-CP-CHECKPOINT-ROLLING-2026-12-05 — compactación y archivo
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: d3609a906d09e975835c2ef27e83caf80c980499.
- Backups exactos previos: checkpoint.md 26a85923c77e975b0e8d747209a2c0544727c4a2; checkpoint_historico.md 3dca831eaad5c36f50a73e66b938e7bf9fa934a5.
- Conteo previo: 254 registros activos y 716 históricos. Se detectó 1 bloque exactamente duplicado en el checkpoint y 2 en el histórico; se conserva una sola copia de cada bloque idéntico. Repeticiones de MAN-CP con contenido diferente son actualizaciones distintas y se preservan.
- Resultado: 253 registros activos únicos; se trasladan los 224 más antiguos y se conservan los 29 más recientes. Se añade este registro: checkpoint activo queda en 30 registros.
- Histórico: 938 registros de trabajo (714 previos únicos + 224 trasladados) más 1 marcador de archivo = 939 encabezados; cero bloques exactamente duplicados con el checkpoint activo.
- No se descarta contenido: todo registro trasladado queda preservado en checkpoint_historico.md. La retención de 30 cumple Normas_repositorio.md.
- Próximo: auditoría editorial/visual M1–M12 conforme al plan; conservar Beta físico como pendiente hasta validación real.


## MAN-CP-MAN-UX-EDITORIAL-MOCKUPS-001 — inicio de auditoría editorial
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: 5c5b9fd0cedb3396b06c103799db752cf4bfae0b.
- Fase previa MAN-UX-ACCORDION-AUTONEXT-001 completada con navegación 213/213, responsive 136/136 y axe 0 violaciones.
- Auditoría estructural M1–M12: 12 H1; 55 H2; 93 H3; 22 H4; 154 imágenes; 11 tablas; 99 listas; 64 acordeones emparejados.
- CSS base existente: paleta neutral y tipografía system-ui, layout lateral responsivo, paneles/accordions, warning-box, control-table, img-container, image-sequence, inspection-image-pair, procedure-steps, source-image-figure y table-scroll.
- Hallazgo: el sistema base es consistente, pero los módulos varían en jerarquía y componentes editoriales especializados; no forzar conteos idénticos ni modificar contenido técnico. Crear primero un prototipo de referencia reutilizando CSS y componentes existentes.
- Próximo: crear Mockup_Editorial_M1-M12.html autocontenido en documentos/gestion/mockups, probar 390/768/1366, teclado, ARIA y overflow; no tocar HTML de producción hasta validar el patrón.


## MAN-CP-MAN-UX-EDITORIAL-MOCKUPS-001 — prototipo creado; QA pendiente
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: 8fe465f95d0efab5a9c0231826e1b7f4f7b68748.
- Prototipo creado: documentos/gestion/mockups/Mockup_Editorial_M1-M12.html. Reutiliza assets/css/style.css y assets/js/main.js; no carga navegación.js ni modifica módulos de producción.
- Componentes: introducción, acordeones, warning-box, pasos con medios, tabla accesible, figura con pie y secuencia horizontal; placeholders locales, sin recursos externos.
- QA ampliado: accessibility-manual.cjs incluye el prototipo; navigation-manual.cjs prueba 390/768/1366, overflow interno, recursos locales, autoavance y teclado; qa-html5-manual.yml valida el HTML.
- Backups: accessibility-manual.cjs 30eefa89f0c96fd86cd3dca515efcfdf0104658f; navigation-manual.cjs 16575dedbcba958de622195913b01f3a254f74bc; qa-html5-manual.yml 19fef7ba001d7b944bce1ba67bd7984e2e4bb881; checkpoint  cf582dcc5556a352f3a40d8837289536211d6390; histórico e1e15e30836433520948ef3f6893cb16468f55f6.
- Próximo: ejecutar las tres suites y corregir hallazgos antes de integrar patrones en producción.


## MAN-CP-MAN-UX-EDITORIAL-MOCKUPS-001 — ajuste del escenario de autoavance
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: 7106e7ccbf6c29c3c14cb443f3dc00a1df692e3a.
- QA run 47488083915: HTML5 SUCCESS (154 informativos, 0 errores; JS syntax PASS; CSS 0 errores). Navegación falló en el autoavance del mockup, timeout en el waitForFunction del segundo panel.
- Ajuste de QA: el primer panel está abierto por defecto; la prueba ahora lo cierra y vuelve a abrir manualmente para armar el acordeón activo, y después desplaza hasta el umbral. Esto elimina ambigüedad entre estado visual inicial y activación por usuario.
- No se modifica main.js ni el comportamiento de producción. Backup navigation-manual.cjs: 8708df6e59b82e54d4907cce875480f1312f44b4; nuevo blob: b2bae5dbbfdd9b0de43227aaa593a3e87124db56.
- Próximo: repetir navegación, axe y responsive; confirmar si el problema estaba en el escenario o en la lógica compartida.


## MAN-CP-MAN-UX-EDITORIAL-MOCKUPS-001 — cierre QA y continuidad
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: f629c8c9798a3fc1bd7dd3380b8fb2b54176e583.
- QA run 47488536686 SUCCESS: navegación/teclado 230/230; responsive 136/136, 0 incidencias; axe 28 escaneos, 0 violaciones y 0 críticas/serias. Nu HTML Checker run 47488083869: 0 errores; JS syntax PASS; CSS 0 errores.
- Comparación M1/M3/M8/M12 realizada. Auditoría M1–M12: cero imágenes sin atributo alt; tablas existentes dentro de regiones accesibles. 32 figuras sin figcaption (M3 4, M12 28) tienen alt descriptivo; no se añadieron pies redundantes.
- Sin cambios en módulos de producción. Prototipo editorial queda COMPLETADO en alcance automatizado. Beta manual y lector de pantalla siguen pendientes globales.
- Siguiente: MAN-UX-CONSOLE-101 — validar instrumentación de errores de consola, revisar artefacto y ejecutar suites.


## MAN-CP-MAN-UX-CONSOLE-101 — instrumentación completa; QA pendiente
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: 062aa92478446bcbb3d669747625b1aedca4d3b5.
- Se detectó una omisión en el primer cambio: el listener del recorrido productivo M1–M12 aún solo guardaba texto. Se corrige para que todos los listeners del harness capturen tipo, texto, URL, línea y columna disponibles.
- Cobertura: mockups M1–M10, M5 específico, páginas productivas M1–M12, presentaciones y embeds M7. El reporte JSON/Markdown muestra origen local/externo-otro/sin ubicación sin inferir cuando no hay URL.
- Se añade control de consistencia entre mensajes legibles y detalles; no se suprimen errores ni se altera el criterio de bloqueo. Sin cambios productivos.
- Backup scripts/qa/visual-manual.cjs: 94378a487cf0d1276518d47830455f197d0659a8. Blob corregido: da877eb9152b07b767d2f25d2622b02a53797199.
- Próximo: ejecutar CI responsive, navegación y axe; inspeccionar artefacto y confirmar procedencia del mensaje compute-pressure.


## MAN-CP-CONTINUIDAD-MANUAL-2026-12-05 — cierre de consola y avance de contenido
- Fecha: 2026-12-05. Rama: redesign/manual-ux-2026-11-30. Commit padre: 58a270aae6926ace73c8bc198c134940bb967b47.
- Run 47518416195: navegación 230/230 PASS; axe 28 escaneos, 0 violaciones/0 críticas-serias. Responsive terminó con ReferenceError en M7 porque consoleErrors/consoleErrorDetails no estaban declarados en el bloque especial de embeds.
- Corregido: arreglos declarados y listener `location()` conectado para M7. Backup `scripts/qa/visual-manual.cjs`: da877eb9152b07b767d2f25d2622b02a53797199. Blob corregido: 2781b985cc6b0502ff0312c9c5774778d3b69d73.
- Artifact visual de 243,781,426 bytes no descargado; logs identificaron la causa. Se evita cargar un ZIP de 243 MB en el contexto.
- Run 47519066150 SUCCESS: responsive 136 ejecuciones/0 incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias. Corregido ReferenceError de M7. Artifact visual 243,878,393 bytes conservado en Actions y no descargado para proteger memoria.
- Paso siguiente: añadir resumen compacto consoleDiagnostics al stdout CI y repetir workflow para verificar procedencia/origen; no atribuir compute-pressure sin esa evidencia.
- Cierre confirmado con run 47520500769: responsive 136/136 sin incidencias; navegación 230/230; axe 28 escaneos, 0 violaciones/0 críticas-serias. El único error de M7/768 procede de `youtube-nocookie.com/.../base.js`, línea 5163, columna 0: reproductor externo, no código local. MAN-UX-CONSOLE-101 cerrada; no se descargó artefacto de ~244 MB.
- Nueva norma registrada: priorizar inspección directa y mockups visuales; ejecutar QA automatizado selectivo/proporcional y evitar suites completas repetidas sin cambios relevantes, sin degradar cobertura ni calidad.
- Próximo: MAN-ELECTRICAL-CONTENT-102, cotejo de Partes V–VII y medios, evitando duplicar lotes 4, 6, 8 y 9.

- Continuidad iniciada: MAN-ELECTRICAL-CONTENT-102, lote 16, cotejo final Partes V–VII. Se reconciliaron lotes 4/6/8/9 y auditorías previas; se detectó y corrigió la omisión de comprobación general de indicadores LED en M4 §4.4.2, condicionada a la documentación del modelo/servicio. Requisitos fotográficos específicos por servicio quedan pendientes de cotejo operativo.



## Cierre de adenda fotográfica — validación puntual (2026-12-05)
- Run HTML5 `47522222484`, commit `53c1195183bddbd61fa5a035e60410cc669365e4`: Nu HTML Checker exit 0; 154 mensajes informativos, 0 errores y 0 warnings. CSS tinycss2: 0 errores.
- El job `html5-conformance` terminó SUCCESS. El alcance del validador incluyó index, M1–M12 y el mockup editorial.
- No se ejecutó una suite responsive/axe adicional para esta modificación exclusivamente textual. El workflow visual iniciado por el push no se usa como criterio de aceptación de esta adenda.
- Lote 16 queda COMPLETADO en su alcance documental y de validación HTML5; quedan aparte las pruebas físicas/Beta y las validaciones OEM de medios excluidos.
- Integridad del árbol: el commit intermedio `429b5b6` se creó con una base de árbol incorrecta y generó una instantánea incompleta. Se restauró inmediatamente con `53c1195`, usando el árbol completo de su padre. La comparación entre `7dc4b80` y `53c1195` confirma únicamente seis archivos modificados; todos los demás archivos del repositorio están presentes. La rama `main` no fue modificada.

- MAN-SOURCE-EXTRACT-IDEMPOTENCE-004: run 47522222504 extrajo texto/medios con 0 errores (645 registros), pero el paso ST-907 falló por buscar una figura antigua de M11. Se corrigió el integrador para conservar la figura vigente y se extendió `[parity-only]` a ST-907/Dashcam/motocicletas. Validado en run 47522657129 SUCCESS: py_compile/self-test PASS; extracción, mapeo e inventario 645 filas/0 errores; paridad 35 bloques; integradores productivos SKIPPED en [parity-only]. Sin cambios productivos ni commits automáticos.

- MAN-ELECTRICAL-CONTENT-102: cierre global para migración documental general segura. Partes I–IV (lotes 1–15) y V–VII (lote 16 + adenda fotográfica) completados. QA run 47522222483: responsive 136/136 sin incidencias, navegación 230/230, axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); HTML5 run 47522222484: 154 info/0 errores/0 warnings, CSS 0; Pages 47522221647 SUCCESS. Artefacto visual ~245 MB no descargado. OEM/licencias de medios y Beta física/lector de pantalla permanecen independientes.

- Beta manual actualizado con comprobaciones M4 §4.4.2, §4.4.6 y §4.4.7: LED según modelo/servicio, canal autorizado para evidencias y separación de listas Tracklink/ControlCar; verificación explícita de que no se publiquen identificadores ni ubicaciones sensibles.



## MAN-CP-MAN-UX-DASHCAM-ALT-016 — inicio de corrección de textos alternativos M12 (2026-12-05)
- HEAD de inicio: `76486046a53bcaee136f020ca1d81ee898e95557`; commit documental de inicio: `f68d20688aec8abd990f049a127d7e30e42780f0`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificaciones.
- Se recuperó la observación pendiente de la auditoría MAN-UX-DASHCAM-AI-010 sobre alts genéricos de M12. Inspección visual individual de siete assets publicados y cotejo con sus contextos HTML.
- M12 blob previo exacto: `ca4d3f54a7c9c7bfc68d62d8b1e3b081f00bb504`. Assets y blobs registrados en `Auditoria_MAN-UX-DASHCAM-ALT-016.md`.
- **Implementación aplicada:** se reemplazaron exclusivamente los siete atributos `alt` por descripciones visuales específicas de accesorios, unidad/cables, cámaras opcionales, esquema de habitáculo, caja de fusibles, camión y formulario.
- Comparación normalizada del HTML contra el respaldo: PASS; al normalizar los valores `alt`, ambos archivos son idénticos. No cambian rutas, bytes de assets, texto técnico, orden, estructura, estilos ni IDs.
- **QA y Code Review:** pendientes; el formulario conserva sus bytes y los datos visibles no se reproducen en el alt. Sigue pendiente confirmar si sus valores son ficticios; anonimización fuera del alcance.
- Próximo: validar HTML5/atributos y realizar Code Review; después actualizar cierre y continuar la siguiente tarea editorial prioritaria.


## MAN-CP-MAN-UX-DASHCAM-ALT-016 — QA parcial y continuidad (2026-12-05)
- Commit de implementación: `bbf4f49c6fd76f45a8f4785f8872612f71ba7404`; módulo M12 blob `cc86bef92d66350584dc2773e73c80df85420d81`.
- Code Review interno favorable: siete descripciones concisas y visualmente respaldadas; no se reproducen valores del formulario ni se infieren funciones eléctricas.
- HTML5 run `47523880589` SUCCESS: Nu HTML Checker exit 0, 154 mensajes informativos, 0 errores y 0 warnings; JS syntax PASS; CSS tinycss2 0 errores.
- Navegación/teclado run `47523880703`: 230/230 PASS. axe-core: 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios; estado REVIEW por comprobaciones incompletas.
- Pages run `47523880259` SUCCESS (build/deploy).
- Responsive Chromium run `47523880703` SUCCESS: 136 ejecuciones, 0 incidencias. MAN-UX-DASHCAM-ALT-016 queda COMPLETADA en su alcance automatizado.
- Los siete assets mantienen sus SHA originales; diff normalizado confirma solo siete atributos alt. Datos de formulario con apariencia personal/vehicular quedan pendientes de confirmar como ficticios o anonimizar por tarea independiente.
- Cierre MAN-UX-DASHCAM-ALT-016: HTML5, JS/CSS, navegación 230/230, responsive 136/136, axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete) y Pages SUCCESS. Beta física/lector de pantalla y confirmación de anonimización del formulario siguen como seguimientos independientes.
- MAN-IMG-GROUP-ORDER-004: implementación aplicada en commit `25df091a59d48c18541ad0cc6c5886837009a4c1`; HTML5 run `47524748899` SUCCESS; Chromium run `47524748894` en ejecución.



## MAN-CP-MAN-IMG-GROUPS-AUDIT-003 — cierre de revisión visual de grupos (2026-12-05)
- HEAD de revisión: `25df091a59d48c18541ad0cc6c5886837009a4c1`; commit de registro: `8da307812e7e4acce9855a368a7db2f08adce5d3`.
- `assets/js/image-layout.js` crea dinámicamente `.image-sequence` a partir de `.img-container` consecutivos dentro de `.text-block` y `.panel`; añade región accesible, nombre contextual, foco y hint móvil.
- Revisión visual de M2/M3/M4/M5/M7 completada; M1/M6/M8/M9/M10/M11 no contienen secuencias adyacentes de este tipo.
- M2 cuatro grupos coherentes; el orden invertido de IMAGEN 1/2 y 3 se corrigió en MAN-IMG-GROUP-ORDER-004.
- M3 tres secuencias coherentes: materiales 1–3; collages de funciones 14/15; interior 16–19. El grupo 14/15 mide 924 px frente a 914 px disponibles (10 px de scroll interno); visualmente los collages son complementarios y el texto sigue legible, por lo que se conserva altura 260 px. El par exterior 21/22 usa wrapper propio y cabe en escritorio; el scroll móvil es intencional.
- M4 cuatro grupos coherentes; M5 siete grupos coherentes; M7 tres grupos coherentes. No se detecta otra inversión de orden que justifique cambios. No se modifica CSS/JS.
- **QA del commit M2:** HTML5 SUCCESS; responsive 136/136 sin incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- **Estado:** COMPLETADA para revisión manual y QA disponible.

## MAN-CP-MAN-IMG-GROUP-ORDER-004 — cierre de corrección de orden de figuras M2 (2026-12-05)
- Commit de implementación: `25df091a59d48c18541ad0cc6c5886837009a4c1`; commit de registro: `8da307812e7e4acce9855a368a7db2f08adce5d3`; rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Backup M2 exacto: `f26444e986c28532dacdcf0010fe2d1fd0aee89d`.
- **Implementación:** en M2 §Serie GV300, orden corregido a `_5.png` (IMAGEN 1/2) → `_6.png` (IMAGEN 3), conforme al DOCX fuente.
- **Diff:** al retirar ambos bloques, el resto de M2 es idéntico; los 18 src y alt se conservan; solo cambia la posición de los dos contenedores.
- **Code Review:** favorable; orden comprobado contra el texto fuente y rótulos visibles.
- **QA:** HTML5 run `47524748899` SUCCESS; responsive run `47524748894` SUCCESS (136 ejecuciones, 0 incidencias); navegación/teclado 230/230 PASS; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages run `47524748851` SUCCESS.
- **Estado:** COMPLETADA para implementación, revisión y QA automatizado.


## MAN-CP-MAN-UX-011 — cierre visual y transferencia a Beta (2026-12-05)
- Commit CSS: `3db59fae5f5de79bc38a9d251189adcbfa6272da`; commit de cierre documental: `3bb0e43d20608dcad064079306870f5d32050c42`.
- Capturas finales artifact `qa-navigation-manual-207.zip`, ID `15935029682`: 360/768/1366 muestran el título en dos líneas centradas.
- HTML5/CSS SUCCESS; navegación 230/230; responsive 136/136, 0 incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- MAN-UX-010/011 cerradas para implementación y QA automatizado. Prueba física y lector de pantalla quedan en Beta.
- `Pruebas_Beta_Manual.md` actualizada con comprobación específica de portada y orden de figuras M2.


## MAN-CP-MAN-UX-012 — completar matriz responsive de ocho anchos (2026-12-05)
- HEAD de inicio: `4ff2913d889250c56802da7136e863bfcb94c708`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- QA actual de M1–M12: responsive 136/136 PASS (run `47526513791`), con siete anchos productivos `[320,375,390,768,851,1280,1366]`.
- La matriz de `MAN-UX-012` requiere `[320,360,390,430,768,850,1024,1440]`; se autoriza sustituir la lista por los ocho anchos requeridos; aumenta la cobertura productiva de 84 a 96 ejecuciones y el total de 136 a 148 (+12).
- Backup exacto de `scripts/qa/visual-manual.cjs`: blob `4d688ddb549ef42890f671980ce3af92d99b79e7`.
- Alcance: cambiar solo `PRODUCTION_WIDTHS` y los dos checks que consideran 1366 como escritorio para que usen 1440. No modificar VIEWPORTS de mockups, presentaciones ni embeds.
- **Implementación aplicada:** `PRODUCTION_WIDTHS` actualizado a `[320,360,390,430,768,850,1024,1440]`; los dos checks de hint desktop pasan a 1440. No se modifica VIEWPORTS de mockups, presentaciones ni embeds.
- Comparación contra backup `4d688ddb549ef42890f671980ce3af92d99b79e7`: PASS; diff limitado a la lista y dos comparaciones desktop.
- **QA:** pendiente; total esperado 148 ejecuciones.## MAN-CP-MAN-UX-CSS-103 — auditoría de validación CSS formal (2026-12-05)
- HEAD de inicio: `649afd04ed4a73a516e20a10e3442768b0e935af`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificaciones.
- Tarea: MAN-UX-CSS-103, cerrar brecha de validación CSS en UX013-B sin reformatar ni alterar estilos productivos.
- Auditoría: `assets/css/style.css` (blob `68ce91ef7a76ef094f92082922e594f37addf151`, 24,341 bytes/372 líneas) es la única hoja de estilos en `assets/css/`. El workflow `qa-html5-manual.yml` solo usa tinycss2 para parseo sintáctico; no ejecuta reglas semánticas CSS.
- Respaldo exacto del workflow: `d041a1f1f4fbf8f9e9847498d77a9b408c266265`. No se modifica producción en esta fase.
- Alcance propuesto: integrar validación Stylelint acotada a errores objetivos (propiedades, at-rules, media features, pseudo-selectors, funciones/unidades desconocidas, hex inválidos y declaraciones duplicadas), sin reglas de formato, orden o estilo.
- Próximo: crear config QA aislada y workflow; ejecutar CI; corregir únicamente defectos reales y estrictamente necesarios; actualizar UX013 y Beta según resultados.


## MAN-CP-MAN-UX-CSS-103-R1 — corregir captura del reporte Stylelint (2026-12-05)
- Commit de integración inicial: `335b5d63e79c20fa215574f55ff73273ff3dd29e`; workflow run `47540704965`, job `145738096227`.
- Stylelint se ejecutó contra `assets/css/style.css`, pero la salida JSON llegó por stderr mientras el workflow solo redirigía stdout. El parser intentó leer archivo vacío y falló.
- Defecto adicional: después del fallo del parser se ejecutó `exit $code` con el código 0 de Stylelint, ocultando el fallo de procesamiento. El job quedó SUCCESS sin interpretar el resultado.
- Evidencia: logs muestran JSON válido de Stylelint con `errored=false` y `warnings=[]`, pero parser JSON lanzó `JSONDecodeError`. No se certifica aún el resultado.
- Respaldo workflow: blob `b551ad2c011621a854636914a8020220dccdbcbf`; config: `a0563fda83462f8d862db655f7523fbd4cbc057d`.
- Próximo: capturar stdout y stderr por separado, seleccionar JSON válido, fallar si no se puede interpretar y propagar código del linter/parser; repetir CI.


## MAN-CP-MAN-UX-CSS-103 — cierre de validación semántica CSS (2026-12-05)
- Commit de integración corregida: `45f342eb21c7e3fe77afe39553f33aaeb4d8048e`; run HTML5 `47540902420`, job `145738712617` SUCCESS.
- Stylelint 16 con nueve reglas objetivas: `files=1 warnings=0 invalid_options=0 parse_errors=0 stylelint_exit=0`.
- Captura corregida: stdout/stderr separados, JSON leído desde el canal válido; parser falla explícitamente si no hay JSON; errores del linter, opciones y parser CSS propagan fallo al job. La incidencia del primer intento queda registrada y resuelta.
- Nu HTML Checker: exit 0, 154 informativos, 0 errores/0 warnings. JavaScript `node --check` 3/3 PASS. tinycss2: 0 errores de sintaxis.
- CSS productivo intacto; no se necesitaron excepciones ni reformatos. Code Review favorable de config/workflow y manejo de errores.
- Próximo: verificar Pages del commit; actualizar Plan UX013; continuar únicamente con verificaciones manuales Beta pendientes, sin repetir suites automatizadas sin cambios.


## MAN-CP-MAN-UX-JS-104 — auditoría de lint estático JavaScript (2026-12-05)
- HEAD de inicio: `b0e0c5d654f739252ce214adecde5ffecf60f6db`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios.
- MAN-UX-CSS-103 cerrada: Stylelint 1 archivo, 0 warnings; tinycss2 0; Nu HTML 0 errores/0 warnings; JS `node --check` 3/3; Pages run `47540901596` SUCCESS.
- UX013-B conserva brecha: los tres scripts tienen comprobación sintáctica con `node --check`, pero no lint estático JavaScript con reglas de errores objetivas.
- Inventario: `main.js` blob `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55` (6,899 bytes/215 líneas); `navigation.js` blob `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf` (19,758 bytes/456 líneas); `image-layout.js` blob `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca` (4,348 bytes/112 líneas).
- Respaldo workflow: `f11cf660194dc2983fd0ba0439565278afd0eeee`. Sin cambios de producción en esta fase.
- Alcance: añadir ESLint temporal a CI con reglas de defectos objetivos; declarar explícitamente globals de navegador usadas; no aplicar formato ni cambios automáticos.
- Próximo: auditar globals/compatibilidad, integrar configuración aislada, ejecutar CI y corregir únicamente errores reales.


## MAN-CP-MAN-UX-JS-104-R1 — completar globals del navegador en ESLint (2026-12-05)
- Commit de integración inicial: `df67a78cba10f5f1bb54d9ebb186d6addcda1747`; workflow run `47541219512`, job `145739692118`.
- Stylelint y tinycss2 completaron correctamente; ESLint ejecutó los tres archivos y detectó solo dos referencias globales faltantes en `navigation.js`: `CSS` línea 178 y `DOMParser` línea 344.
- Inspección de código confirma que son APIs estándar del navegador usadas como `CSS.escape()` y `new DOMParser()`; no son variables locales ni errores productivos.
- Reporte: 3 archivos, 2 errores no-undef, 0 warnings, 0 errores fatales. No se modificó JS productivo.
- Próximo: declarar únicamente ambos globals como readonly en configuración ESLint y repetir workflow.


## MAN-CP-MAN-UX-JS-104 — cierre de lint estático JavaScript (2026-12-05)
- Commit de configuración final: `70394239fe358ab977a184fdc3d8a57ecdc62f65`; workflow run `47541337201`, job `145740059037` SUCCESS.
- ESLint 9 en `main.js`, `navigation.js`, `image-layout.js`: 3 archivos, 0 errores, 0 warnings, 0 errores fatales. Se declararon únicamente los globals del navegador usados, incluidos `CSS` y `DOMParser` tras revisión de sus usos.
- No se modificaron scripts productivos. Code Review favorable de configuración y reglas objetivas; sin formato ni autofix.
- Stylelint: 1 archivo, 0 warnings/opciones inválidas/parse errors. tinycss2: 0 errores. Nu HTML Checker: 154 info, 0 errores/0 warnings. `node --check` 3/3 PASS.
- Pages del commit `70394239fe358ab977a184fdc3d8a57ecdc62f65` sigue en ejecución al registrar este checkpoint.
- Próximo: confirmar Pages; continuar revisión de accesibilidad manual/Beta, que no puede certificarse mediante CI.


## MAN-CP-MAN-UX-A11Y-105 — hacer accionable el resumen de axe incomplete (2026-12-05)
- HEAD de inicio: `86f93f3b8e715888bb4e6aaf673a955a1fe99a2f`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` intacta.
- MAN-UX-CSS-103 y MAN-UX-JS-104 completadas en QA automatizado; UX013 sigue abierta por revisión manual de accesibilidad/Beta.
- Auditoría del harness `scripts/qa/accessibility-manual.cjs` (blob `64752b7eb453a7d236cddd6e73cd1530e1df124d`): el reporte conserva `incompleteRules` en JSON, pero el resumen final concatena `report.scans` (array) en vez de `report.scans.length`, por lo que el log muestra `[object Object]` repetidos. El Markdown solo muestra el conteo por scan, no enumera las reglas incomplete.
- Alcance: corregir resumen del conteo y agregar un resumen agregado de reglas incomplete por ID, páginas, anchos y nodos, manteniendo los detalles completos en JSON. No cambiar criterios de aceptación ni ignorar findings.
- Próximo: implementar, ejecutar QA de accesibilidad y revisar el resumen en logs; mantener explícito que axe incomplete requiere revisión manual.


## MAN-CP-MAN-UX-A11Y-105-R1 — corregir sintaxis del resumen axe (2026-12-05)
- Commit del cambio: `7c2e0a3b4199a12aa09b4d2bfec9d590aae1aa48`; workflow run `47541663899`, job `145741062546`.
- La suite de accesibilidad falló al cargar `accessibility-manual.cjs`: `SyntaxError: Invalid or unexpected token` en el log final. El bloque de resumen insertó dos instrucciones console.log separadas por la secuencia literal `\\n` fuera de una cadena, no por un salto de línea JavaScript.
- No se llegó a ejecutar axe; no hay resultado nuevo de accesibilidad. No afecta código productivo.
- Backup exacto: blob `3ddcf7f644d0718a1ba378d77536b296aee3b537`.
- Próximo: separar correctamente las dos instrucciones, validar sintaxis con node --check y repetir workflow.


## MAN-CP-MAN-UX-A11Y-105 — cierre del resumen accionable axe (2026-12-05)
- Commit de implementación: `2c877ff929fae248d8d3041c4c6e2ba145f15887`; workflow run `47541808858`, job axe `145741521149` SUCCESS.
- Corrección: el resumen usa `report.scans.length` y agrega reglas incomplete por ID, páginas, anchos y nodos; conserva el detalle por nodo en JSON y lo refleja en Markdown.
- Resultado: `AXE REVIEW: 28 escaneos, 0 violaciones, 0 críticas/serias`. Incomplete: `color-contrast` en M10/M12/M2/M8/editorial-mockup, anchos 390/1366, 36 nodos; `frame-tested` en M7, anchos 390/1366, 8 nodos.
- El primer intento de este cambio falló por SyntaxError en el script; se corrigió la secuencia de salto de línea y el rerun confirmó sintaxis y ejecución. Sin cambios productivos.
- Navegación/teclado del mismo run: SUCCESS. Responsive del run `47541808858` sigue en ejecución al registrar este checkpoint.
- Próximo: revisar resultado responsive; transferir a Beta el lector de pantalla, el iframe M7 y el prototipo editorial; no declarar WCAG global.



## MAN-CP-MAN-UX-A11Y-105 — cierre de QA responsive y publicación (2026-12-05)
- HEAD base verificado: `d41ec49041b281d682df5402d946cb795b0676f6`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin modificaciones.
- QA visual run `47541808858`: axe job `145741521149` SUCCESS (28 escaneos, 0 violaciones, 0 críticas/serias; REVIEW por incomplete); navegación/teclado job `145741521361` SUCCESS; responsive job `145741521405` SUCCESS.
- Pages build/deploy run `47542200843` SUCCESS sobre HEAD `d41ec49041b281d682df5402d946cb795b0676f6`.
- MAN-UX-A11Y-105 queda cerrada para resumen y validación automatizada; UX013-E sigue abierta para lector de pantalla real, revisión visual del prototipo editorial y reproductor externo M7. Beta física sigue pendiente.
- No se descargaron artefactos grandes ni se modificó código productivo en este cierre.
- Próximo: continuar tareas abiertas no bloqueadas del registro; no repetir suites completas sin cambios relevantes.



## MAN-CP-MAN-EDITORIAL-GPS-COMMANDS-001 — cierre verificado (2026-12-05)
- HEAD de inicio: `91f344b289b4b3e9946c6e68c4f8df6887226813`; rama de trabajo `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificaciones.
- Implementación original en commit `77b3320e5c31fe84950c327c3a074159463a5ec0`: retiro exclusivo del bloque de configuración SMS y comandos AT no universales de M1.
- Revisión del HEAD actual: M1 conserva continuidad entre «Diferenciación de Usos» y «GPS vs. Rastreador»; definiciones generales IMEI/ICCID y contenido posterior permanecen. Búsqueda literal en M1–M10: 0 ocurrencias de `AT+APN`, `AT+SERVER`, `AT+REPORT` y «Configuración vía SMS».
- QA del commit de implementación: workflow Chromium run `47135012339` SUCCESS; axe, navegación/teclado y responsive SUCCESS. Regresión posterior: Nu HTML Checker run `47522222484` SUCCESS (0 errores/0 warnings); QA visual run `47541808858` SUCCESS; Pages run `47542200843` SUCCESS.
- Auditoría y plan actualizados para corregir su estado contradictorio. MAN-EDITORIAL-GPS-COMMANDS-001 COMPLETADA. Sin cambios productivos adicionales en este cierre.
- Próximo: revisar la tarea Beta M11 y los demás pendientes manuales sin simular pruebas de navegador/dispositivo.


## MAN-CP-MAN-BETA-TESTS-M11-001 — reconciliación de alcance (2026-12-05)
- HEAD de inicio: `0e460f37c9f4ddc641883c86227653e1290bb4e2`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- La auditoría del 2026-12-03 indicaba dos visores PDF embebidos. El historial de M11 muestra el commit `4063dceb7fcea7e2af7fe5077b604acb8c37a153` («retirar visor PDF del ST-907») el 2026-12-03; el HTML vigente no contiene `iframe`, `.pdf` ni enlaces de visor.
- M11 vigente contiene la figura local `../assets/images/imagen%20st907_referencia_arnes2.png`, con texto alternativo y pie descriptivos. La prueba Beta debe comprobar carga/legibilidad de esa figura, presentación responsive y continuidad del contenido, no el renderizado de PDFs inexistentes.
- QA automatizada actual: responsive 149/149 en matriz de ocho anchos (run `47527518399`); QA visual posterior run `47541808858` SUCCESS, incluyendo axe/navegación/responsive; Pages `47542200843` SUCCESS. Estas ejecuciones no sustituyen prueba manual en navegador/dispositivo.
- **Estado:** alcance estático reconciliado; aceptación Beta real pendiente de ejecución humana. No se sustituye la figura ni se modifica producción.


## MAN-CP-MAN-BETA-TESTS-M11-001 — reconciliación final de lista Beta (2026-12-05)
- HEAD base: `ad19a75696410d56364148a3b1f7b87c77ce2d4a`; rama `redesign/manual-ux-2026-11-30`; `main` no modificada.
- Corregida la lista Beta: M11 tiene una única figura local del arnés ST-907, no dos imágenes estáticas ni visor PDF. Se mantienen pruebas manuales de carga, ampliación, legibilidad, proporción, tabla de pines y responsive.
- Auditoría estática: cero iframe/rutas PDF en M11; una figura local con alt y figcaption.
- QA: responsive 149 ejecuciones/0 incidencias (run `47527518399`); QA visual `47541808858` SUCCESS; Pages `47542200843` SUCCESS.
- Estado: reconciliación documental completada; aceptación Beta física/navegador real pendiente. Sin cambios productivos.
- Próximo: continuar tareas activas no bloqueadas; no marcar como ejecutada la aceptación Beta manual.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE18 — Parte V / fusibles (2026-12-05)
- HEAD de inicio: `b61b4e5edef9037101d6a428448a7768e8621c76`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- M7 §7.5 ampliado con pasos de localización de cajas, lectura de leyendas, distinción entre fusible/relé/módulo y límites del ejemplo Ford Territory 2025.
- Se cotejó con Parte V y PDF páginas 63–68. La información base de comportamiento de bomba y criterios de ignición ya estaba presente; se evitó duplicarla.
- Imágenes originales identificadas por metadatos, pero sus binarios no están disponibles en los medios de la rama. Integración visual pendiente de recuperación de originales.
- Revisión estática/manual focalizada; no se ejecutaron suites locales ni GitHub Actions.
- **Estado:** texto integrado; imágenes pendientes. Próximo: recuperar los binarios originales de Parte V y después continuar con el siguiente bloque fuente no integrado.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE19 — Parte V / bomba e ignición (2026-12-05)
- Sesión: MAN-20261205-S01. Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` intacta (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- HEAD de inicio real: `190b975bf6cafee581483eadbb11ec9879867439` (el checkpoint anterior apuntaba a un commit anterior; se verificó la referencia remota antes de continuar).
- Tarea: MAN-ELECTRICAL-CONTENT-102, lote 19. Fuente: Parte V DOCX §§6.5.2–6.5.3; artifact 15596249451 / run 46871152142 / SHA-256 `72f654a610a28087df2d87b1ddb1dd4345e880eee91f281812cc39e95504f375`.
- Archivo productivo: `modulos/modulo7.html`. Backup exacto previo: blob `ac6d43ff76d4df4b62e4322c9800601fd9c7e358`.
- Implementación: se añadieron los comportamientos de alimentación de bomba tradicional, tipo ignición y temporizada; reconocimiento de IGN/IG1/IG2; ejemplo Ford Territory 2025 limitado a RY02 y F29 10 A. No se añadieron procedimientos de corte exploratorio, puentes, pinouts ni colores.
- Medios: image5/image6 excluidas por marca de agua; image7 Kia sin año/modelo; image15–17 inspeccionadas como ejemplo Ford Territory 2025; integración binaria y revisión de procedencia pendientes.
- Pruebas: revisión estática/manual del fragmento, cotejo textual y visual de medios. No se ejecutaron suites locales ni Actions.
- Estado: texto complementario implementado; imágenes pendientes. Próximo: resolver integración binaria/procedencia de image15–17 y continuar con la siguiente brecha fuente no bloqueada.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE20 — Parte V / bloqueo y motocicletas (2026-12-05)
- HEAD de inicio: `0d513cee25f78d835de88245fe14587ac5501487`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote anterior Lote19: commit `0d513cee25f78d835de88245fe14587ac5501487`.
- Fuente: Parte V DOCX §§6.5.4–6.5.5; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo7.html`; backup exacto: `f19f802ea64c3a9162c35d0151750b1a33384887` (blob previo `f19f802ea64c3a9162c35d0151750b1a33384887`).
- Implementación: diferencia entre START y alimentación del switch; ubicación orientativa de fusilera; Kill Switch; precaución sobre señal Shock; acceso a paneles/tanque; EFI y ejemplo Honda Africa Twin 2022 FUEL PUMP 10 A, no extrapolable.
- Medios: image22, image25–28, image30–31 inspeccionadas; image23 excluida como pinout genérico; image29 QR no verificable. No se publican asignaciones de colores ni diagramas universales.
- Pruebas: cotejo textual, inspección visual de medios y revisión estática del fragmento; no se ejecutaron suites locales ni Actions.
- Estado: texto integrado; medios pendientes. Próximo: seguir con la siguiente brecha fuente de Parte V no integrada y revisar las imágenes publicables sin detener el desarrollo.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE21 — Parte VII / desinstalación y reactivación (2026-12-05)
- HEAD de inicio: `c00947caf2afe52149c13d441f75342763956976`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote20: `c00947caf2afe52149c13d441f75342763956976`.
- Fuente: Parte VII DOCX, secciones VIII (desinstalación) y IX (reactivación), artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo9.html`; backup exacto: `ed8624efcdf9fee70fe7e8ede50201e3a66aa15a` (blob previo `ed8624efcdf9fee70fe7e8ede50201e3a66aa15a`).
- Implementación: M9 §9.4 desinstalación y §9.5 reactivación. Se documentan localización, inventario, restauración de circuitos, pruebas, OT, evidencia, notificación a Monitoreo, evaluación de unidad, REC, autorización de reprogramación y cierre.
- Privacidad: no publicar IMEI/SIM ni fotos identificables; resguardo solo en sistemas internos autorizados.
- Matriz: filas 367–464 y 465–481 actualizadas de ausentes a implementadas en texto.
- Pruebas: cotejo documental y revisión estática del HTML; sin suites locales ni Actions.
- Estado: texto implementado; prueba Beta de navegación/lectura pendiente. Próximo: continuar con pruebas de instalación/monitoreo y demás brechas Parte VII.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE22 — Parte VII / pruebas manuales y Monitoreo (2026-12-05)
- HEAD de inicio: `ceef54ebf90a9149018501f9d57a8c1fc3691842`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote21: `ceef54ebf90a9149018501f9d57a8c1fc3691842`.
- Fuente: Parte VII DOCX, pruebas de funcionamiento 144–155 y Monitoreo 204–227; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `61aea080354dadb416cf184643d9bcfb6a28a70e`.
- Implementación: M4 §4.4.1 incorpora comunicación y GNSS al checklist; separa resultados por función instalada y advierte que LED no acredita ubicación. M4 §4.4.6 ya contiene flujo de coordinación remota.
- Matriz y Beta: actualización pendiente para el siguiente checkpoint.
- Pruebas: cotejo fuente y revisión estática; no se ejecutaron suites locales ni Actions. Beta física de funciones sigue pendiente.
- Próximo: actualizar matriz/Beta, revisar puesta en marcha/estados LED y campos de OT; continuar Parte VII.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE23 — Parte VII / autodescarga de batería (2026-12-05)
- HEAD de inicio: `e3c3bf26a6bb09eb09373836f8cf3de227b4cfc4`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote22: `e3c3bf26a6bb09eb09373836f8cf3de227b4cfc4`.
- Fuente: Parte VII DOCX, estado de batería/autodescarga 806–829; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo8.html`; backup exacto: `a41e830800a0b30c1c651598170ba647b1de8835`.
- Implementación: M8 §8.4.5 incorpora la comprobación de autodescarga de 24–48 h con condiciones de banco y autorización OEM; advierte sobre desconexión de batería en el vehículo y exige confirmar con prueba de capacidad/conductancia.
- La tabla de 0,58 mA, comparación 180/35/145 mA y tablas de tensión/carga ya estaban implementadas; no se duplicaron.
- Matriz de trazabilidad: pendiente de reconciliación en el siguiente commit.
- Pruebas: cotejo de fuente y revisión estática; sin suites locales ni Actions.
- Próximo: actualizar matriz y continuar con los bloques restantes de diagnóstico Parte VII.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE24 — Parte VII / protección y reinstalación (2026-12-05)
- HEAD de inicio: `cefa5af16f4971e4ae7bbe9e319ec64bb89f110e`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote23: `cefa5af16f4971e4ae7bbe9e319ec64bb89f110e`.
- Fuente: Parte VII DOCX §§8.5–8.7; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `315762ce25d713a671e284dd79a3651b2311b290`.
- Implementación: M4 §§4.4.2–4.4.4 amplía ocultamiento, accesibilidad de mantenimiento, recorrido del arnés, protección de conectores, reinstalación de paneles y verificación de mecanismos/funciones.
- Pruebas: cotejo documental y revisión estática; sin suites locales ni Actions. Beta física pendiente.
- Próximo: actualizar matriz y continuar con requisitos de aceptación y brechas de diagnóstico de Parte VII.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-TRAZABILIDAD-PARTEVII-2026-12-05
- HEAD de inicio: `e30b5fb6831719807cd9d0985d923e565e22af5d`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Reconciliación documental de lotes 21–24: M4 pruebas/OT/Monitoreo/protección/reinstalación; M9 desinstalación/reactivación; M8 diagnóstico de dispositivo/reclamos/batería.
- Se actualizó la sección de estado vigente en `Matriz_trazabilidad_fuentes_web.md`; las notas históricas anteriores se conservan.
- Beta manual: puntos M4/M8/M9 agregados, todos pendientes de ejecución física; no se simulan como PASS.
- Pendientes: criterios de aceptación 305–366, estados LED por modelo/firmware, pinouts OEM y valores contradictorios. Próximo: continuar con aceptación de instalación y no reabrir bloques ya cubiertos.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE25 — Parte VII / criterio de aceptación (2026-12-05)
- HEAD de inicio: `3fec7722db2a24236df7faf6bb04f26358916a36`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Parte VII DOCX §§8.8–8.9; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `b981d70b70d94340698d1b2260f199ce4b148c62`.
- Implementación: nuevo M4 §4.4.8 consolida criterio de aceptación por seguridad, electricidad, arnés, componentes, integridad física, pruebas, documentación y limpieza. §4.4.6 aclara que pruebas obligatorias pendientes/fallas sin corregir impiden declarar la instalación aprobada.
- Matriz/Beta: actualización pendiente en el siguiente checkpoint.
- Pruebas: cotejo fuente y revisión estática; sin suites locales ni Actions.
- Próximo: continuar con la siguiente brecha Parte VII y actualizar trazabilidad.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE25-CIERRE (2026-12-05)
- Commit de implementación: `ab5fb66311899da4d6cd0a8a838ad8801ebf2681` en `redesign/manual-ux-2026-11-30`; `main` sigue protegida.
- M4 §4.4.8 implementado y §4.4.6 alineado con criterio de aceptación de Parte VII §§8.8–8.9.
- Matriz 305–366 actualizada a implementado en texto; Beta incluye verificación manual pendiente.
- No se ejecutaron pruebas físicas ni se marca aceptación Beta.
- Próximo: auditar la brecha 515–592 de diagnóstico de instalación/relé/periféricos, sin añadir pinouts ni procedimientos OEM no verificados.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE26 — Parte VII / no arranca tras bloqueo (2026-12-05)
- HEAD de inicio: `467341e8fe9b99d519d39fa0e18ac5f92ccc2245`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Parte VII DOCX, fallas de instalación 515–592; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo8.html`; backup exacto: `8722422c83ceaaca129bb32cd65b138585027cc1`.
- Implementación: M8 §8.3 incorpora flujo de parada/escalamiento ante no-arranque después de prueba de bloqueo, consulta de fusibles OEM, comprobación segura, reemplazo de igual tipo/amperaje y derivación.
- Bloqueado/no incorporado: pinout 87a e instrucción de invertir terminales; requiere validación de la configuración específica.
- Pruebas: cotejo documental y revisión estática; sin suites locales ni Actions.
- Próximo: actualizar matriz/Beta y continuar con fallas de instalación/periféricos no bloqueadas por pinout OEM.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-TRAZABILIDAD-LOTE25-26 (2026-12-05)
- HEAD de inicio: `e47c8c5b98e7fadb6ba0e2f7501489e035d714d4`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Lote25: M4 §4.4.8 criterio de aceptación y §4.4.6 cierre condicionado; matriz 305–366 implementado.
- Lote26: M8 §8.3 diagnóstico seguro de no-arranque después de bloqueo; matriz 515–592 parcial con pinout 87a e inversión genérica excluidos.
- Beta manual actualizada; ninguna prueba física se marca ejecutada.
- Próximo: continuar con causas de instalación/periféricos sin pinouts no validados y revisar estados LED únicamente cuando se identifique modelo/firmware.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE27 — PDF páginas 63–68 / localización de bomba (2026-12-05)
- HEAD de inicio: `b8b801cae07d865437703da849b6281767071448`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf, páginas 63–68; Parte V DOCX §§6.5.2–6.5.3; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo7.html`; backup exacto: `59c854809cce87b335cd90d36982e9db141d9267`.
- Implementación: M7 §7.5 amplía la localización de fusibles/relés de bomba, consulta de diagrama OEM, identificación por variante, acceso a fusilera, recorrido de arnés y restricciones de continuidad.
- No se añadieron cortes, pinouts, colores, pruebas en vivo ni simulación manual de pestillos.
- Próximo: actualizar matriz/Beta, integrar medios originales aprobados y continuar cotejo PDF.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE28 — PDF páginas 74–76 / motocross 2T (2026-12-05)
- HEAD de inicio: `e8b7d8594cb7537cd2901290b83170c20714ae98`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf páginas 74–76; Parte V DOCX §§6.5.5–6.5.6.
- Archivo productivo: `modulos/modulo9.html`; backup exacto: `f8db617f565e57ed347842ab50292078033c467f`.
- Implementación: M9 §9.1 especifica restricción para motocross de competición 2T sin DC/batería compatible y alternativa GPS Móvil.
- No se añadieron procedimientos eléctricos específicos de CDI/bobina ni pinouts.
- Próximo: actualizar matriz/Beta y continuar cotejo PDF.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE29 — PDF páginas 97–98 / coordinación Monitoreo (2026-12-05)
- HEAD de inicio: `2abc2a037e666467a7daa9005913b155ffd89f9f`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf páginas 97–98; Parte VII §8.4.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `242098d632d9e2191f8aaa772e7485853db687fa`.
- Implementación: M4 §4.4.6 añade modelo de mensaje con campos editables y referencia de ubicación/puntos cercanos para comparación GNSS.
- Privacidad: datos identificables solo en canales/sistemas corporativos autorizados.
- Próximo: actualizar matriz/Beta y continuar revisión del PDF.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE30 — PDF páginas 109–115 / revisión por falla (2026-12-05)
- HEAD de inicio: `93a040f1d099ff8eaebdb2d0b20bdc6292a35034`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf páginas 109–115; Parte VII sección X.
- Archivo productivo: `modulos/modulo8.html`; backup exacto: `f82d7cb91f7a60a4257d41ca9872334552fae297`.
- Implementación: M8 §§8.2–8.3 amplía REC, señal IGN/movimiento falso, botón de pánico y causas externas al GPS.
- No se incorporan pinouts, colores, pruebas de corte ni reparación mecánica fuera de competencia.
- Próximo: actualizar matriz/Beta y continuar cotejo de las páginas restantes del PDF.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-COBERTURA-PDF-63-115 (2026-12-05)
- HEAD de inicio: `bc64085d34cdac93702fb4dd9b3e437e5fd529d7`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Reconciliación PDF 63–115: M7 §7.5 (bomba/ignición); M9 §§9.1/9.3/9.4/9.5 (restricciones, desinstalación y reactivación); M4 §§4.4.1–4.4.8 (pruebas, Monitoreo, protección, aceptación); M8 §§8.2–8.4 (diagnóstico).
- Matriz de trazabilidad y Beta actualizadas. Pruebas físicas permanecen pendientes; no se marcan PASS.
- Medios candidatos: image15–17 Ford Territory 2025 e image31 Honda Africa Twin 2022; integración binaria pendiente. image5/6 excluidas por marca de agua; diagramas de pinout no se generalizan.
- Próximo: resolver incorporación de medios, identificar LED por modelo/firmware y seguir con los archivos fuente Word/PDF aún no cotejados.


## MAN-CONTENT-PARITY-PART-I-001 — precisión GNSS y glosario (2026-12-05)
- HEAD de inicio: `13dd691e142cae945251f20b166fac8de5c5d632`; rama `redesign/manual-ux-2026-11-30`; `main` protegida, sin cambios en esta tarea.
- Fuente: `Manual Borrador_parte I.docx`, §§1.1–1.3 y términos GNSS/A-GPS/IMEI/ICCID; extracción cotejada en artifact `fuentes-texto-trazabilidad`, run `47522657129`, artifact `15933674195`.
- Archivo productivo: `modulos/modulo1.html`; backup exacto: blob `c4a427dc75945600818d3421c263a0c7c470aab7`.
- Implementación: M1 §1.1.2 corrige «triangulación» por trilateración, explica el cálculo con tiempos/distancias satelitales y distingue GNSS de las constelaciones GPS, GLONASS, Galileo y BeiDou. Se aclara el papel auxiliar de A-GPS sin atribuir a la red celular el cálculo de posición.
- Glosario M1 incorpora GNSS, trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID, con nota de tratamiento de identificadores por canales autorizados.
- No se alteran pines, cableados, procedimientos eléctricos ni datos de conexión de equipos.
- Revisión: cambios textuales localizados y anclas HTML verificadas; Beta visual/lectura y cotejo editorial pendientes. No se declara prueba física ni accesibilidad manual.
- Próximo: continuar cotejo Parte I–II, especialmente diferencias de pinout por modelo, y revisar herramientas/recepción en Partes III–V.

## MAN-CONTENT-PARITY-PART-II-001 — capacidades y seguridad de conectores (2026-12-05)
- HEAD de inicio: `f89ff1b12a15252a2d231f32f4bf2a2fa13d2da7`; rama `redesign/manual-ux-2026-11-30`; `main` no modificada.
- Fuente: `Manual Borrador_parte I.docx`, Parte II, párrafos 199–228 y secciones GV58LAU/GV75W; artifact `15933674195`, run `47522657129`.
- Archivo productivo: `modulos/modulo2.html`; backup exacto: blob `7468584ab01020cddd5675eb37e2e11ac881c069`.
- Implementación: M2 explicita las cuatro áreas funcionales de la fuente (localización, alertas/conducción, comunicación/seguridad y telemetría/sensores) y aclara que dependen del modelo, accesorios y configuración.
- Seguridad: se elimina la instrucción genérica de suprimir el conector GV75W y empalmar directamente; se indica detener y solicitar conector/arnés compatible o procedimiento aprobado. Se sustituye la secuencia universal de conexión por color en GV58LAU por referencia a ficha técnica y secuencia del fabricante.
- Revisión: cambios textuales exactos y HTML estático; pinouts existentes no se han ampliado ni generalizado. Beta visual y verificación de hardware pendientes.
- Próximo: continuar cotejo de Parte II, revisar periféricos y avanzar a Parte III herramientas.

## MAN-CONTENT-PARITY-PART-III-001 — medición segura de corriente (2026-12-05)
- HEAD de inicio: `7f8dd7928e780b180715c23795815a4f22075ced`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: `Manual Borrador_parte I.docx`, Parte III, párrafos 423–444; artifact `15933674195`, run `47522657129`.
- Archivo productivo: `modulos/modulo5.html`; backup exacto: blob `b97bd50176a3beedd4f809930229bf61559afde8`.
- Implementación: M5 distingue mediciones de resistencia/continuidad (circuito desenergizado) de medición de corriente (circuito energizado y multímetro en serie). Añade límites de rango, bornes, fusible interno, prohibición de colocar el amperímetro en paralelo con batería, exclusión de corrientes de arranque y restauración de la punta roja al borne V/Ω.
- La medición de consumo en reposo queda condicionada a tiempos y estados definidos por el fabricante del vehículo.
- Revisión: bloque HTML localizado y advertencia corregida; no se realizaron mediciones físicas ni pruebas Beta.
- Próximo: continuar con las herramientas restantes de Parte III y el cotejo de las Partes IV–VI.

## MAN-MEDIA-FUEL-IGNITION-001 — identificación de figuras OEM fuente (2026-12-05)
- HEAD de inicio: `1fa86e0be3cb2865c24f58d970490c6241d6d3f0`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: `Manual Borrador_parte V.docx`, mapa `docx_image_context.tsv`, artifact `15933674195` / run `47522657129`; medios extraídos del artifact `15933803623`.
- Archivo productivo: `modulos/modulo7.html`; backup exacto: blob `5c63205cd5708a0bd1a34aa4cf651d3f6811ca7f`.
- Revisión visual: image15 = tabla de relé Ford Territory 2025, RY02 relé de encendido n.º 1; image16 = tabla/diagrama Ford Territory 2025, F29 10 A fusible principal de encendido; image31 = fusilera Honda Africa Twin 2022, FUEL PUMP 10 A.
- M7 incorpora el contexto textual específico y limita los datos a esos modelos/años. No extrapolar ubicación ni amperaje a otros vehículos.
- image17 (foto de caja Ford) queda pendiente de validar correspondencia exacta con el diagrama antes de publicación. image5/image6 siguen excluidas por marcas de agua.
- Los binarios image15/image16/image31 todavía no se han incorporado al árbol del sitio; pendiente el flujo de transferencia/publicación de medios. La revisión visual confirma contenido, no calidad final responsive en el manual.
- Próximo: resolver integración de los tres binarios y después revisar visualmente M7 en móvil/escritorio.


## MAN-SOURCE-MIGRATION-NO-PDF-003 — M11 con medios independientes
- Las figuras M11 se generan desde image2.jpeg (unidad/arnés) e image3.png (formulario) del DOCX ST-907; el texto operativo permanece como HTML. No se usan páginas PDF renderizadas. QA pendiente.


## MAN-MODULE-JC371-001 — M12 integrado
- Se genera modulos/modulo12.html desde el DOCX fuente, con 18 secciones, 29 referencias de imagen y 28 WebP únicas.
- Inventario y SHA-256: documentos/gestion/Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md.
- QA pendiente; ubicación de montaje no se declara definitiva.


## MAN-WORD-MIGRATION-002-PARTE-IV-MOTO
- M4 incorpora configuración de relé para motocicletas con pulso negativo, dos imágenes originales del DOCX y advertencias de aplicación por modelo.
- Auditoría: documentos/gestion/Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md. Respaldo temporal no versionado.
- QA responsive, navegación y axe pendientes.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## Continuidad de implementación — 2026-12-05, actualización M7 y lotes de medios
- HEAD verificado: `f0f124a30f527807833c1a0a86933f17b58e0254`; rama `redesign/manual-ux-2026-11-30`; `main` intacta en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- MAN-MEDIA-FUEL-IGNITION-001 completado en binarios: imágenes originales image15/image16 (Ford Territory 2025 RY02/F29 10 A) e image31 (Honda Africa Twin 2022 FUEL PUMP 10 A) integradas como WebP en `assets/images/`; image17 sigue retenida por correspondencia no confirmada.
- M7 §7.5 amplía la explicación didáctica de lectura de las tablas y el diagrama: identificación de la caja, consulta separada de relés/fusibles y verificación OEM. La referencia Honda se limita al modelo/año documentado. No incluye instrucciones de corte ni conexiones.
- Flujo de extracción run `47554689750` SUCCESS. Commits automatizados: `78440390394092d1a123b9774fd5c9285e1559ef` (ST-907), `962e7e77c98611ea14a6aa5fcbdc3514477cf762` (Dashcam JC371 M12), `83f75800eb83bf9d7617610336c4bfc0b9dcd482` (relé motocicletas M4), `887c0f8e032a9cac7c8061c49b42cec00a7af35e` (medios M7).
- La revisión estática de M7 confirma los tres archivos y pies/alt. Beta visual en navegador móvil/escritorio sigue pendiente.
- Auditoría Partes V–VI: los pasos fuente de corte de bomba, Push Start, señal positiva/negativa, relé y CDI no se publican como instrucciones generales por depender de modelo y arquitectura. Se conserva el flujo seguro de identificación documental y se incorporan ejemplos específicos sin universalizar.
- Próximo: cotejar contenido restante no condicionado por modelo de Partes II–VI y corregir brechas reales en módulos, priorizando herramientas, recepción, preinstalación, instalación y pruebas. Mantener la validación visual focalizada; no esperar CI para implementar.

- Actualización de trazabilidad M7 (lote 18): auditoría y matriz de imágenes de Parte V reconciliadas con los binarios publicados; image15/image16/image31 integradas, image17 retenida y image5/image6 excluidas por marcas de agua. La explicación de lectura de las tablas se encuentra en M7 §7.5. Beta visual pendiente.


## Continuidad — auditoría estática de medios M7 y reconciliación de HEAD (2026-12-05)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; HEAD verificado antes de este checkpoint: `ae83bdba0875a7de5c9709c5f783bb5d7692cd86`. Rama base protegida `main`: `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Comparación de ramas: divergencia confirmada; la rama de trabajo contiene el historial de desarrollo y `main` tiene cuatro commits posteriores respecto de la base común. No se realiza merge, rebase ni actualización de `main`.
- Auditoría estática de `modulos/modulo7.html`: se confirman las referencias únicas a las tres figuras integradas (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP), cada una con texto alternativo, pie y carga diferida. Los tres binarios existen en `assets/images/` y sus SHA de blob son: RY02 `7d953d10a47beb036076d958bc78071c2dfa6235`; F29 `b19f4e8c2f52bbd8e1998db7f9e5217533ce10aa`; Honda `2a397a72b0f658e566da466472deef0935ab4499`.
- CSS: `.m7-source-figure` limita el ancho al contenedor, usa imagen al 100% con altura automática, `object-fit:contain`, máximo 75vh y pie legible. El contenedor general `.img-container` también mantiene ancho máximo y comportamiento responsive. No se modificó HTML, CSS ni binarios.
- Resultado: integración binaria ya estaba completada en el HEAD real, aunque algunos registros históricos conservan el estado previo de “pendiente”. La comprobación realizada es estática; no equivale a una prueba visual real en navegador móvil/escritorio.
- Pendiente inmediato: reconciliar las entradas antiguas de `Tareas_activas_34.md`, `Matriz_trazabilidad_fuentes_web.md` y planes/auditorías para que reflejen la integración ya existente; después ejecutar la aceptación visual Beta en navegador/dispositivos reales cuando estén disponibles. Mantener image17 retenida y image5/image6 excluidas.
- Siguiente trabajo de contenido: la auditoría global de MAN-ELECTRICAL-CONTENT-102 declara cerrado el cotejo general seguro; no reabrir secciones ya implementadas. Los bloqueos independientes son estados LED sin modelo/firmware, diagramas/pinouts sin validación OEM, medios retenidos y pruebas Beta físicas.
