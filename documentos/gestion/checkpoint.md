# Checkpoint de continuidad — Manual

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

- Mantenimiento del checkpoint: se trasladaron los 7 registros más antiguos al histórico para cumplir el máximo de 30; archivo commit b066d343d3698c54d03ff16be8204652d649347a.

- Changelog de mantenimiento del histórico actualizado en commit 53530c66c9704e4a82c09c39a5221dfb716691a3.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-QA-026 — requisito complementario de electrónica vehicular (2026-12-07)
- HEAD verificado al inicio: `cf2905f9631be4359b4378c095e2f7739af33a07`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y no modificada.
- Se amplió la auditoría única con QA-VIS-026 para evaluar la cobertura introductoria de electrónica vehicular y sistemas modernos de encendido.
- Se aclaró el criterio editorial: las ampliaciones técnicas correctas incorporadas después de la migración se conservan aunque no aparezcan en el PDF/DOCX; la ausencia en la fuente no constituye por sí sola una omisión.
- Se añadieron como requisitos de evaluación DC/AC, magnitudes eléctricas, polaridad, sistemas nominales 12/24 V, batería, alternador, regulación, distribución/protección y sistemas de encendido por llave, botón/Smart Key, tarjeta y activación sin botón mediante autorización electrónica/pedal de freno.
- Restricción: requisito documentado únicamente; no se modificó HTML, CSS, JavaScript ni assets ni se implementaron aún los nuevos temas.
- Pruebas: lectura de normas y registros; inspección estática del panel 1.2 en `modulos/modulo1.html`. Sin navegador ni prueba visual ejecutada.
- Pendientes: cotejo detallado de 1.2.1–1.2.10; investigación técnica con fuentes fechadas; revisión del glosario y otros bloques M1; QA visual móvil/escritorio y evidencia de cierre.
- Siguiente: continuar auditoría M1 sin avanzar a M2 hasta cerrar todas las verificaciones.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-1.2-MAPPING — matriz individual (2026-12-07)
- HEAD de inicio: `ff788914a677987da1993034fa3c6924c8909bc2`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y sin cambios.
- QA-VIS-023 ampliado con matriz individual de 1.2.1–1.2.10, citando páginas del PDF y párrafos de las Partes III, VI y VII.
- QA-VIS-024 ampliado con validaciones pendientes: sentido convencional de corriente/electrones, carácter nominal de 12/24 V, rango analógico 0–12 V, alcance de PWM y regla Add-a-Fuse.
- Se conserva la distinción entre contenido fuente, ampliaciones técnicas y diferencia PDF/DOCX sobre alternador. QA-VIS-026 sigue como requisito, no como implementación.
- No se modificó HTML, CSS, JavaScript ni assets. No se ejecutó navegador; las pruebas visuales siguen pendientes.
- Pendientes: validar técnicamente las afirmaciones; cotejar tablas/avisos y glosario; revisar los demás bloques de M1; pruebas móvil/escritorio y cierre con evidencia.
- Siguiente: completar validaciones y revisión restante de M1 antes de M2.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-1.3-GLOSSARY — cotejo textual (2026-12-07)
- HEAD de inicio: `0d658d2cd6aca0dea5d5e3a29dec2445da8e8924`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y sin cambios.
- Se completó cotejo textual de 1.3 con PDF p.7 / DOCX Parte I párrs.140–163 y del glosario 1.4 con PDF p.8 / DOCX Parte I párrs.166–182.
- QA-VIS-002 y QA-VIS-003 conservan diferencias textuales concretas que deberán corregirse después de la auditoría, sin eliminar las competencias ni definiciones fuente.
- Las entradas técnicas complementarias del glosario pueden conservarse; la ubicación del glosario al final de M1 es correcta.
- Sin cambios en HTML/CSS/JS/assets. No se ejecutó navegador ni investigación externa por falta de herramientas disponibles en la conexión; ambas validaciones siguen pendientes.
- Pendientes: resolver técnicamente QA-VIS-024/025/026; inspeccionar visualmente M1 en móvil/escritorio; revisar acordeones, navegación, tablas e iconos; cerrar M1 con evidencia.
- Siguiente: completar la auditoría funcional/visual restante de M1 antes de iniciar M2.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-STATIC-QA — inspección estructural (2026-12-07)
- HEAD de inicio: `feedd27f51783013c9c52c00822274b5f88797a5`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y sin cambios.
- QA estático de M1: 14 IDs sin duplicados, tres enlaces internos válidos, dos tablas con wrappers de scroll, dos iconos de advertencia con tamaño CSS 34×34 px y scripts locales presentes.
- CSS contiene breakpoints móviles/escritorio y foco visible en los contenedores de tablas; no se considera evidencia de renderizado visual real.
- No se modificó HTML/CSS/JS/assets. No se abrió navegador ni se tomaron capturas.
- Pendientes: pruebas visuales reales móvil/escritorio, interacción de acordeones/navegación, teclado/foco/scroll, validaciones técnicas QA-VIS-024/025/026 y correcciones posteriores a auditoría.
- Siguiente: completar inspección visual y funcional de M1 cuando exista entorno de navegador; no iniciar M2 mientras M1 siga abierto.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-INTRO-PRESABERES-027 — cotejo 1.1 (2026-12-07)
- HEAD de inicio verificado: `5a188a0aafc8adb6b456b15743917355af3908b9`; rama `redesign/manual-ux-2026-11-30`; `main` sin modificaciones.
- Cotejados propósito/introducción y 1.1 con PDF pp.5–6 y DOCX Parte I párrs.109–138.
- QA-VIS-027 registra correspondencia fuente-web y cuatro ampliaciones a validar: reporte sin SIM/cobertura, LBS reducido a triangulación, garantía universal de corte remoto seguro y coherencia de lista GNSS.
- No se localizaron figuras didácticas de fuente en los párrafos de 1.1; los medios tempranos del DOCX son preliminares/de portada.
- Sin cambios HTML/CSS/JS/assets. Sin navegador ni consulta externa; no se declara aprobación visual ni validación técnica externa.
- M1 continúa abierto. Pendiente: tablas/avisos, revisión funcional restante y evidencia visual real. M2 permanece bloqueado hasta cierre de M1.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-TABLE-NAV-028 — tablas y revisión estática (2026-12-07)
- HEAD de inicio: `38fe69f8e301ed8bdc0cd678a15f2bcbf1f0ba77`; rama de trabajo exclusiva; `main` intacta.
- QA-VIS-028 documenta tabla complementaria de ubicaciones, tabla de glosario, dos iconos warning y revisión estática de acordeones/navegación/CSS.
- Código contempla ARIA, Escape, foco/Tab, búsqueda asíncrona y scroll de tablas; sin navegador funcional. Chromium headless no pudo cargar el sitio remoto por timeout; sin screenshots ni viewport real.
- Sin cambios en HTML/CSS/JS/assets. M1 abierto; pendientes de corrección editorial, validación técnica y prueba visual/funcional real. M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-TEXT-ALIGN-029 — alineación introductoria (2026-12-07)
- Se registra QA-VIS-029: `#m1-introduccion` fuerza alineación izquierda y contradice el criterio global de texto justificado de `Normas_repositorio.md`, salvo aprobación específica.
- No se modifica CSS. Pendiente confirmar autorización y resolver en fase posterior. M1 permanece abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-SCOPE-ONLY-AUDIT — alcance corregido (2026-12-07)
- El responsable confirmó que la fase actual es exclusivamente auditoría visual comparativa del manual web frente a PDF y Word.
- Solo comparar y registrar hallazgos en el archivo único de auditoría. No corregir, implementar ni modificar código, contenido web, estilos, imágenes, estructura o recursos.
- La inspección de código/DOM no se considera evidencia de comparación visual. Los controles sin renderizado real permanecen pendientes.
- Las correcciones pertenecen a una fase posterior, sujeta a autorización expresa. Continuar el cotejo fuente-web apartado por apartado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-VISUAL-030 — introducción M1 (2026-12-07)
- Norma específica de auditoría visual comparativa incorporada a `Normas_repositorio.md` en commit `6d37202c0bfbb50b134b012da1926cb50bf31193`.
- QA-VIS-030 registra el bloque M1: PDF pp.5–8, Word Parte I párrs.109–182 y `modulos/modulo1.html`.
- Inventario Word Parte I: dos imágenes en párrafos preliminares 1 y 3; no se localizaron imágenes fuente en el cuerpo 109–182. Los dos warning del HTML son iconos.
- No se pudo ejecutar comparación visual lado a lado: no hay render web ni render de páginas PDF/Word disponible en esta conexión. Pendiente evidencia visual real; sin PASS.
- No se modificó código, estilos, contenido ni assets del manual. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-RENDER-CI-031 — evidencia web recuperada (2026-12-07)
- Se recuperó el artefacto `qa-visual-manual-303` del workflow `QA visual responsive del manual`, run 47858867300, commit 77d4caf380e859a52d523e4957a4957d87caf1c9, artifact 16077667877.
- Chromium/Playwright generó capturas de M1 en 320, 360, 390, 430, 768, 850, 1024 y 1440 px. Ocho respuestas HTTP 200; cero overflow horizontal; dos imágenes cargadas; cero rotas; cero sin alt; cero errores JS/consola.
- Se revisaron capturas móvil 390 y escritorio 1440. El render web M1 ya está disponible. El compare Git 77d4caf...892099d confirma que los commits posteriores solo cambiaron documentación/gestión y borraron informes históricos; no cambiaron módulos, estilos, scripts ni assets.
- El artefacto de fuentes aporta texto, medios DOCX y renders PDF selectivos pp.41,42,67,68,72,73; no aporta renders PDF pp.5–8 ni páginas Word Parte I 109–182. La paridad visual comparativa sigue pendiente por ese lado de la evidencia.
- QA-VIS-031 añadido a la auditoría única. No se modificó el manual ni los documentos fuente. M1 sigue abierto; M2 bloqueado.
- Próximo: resolver renderizado de las páginas fuente por un método automatizado/local disponible y continuar el cotejo visual M1.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-CALLOUT-032 — clasificación de iconos (2026-12-07)
- QA-VIS-032: en el render web M1, «REGLA DE FUSIBLES» y «Importante: la ubicación no es universal» comparten el mismo triángulo amarillo `warning_icon.png`.
- Clasificación pendiente, no defecto confirmado: las fuentes PDF pp.7–8 y Word Parte I párrs.109–182 no muestran figura equivalente. Contrastar con la convención general de nota importante vs advertencia en otros módulos.
- Se revisó el artefacto Pages actual: no contiene PDF/DOCX fuente. `fuentes-extraidas.zip` contiene texto/medios y solo renders PDF selectivos pp.41,42,67,68,72,73. La búsqueda exacta en Library no encontró los originales.
- No se utilizaron presentaciones ni manuales complementarios como sustitutos. La paridad visual fuente-web M1 sigue pendiente; el render web M1 ya está recuperado.
- Sin cambios al manual ni a las fuentes. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-TABLE-033 — tabla 1.2.10 responsive (2026-12-07)
- QA-VIS-033 confirmado en capturas Chromium M1 de 320 y 390 px: tabla de tres columnas comprimida; encabezados y términos se parten en fragmentos, filas excesivamente altas.
- El hint «Desliza horizontalmente» aparece, pero el documento no presenta overflow. HTML asigna `.table-scroll`; la regla CSS de `min-width:520px` requiere `.table-scroll--wide`, clase ausente en ese wrapper.
- Es un defecto responsive de contenido complementario web; no una omisión fuente PDF/Word M1. No modificar CSS/HTML durante auditoría.
- Próximo: revisar la tabla del glosario en móvil. M1 sigue abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-VISUAL-RECHECK-029 — alineación y glosario (2026-12-07)
- Las capturas Chromium CI confirman que el propósito M1 aparece alineado a la izquierda en móvil 390 y escritorio 1440 px; QA-VIS-029 queda confirmado visualmente frente a la norma de justificación.
- La tabla del glosario se revisó a 320/390 px: no se aprecia recorte lateral; términos y definiciones se envuelven en varias líneas. Sin nuevo hallazgo independiente; conservar observación de legibilidad para el cotejo de fuente.
- Sin cambios productivos. M1 abierto y M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-EDITORIAL-NAV-034 — revisión editorial y navegación (2026-12-07)
- Se amplió `Normas_repositorio.md` con requisitos técnicos para imágenes (nombre, tipo, medidas, relación de aspecto, posición, alineación, ajuste de texto y viewport), iconos funcionales en línea (Lock/Unlock/Check Engine/EPC), títulos/economía del lenguaje, navegación, metatexto y aclaraciones redundantes.
- QA-VIS-034 registra título web 1.3 más extenso que los títulos fuente y dos frases metatextuales en cierres de 1.3 y 1.4 que describen la organización del manual. Se distinguen de referencias concretas útiles como «Consultar el M5».
- M1 no presenta Lock/Unlock/Check Engine/EPC en línea en el tramo revisado; los triángulos warning son iconos independientes ya clasificados.
- Navegación HTML M1: botón Contenido, índice global `manual-toc`, retorno al índice principal, acordeones 1.1–1.4 y retorno al inicio. La interacción/destino real del índice queda pendiente de prueba funcional.
- Los párrafos 109–182 de Parte I no tienen figuras fuente en el inventario; por ello no hay medidas/proporciones fuente para comparar en ese bloque. La comparación visual fuente-web sigue pendiente; M1 abierto; M2 bloqueado.
- No se modificó el manual ni documentos fuente.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-SOURCE-REPO-AVAILABLE (2026-12-07)
- El árbol Git recursivo confirma los originales: `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` (13,957,866 bytes; blob 2fb4f9e24421a53108803d5e1a4c140c560a8def); Word Parte I `documentos/fuentes/Manual Borrador_parte I.docx` (2,213,477 bytes; blob 49f85292df0ae2eabe6e7ec538f9025ef462ce84).
- La anotación anterior de búsqueda sin resultados en Library solo aplica a esa biblioteca, no al repositorio. La limitación es descargar/renderizar los binarios desde la conexión actual, no la ausencia de fuentes.
- Continúa pendiente render PDF pp.5–8 y páginas Word Parte I párrs.109–182. Buscar alternativa local/automatizada sin pedir intervención y sin modificar fuentes/manual.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-ICONOGRAPHY-EDITORIAL-RULES (2026-12-07)

