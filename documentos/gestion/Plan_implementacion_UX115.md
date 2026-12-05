# Plan de revisión humana — MAN-UX115

- Fecha de inicio: 2026-12-02.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD de inicio: `ab3060440209e3b320ce9d172728fbef0d5bf27e`.
- Evidencia base: artefacto Actions `15683977547`, run `47031072302`.
- Estado: EN CURSO.

## Objetivo

Clasificar manualmente los candidatos del comparador Word→HTML sin asumir que las coincidencias heurísticas son omisiones reales y sin incorporar contenido técnico inseguro, obsoleto, específico de modelo no verificado o que vulnere privacidad.

## Fases

### Fase 1 — Revisión contextual prioritaria (actual)
- Cotejar las Partes III, VI y VII con M1–M10.
- Clasificar cada candidato: ya cubierto, paráfrasis suficiente, omisión válida, duplicado, obsoleto/no aplicable, bloqueado por seguridad/privacidad o pendiente de evidencia.
- Registrar índice del bloque, módulo destino, justificación y decisión.
- Identificar contradicciones y contenido técnico existente que requiera corrección.
- Estado: revisión inicial de estructura completada; clasificación exhaustiva pendiente.

### Fase 2 — Validación técnica y de privacidad
- Verificar tensión, pines, fusibles, cableado y compatibilidad mediante ficha oficial de modelo/revisión exactos o responsable técnico.
- No publicar listas de vehículos no aptos ni métodos de bloqueo por marca sin evidencia OEM.
- No incorporar instrucciones para ocultar micrófonos ni impedir que personas afectadas conozcan la captación de audio.
- Exigir aviso/consentimiento y revisión de privacidad/legal antes de describir servicios de captación de audio.
- Si no existe fuente fiable, clasificar como BLOQUEADO; no inferir ni inventar.

### Fase 3 — Implementación controlada
- Definir tareas atómicas por módulo y sección.
- Auditar cada archivo, conservar su blob SHA como respaldo exacto y registrar el alcance antes de editar.
- Modificar únicamente contenido aprobado; conservar estructura, IDs, navegación y estilos no relacionados.
- Comparar el archivo contra el blob de respaldo y revertir diferencias fuera de alcance.

### Fase 4 — Code Review y pruebas
- Revisar exactitud técnica, claridad, duplicados, referencias, enlaces, estructura y accesibilidad.
- Ejecutar pruebas locales y GitHub Actions disponibles.
- Inspeccionar capturas en viewports 360/390/768/1366 cuando se modifique presentación.
- No declarar validación de navegador real, lector de pantalla ni beta si no se ejecutaron.

### Fase 5 — Cierre y continuidad
- Actualizar auditoría, registro de tareas, changelog y checkpoint en cada commit.
- Cerrar únicamente los candidatos con evidencia y pruebas.
- Continuar automáticamente con Partes I/II/IV/V y luego con tareas de imagen/tipografía que sigan abiertas.

## Criterios de aceptación

1. Cada candidato relevante tiene una decisión explícita y trazable.
2. Ningún dato OEM, pinout, procedimiento de bloqueo o compatibilidad se incorpora sin fuente verificable.
3. Ningún texto promueve captación de audio encubierta o ausencia de aviso a personas afectadas.
4. Los cambios productivos tienen respaldo, diff acotado, Code Review favorable y pruebas correspondientes.
5. El checkpoint registra el HEAD, fase, tarea, resultados, bloqueos y siguiente paso.


## Avance de implementación — Parte III (2026-12-02)
- Respaldo de `modulos/modulo3.html`: `19502593825e9f8c19fb80f87420b222a3d66760`.
- Correcciones limitadas a tres bloques del apartado de voltaje: precisión serie/paralelo, indicador del tablero/toma de encendedor y método de medición con multímetro.
- No se incorpora la recomendación fuente de mantener siempre conectada la batería; se mantiene bloqueada hasta validar un procedimiento específico del fabricante.
- Pendiente: diff contra respaldo, Code Review y workflow Chromium completo.


