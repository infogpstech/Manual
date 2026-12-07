# Checkpoint de continuidad — Manual

## MAN-CP-MAN-PARTE-VI-MEDIA-001 — registro de tarea y próximos cotejos (2026-12-07)
- Tareas_activas.md actualizado en commit 54d3260de85f3361e455f366a4ad69a2f91663de con el resultado del run 47840500125 y el estado real de los 25 medios.
- Extracción/integridad completadas; 4 correspondencias existentes confirmadas (3 por SHA y 1 por identidad de píxeles); 21 medios pendientes de cotejo individual.
- No se han modificado módulos, CSS ni assets productivos.
- Próximo: completar matriz Parte VI, comparar posición/dimensiones contra la fuente y continuar con las figuras no duplicadas.


















## MAN-CP-MAN-PARTE-VI-MEDIA-001 — plan de extracción actualizado (2026-12-07)
- Plan_MAN-PARTE-VI-MEDIA-001.md actualizado en commit ae451b537f0c33d33dce84431e10f2f93362e778.
- Run 47840500125 SUCCESS; artefacto 16068333613, 25 medios/30 referencias.
- Matriz individual y cotejo de 21 medios siguen pendientes; no se declara migración gráfica completa.


















## MAN-CP-MAN-PARTE-VI-MEDIA-001 — changelog actualizado (2026-12-07)
- CHANGESLOGS.md actualizado en commit cd43aca101e7931fa2cc0ebb83313d8a09004ed1; registra el run 47840500125, la extracción 25/30 y las cuatro correspondencias preliminares.
- Los 21 medios restantes siguen pendientes de cotejo individual; no hay integración productiva en este commit.


















## MAN-CP-MAN-PARTE-VI-LAYOUT-001 — captura de dimensiones y posición Word (2026-12-07)
- HEAD verificado: `c529c7b520d83b853ce8aa1e0ed99f816cb3adb2`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- La extracción Parte VI está completa (25 medios/30 referencias), pero el mapa actual solo registra párrafo y contexto; no registra tamaño OOXML ni anclaje/ajuste de texto.
- Backup exacto de `scripts/extraer_medios_parte_vi.py`: blob `56f72881f667edb6a19532022a2038a23ebc0b89`.
- Alcance siguiente: ampliar el artefacto selectivo con `layout.tsv` que capture ancho/alto OOXML, tipo inline/anchor, posición horizontal/vertical y modo de ajuste; no tocar HTML, CSS ni assets productivos.


















## MAN-CP-MAN-PARTE-VI-LAYOUT-001 — ajuste del manifiesto de disposición (2026-12-07)
- HEAD verificado: `08d88feb4db03dd1597fea2d1eade84d389c6507`; se añadió captura de `wp:extent`, inline/anchor, alineación/offset y ajuste de texto al extractor Parte VI en commit `08d88feb4db03dd1597fea2d1eade84d389c6507`.
- Backup del script antes del cambio: blob `56f72881f667edb6a19532022a2038a23ebc0b89`.
- Revisión estática detectó que los delimitadores del nuevo `layout.tsv` quedaron escapados como texto literal; se corregirán antes de utilizar el manifiesto. Run 47842492058 en ejecución; su artefacto no se aceptará hasta verificar el separador y los valores.
- Próximo: corregir delimitadores, repetir extracción y validar 30 referencias, 25 medios y dimensiones/posiciones OOXML.


















## MAN-CP-MAN-PARTE-VI-LAYOUT-002 — auditoría de recorte OOXML (2026-12-07)
- HEAD: `d7b34b7276c369e707590edeb5064d42576a26e5`; run 47842603679 SUCCESS; artifact 16071235048 incluye 30 referencias con ancho/alto y posición.
- Comparación de dimensiones de marco con las dimensiones raster detectó relaciones de aspecto distintas en varias figuras; el layout actual aún no registra `a:srcRect` (recorte de imagen) ni el modo de relleno.
- Backup del extractor antes del siguiente ajuste: blob `cb468f1849aa3f6bf0cfe9897b47fd5eddf5afcc`.
- Próximo: añadir campos de recorte y relleno al manifiesto para distinguir el tamaño del marco de la composición visible. No se aplicará ningún recorte ni deformación en la web; se utilizarán los datos para decidir la adaptación fiel y documentar diferencias inevitables.


