- Se aclaró que «Imágenes para referencia visual» y rótulos equivalentes no deben aparecer en el manual web: todas las imágenes del repositorio son referencias visuales por su naturaleza. Se deben localizar y registrar; retirar esos rótulos solo en una fase de corrección autorizada. No retirar imágenes ni pies técnicos.
- Criterio de triángulos: amarillo = nota importante que requiere atención; rojo = advertencia cuyo incumplimiento puede causar daño al sistema eléctrico del vehículo. `warning_icon.png` fue verificado visualmente como amarillo; `warning_icon1.png` es el segundo recurso, asignado a la categoría roja por indicación del responsable.
- Se identificaron iconos independientes: `assets/images/m7_sleep_mode_locks.png` (Lock) y `assets/images/m7_sleep_mode_unlocks.png` (Unlock). Cada uno debe utilizarse para su función y revisarse en contexto, tamaño, proporción y alineación.
- QA-VIS-032 debe reevaluarse con la clasificación semántica nueva; no se cambia el manual durante la auditoría.
- Se actualizaron Normas, auditoría única, tareas y plan. Sin cambios a HTML/CSS/JS/assets ni documentos fuente. M1 continúa abierto; M2 bloqueado hasta cerrar M1.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-QA-VIS-036 (2026-12-07)