## Revisión de Parte III y decisión para Parte VI (2026-12-02)
- Parte III: 97 candidatos mapeados por rangos contra M3/M4/M6/M7. Los temas de inspección, higiene, desmontaje, cableado y relés ya tienen cobertura temática; no se importan duplicados. Las recomendaciones técnicas no verificadas quedan bloqueadas.
- Corrección de tensión en M3 publicada en `aaa5f078`; QA run `47033029606` SUCCESS (105/105 navegación, 63 ejecuciones responsive sin incidencias, 0 violaciones axe, observaciones incomplete pendientes de revisión manual).
- Parte VI: siguiente implementación acotada, añadir a M7 la distinción entre instalar ubicación GPS y habilitar bloqueo remoto. No importar lista de modelos ni método CDI/bobina de alta.
- Parte VII: conservar bloqueo de contenido de micrófono oculto/secreto; no agregar pinouts ni compatibilidades sin ficha OEM exacta.
- Lista Beta independiente no encontrada; utilizar temporalmente workflow QA vigente y mantener pendiente la formalización de la lista Beta.


## Avance de Parte VI — criterio seguro de inmovilización
- Se incorporó en M7 la separación entre ubicación GPS y bloqueo remoto, la exigencia de método documentado/validado y la prohibición de activar corte de motor con el vehículo en movimiento.
- Respaldo M7: `869f4245a8d39b591108abcb9d1eeb5286cc3142`.
- No se importan listas de modelos ni instrucciones de corte del DOCX sin evidencia OEM.
- Pendiente: Code Review y workflow Chromium; continuar revisión contextual de Parte VI y luego Parte VII.


## Corrección preventiva adicional — Sleep Mode en M7
- Se reemplazó la simulación genérica del cierre de puertas (retirar/desconectar sensor o forzar pestillo con destornillador) por el uso exclusivo del procedimiento OEM de servicio.
- Se condicionó el cierre remoto a que lo exija el fabricante y no haya personas dentro ni se comprometa la salida del técnico.
- Se sustituyó el tiempo fijo 3–5 min por el tiempo de reposo específico del fabricante.
- Respaldo M7: `9e6491d303dc98e2e80ad0079f0327fe2fd66a90`.
- Pendiente: QA Chromium y Code Review.


## Avance de Parte VII — privacidad del micrófono
- Se incorpora un requisito de autorización e información/consentimiento o base legal aplicable; no se acepta la solicitud del cliente como sustituto automático; se prohíbe captación encubierta y se restringe el acceso a audio.
- Respaldo M2: `e7a45ecd639fc13c6a1eb9ee2d6b1ded6a0f95aa`.
- No se agregan instrucciones para ocultar micrófonos ni pinouts de parlante sin ficha OEM.
- Pendiente: Code Review y QA Chromium.


## Avance de Parte VII — apartado de parlante
- Se añade 2.3.4 con descripción general de reproducción de mensajes desde el centro de control cuando el equipo/servicio lo admitan.
- Compatibilidad, pines y arnés deben verificarse con ficha OEM exacta; no se infieren colores ni pinouts.
- Se incluyen protección del cableado, fijación sin interferencia con sistemas de seguridad y prueba autorizada.
- Respaldo M2: `14cfb9d59ec27d2fe8bbc65faa2a7b275f9ce3a9`.
- Pendiente: Code Review y QA Chromium.


## Actualización de estado — 2026-12-02
- M2: apartado de parlante y salvaguardas de privacidad para micrófono implementados y probados.
- M7: advertencias de bloqueo remoto y Sleep Mode revisadas; MAN-UX-SAFETY-011 permanece bloqueado por decisión P0 previa.
- Parte III: triage de 97 candidatos; tres correcciones de precisión en M3.
- Partes I/II/IV/V: triage inicial de 375 candidatos; cotejo bloque a bloque pendiente.
- Parte VII: cobertura M4/M6/M8/M10 identificada; consumo parasitario y pinouts no verificados permanecen bloqueados.
- QA commit `551c8ba9`: responsive 63/63, navegación 105/105, axe 0 violaciones/0 críticas (REVIEW por incomplete M7/M10), Pages SUCCESS.
- El registro activo continúa en `Tareas_activas_13.md`; checkpoint actual conserva 30 entradas y las anteriores se archivan en `checkpoint_historico.md`.

## QA de M2 y continuidad — 2026-12-03
- QA del commit `828ed9c6fcd1fd294a8cd21331ba07e6717d5b18`: workflow `47036520778` SUCCESS en los tres jobs (axe-core, navegación/teclado y responsive).
- M2: axe en 390/1366 px, HTTP 200, cero violaciones y cero incomplete. Captura M2/390 inspeccionada sin overflow horizontal observado.
- El reporte global conserva estado REVIEW por iframes de vídeo externos de M7 y un incomplete M10. No cerrar la revisión global de accesibilidad por este resultado.
- El QA automatizado no sustituye pruebas reales de audio ni valida pinouts/compatibilidad OEM.
- Siguiente fase: clasificación contextual de Parte VI (106 candidatos) y Parte VII (665 candidatos); preservar los procesos del manual y las normas editoriales vigentes.