## MAN-CP-MAN-PARTE-VI-LAYOUT-003 — captura de recorte y relleno OOXML (2026-12-07)
- Backup exacto de `scripts/extraer_medios_parte_vi.py`: blob `cb468f1849aa3f6bf0cfe9897b47fd5eddf5afcc`.
- La inspección de layout.tsv mostró marcos cuya relación de aspecto difiere del raster; falta registrar `a:srcRect` y si Word utiliza relleno stretch/tile.
- Se ampliará solo el manifiesto de extracción; no se cambiarán imágenes, HTML, CSS ni decisiones editoriales.


















## MAN-CP-MAN-M7-QR-VIDEO-EMBED-001 — implementación de reproductores (2026-12-07)
- HEAD de inicio: `391d2cc8a37f5d77d22dd50dd4f391ad96c6aa45`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y sin cambios.
- M7 respaldado antes de editar: blob `f50a9e255459b886d662eed4ef3305057d512852`.
- Cinco QR sustituidos por reproductores en su contexto. Se conservan Sleep Mode y los videos repetidos en sus dos ubicaciones; seis iframes y cuatro IDs únicos.
- CSS responsive existente reutilizado; sin cambios CSS. Archivos QR originales conservados en assets, sin referencias HTML.
- Revisión estática: PASS (seis iframes, cuatro IDs únicos, seis bloques, cero referencias `video_qr`).
- Beta pendiente: pulsar Play en cuatro videos únicos y revisar móvil/escritorio. El QA anterior no verificó reproducción audiovisual real.
- Auditoría y plan creados; tarea y pruebas Beta actualizadas.
















## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001 — auditoría integral y consolidación de gestión (2026-12-07)
- HEAD de inicio: `cb9b5c72c7b49560c8ba0ab49879c32238bfa085`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y sin cambios.
- No se modificó HTML, CSS, JavaScript ni assets. Esta etapa es de auditoría sin código.
- Auditoría única: `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`; plan de continuación incluido dentro del mismo archivo.
- Hallazgos confirmados: M3 presenta 12 subtemas del panel lateral dentro de un único acordeón; la mayoría de módulos no representa subtemas en el panel; el tema activo no sigue scroll manual; entrada general a módulos deja acordeones cerrados; nota importante de PDF p.41 pierde triángulo amarillo en M4.
- Riesgos de escala: Check Engine usa regla genérica de 260 px; triángulos tienen 34×34 px; EPC 72×30 px y Lock/Unlock 24×24 px. Cotejo final de navegador pendiente.
- Evidencia PDF visual: pp.41, 42, 67, 68, 72 y 73 (artifact 16068793649). Recursos M4 pp.41–42 coinciden; escala final pendiente.
- Recortes DOCX: manifiesto Parte VI no incluye `a:srcRect` ni modo de relleno; cotejo global pendiente.
- M7 QR: seis reproductores, cuatro IDs únicos; reproducción audiovisual pendiente.
- QA responsive run 47846422017: FAILURE, 149 ejecuciones/34 incidencias; axe-core y navegación/teclado SUCCESS.
- Registro raíz de tareas preservado en `Tareas_activas_historico_2026-12-07.md`; tareas vigentes consolidadas en `Tareas_activas_38.md`; 240 registros antiguos de checkpoint trasladados al histórico y 29 recientes conservados más esta entrada (30).
- Las auditorías históricas se conservan; esta es la única auditoría activa para la revisión visual/funcional.
- Próximo: completar cotejo de las siete partes DOCX/PDF y revisión manual responsive/funcional; no implementar código hasta cerrar auditoría.














## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM — secuencia de figuras Ford Territory (2026-12-07)
- Se amplía la auditoría única con F-014: el PDF p.67 presenta F29 antes de la secuencia de p.68; M7 HTML presenta RY02 primero y F29 después (líneas 503–508).
- La tarea histórica `MAN-PDF-FORD-TERRITORY-CAPTION-001` ya registra la diferencia Word/M7 frente al PDF; falta confirmar directamente la secuencia DOCX.
- No se modifica código ni se reordenan figuras durante la auditoría.
- Auditoría: `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`; Beta y registro de tareas actualizados.












## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM-2 — cotejo visual Parte II y IV (2026-12-07)
- Parte II image15 (1047×1203) coincide en contenido/composición con `m3_identificacion_vehiculo.webp` de M3; tamaño renderizado pendiente.
- Parte IV image34 (1280×573) coincide visualmente con `m7_corte_ignicion_ubicacion_arnes_parte_iv.png`; image36 (886×571) coincide con `m7_ford_escape_2013_2019_ubicaciones_ignicion.png` y se conserva como composición única de tres vistas.
- Auditoría única F-015/F-016 actualizada; tareas, Beta y changelog actualizados. No se modifica código.










## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM-3 — iconos Parte V (2026-12-07)
- Parte V image24 es un triángulo amarillo de advertencia; M7 lo presenta dos veces como `.m7-source-figure` con imagen al 100% de ancho (líneas 650, 653): F-017.
- Parte V image14 coincide visualmente con `m7_testigo_motor.webp` (Check Engine), pero M7 hereda altura genérica de 260 px: F-018.
- Parte V image13 es una cuadrícula de iconos extraída en bruto; Word la recorta para mostrar controles individuales. M7 conserva dos iconos Lock/Unlock separados de 24 px: F-019.
- Auditoría, tareas, Beta y changelog actualizados. No se modifica código.








## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM-4 — clasificación de medios Parte V/VI (2026-12-07)
- Parte V/VI: image13/image9 es una hoja extraída de iconos Lock/Unlock afectada por recorte Word; M7 conserva iconos individuales.
- Parte V image14 es Check Engine y coincide con `m7_testigo_motor.webp`; image24/Parte VI image3 es triángulo amarillo, presentado a ancho completo en dos figuras M7.
- Parte V image5/image6 con marcas de agua no se referencian en M7; exclusión intencional. Parte VI circuitos/pinouts y antena/micrófono quedan sujetos a derechos/validación OEM.
- Se amplía la única auditoría y se actualizan tareas/Beta/changelog. No se modifica código.






## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM-5 — apertura inicial y README (2026-12-07)
- Inventario M1–M12: 66 acordeones, cero activos en HTML inicial; se confirma que entrar sin hash no abre un primer panel. Autoavance previo no cubre apertura inicial.
- `README.txt` marca todas las 18 secciones de su checklist como completas pese a que tareas vigentes siguen abiertas; actualizar después de la auditoría.
- Se amplía la auditoría única con F-020/F-021; tareas, Beta y changelog actualizados. Sin cambios de código.




## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-PLAN — plan formal de fase (2026-12-07)
- Se crea `Plan_MAN-QA-VISUAL-FUNCIONAL-001.md` como plan formal separado, conforme a Normas_repositorio.md.
- El único informe de auditoría sigue siendo `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`; no se crean auditorías por módulo.
- El plan confirma que esta fase no modifica HTML, CSS, JavaScript ni assets; incluye fases A–E y criterios de aceptación.
- Tareas y changelog actualizados. Próximo: completar cotejo de las siete partes y pruebas manuales.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM-6 — estado de paridad heredado (2026-12-07)
- Se incorporó a la auditoría única el estado de triage textual de Partes I–VII a partir de las auditorías previas.
- Se registran pendientes gráficos específicos: 13 medios de Parte III sin coincidencia perceptual cercana; 21 medios de Parte VI sin cotejo individual; recortes Word sin `a:srcRect`; recursos de Parte VII por revisar.
- Los cierres de triage textual no se consideran cierre de paridad visual.
- Tareas, Beta y changelog actualizados. Sin cambios de código.


## MAN-CP-DOCS-CLEANUP-TASKS-001 — verificación de limpieza y unificación documental (2026-12-07)
- HEAD remoto contrastado al iniciar: `df92ef2b8a750075f2cdba9e37b624804b2b842b`; rama `redesign/manual-ux-2026-11-30`. La rama base `main` no se modificó.
- Auditorías: inventario de 174 archivos en la raíz de gestión (173 archivos con prefijo `Auditoria` más `Auditoría.md`). La auditoría visual/funcional vigente para esta fase está centralizada en `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`; los informes restantes se conservan como evidencia histórica y referencias cruzadas. No se borran ni mueven registros históricos.
- Tareas: la unificación ya está aplicada en `Tareas_activas_38.md`; `Tareas_activas.md` funciona como índice maestro corto y `Tareas_activas_historico_2026-12-07.md` conserva el registro anterior. Los archivos numerados anteriores permanecen como históricos.
- Verificación adicional: el inventario actual no contiene `Tareas_activas_30.md`, aunque el índice describe el rango 2–37; se deja como discrepancia documental por reconciliar, sin crear un archivo vacío ni alterar el histórico.
- Resultado de las dos primeras actividades: limpieza lógica de auditorías y centralización de la auditoría vigente confirmadas; consolidación del registro de tareas confirmada. No se requiere repetir ni eliminar documentación histórica.
- Sin cambios en HTML, CSS, JavaScript, assets ni fuentes. No se ejecutaron pruebas de código; se verificaron metadatos Git y contenido de gestión.
- Próximo: continuar la auditoría visual/funcional MAN-QA-VISUAL-FUNCIONAL-001 desde los cotejos gráficos pendientes de las siete partes y los controles de navegación/funcionalidad.