- Recorrido estático de M1–M12: no aparece el rótulo literal «Imágenes para referencia visual». Se registraron pies descriptivos M4/M7 y un intro de grupo M7 para evaluar si la frase genérica puede retirarse sin perder información técnica.
- Triángulo amarillo encontrado en M1/M3; triángulo rojo en M2–M9. Se debe clasificar cada aviso según si ignorarlo puede causar daño al sistema eléctrico, sin basarse solo en el rótulo «importante»/«precaución».
- M7 usa m7_sleep_mode_locks.png con cierre remoto (línea 239) y m7_sleep_mode_unlocks.png con apertura (línea 343). La figura compuesta m7_bloqueo_seguros_iconos.png no reemplaza los dos iconos independientes.
- QA-VIS-032 queda pendiente de clasificación contextual. Sin cambios al manual. M1 abierto; M2 bloqueado.

 
## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002 — PRIORIDAD DE COTEJO VISUAL Y RENDER M1 (2026-12-07)

- Norma prioritaria: comparación lado a lado de PDF/Word renderizados frente al manual web renderizado, para comprobar contenido y fidelidad gráfica. HTML, CSS y texto extraído no reemplazan evidencia visual.
- Se resolvió el bloqueo de acceso binario creando una herramienta auxiliar en la rama de trabajo: `.github/workflows/qa-source-visual-m1.yml`. GitHub Actions tiene acceso al PDF y DOCX fuente; el flujo convierte Word a PDF con LibreOffice y renderiza mediante PyMuPDF.
- PDF objetivo: páginas 5–8. Word objetivo: páginas que contengan párrafos 109–182 de `Manual Borrador_parte I.docx`. El artefacto `qa-source-render-m1` debe incluir PNG/TXT y `word-page-paragraph-map.txt`.
- Ejecución #47890510692 en curso al crear este checkpoint. Próximo paso obligatorio: consultar estado, descargar artefacto, inspeccionar renders, comparar con capturas web desktop/móvil y registrar hallazgos en la auditoría única.
- Procedimiento reusable: abrir Actions → workflow «QA visual de fuentes — M1» → ejecución/artefacto `qa-source-render-m1`; o modificar el workflow/fuentes en la rama de trabajo para activar push. Mantener M1 abierto hasta evidencia comparativa. No iniciar M2.
- No se cambió HTML/CSS/JS/assets ni documentos fuente; solo se agregó herramienta auxiliar QA y se actualiza gestión documental. `main` permanece protegida.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-RENDER-DIAG-038 (2026-12-07)
- HEAD verificado al iniciar: c63ba8b5e5bdbde0634d2d79164ba23f4cac00a6, rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Se consultó run 47890510692/job 146879157604: FAILURE. Checkout e instalación completados; el render falló al abrir DOCX con python-docx por `BadZipFile: Bad CRC-32 for file 'word/media/image5.png'`. No se publicó artefacto (0 artifacts).
- El commit c63ba8b ya contiene la solución: extraer solo `word/document.xml` mediante zipfile/lxml, evitando validar medios corruptos que no son necesarios para extraer párrafos. Ese commit no disparó el workflow porque el filtro push no incluía archivos de gestión.
- Se amplía el filtro push con `documentos/gestion/checkpoint.md`; este commit de checkpoint debe iniciar una ejecución con el código corregido. Reutilizar el workflow `.github/workflows/qa-source-visual-m1.yml`, revisar el artefacto `qa-source-render-m1` y el mapa `word-page-paragraph-map.txt`.
- Pendiente inmediato: comprobar nuevo run y artefacto; comparar renders PDF pp.5–8 y Word párrs.109–182 contra capturas Chromium M1 desktop/móvil; registrar hallazgos en la auditoría única. Sin evidencia de fuente renderizada no hay PASS.
- Sin cambios a HTML/CSS/JS/assets ni documentos fuente; M1 abierto, M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-RENDER-TRIGGER-039 (2026-12-07)
- Commit documental anterior: faa58c54a2d9f90d82f808177b4bf466d4f557dc. El workflow no apareció entre las ejecuciones asociadas a ese SHA; solo se observó Pages build. Se inspecciona el disparador en un commit separado para asegurar que GitHub registre la actualización del workflow.
- Se conserva el filtro de checkpoint y se añade revisión identificable del workflow. El código de extracción XML directa de HEAD c63ba8b permanece vigente.
- Próximo: consultar Actions para este nuevo SHA; si no se inicia automáticamente, la conexión disponible no ofrece dispatch manual. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-VISUAL-SOURCE-039 (2026-12-07)
- HEAD anterior: f3a6920d2cc9158335c2fc83e543c557f7ac0ab9; rama de trabajo exclusiva. `main` permanece sin cambios.
- Se resolvió el bloqueo del render Word: run 47893102337/job 146888333452 SUCCESS. Artifact 16091319603 `qa-source-render-m1` (1.8 MB; SHA-256 51eb151d13f95cc2142e2d67251d44f91c37b290a204711dc0081a7c5959f833). Procedimiento: checkout de rama → LibreOffice headless DOCX→PDF → PyMuPDF PDF pp.5–8 a 2× y Word páginas que contienen párrafos 109–182 a 1.8× → mapa `word-page-paragraph-map.txt`.
- Causa resuelta de run anterior: python-docx validaba medios DOCX y fallaba por CRC en `word/media/image5.png`. La versión actual lee solo `word/document.xml` con zipfile/lxml, evitando recorrer medios. El nuevo run confirma la corrección.
- Se inspeccionaron visualmente renders PDF pp.5–8, Word Parte I páginas 6–9 y capturas web M1 desktop 1440 y móvil 390. QA-VIS-039 documenta el cotejo. En ese tramo no hay figuras didácticas fuente; el texto principal está presente; se confirman visualmente las diferencias editoriales ya registradas en QA-VIS-002/003/004/034. M1 sigue abierto.
- Siguiente etapa obligatoria: M1 1.2.1–1.2.10. Renderizar PDF pp.32–33 y DOCX Parte III párrs.53–64,106–107,204–217,241–259; Parte VI 108–170; Parte VII 159–163,209–210,825–877,1072–1075,1222–1230,1266–1291. Comparar con web 1.2 a escritorio/móvil; no pasar a M2.
- Sin modificaciones productivas ni a documentos fuente. Herramientas auxiliares QA únicamente en rama de trabajo.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-RENDER-MERGE-040 (2026-12-07)
- El workflow auxiliar separado para M1 1.2 no generó ejecución en el push de prueba; solo se inició Pages. Para evitar depender de un workflow recién agregado, se integra el job de render eléctrico como segundo job del workflow ya registrado y ejecutado `.github/workflows/qa-source-visual-m1.yml`.
- Se amplían sus filtros a las fuentes Word Partes III, VI y VII. El nuevo job renderiza PDF pp.32–33 y fragmentos DOCX de los rangos registrados en QA-VIS-039. Se corrigen escapes del script para normalización de texto y saltos de línea.
- Se retira el workflow separado no ejecutado. El próximo push de checkpoint debe activar ambos jobs en el workflow conocido. M1 sigue abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-ELECTRICAL-RENDERS-040 (2026-12-07)
- Commit de inicio del render eléctrico: 5aa247dde0583414a8e7444a0aacf1baa24596ea. Run 47894752310 SUCCESS; jobs 146894171973 (M1 1.2) y 146894172768 (Parte I, repetido), artifact 16094590575 `qa-source-render-m1-electrical` (22,143,437 bytes; SHA-256 4fc10783d9a6b6ce4709a3078c55235f0e5856242f3adbb9b87388d27de597d9).
- Render: PDF pp.32–33; Parte III páginas 3,4,6,12,13,16,17; Parte VI pp.5–8; Parte VII pp.8,9,33,34,35,37,47,50,51,56,57,58. Mapas por párrafo y PNG/TXT en artifact. El flujo combinado ya funciona.
- Se inspeccionaron las páginas renderizadas y capturas web M1 1440/390. QA-VIS-040 documenta clasificación de figuras: baterías de PDF p.33/Parte III p.4 están en preinstalación; imágenes de arnés/empalmes/ignición/fusibles/relés/alternador corresponden a procedimientos/diagnóstico. No se deben copiar a M1 fundamentos solo por similitud temática.
- Confirmada la compresión móvil de tabla 1.2.10 (QA-VIS-033) y observación de glosario móvil. M1 abierto por tablas, avisos y navegación/interacción. M2 bloqueado.
- No se modificó el manual productivo ni las fuentes. Herramientas auxiliares QA únicamente.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-TRIGGER-CLEANUP-041 (2026-12-07)
- Tras validar los renders de M1 Parte I y 1.2, se retiran del filtro push los disparadores por cambios en checkpoint y en el propio workflow. Mantener únicamente los cuatro archivos fuente PDF/DOCX relevantes (Manual Borrador.pdf y Partes I/III/VI/VII) para evitar repetir renders por commits documentales.
- El flujo conserva `workflow_dispatch` para ejecuciones manuales desde GitHub Actions. Los cambios de normas, auditoría, tareas o checkpoint ya no lanzan automáticamente renderizaciones costosas.
- Resultado de la última ejecución de render: run 47894752310 SUCCESS, ambos jobs y artefactos publicados. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-REPO-STATE-042 (2026-12-07)
- Verificación final de ramas por GitHub API: rama de trabajo HEAD 6f663e3753f88c700d8604d3a40f6f6f4aa3742b; `main` HEAD 9371492ebe968f9b4f6913d1d6f5e319c5e063e9, sin cambios realizados. La API informa `protected=false` tanto para la rama de trabajo como para `main`; aunque la instrucción del responsable es tratar `main` como protegida y no modificarla, la protección técnica no aparece activada en GitHub. No cambiar configuración sin autorización.
- El repositorio no contiene `README.md` en la raíz; el documento existente es `README.txt`, que se consultó para arquitectura y checklist.
- Estado de los renders: run 47893102337 SUCCESS (PDF pp.5–8/Word Parte I); run 47894752310 SUCCESS (PDF pp.32–33/Word Partes III/VI/VII). QA-VIS-039 y QA-VIS-040 registrados. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-DEV-BLOCKER-LOG-001-043 (2026-12-07)
- Se crea documentos/gestion/Registro_bloqueos_y_metodos_resolucion.md con procedimiento acumulativo e incidentes BLK-001 a BLK-004.
- BLK-001 CRC DOCX: RESUELTO con extracción directa de word/document.xml mediante zipfile/lxml + LibreOffice/PyMuPDF; run 47893102337 SUCCESS.
- BLK-002 workflow eléctrico sin ejecución: RESUELTO integrando el job al workflow M1 conocido; run 47894752310 SUCCESS.
- BLK-003 README.md ausente: RESUELTO para lectura usando README.txt.
- BLK-004 API informa protected=false en main y rama de trabajo: PARCIAL; main permanece intacta, no se cambia configuración sin autorización.
- Se agrega regla de continuidad en Normas_repositorio.md. NORMAS_DESARROLLO.md no se modifica por prohibición expresa.
- Continuación M1: inspección de modulos/modulo1.html identifica dos avisos con warning_icon.png amarillo; QA-VIS-041 registra clasificación contextual pendiente. No hay cambios productivos.
- Próximo: cerrar clasificación de avisos, responsive de tablas, navegación/acordeones y QA-VIS-024/025. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-DEV-BLOCKER-LOG-001-M1-CONTINUITY-044 (2026-12-07)
- Registro de bloqueos y norma de continuidad creados en commit 9ee632db21294600ec7917e0915db815a4f68bc5.
- Se documentan BLK-001 a BLK-004 y la regla de diagnosticar, cambiar método y continuar tareas independientes sin simular resultados.
- Continuación M1: inspección de modulo1.html líneas 235–243 y 302–305; QA-VIS-041 separa el cuestionamiento Add-a-Fuse de la nota de ubicación. Sin cambios productivos.
- Siguiente: revisión de avisos, responsive, acordeones/navegación y QA-VIS-024/025. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-QA-VIS-041-045 (2026-12-07)
- Se agregó QA-VIS-041 al informe único: ambos avisos de M1 1.2 usan triángulo amarillo; «REGLA DE FUSIBLES» queda vinculado a QA-VIS-024 y la nota de ubicación requiere clasificación por consecuencia, no por el rótulo «Importante».
- Evidencia: modulos/modulo1.html líneas 235–243 y 302–305; capturas web M1 desktop 1440 y móvil 390 ya inspeccionadas en el bloque QA-VIS-040.
- No se cambió HTML, CSS, JS ni assets. Próximo: resolver clasificación contextual con evidencia técnica, revisar responsive/interacción de tablas, acordeones y panel lateral; M1 abierto, M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-BETA-CHECKS-046 (2026-12-07)
- Se amplía Pruebas_Beta_Manual.md con cinco controles específicos de M1: tabla 1.2.10, glosario 1.4, cuatro acordeones, enlaces profundos/retorno, sincronización de panel al scroll y clasificación de triángulos.
- Revisión estática adicional: main.js inicializa aria-expanded/aria-controls y contiene apertura progresiva del siguiente acordeón; navigation.js gestiona hash/popstate, apertura del panel por enlaces, menú móvil, Escape y ciclo de foco. La prueba real de interacción y scroll sigue pendiente, no se declara aprobada.
- CSS de M1: .table-scroll--wide aplica min-width:520px, pero la tabla 1.2.10 usa solo .table-scroll; el problema responsive está registrado en QA-VIS-033. No se modifica código durante auditoría.
- Siguiente: validar semántica de avisos, QA-VIS-024/025 y comportamiento en navegador/Beta cuando se disponga de entorno. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-PLAN-UPDATE-047 (2026-12-07)
- Se actualiza el plan de auditoría para incluir el registro de bloqueos y QA-VIS-041. La prueba Beta M1 ahora incluye tabla 1.2.10, glosario, cuatro acordeones, navegación por hash/scroll y clasificación de triángulos.
- HEAD registrado tras commits de esta continuidad: 5b04408bb064dcb4b97f681cff0c5940aa3e9383. Los commits anteriores incluyen 9ee632db (documento de bloqueos/norma), 91cbf8de (tarea transversal) y 9bb5f1f4 (QA-VIS-041).
- No se modificó manual productivo ni fuentes. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-RENDERS-CONTINUITY-048 (2026-12-07)
- Se descargó y abrió el artefacto GitHub Actions 16094590575 qa-source-render-m1-electrical (run 47894752310; SHA-256 4fc10783d9a6b6ce4709a3078c55235f0e5856242f3adbb9b87388d27de597d9). ZIP de 22,143,437 bytes; herramientas de inspección local unzip y visor de imágenes.
- Se inspeccionaron los renders fuente: PDF p.33 (1224×1584) y Word Parte III p.4 (1024×1448) contienen las mismas cuatro figuras de baterías, en orden diagramas serie/paralelo y luego fotografías serie/paralelo. Están bajo «Verificación del Sistema de Baterías» dentro de preinstalación; no corresponden a M1 fundamentos 1.2.4. QA-VIS-042 registra el cotejo y remite verificación de destino a M3.
- Se inspeccionó Word Parte VII p.56: encabezado 2.5.7 y desarrollo de diagnóstico de alternador/carga, lista de causas y comienzo de medición de tensión. El PDF pp.32–33 no presenta ese desarrollo. M1 1.2.5 es una introducción que remite diagnóstico al módulo correspondiente; QA-VIS-043 mantiene pendiente la prevalencia de versiones y cotejo del módulo de destino.
- QA-VIS-044: aviso «Importante: la ubicación no es universal» clasificado como advertencia roja según la norma por el riesgo de dañar circuitos al intervenir sin confirmar el diagrama; actualmente usa warning_icon.png amarillo. El aviso «Use siempre Add-a-Fuse» no se clasifica hasta validar técnicamente alcance y consecuencias. Sin cambios productivos.
- Evidencia web de M1 usada: capturas Chromium del run 47858867300 (1440/390), previamente registradas en QA-VIS-040; no se generó nueva captura de navegador en esta continuación.
- Siguiente: revisar visualmente M3 para el destino de las figuras de batería y el módulo de diagnóstico para alternador; cerrar QA-VIS-024/025, QA-VIS-033/034 y pruebas funcionales de M1. M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-NAV-AUTOMATION-049 (2026-12-07)
- Descargado y examinado artefacto 16076068382 qa-navigation-manual-303.zip del run 47858867300 (commit de prueba 77d4caf380e859a52d523e4957a4957d87caf1c9).
- report.md: PASS, 230/230 comprobaciones. Para M1 confirma deep link HTTP 200, hash conservado, acordeón destino expandido, ubicación activa, retorno al índice, Enter/Espacio, autoavance al final del panel, no avance por clic/scroll ascendente, no cascada y conservación de foco/hash.
- QA-VIS-045 registra la evidencia. QA-VIS-001 sigue abierto porque no se verificó sincronización del panel lateral con scroll manual. La apertura/cierre de los cuatro acordeones de M1 y la revisión visual responsive siguen pendientes.
- Se actualizó Pruebas_Beta_Manual.md separando checks automatizados aprobados de verificaciones manuales restantes. No se modificó código ni recursos.
- M1 abierto; M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-RESPONSIVE-REPORT-050 (2026-12-07)
- Descargado el artifact 16077667877 qa-visual-manual-303.zip del run 47858867300/job 146767196119. SHA-256 ZIP 0ff8c5cc76b70197696fa9caf73f37dd6cb2cab82a7a6e2bd79bd440fc388894.
- Reporte: Chromium/Playwright, 149 ejecuciones, FAIL, 34 incidencias; cero errores de consola. En las 96 páginas productivas M1–M12: HTTP 200, sin overflow global, imágenes rotas ni alt ausente según métricas generales.
- M1: ocho viewports (320/360/390/430/768/850/1024/1440) sin overflow global, imágenes rotas, alt ausente ni JS. Dos triángulos de 34×34. Tabla 1.2.10 a 320 px: 238 px de ancho; a 390 px: 308 px; no tiene scroll interno en ninguno de los dos casos. La captura 390 confirma palabras fragmentadas y filas altas; el mensaje «Desliza horizontalmente» aparece sin scroll real. QA-VIS-033 confirmado.
- QA-VIS-046 registra 34 señales en M4/M7/M11, aún sin clasificar como defectos: M4 dos imágenes de 127/161 px frente a expectativa fija 260; M7 imágenes con alturas naturales diversas, dos grupos con 11 px de diferencia vertical y seis iframes frente a cuatro esperados; M11 muestra tres figuras ST-907 cargadas mientras el script espera dos. Se exige cotejo de fuentes antes de aceptar o descartar.
- M1 sigue abierto por QA-VIS-001/002/003/004/024/025/029/033/034, clasificación de Add-a-Fuse, validación documental, responsive y pruebas manuales restantes. M2 bloqueado. Sin cambios productivos.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-CHECKPOINT-051 (2026-12-07)
- Último commit documental previo: b7c74a218629fb6338cbe0e642f2a96af2d7e421.
- Se consolidan QA-VIS-042 a QA-VIS-046 y la actualización de QA-VIS-033 en el informe único. El artefacto fuente M1 eléctrico fue descargado e inspeccionado; se confirmaron visualmente las figuras PDF p.33 ↔ Word Parte III p.4 y el desarrollo Word Parte VII p.56.
- QA-VIS-044: aviso de ubicación no universal debe usar triángulo rojo en la futura fase autorizada; el aviso Add-a-Fuse permanece sin clasificación hasta validación técnica.
- QA-VIS-045: navegación M1 automatizada PASS 230/230; scroll manual del panel lateral y revisión manual de cuatro acordeones siguen pendientes.
- QA-VIS-046: QA responsive FAIL con 34 señales, concentradas en M4/M7/M11. M1 no tiene fallos de carga, overflow global, alt ausente ni errores JS en 8 viewports; QA-VIS-033 sí permanece confirmado por compresión visual de tabla 1.2.10 y mensaje de scroll sin scroll interno.
- No se modificaron HTML, CSS, JS, recursos ni fuentes. M1 sigue abierto; M2 bloqueado por secuencia de auditoría.
- Próximo: cerrar los pendientes M1 QA-VIS-001/002/003/004/024/025/029/033/034 y completar Beta manual. Reutilizar artefactos y procedimientos ya registrados; no repetir extracción/renderizado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-AXE-ACCESSIBILITY-052 (2026-12-07)
- Descargado y revisado artefacto 16077167032 qa-accessibility-manual-303.zip, run 47858867300/job 146767195828.
- axe-core/Chromium: M1 a 390 y 1366 px, HTTP 200, cero violaciones (críticas, serias, moderadas o menores) y cero incomplete. QA-VIS-047 registrado como PASS automatizado.
- El job general quedó REVIEW por 4 violaciones moderadas en M6/M12 y nodos incomplete en otras páginas; no son hallazgos de M1. La revisión manual de lector de pantalla/teclado/contenido alternativo sigue pendiente.
- M1 abierto por QA-VIS-001/002/003/004/024/025/029/033/034, clasificación de Add-a-Fuse y Beta manual. Sin cambios productivos.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-CHECKPOINT-053 (2026-12-07)
- Commit documental anterior: cc88b544a2322f9c9f631095ab924dee4204fd3c.
- QA-VIS-047: M1 obtuvo PASS de axe-core en 390 y 1366 px, sin violaciones ni nodos incomplete. La revisión manual de accesibilidad sigue pendiente.
- QA-VIS-045: navegación automatizada 230/230 PASS; no acredita scroll manual del panel lateral ni prueba individual de los cuatro acordeones.
- QA-VIS-046: el QA responsive general falla por 34 señales de M4/M7/M11; M1 no reporta fallos generales de carga/overflow/alt/JS en ocho viewports. QA-VIS-033 sigue confirmado por compresión de tabla 1.2.10 y aviso de scroll sin overflow interno.
- M1 sigue abierto; no iniciar M2. Próxima prioridad M1: revisión manual de navegación/scroll y cierre de las validaciones QA-VIS-001/002/003/004/024/025/029/033/034. Sin cambios productivos.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-SKILLS-GLOSSARY-VISUAL-054 (2026-12-07)
- Se reutilizaron los artefactos qa-source-render-m1.zip y qa-visual-manual-m1.zip; se inspeccionaron directamente renders PDF pp.7–8, Word Parte I pp.8–9 y capturas web M1 390/1440 px.
- QA-VIS-048: 1.3 mantiene siete competencias y orden general; la web añade introducción/cierre y condensa detalles ya registrados en QA-VIS-002. 1.4 transforma doce definiciones numeradas fuente en tabla de dos columnas y agrega términos complementarios; se confirman diferencias QA-VIS-003. En móvil la tabla es alta/estrecha, sin recorte lateral observado.
- No se identifican figuras fuente omitidas en las páginas cotejadas. No se modificó código, contenido ni recursos.
- M1 permanece abierto por QA-VIS-001/002/003/004/024/025/029/033/034, avisos, validaciones técnicas y pruebas manuales. M2 bloqueado.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-PRESABERES-VISUAL-055 (2026-12-07)
- Se inspeccionaron renders PDF p.6 y Word Parte I p.7, comparándolos con capturas Chromium web M1 390/1440 px.
- QA-VIS-049: los cuatro apartados fuente 1.1.1–1.1.4 mantienen orden general en web. En 1.1.2 la fuente presenta dos viñetas («Triangulación» y «Sincronización de Tiempo»); la web amplía a tres bloques, sustituye el término por «Trilateración y cálculo de posición» y no explicita altitud en la frase de coordenadas. No hay figuras fuente omitidas en esa página.
- QA-VIS-004 sigue pendiente de validación técnica; no se modificó contenido ni código.
- M1 abierto; M2 bloqueado por secuencia.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-CHECKPOINT-056 (2026-12-07)
- Commits documentales recientes: fa6e96b5a5ecea48fd068fc4cfeb5c522b230a9b (QA-VIS-048) y c7d15962a43c95af9ba99d7a132ed0b5b34c65e7 (QA-VIS-049).
- QA-VIS-048: cotejados renders PDF pp.7–8, Word Parte I pp.8–9 y capturas web 390/1440 px. M1 1.3 conserva siete competencias y orden general, con condensaciones ya descritas en QA-VIS-002; M1 1.4 convierte doce definiciones numeradas en tabla de dos columnas y agrega términos complementarios, con pérdidas/cambio de términos ya descritos en QA-VIS-003. Sin figuras fuente omitidas en estas páginas.
- QA-VIS-049: cotejados PDF p.6, Word Parte I p.7 y web 390/1440. M1 1.1 conserva cuatro apartados; 1.1.2 amplía dos viñetas fuente a tres bloques, cambia «Triangulación» por «Trilateración» y no explicita altitud en la frase de coordenadas. QA-VIS-004 sigue pendiente de validación técnica.
- Evidencia fuente reutilizada: qa-source-render-m1.zip; evidencia web: qa-visual-manual-m1.zip y qa-visual-manual-303.zip. No se repitieron renders ni capturas. Se inspeccionaron directamente los PNG de fuente y web.
- Sin cambios en HTML/CSS/JS, imágenes ni documentos fuente. Fase de auditoría exclusivamente observacional.
- M1 continúa abierto: QA-VIS-001/002/003/004/024/025/029/033/034, QA-VIS-041/044 y pruebas manuales siguen pendientes. M2 permanece bloqueado.
- Siguiente: completar cotejo visual de las subsecciones M1 1.2.1–1.2.10 frente a las fuentes que realmente contienen contenido equivalente, confirmar explícitamente las secciones que son ampliaciones web sin equivalente fuente y mantener abiertas las validaciones técnicas que requieran aprobación. No confundir secciones adicionales con omisiones del original.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-ELECTRONICA-VISUAL-057 (2026-12-07)
- HEAD previo verificado: 1130c49c701a8ea1918906c9505b201eb3214325; `main` permanece en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9. Solo se actualiza la rama de trabajo.
- QA-VIS-050: cotejados visualmente los renders PDF pp.32–33, Word Parte III/VI/VII indicados en el informe y captura web M1 390 px (con referencia a 1440 px). Se revisaron las imágenes PNG completas de fuente y los tramos 1.2.1–1.2.10 de la captura web.
- La sección 1.2 web es una síntesis conceptual ampliada; las fuentes de batería, fusibles, relés, arnés, alimentación y alternador pertenecen a procedimientos concretos. No se trasladan ni se declaran omitidas en M1 por similitud temática. Queda pendiente comprobar su paridad en los módulos de destino.
- QA-VIS-033 se mantiene confirmado: tabla 1.2.10 móvil con palabras fragmentadas, columnas comprimidas/filas altas y aviso de desplazamiento sin scroll interno real.
- QA-VIS-024/025/033/034 y Beta manual permanecen abiertos. M1 no se cierra; M2 sigue bloqueado por secuencia.
- Sin cambios en HTML/CSS/JS, imágenes ni documentos fuente. Auditoría visual observacional; evidencia reutilizada desde `qa-source-render-m1-electrical.zip` y `qa-visual-manual-m1.zip`.
- Siguiente prioridad: continuar cotejo visual M1 y cerrar los hallazgos abiertos con evidencia directa; después verificar manualmente la interfaz cuando haya navegador real. No iniciar M2.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M1-INTRODUCCION-VISUAL-058 (2026-12-07)
- QA-VIS-051: comparación visual de PDF p.5, Word Parte I p.6 y web M1 390/1440 px.
- Los cuatro párrafos y su orden se conservan; el subtítulo «Propósito del manual» es editorial adicional. No hay figuras fuente en esa página.
- Hallazgo: la web presenta fragmentación de palabras con guiones en cortes de línea, muy visible a 390 px y también presente a 1440 px. No se detectó pérdida o recorte de párrafos en el tramo inspeccionado.
- Se registra únicamente el hallazgo; no se modifica HTML/CSS/JS, contenido ni recursos. No se determina causa CSS ni se propone como corrección ejecutada.
- M1 sigue abierto; M2 no inicia. QA-VIS-001/002/003/004/024/025/029/033/034 y QA-VIS-041/044 permanecen activos, además de QA-VIS-051 y Beta manual.
- Siguiente: continuar cotejo visual M1 con las evidencias fuente disponibles y registrar diferencias sin resolver código.