## Triage contextual de Partes VI/VII — 2026-12-03
- Parte VI: 121 bloques, 106 candidatos heurísticos. Se clasificó tramo inicial: cortes CDI/bobina y listas por modelo quedan bloqueados sin evidencia OEM; la separación ubicación GPS/bloqueo ya está cubierta en M7; no duplicar.
- Parte VII: 816 bloques, 665 candidatos. No importar ubicaciones ocultas/confidencialidad de micrófono. El bloque fuente sobre parlante bidireccional requiere verificación funcional y no se afirma en M2. El bloque 828 propone una prueba con batería desconectada 24–48 h y queda bloqueado por contradecir el proceso del manual.
- Aplicar las normas MAN-EDITORIAL-NOLEGAL-001 y MAN-PROCESS-FIDELITY-001; no añadir términos legales, ni alterar procesos. No se modificó HTML productivo.
- La revisión sigue abierta; continuar clasificación detallada de candidatos de VI/VII.

## Revisión técnica de candidatos de batería — 2026-12-03
- Se revisaron los candidatos de Parte VII 662–829, 830–855 y 894. La prueba de dejar la batería desconectada 24–48 horas queda BLOQUEADA por contradecir el proceso del manual.
- Los procedimientos de consumo parasitario, conexiones de multímetro y rangos mA no se importan sin procedimiento OEM/experto; no deben presentarse como valores universales.
- La comparación de consumo con GPS conectado/desconectado es distinta de desconectar la batería y solo podría evaluarse con procedimiento autorizado para el vehículo y equipo.
- M4 línea 256 recomienda no requerir desconexión de terminal de batería/chasis; M8 prohíbe pruebas genéricas no autorizadas. Sin contradicción detectada en los pasajes actuales.
- Sin cambios productivos. Continuar auditoría contextual de los candidatos restantes.


## Continuidad de revisión contextual — 2026-12-03
- Se amplió la revisión de Parte VI a los bloques 21–134 y de Parte VII a 21–660, contrastando los temas con M4, M6 y M8.
- Parte VI: quedan bloqueados los métodos de corte/ignición, manipulación de sensores de puerta, señales de apertura y afirmaciones por modelo sin documentación OEM. Las recomendaciones generales de empalmes/alimentación se solapan con M4; evitar duplicados.
- Parte VII: pinouts de parlante/buzzer/sensores quedan pendientes de fichas oficiales exactas. Los requisitos generales de instalación (57–366) se solapan con módulos existentes. Desinstalación/reactivación (368–486) requiere cotejo granular con M6; diagnóstico (487–660) con M7/M8/M5.
- La clasificación anterior es contextual y por bloques temáticos; no equivale a cerrar todos los candidatos heurísticos. No se modifica contenido productivo.
- Siguiente tramo: cotejar Parte VII 368–660 bloque a bloque con M6/M7/M8, identificar brechas válidas y registrar cada decisión. Mantener abiertos los bloqueos OEM y MAN-UX-SAFETY-011.

## Cotejo de Parte VII 368–660 — 2026-12-03
- 368–486: desinstalación/reactivación con cobertura temática en M6; queda pendiente la matriz subpaso a subpaso.
- 487–523: diagnóstico GPS con cobertura temática en M8; compatibilidad, reprogramación, antenas y sustitución REC requieren evidencia.
- 524–576: fusibles/relés; no importar inversión genérica de conexiones de relé (bloque 570) ni terminales sin diagrama exacto. La sustitución de fusible debe conservar tipo y amperaje especificados.
- 578–592: accesorios; solapamiento M2/M4. Verificaciones genéricas pueden cotejarse, pero pinouts y señales dependen de ficha exacta.
- 593–634: atención de reclamos y no arranque. Desconectar GPS (603–605) no equivale a desconectar batería. La restauración del circuito original no autoriza improvisar conexiones.
- 635–660: señal de ignición y botón de pánico; cobertura temática M4/M7, sin importar colores/pines no verificados.
- Próximo: construir matriz granular M6/M8 por subpaso y cerrar candidatos restantes; no modificar HTML mientras no exista omisión concreta validada.