## MAN-CP-DOCS-AUDIT-RESET-002 — reinicio documental de auditorías (2026-12-07)
- Orden expresa del responsable: eliminar todos los archivos de auditoría obsoletos del repositorio, incluidos respaldos/copias y mockups cuyo nombre identifica una auditoría.
- Se eliminaron 175 archivos de auditoría identificados en todo el repositorio; se creó un único registro nuevo: `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`, sin reutilizar hallazgos anteriores.
- La auditoría nueva inicia sin hallazgos ni estados heredados; todas las áreas de cobertura quedan pendientes de inspección directa contra el código y los documentos fuente actuales.
- Se conservaron íntegros los registros de tareas, históricos de tareas, normas, changelog y checkpoints. Las menciones históricas a auditorías anteriores no constituyen evidencia técnica vigente.
- La limpieza de auditorías y la unificación del registro de tareas quedan completadas. No se modificaron módulos, CSS, JavaScript ni assets productivos.
- Próximo: ejecutar la auditoría visual/funcional nueva, documentando todos los hallazgos únicamente en el archivo recién creado.

## MAN-CP-DOCS-AUDIT-RESET-002-RECONCILE — corrección de referencias vigentes (2026-12-07)
- Se corrigieron las referencias residuales en el registro maestro de tareas: el único informe vigente es `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- Los detalles heredados de tareas se mantienen como historial y pendientes por revalidar; no se tratan como hallazgos actuales.
- La auditoría nueva permanece sin hallazgos evaluados. No se modificó código productivo.


## MAN-CP-CLEANUP-AUDIT-COPIES-003 — eliminación de copias residuales (2026-12-07)
- Revisión recursiva de la rama encontró 13 copias residuales de `Auditoría.md` dentro de respaldos de implementaciones anteriores.
- Se eliminaron únicamente esos documentos de auditoría; se conservaron los respaldos de código asociados para no destruir la trazabilidad técnica ni archivos fuente de comparación.
- Se corrigieron saltos de línea literales y referencias del registro maestro de tareas para que la única auditoría vigente sea `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- Los planes de implementación y scripts auxiliares con la palabra auditoría en su nombre no son informes de auditoría y se conservaron.
- El historial de tareas se mantiene; la ausencia de `Tareas_activas_30.md` no se reconstruye porque no se ha recuperado un contenido verificable de ese archivo.
- Próximo: completar la auditoría visual nueva cuando el responsable indique iniciar esa fase.