- Ampliación QA-VIS-051: inspeccionados los recortes de M1 320/360/390/430/768/1024/1440 px. El patrón de división de palabras con guion aparece en los siete; impacto visual mayor en 320/360 px. Sin cambios productivos.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-FUENTE-HTML-PDF-059 (2026-12-07)
- Se localizó y verificó `documentos/fuentes/manual/manual.html` (920,066 bytes) y sus 115 PNG asociados `manual001.png`–`manual115.png`.
- El HTML reproduce páginas del documento original con imagen de página y texto posicionado como capa HTML. En varias páginas el PNG es blanco/casi blanco y el texto está en nodos HTML; por tanto, para cotejo visual se inspeccionan ambas capas y nunca se interpreta el PNG aislado.
- Mapeo inicial: p.5 introducción; p.6 presaberes 1.1–1.2; p.7 conocimientos para instalación; p.8 términos; p.9 inicio de parte II. PNG 001 y 009–010 visualizados como prueba de que el método permite recuperar imágenes/ubicación original.
- Desde este checkpoint, `documentos/fuentes/manual/manual.html` es fuente visual complementaria prioritaria junto a PDF/Word. Uso exclusivo de referencia, no plantilla para convertir o reemplazar el manual web actual.
- Método alternativo documentado: fetch_file del HTML, localizar pageN-div y extraer el PNG asociado mediante encoding base64 para inspección directa. No se modificó código, contenido, imágenes ni fuentes.
- M1 sigue abierto; M2 bloqueado. Continuar auditoría solo registrando hallazgos.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-ESTRUCTURA-FUENTE-060 (2026-12-07)
- QA-VIS-053: el HTML convertido de la fuente presenta p.6 «I-PRESABERES» con cuatro temas numerados 1.1–1.4; la web los numera 1.1.1–1.1.4. Fuente p.7 ubica siete competencias bajo 2.1; web las presenta como 1.3. Fuente p.8 titula glosario «3. Términos y conceptos claves»; web lo presenta como 1.4.
- La correspondencia temática y orden se conserva, pero la jerarquía/numeración difiere. No se decide prevalencia hasta cotejar PDF Manual Borrador y Word vigentes.
- Páginas 5–8 del HTML fuente no tienen imágenes de contenido visibles; PNG casi blanco con texto HTML posicionado. Página 9 sí contiene cuatro imágenes de GPS, pertenecientes a Parte II.
- La fuente HTML se mantiene como referencia visual adicional, no plantilla ni reemplazo del manual web. Sin cambios productivos.
- M1 abierto; M2 bloqueado. Continuar registrando hallazgos, sin resolver código.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-CONTROL-FUENTES-061 (2026-12-07)
- Se verificó que las dos rutas del PDF consolidado (`documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf`) apuntan al mismo blob SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; no son versiones distintas.
- QA-VIS-049 ya aporta render PDF p.6 y Word Parte I p.7 y confirma los cuatro temas/orden, pero no especifica la numeración individual. No se afirma que PDF/Word confirmen una de las jerarquías numéricas.
- QA-VIS-053 permanece abierto como diferencia observada entre HTML convertido y web, sin prevalencia definida. No se modifica producción ni se inicia M2.