## Implementación M6 — verificación posterior a desinstalación
- Tarea atómica: MAN-UX115-M6-POSTCHECK-01.
- Respaldo M6: blob `2e0fcb424be91cb8ed4b38c5224a1ad2a3bb02b3`.
- Cambio previsto: hacer explícita la comprobación condicional de las funciones/circuitos realmente intervenidos, siguiendo procedimiento específico del vehículo.
- Límites: no añadir secuencia eléctrica, prueba de corte, desconexión de batería ni conducción. No tocar M7 ni MAN-UX-SAFETY-011.
- Aprobación: solo tras diff acotado, Code Review y prueba de estructura HTML.

## Resultado de implementación M6 — 2026-12-03
- Se implementó `MAN-UX115-M6-POSTCHECK-01` en `modulos/modulo6.html`, sección 6.6, commit `0879c8a3c19cb8ac373193345faf5a4a3e422479`.
- El único cambio productivo es una línea de verificación condicional de las funciones afectadas (ignición/arranque, seguros y accesorios), siguiendo procedimiento aprobado.
- Se excluyeron pruebas de corte, desconexión de batería y conducción del vehículo.
- Code Review manual: sin bloqueos. Estructura HTML validada mediante balanceo de etiquetas y unicidad de sección.
- Run `47093600136` de QA Chromium responsive/navegación/axe-core se encontraba en ejecución; completar revisión al terminar.


### Actualización 2026-12-03 — QA M6 y cotejo Parte VII 135–366
- MAN-UX115-M6-POSTCHECK-01: implementada en M6 6.6, commit `0879c8a3c19cb8ac373193345faf5a4a3e422479`.
- QA run `47093600136`: SUCCESS en responsive Chromium, navegación/teclado y axe-core WCAG.
- Cotejo adicional de Parte VII 135–366: los aspectos de arnés, alivio de tensión en conectores, protección, reinstalación, limpieza y checklist ya están representados en M4/M5/M6. No duplicar.
- Se excluyen pruebas con probador incandescente, colores/pines y comandos de bloqueo/apagado remoto de la fuente hasta contar con documentación OEM y procedimiento autorizado de la variante exacta.
- Pendiente: bloques 203–227 (documentación y coordinación con monitoreo), resto de candidatos de Parte VII y Parte VI; continuar cotejo de las demás partes. MAN-UX115 permanece EN CURSO.


## MAN-UX115-M4-MONITORING-01 — flujo de validación con monitoreo (2026-12-03)
- Estado: auditoría completada; diseño aprobado para implementación.
- Archivo destino: `modulos/modulo4.html`, sección 4.4, después de 4.4.5.
- Respaldo exacto: blob SHA `ff493182d81487365f6f6826bff366ae4ea37e48`.
- Contenido a incorporar: completar la Orden de Trabajo y evidencia; remitir al centro de monitoreo por canal autorizado un resumen que identifique tipo de trabajo, servicio, IMEI/identificador cuando corresponda, funciones instaladas, ubicación del trabajo y observaciones relevantes; esperar confirmación de recepción; coordinar pruebas con el oficial; permanecer disponible y ejecutar únicamente acciones solicitadas que correspondan a funciones instaladas y procedimientos autorizados; contrastar ubicación física con plataforma; registrar resultado o incidencia antes del cierre.
- No duplicar los datos ya registrados en M3 ni las pruebas manuales 4.4.1. No introducir un ejemplo de mensajería obligatorio ni métodos de corte, pinouts, pruebas de inmovilización no aprobadas o cambios a procesos del vehículo.
- Validación: diff contra respaldo; revisión HTML/estructura; Code Review; workflow Chromium responsive, navegación/teclado y axe-core; inspección de artefactos. Beta real no se declara si no se ejecuta.


### Implementación — MAN-UX115-M4-MONITORING-01
- Se implementó la subsección 4.4.6 en M4 con el flujo de documentación, comunicación autorizada, confirmación de recepción, coordinación de pruebas y cierre por confirmación o incidencia documentada.
- Se conserva la distinción entre pruebas manuales (4.4.1) y validación desde monitoreo. Las funciones remotas se limitan a procedimientos autorizados y validados; no se incluyen métodos de corte ni secuencias de inmovilización.
- Respaldo: ff493182d81487365f6f6826bff366ae4ea37e48. Comparación estática acotada y revisión estructural preliminar PASS.
- Pendiente: QA Chromium responsive, navegación/teclado, axe-core e inspección de artefactos.