## MAN-CP-TASK-HISTORY-RECONCILE-004 — reconciliación del índice histórico (2026-12-07)
- Se corrigió el rango documental del historial: están presentes los archivos numerados 2–29 y 31–38; falta `Tareas_activas_30.md`.
- La búsqueda del árbol histórico consultado tampoco recuperó ese archivo. Se conserva la secuencia real sin inventar un documento vacío ni reconstruir contenido.
- El índice y el registro maestro ahora describen exactamente los archivos existentes. Los registros de tareas disponibles y el histórico raíz permanecen conservados.
- Limpieza de auditorías: queda un único informe vigente; las copias residuales en respaldos fueron eliminadas.
- La etapa de limpieza documental queda cerrada. La auditoría visual nueva es una etapa posterior, no iniciada en esta operación.

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002 — inicio efectivo y primer hallazgo (2026-12-07)
- HEAD verificado antes del commit: `fb2bcd14051d3cbe804fdbd3358fac93da68bd7c`; rama `redesign/manual-ux-2026-11-30`. `main` permanece sin modificaciones; HEAD `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- Normas leídas: `documentos/gestion/NORMAS_DESARROLLO.md` y `documentos/gestion/Normas_repositorio.md`; también README y documentos de gestión vigentes.
- Aclaración editorial incorporada: portada independiente; introducción en panel lateral y al inicio de M1; tabla de contenido del PDF sustituida por navegación lateral propia; glosario al final de los módulos.
- Inspección estática inicial: index.html, M1, navigation.js y style.css. Portada/introducción/glosario muestran conformidad estructural preliminar; no se ejecutó inspección visual en navegador ni cotejo completo de fuentes en esta pasada.
- Hallazgo confirmado QA-VIS-001: el enlace activo del panel depende del hash y eventos hashchange/popstate; no hay sincronización del scroll manual. Se registró en `Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- No se modificó HTML, CSS, JavaScript ni recursos productivos. Pruebas: inspección estática focalizada; navegador físico y viewports pendientes.
- Próximo paso: cotejar M1 contra PDF consolidado y DOCX Parte I; continuar secuencialmente con los módulos y partes restantes. La auditoría permanece abierta.
- Este registro se incorpora en el mismo commit documental que actualiza auditoría, tareas, plan y pruebas Beta.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-CONTENT — cotejo de Parte I (2026-12-07)
- HEAD de inicio: `874856a08252b23a8fc500f45ea6300d58582776`; rama `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Cotejo directo de M1 con PDF pp. 5–8 y DOCX Parte I párrafos 109–182. Introducción coincide; presaberes conservan contenido principal; no se identifican imágenes fuente en esos pasajes.
- Se registran QA-VIS-002 (competencias condensadas), QA-VIS-003 (definiciones del glosario resumidas/cambio de término) y QA-VIS-004 (Triangulación/Trilateración pendiente de decisión técnica). QA-VIS-001 permanece vigente para scroll del panel.
- La posición del glosario al final de M1 es correcta; no se registra como defecto.
- Auditoría, plan, tareas, Beta y changelog actualizados. No se modificó HTML, CSS, JavaScript ni assets.
- Próximo: continuar el cotejo de M2 con las secciones correspondientes de Parte I y el PDF; verificar después M1 en Beta móvil/escritorio.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-TEXT — cotejo de modelos y pines (2026-12-07)
- HEAD de inicio: `312302bccda9878ee9f85f835986ecee19eabcc6`; rama `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Cotejo textual de M2 con PDF pp. 9–13 y DOCX Parte I, párrafos 199–395. Se revisaron modelos descontinuados, GV300, GV58LAU, GV75W y tablas de pines.
- Hallazgos QA-VIS-005 a QA-VIS-009: precauciones GV58LAU incompletas; contradicción sobre empalmes GV75W; IP67/maquinaria pesada sin respaldo en el pasaje fuente; detalle de conexión de tierra pin 6 omitido; variantes físicas GV58LAU no diferenciadas.
- Se conserva como conforme la advertencia sobre discrepancia de tensión 8–36 V en texto y 8–32 V en etiquetas, condicionada a la revisión exacta.
- Figuras, etiquetas, periféricos y CAN/LIN quedan pendientes de cotejo visual/fuente. No se modificó código ni assets.
- Próximo: continuar M3 y sus fuentes de recepción/identificación de vehículo.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M3 — cotejo recepción y preinstalación (2026-12-07)
- HEAD de inicio: `32058e865232503c9e93b1355ad2735e5d0f947c`; rama `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Cotejo textual M3 con PDF pp. 20–35 y DOCX Parte II, párrafos 154–245. Preparación, OT, recepción, inspección y comienzo de preinstalación revisados.
- QA-VIS-010: orden de recepción reordenado y saludo duplicado; QA-VIS-011: fuente Smart Key internamente inconsistente, web remite a OEM; QA-VIS-012: diferencia técnica sobre estimar voltaje por brillo de probador de línea.
- Tres imágenes fuente seleccionadas (image15–17) coinciden visualmente con recursos web de identificación, área de trabajo e inspección visual interior.
- Resto de figuras, formulario OT, responsive y navegación pendientes. No se modificó HTML/CSS/JS/assets.
- Próximo: continuar con M4 y sus fuentes correspondientes.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002 — complemento visual M3 (2026-12-07)
- HEAD verificado antes del commit: `442749a807497e116bae8ff7e060d8ca21da135b`; rama `redesign/manual-ux-2026-11-30`. `main` sin modificaciones.
- Se inspeccionó la fotografía original de Parte III, imagen 14: muestra baterías reales instaladas en serie y en paralelo. M3 presenta esquemas, pero no referencia esa fotografía.
- Se registra QA-VIS-013 para que el responsable decida si la fotografía debe añadirse como complemento o si su sustitución por esquemas queda aprobada.
- Se amplía QA-VIS-012: las imágenes fuente 18 y 19 del probador de línea tampoco se utilizan en M3; su omisión debe quedar ligada a la validación técnica del método.
- No se modificó código ni recursos productivos. Próximo: continuar M4 y mantener abiertas las decisiones editoriales/técnicas de M3.
- Este registro se incorpora en el mismo commit documental que actualiza auditoría, tareas, plan y Beta.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M4 — cotejo arnés y empalmes (2026-12-07)
- HEAD de inicio: `f67c389eef8b95191cbcf6f755dea22918853ac7`; rama `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Cotejo de M4 con DOCX Parte III/IV: arnés, calibres 16/22, puntos de conexión, recorrido, empalmes, encintado y terminales.
- Cuatro figuras fuente image39–42 coinciden visualmente con los recursos web (puntos de conexión, recorrido, calibres y empalmes escalonados).
- QA-VIS-014: advertencia global anti-soldadura contradice el método fuente específico para micrófono; QA-VIS-015: detalles de conexión y ubicación de micrófono no aparecen en su sección; QA-VIS-016: «Norma Técnica» sin referencia identificada.
- Resto de figuras, pruebas, periféricos y responsive pendientes. No se modificó HTML/CSS/JS/assets.
- Próximo: continuar con M5 y fuentes de periféricos/pruebas.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002 — corrección de identificadores de hallazgos (2026-12-07)
- HEAD previo: `24899828b2b9fd79c2714228eff5c7318f12ef82`; rama `redesign/manual-ux-2026-11-30`; `main` sin modificaciones.
- Se detectó colisión de IDs: QA-VIS-013 estaba asignado tanto a la fotografía de baterías omitida en M3 como a la soldadura del micrófono en M4.
- Se conserva QA-VIS-013 para M3 y se renumeran los hallazgos de M4: micrófono/soldadura QA-VIS-014, detalles de conexión/ubicación QA-VIS-015 y rótulo «Norma Técnica» QA-VIS-016.
- Se actualizaron auditoría, tareas, plan y changelog para mantener trazabilidad única. Sin cambios en código ni recursos productivos.
- Este registro documenta la corrección en el mismo commit.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M5 — cotejo herramientas y seguridad (2026-12-07)
- HEAD de inicio: `f54312f699fb868673b953e4d5d050bb25127bb4`; rama `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Cotejo textual M5 con PDF pp. 14–20 y DOCX Parte II, párrafos 1–165: herramientas de medición, corte, pelado, remachado y materiales.
- QA-VIS-016: medidas de desarmadores y sockets añadidas sin respaldo en el pasaje cotejado; QA-VIS-017: contradicción M3/M5 sobre brillo del probador de línea; QA-VIS-018: duplicación de coaxial/fibra y desmontaje entre módulos.
- Imágenes fuente y responsive pendientes. No se modificó HTML/CSS/JS/assets.
- Próximo: continuar con M6.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M6 — cotejo desmontaje y desinstalación (2026-12-07)
- HEAD de inicio: `eaf40455f3884f7297083cc06ffdf2ca990068fe`; rama `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Cotejo M6 con PDF pp. 100–108 y DOCX Parte VII: reinstalación, limpieza, desinstalación y reactivación.
- QA-VIS-019: falta método y figura fuente de localización por botón de pánico; QA-VIS-020: omite umbral de un mes y reglas de unidad REC; QA-VIS-021: procedimientos de desmontaje/almacenamiento ampliados sin fuente directa identificada.
- Figuras y responsive pendientes. No se modificó HTML/CSS/JS/assets.
- Próximo: continuar con M7 (relés, bloqueo y señales).


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M7-PRELIMINAR — inventario estructural (2026-12-07)
- HEAD de inicio verificado: `96e7f8d3b9a854e8cb45411ab684be35ff8e70d9`; rama `redesign/manual-ux-2026-11-30`; rama base `main` consultada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9` y no modificada.
- Se verificó el estado remoto de la rama de trabajo; el HEAD real era posterior al registrado en el resumen de tareas previo. No se realizó reset ni se sobrescribieron cambios.
- Se inspeccionó estáticamente `modulos/modulo7.html`: cinco acordeones principales, seis instancias de video/cuatro IDs únicos, inventario de recursos de relés, señales, Push Start, bomba, BCM y motocicletas.
- QA-VIS-022 registra la referencia duplicada del recurso compuesto `m7_bloqueo_seguros_iconos.png` en 7.2.2; queda pendiente contrastarla con la fuente antes de recomendar una corrección.
- Check Engine requiere revisión de escala en navegador; el cotejo PDF/DOCX, imágenes, recortes, responsive y playback de M7 siguen pendientes. No se modificó HTML/CSS/JS ni assets.
- Se incorporó la aclaración del responsable: glosario al final de cada módulo; introducción breve en panel lateral de portada y completa al inicio de M1; tabla de contenido del PDF sustituida por navegación lateral propia y sincronizada.
- Próximo paso: completar cotejo de M7 contra PDF/DOCX y evidencia visual; mantener auditoría abierta.

- **QA estático M7 posterior al checkpoint:** 53 imágenes referenciadas y todas las rutas locales existentes; seis iframes/cuatro IDs de video; cero anclas locales rotas y cero IDs HTML duplicados. Cuatro recursos gráficos se reutilizan dos veces; pendiente validar si cada repetición responde al contexto fuente. No se ejecutó navegador ni playback.
- **CI:** sin workflows push asociados al commit documental.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M7-STATIC-QA — checkpoint complementario (2026-12-07)
- Commit documental previo: `2c051fb14e22ad31861dab69e924c068f02583a5`; HEAD verificado al iniciar esta actualización; rama de trabajo exclusiva.
- Resultado estático M7: 53 imágenes con rutas locales existentes; seis iframes y cuatro IDs de video; cero anclas locales rotas y cero IDs duplicados. Se registraron cuatro referencias gráficas repetidas para cotejo contextual.
- No hay workflows push asociados a los commits documentales revisados. No se ejecutó navegador ni reproducción real; no se declara PASS visual ni audiovisual.
- Los documentos de normas, repositorio y README.txt fueron leídos completos en esta sesión. No existe README.md en la raíz; la guía presente es README.txt. La norma vigente limita la auditoría a evidencia directa y exige registrar las limitaciones.
- Próximo paso obligatorio: cotejar M7 contra PDF consolidado y las partes Word correspondientes; revisar figuras, recortes, orden, posición y composición antes de avanzar a M8. No modificar código ni assets durante la fase de auditoría.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-SEQUENTIAL-001 — corrección de secuencia (2026-12-07)
- HEAD verificado al inicio: `7a9a1b8ec93ef130471cb12790bbda4349d67f83`; rama `redesign/manual-ux-2026-11-30`. La rama protegida `main` no se modificó.
- Se leyeron las normas vigentes y README.txt (no existe README.md en la raíz). El registro maestro vigente es Tareas_activas_38.md.
- Auditoría actualizada: commit `a403223870184a0f98351af1ef5dbd654d6fe906`. Se confirma que M1–M6 tienen cotejos textuales secuenciales, pero cobertura visual/funcional incompleta; M7 solo tiene inventario estático; M8–M10 no iniciados.
- Registro de tareas actualizado: commit `942f94b147fe92b12caae5bd89763a050045b322`. Changelog actualizado: commit `5443403e637ffec6aaa9c665cf6061d584b217f0`.
- Se fijó la regla de no avanzar al módulo siguiente hasta clasificar todas las secciones y recursos del módulo actual. El trabajo se reanuda desde M1 para completar sus pendientes, conservando QA-VIS-002 a QA-VIS-004.
- No se modificó HTML, CSS, JavaScript ni assets. Esta actualización documental no declara módulos cerrados ni pruebas visuales/Beta aprobadas.
- Próximo paso: completar M1 de principio a fin en sus pendientes visuales/funcionales; después M2, M3 y sucesivos sin saltos.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-COVERAGE-023 — M1 sección 1.2 (2026-12-07)
- HEAD al inicio: 1d64c7339313d0771b0cc6f0586c2574dce973d2; rama de trabajo redesign/manual-ux-2026-11-30; main protegida y sin cambios.
- Auditoría actualizada: commit e711926e6ba7f642f1bfef48dff12b5311f9e4e3. Plan actualizado: 19255d5f0a0682cc7fcdf6c0298d2bf243f11af8. Registro maestro actualizado: 6d45f167c64be6adfcd31277ef3c39526f0ba5ea. Changelog actualizado: f3c19b622dd183759b3bac9950d2e35873a39349.
- M1: inspección estructural de cuatro acordeones, diez subsecciones en 1.2, dos tablas en 1.2, tabla de glosario y dos iconos de advertencia; sin formularios ni reproductores.
- QA-VIS-023 registra una brecha de trazabilidad para 1.2.1–1.2.10: el cotejo M1 existente solo cita PDF pp.5–8 y DOCX Parte I párrs.109–182 y no mapea el bloque 1.2. Estado pendiente de evidencia, no omisión confirmada.
- M1 sigue abierto; no se inicia M2 hasta localizar las fuentes exactas, completar cotejo y revisión visual/responsive de M1. No se modificó código, CSS, JavaScript ni assets.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-SOURCE-MAP — trazabilidad de 1.2 (2026-12-07)
- HEAD al inicio: 33b341ce5d2bdfd47975b7c3322f9058fe5e663a; rama redesign/manual-ux-2026-11-30; main protegida y sin cambios.
- Fuente textual verificada: run 47842603679, artifact 16070121595, SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19. Se comprobaron los blobs actuales del PDF y las siete partes DOCX en la rama.
- Auditoría QA-VIS-023 ampliada: M1 1.2 agrupa temas de varias partes; se documentan correspondencias para voltaje/baterías, fusibles/relés, alimentación/ignición, masa y alternador. Ley de Ohm, P=V×I, PWM y clasificación analógica/digital no se localizaron en las siete fuentes principales. Se registró diferencia PDF/DOCX sobre alternador.
- Auditoría commit 11a8f282d442f21fa5010a3c3fa3064229a3d08f; plan commit d4cb6eb63b98aab4c277a3a6004b9af7ee0c045a; tareas commit a6638679b0730e6eb02bb7055fce97a6cf87ffd1; changelog commit 40bed2203561de505311aa8e0cab96a6da2f7ea6.
- M1 sigue abierto; falta cotejo frase por frase, tablas/iconos y pruebas responsive. M2 no se inicia hasta cerrar M1. Sin cambios de código ni assets.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-QA-024-025 — hallazgos de M1 1.2 (2026-12-07)
- HEAD al inicio: 10b65516987a91bea0a534b3dc5e424924f7a63e; rama redesign/manual-ux-2026-11-30; main protegida y sin cambios.
- QA-VIS-024 y QA-VIS-025 agregados al informe: conceptos eléctricos sin correspondencia directa localizada en las siete fuentes principales; diferencia PDF/DOCX en alternador/sistema de carga.
- Auditoría commit 1a6aec3dc39316e44f1f985cf6d942a2ce2636a9; plan commit aa3660b55be274cf9abe9a3615975e33f3cf5762; tareas commit 85e76c24d717e192e346b4f31a0181929028cda4; changelog commit 9db25a1b7207fc72663ec2c7e9208b4a44106243.
- QA-VIS-023 permanece abierto para completar trazabilidad de todos los subapartados 1.2. M1 sigue abierto; no avanzar a M2. Sin cambios en código ni assets.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-VISUAL-INVENTORY — iconos y tablas (2026-12-07)
- HEAD al inicio: 95a96b9f80909a5519fcda3fa3be18cbaf817025; rama redesign/manual-ux-2026-11-30; main protegida y sin cambios.
- Se inspeccionaron los dos iconos warning_icon.png de M1: triángulo amarillo de advertencia, no figura didáctica; CSS 34×34 px. Parte I párrs.109–182 / PDF pp.5–8 no contienen figuras didácticas para los bloques cotejados.
- Las tablas de M1 usan .table-scroll y overflow-x:auto; falta prueba real a 360/390/768/1366 px y verificación de foco/legibilidad.
- Auditoría commit 3b4d20af77cb62626050724a76fc03b3321afb8d; plan commit 8c4b6a802a6d6b2f25adf0e9ddfd88e9f39c3843; tareas commit a7e0a1057639f16a24cd96f385fd719abc447f79; changelog commit 90406757c0fa7d4c94931aaa996a752c2a598634.
- M1 permanece abierto por QA-VIS-023/024/025 y responsive pendiente. No se inicia M2. Sin cambios en HTML/CSS/JS/assets.