### Validación final — MAN-UX115-M4-MONITORING-01
- Run 47096601308 SUCCESS: Chromium responsive 63/63; navegación/teclado 105/105; axe-core 22 escaneos con 0 violaciones. M4 no presenta incomplete en 390/1366 px.
- Pages build/deploy 47096599254 SUCCESS.
- Capturas M4 productivo 390/1366 inspeccionadas; sin overflow observado.
- Tarea atómica cerrada. La revisión global de accesibilidad permanece REVIEW por incomplete ajenos al cambio (iframes M7 y M10 móvil) y no sustituye lector de pantalla ni Beta.


## MAN-UX115-POWER-PERIPH-01 — alimentación y periféricos no documentados (2026-12-03)
- Estado: auditoría completada; implementación aprobada.
- M2: añadir 2.3.5 Buzzer y 2.3.6 Sensores de temperatura/nivel de combustible. Explicación funcional general; exigir verificación de compatibilidad de unidad, periférico, interfaz y configuración mediante documentación oficial. Sin pines, colores, voltajes, asignaciones ni compatibilidad por modelo no verificada.
- M4: añadir criterio de alimentación en 4.1: no tomar energía de líneas de sensores/circuitos críticos y comprobar capacidad del circuito para consumo del GPS y accesorios según documentación técnica.
- Límites: no importar bloques 6–16 de micrófono (ocultamiento/confidencialidad), pinouts del parlante/buzzer/sensores ni métodos de corte. No recomendar desconectar batería.
- Respaldos: M2 d1c61890d32d340c7894edc1d0590d63b52617bb; M4 05f9b280b73493a714e48b52605eabcffcd28623.
- QA: diff acotado, revisión editorial/técnica, Chromium responsive, navegación/teclado, axe-core y Pages.


### Implementación — MAN-UX115-POWER-PERIPH-01
- M2 2.3.5–2.3.6: contenido general de buzzer y sensores de temperatura/nivel de combustible, condicionado a compatibilidad exacta y documentación del fabricante.
- M4 4.1: selección de fuente de alimentación sin usar líneas de sensores/circuitos críticos y comprobación de capacidad para el consumo del GPS y accesorios.
- Se excluyeron pinouts, colores, salidas, calibraciones y compatibilidad por modelo sin evidencia OEM. No se importó el contenido de micrófono 6–16 ni se modificó el proceso de batería.
- Code Review estático preliminar PASS. QA pendiente.


## MAN-UX115-M6-RESTORE-FINISH-01 — cierre de restauración en desinstalación (2026-12-03)
- Estado: auditoría completada; implementación aprobada.
- Archivo: modulos/modulo6.html, sección 6.6.
- Añadir criterio para retirar solo fijaciones exclusivas de GPS que no sean parte del aislamiento/protección original; asegurar conductores originales y verificar que no queden cables expuestos, sueltos o conectados innecesariamente.
- Precisar que, cuando el proceso lo requiera, se confirme con monitoreo que el equipo quedó retirado del servicio.
- Mantener restauración de circuitos bajo diagrama/procedimiento autorizado. No agregar pasos de relé/corte, método de localización por botón de pánico, duración de vencimiento, reglas REC ni prueba con conducción/batería desconectada.
- Respaldo M6: 124812e0d48df4da139b7601f4c1dd6f2dc6b7a1.
- QA: diff acotado, Code Review y workflow Chromium/axe/Pages.


### Implementación — MAN-UX115-M6-RESTORE-FINISH-01
- Se implementan las dos omisiones de los bloques 404–406 y 430 en M6 6.6, sin alterar el proceso de restauración eléctrica.
- El retiro de materiales se limita a elementos de fijación exclusivos del GPS que no formen parte del aislamiento/protección original.
- La confirmación con monitoreo se exige solo cuando el proceso vigente lo requiera.
- Respaldo: 124812e0d48df4da139b7601f4c1dd6f2dc6b7a1. Code Review estático preliminar PASS.
- QA Chromium/axe/Pages pendiente.


### Validación — MAN-UX115-M6-RESTORE-FINISH-01
- Run 47098438059 SUCCESS: responsive 63/63; navegación/teclado 105/105; axe 22 escaneos/0 violaciones. M6 sin incomplete en 390/1366.
- Pages run 47098435074 SUCCESS. Captura M6 móvil inspeccionada sin overflow.
- Tarea atómica completada. MAN-UX115 global continúa abierta.

## MAN-UX115-M8-POWER-01 — diagnóstico de posible pérdida de alimentación (2026-12-03)
- Estado: auditoría completada; implementación aprobada.
- Archivo: modulos/modulo8.html, sección 8.2.1.
- Añadir como posible causa de ausencia de ubicación una interrupción de alimentación; indicar que se registren indicadores y se derive la comprobación eléctrica a personal autorizado y procedimiento aprobado. No reconectar ni manipular conductores durante el triage.
- No importar reubicación oculta, duración de respaldo interno, REC/modelos no validados, pruebas de fusibles/relés, pines ni cortes.
- Mantener MAN-UX-SAFETY-011 P0 bloqueada; M8 remite actualmente a un apartado M7 que contiene un método de prueba de corte.
- Siguiente: respaldar M8, implementar el párrafo/bullet, Code Review y QA.


### Implementación — MAN-UX115-M8-POWER-01
- Se añade a M8 8.2.1 la interrupción de alimentación como causa posible de ausencia de ubicación.
- Se limita la respuesta a registrar indicadores y remitir la revisión eléctrica a personal autorizado/procedimiento aprobado; sin reconexiones ni manipulación de circuitos durante triage.
- Respaldo: f1bdb3292a86b14774ab601f0d1fa37e6bb0036c. Code Review estático preliminar PASS.
- QA Chromium/axe/Pages pendiente.


### Validación — MAN-UX115-M8-POWER-01
- Run 47099228637 SUCCESS: responsive 63/63; navegación 105/105; axe 22 escaneos/0 violaciones. M8 sin incomplete en 390/1366.
- Pages run 47099227142 SUCCESS. Captura M8 móvil inspeccionada sin overflow.
- Tarea atómica completada. MAN-UX115 global continúa abierta.

## MAN-UX115-M8-BATTERY-CAUSES-01 — causas alternativas de descarga de batería (2026-12-03)
- Estado: auditoría completada; implementación aprobada.
- Archivo: modulos/modulo8.html, sección 8.3.
- Añadir un párrafo breve con causas generales: batería deteriorada, estacionamiento prolongado, trayectos cortos, luces/accesorios activos, módulos que no entran en reposo, sistema de carga y consumo de otros circuitos.
- Aclarar que son posibilidades, no conclusiones; la descarga posterior a una instalación no demuestra que el GPS sea responsable.
- No añadir mediciones, valores mA/voltaje, pruebas de alternador, desconexión de batería, comparación GPS conectado/desconectado ni métodos de aislamiento.
- Siguiente: respaldar M8, implementar, Code Review y QA.


### Implementación — MAN-UX115-M8-BATTERY-CAUSES-01
- Se añade en M8 8.3 un párrafo con causas generales de descarga de batería, indicando que son hipótesis y que la coincidencia temporal no prueba responsabilidad del GPS.
- No se importan métodos de diagnóstico eléctrico, valores de corriente/voltaje ni procesos de desconexión.
- Respaldo M8: 68a9233af7265ae80a1127e831520446c5fca9df. Code Review estático preliminar PASS.
- QA Chromium/axe/Pages pendiente.


## Estado final de MAN-UX115 — 2026-12-03
- Clasificación humana de Parte VI 1–142 y Parte VII 1–924: COMPLETADA.
- Seis mejoras de contenido seguras implementadas en M2/M4/M6/M8 y validadas con Chromium, navegación/teclado, axe-core y Pages.
- Los cinco commits productivos pasaron QA responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones y Pages SUCCESS.
- Los módulos modificados no presentan overflow ni incomplete en 390/1366 px. El reporte axe global queda REVIEW por un iframe M7 y un incomplete M10 móvil, sin violaciones axe.
- Beta manual: PENDIENTE. No existe una lista de pruebas Beta en el repositorio y no se ejecutaron pruebas con usuarios.
- Bloqueos: MAN-UX-SAFETY-011 P0 y procedimientos/modelos eléctricos sin documentación OEM exacta. No desbloquear sin evidencia y autorización.
- No se modificó main. Checkpoint conservado con 30 registros recientes y archivo histórico actualizado.
