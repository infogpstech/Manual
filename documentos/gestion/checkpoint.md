

### MAN-CP-MAN-UX115-PARITY-COMPLETE
- Fecha: 2026-12-03. HEAD de código y docs previo: 39942bea1b399a783938e559a32e8c61aee15b09.
- Run 47031072302 SUCCESS; 1,649 bloques Word→HTML comparados; artefacto 15683977547 con TSV/Markdown.
- Totales heurísticos: 79 exactos, 327 probables, 464 revisar paráfrasis y 779 posibles omisiones. La clasificación no equivale a omisión real; se detectaron índices, dedicatorias, direcciones y encabezados como falsos positivos.
- MAN-UX115: auditoría automática completada; revisión humana pendiente. No se importó texto automáticamente.
- Próximo: revisar contenido técnico operativo vigente en Partes III/VI/VII; verificar contexto de imágenes, seguridad, vigencia y fuentes antes de integrar.

### MAN-CP-MAN-UX115-HUMAN-REVIEW-START
- Fecha: 2026-12-02. Rama: `redesign/manual-ux-2026-11-30`. HEAD de inicio: `ab3060440209e3b320ce9d172728fbef0d5bf27e`; tree: `58698845d8ed6c0f599122596c19f3b698deeae3`.
- Estado Git verificado: la rama está 1,695 commits ahead y 4 behind `main`, con historial divergente; merge-base `da34f3ba9d74379eb037f2c60972ab6edcc26551`. No modificar, mergear ni rebasar `main`.
- Se descargó el artifact `15683977547` del run `47031072302`; el informe compara 1,649 bloques. Totales corregidos: 79 exactos, 327 probables, 464 paráfrasis, 779 posibles omisiones heurísticas.
- Revisión contextual inicial: Parte III (153 bloques), VI (121) y VII (816) cotejadas con M2/M3/M4/M7/M10. Se identifican correcciones técnicas candidatas en M3, restricción de procedimientos de bloqueo sin evidencia OEM y bloqueo editorial de instrucciones de ocultamiento/secreto de micrófono.
- Candidatos pendientes de clasificación exhaustiva: 97 Parte III, 106 Parte VI, 665 Parte VII. No se modificó código productivo.
- Documentos de esta fase: `Auditoria_MAN-UX115_Revision_Humana_2026-12-02.md`, `Plan_revision_MAN-UX115.md`, actualización de `Tareas_activas_12.md`.
- Próximo: completar Parte III, validar fuentes técnicas/privacidad y definir correcciones acotadas con blob SHA de respaldo.

### MAN-CP-MAN-UX115-PART-III-VOLTAGE-FIX
- Fecha: 2026-12-02. HEAD de inicio: `90274fda1d2fbc2df1a7e6814274853e836ea97d`; tree: `aba7fff6a668cace3396b2d98166be21bffa9e6a`.
- Respaldo exacto de `modulos/modulo3.html`: blob SHA `19502593825e9f8c19fb80f87420b222a3d66760`.
- Se corrigen tres bloques de texto: tensión/capacidad de baterías en serie/paralelo; indicador de voltaje del tablero y toma de encendedor; prohibición de inferir tensión por brillo del probador y medición con multímetro.
- No se modifica la recomendación general sobre desconexión de batería porque requiere criterio OEM; tampoco pinouts, relés, cableado ni métodos de bloqueo.
- Diff y Code Review estáticos pendientes de verificación final; el workflow `qa-visual-manual.yml` debe ejecutarse por cambio en `modulos/**`.

### MAN-CP-MAN-UX115-PART-III-TRIAGE-QA
- Fecha: 2026-12-02. HEAD probado: `aaa5f078d0dc5bb88ee4a1b0e7db5ed34cd93887`.
- Parte III: 97 candidatos mapeados por rangos. Inspección M3, higiene/desmontaje M6, cableado M4 y señales/relés M7 ya cubren los principales temas. No importar contenido duplicado ni indicaciones de lubricantes, herramientas metálicas, calibres, cortes o esquemas específicos no validados.
- QA run `47033029606`: SUCCESS. Navegación 105/105; responsive 63 ejecuciones y 0 incidencias; axe 0 violaciones y 0 críticas, pero estado REVIEW por 4 iframes de vídeo M7 (incomplete en 390/1366) y contraste incompleto M10 a 390 px.
- No se localizó lista Beta independiente en 472 rutas del árbol; pendiente documental.
- Próxima etapa: añadir a M7 el criterio seguro que separa aptitud de ubicación GPS y bloqueo remoto. Mantener `main` intacta.

### MAN-CP-MAN-UX115-PART-VI-SAFE-IMMOBILIZATION
- Fecha: 2026-12-02. HEAD de inicio: `143afd46024b74e97594fe82fa07cb0c45b4a60f`; tree: `de7154cf4d9b4162f8322a7e1a1a2e64bdf577cc`.
- Respaldo exacto M7: blob SHA `869f4245a8d39b591108abcb9d1eeb5286cc3142`.
- Se añade al bloque de advertencia de M7: ubicación GPS y bloqueo remoto son evaluaciones independientes; no improvisar cortes sin método documentado/validado para la variante exacta; no activar comandos que interrumpan el motor con el vehículo en movimiento y limitar inmovilización a condiciones seguras validadas con el vehículo detenido.
- No se incorporan listas de modelos ni métodos de corte de CDI/bobina de alta.
- Code Review y workflow Chromium pendientes; continuar con Parte VI y VII.

### MAN-CP-MAN-UX115-SLEEPMODE-SAFETY
- Fecha: 2026-12-02. HEAD de inicio: `cabbf6d23abd62c7413fd2eefbf05f02fb1e7ce7`; tree: `17fec651862212422645e1323be88a9b5766af39`.
- Respaldo exacto M7: `9e6491d303dc98e2e80ad0079f0327fe2fd66a90`.
- Se eliminan instrucciones genéricas para retirar/desconectar sensores o forzar pestillos con destornillador; si una puerta debe permanecer abierta, usar solo procedimiento OEM. Cierre remoto condicionado a procedimiento OEM, vehículo sin personas dentro y salida segura del técnico. Tiempo de reposo según fabricante, sin intervalo universal 3–5 minutos.
- Se corrige también la inferencia de que solo quedan activas líneas permanentes.
- QA y Code Review pendientes.

### MAN-CP-MAN-UX115-MICROPHONE-PRIVACY
- Fecha: 2026-12-02. HEAD de inicio: `68508256d9d6259484508036b78c97f6922f3bb6`; tree: `0078fb414e9514e4d4345d715d820839ee9ac510`.
- Respaldo exacto M2: blob SHA `e7a45ecd639fc13c6a1eb9ee2d6b1ded6a0f95aa`.
- Se añade requisito de autorización y cumplimiento de información/consentimiento o base legal aplicable a las personas captadas; la solicitud del cliente no sustituye esos requisitos. Se prohíbe la captación encubierta y se limita el acceso al audio a usuarios autorizados.
- No se incorporan instrucciones de ocultamiento ni pinouts nuevos.
- Code Review y QA pendientes.

### MAN-CP-MAN-UX115-SPEAKER-AND-REGISTER-CONSOLIDATION
- Fecha: 2026-12-02. HEAD previo: `f9132aafccbac3065ccc52805cd16cf18c60fd22`; tree previo: `17bf0ce03adf21bde507da4f3f7c217d8e240f3a`.
- Se incorpora 2.3.4 Servicio de parlante en M2 sin pinouts ni colores no validados; respaldo exacto: `14cfb9d59ec27d2fe8bbc65faa2a7b275f9ce3a9`.
- QA del HEAD previo `f9132aaf`: run 47034009615 SUCCESS; navegación 105/105, responsive 63/63 sin incidencias, axe 0 violaciones (REVIEW por incomplete M7/M10), Pages SUCCESS.
- Se traslada el histórico excedente de checkpoint.md a checkpoint_historico.md para conservar solo 30 registros recientes; se crea Tareas_activas_13.md por superar Tareas_activas_12.md los 10,000 caracteres y se establece Plan_implementacion_UX115.md como plan de fase.
- Continuidad: MAN-UX115 sigue abierta; terminar QA de M2, continuar revisión de Partes VI/VII y después I/II/IV/V. MAN-UX110/111 y MAN-UX114/117 siguen abiertas para revisión global.

### MAN-CP-MAN-UX115-PARTS-I-II-IV-V-TRIAGE-QA
- Fecha: 2026-12-02. HEAD revisado: `551c8ba92ead77d288aeb2eb44d595c6c4945b34`.
- Partes I/II/IV/V: triage inicial de 375 candidatos; clasificación exhaustiva pendiente. Parte VII: M4/M6/M8/M10 cubren verificación, desinstalación/reactivación, diagnóstico y glosario; no incorporar mediciones parasitarias sin fuente.
- MAN-UX-SAFETY-011 sigue bloqueado P0; no editar la prueba de corte de cable/arranque sin diagrama OEM y autorización.
- QA run `47034575309`: SUCCESS; responsive 63/63, navegación 105/105, axe 0 violaciones/0 críticas con incomplete M7/M10; Pages run `47034572851`: SUCCESS.
- M2/M7 productivos revisados a 390/1366 px, sin overflow observado; conteos HTML equilibrados y sin IDs duplicados.
- GitHub API reporta `main.protected=false`; se mantiene intacta por instrucción del usuario. No se encontró lista Beta independiente.
- Próximo: clasificación detallada de Partes I/II/IV/V y validación OEM; luego revisión global MAN-UX110/111 y MAN-UX114/117.

### MAN-CP-MAN-UX-MIC-001 — corrección de autorización del micrófono
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Respaldo exacto del módulo 2 creado antes de editar: commit `c179341d99bc5db3a106a44145732dcd125d8601`.
- M2, apartado 2.3.3: la autorización y coordinación del servicio quedan a cargo del titular del contrato o su representante formal; el técnico no solicita autorizaciones individuales a conductores/usuarios y verifica que el micrófono figure en la orden de trabajo.
- Implementación: `828ed9c6fcd1fd294a8cd21331ba07e6717d5b18`.
- Se mantiene la restricción editorial de no añadir instrucciones de captación encubierta o secreto del micrófono.
- Pendiente: verificar el diff y el workflow de publicación/QA sobre el HEAD resultante.

### MAN-CP-MAN-EDITORIAL-NOLEGAL-001 — norma editorial registrada
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Se incorpora en `documentos/gestion/Normas_repositorio.md` una norma permanente: no introducir términos, obligaciones ni interpretaciones legales ausentes del manual o no solicitadas por el responsable.
- Se distingue expresamente la ampliación técnica permitida: aclarar conceptos y procedimientos sin alterar los términos, alcance ni sentido original.
- Criterio de micrófono: el técnico trata el servicio solo con el titular del vehículo/contrato o contratante indicado y no lo menciona a personas ajenas al contrato.
- Aplicación: todas las futuras tareas de edición, revisión y ampliación de contenido.

### MAN-CP-MAN-PROCESS-FIDELITY-001 — norma de prevalencia de procesos
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD anterior a este registro: `aa131c93589edc8732c5ef51d1fd4a4702ed5f33`.
- Se establece que las explicaciones técnicas pueden aclarar conceptos, pero nunca contradecir, sustituir ni alterar los procesos, pasos o restricciones del manual. Ante discrepancias, prevalece el proceso escrito y se consulta antes de proponer cambios.
- Batería: se debe respetar la recomendación de no desconectarla. En determinados modelos, desconectar/reconectar puede encender testigos; en algunos Honda, estos solo se apagan al conducir, y el técnico no tiene permitido conducir el vehículo. No recomendar desconectar la batería ni conducir para apagar testigos; no generalizar el ejemplo a todos los modelos.
- Solo se actualizan normas y registros de gestión; no se modifica ningún procedimiento del manual ni se toca `main`.
- Próxima continuidad: aplicar este criterio al revisar los procesos de las Partes I/II/IV/V y continuar MAN-UX115; mantener las tareas abiertas hasta su verificación.

### MAN-CP-MAN-UX115-M2-QA-AND-PART-VI-VII-CONTINUATION
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD de inicio: `26e470ccdbac79bca51d468be221b8adfe69a5cc`.
- QA M2 probado en commit `828ed9c6fcd1fd294a8cd21331ba07e6717d5b18`; workflow `47036520778` SUCCESS. Jobs axe-core, navegación/teclado y responsive SUCCESS.
- M2 axe 390/1366: HTTP 200, 0 violaciones, 0 incomplete. Reporte global REVIEW por iframes externos M7 y un incomplete M10; no afecta el resultado aislado M2.
- Captura M2/390 inspeccionada; sin overflow horizontal observado. No se ha probado el servicio de audio en un vehículo ni se certifica compatibilidad de hardware.
- Se mantiene MAN-UX115 abierta. Próxima actividad: clasificación contextual de 106 candidatos de Parte VI y 665 de Parte VII, con contraste de la fuente y los módulos actuales.
- Restricciones: MAN-UX-SAFETY-011 sigue bloqueada P0; no importar listas de vehículos, pinouts, cableado o métodos de corte sin evidencia OEM verificable. Aplicar MAN-EDITORIAL-NOLEGAL-001 y MAN-PROCESS-FIDELITY-001. No modificar `main`.

### MAN-CP-MAN-UX115-PART-VI-VII-CONTEXT-TRIAGE-02
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Artefacto fuente: `15683977547` (comparador Word→HTML). Filtro exacto por nombre de documento: Parte VI 121 bloques/106 candidatos; Parte VII 816 bloques/665 candidatos.
- Parte VI: bloques 1–16 sobre corte CDI/bobina y listas de vehículos no aptos quedan BLOQUEADOS sin fuente OEM/variante exacta. Bloques 18–20 y 42–44 ya están cubiertos en M7 mediante separación ubicación GPS/bloqueo. No duplicar.
- Parte VII: bloques 2, 6, 8, 10–15 sobre ubicación/ocultamiento del micrófono no se importan; se aplica la norma de comunicación exclusiva con titular/contratante indicada. Bloque 18 no autoriza afirmar bidireccionalidad del parlante sin verificación funcional por modelo.
- Contradicción crítica: bloque 828 recomienda mantener la batería desconectada 24–48 h para repetir una medición. Se bloquea por contradecir el proceso del manual de no desconectar la batería. Aplicar norma de prevalencia de procesos; no recomendar conducir el vehículo para apagar testigos Honda.
- No se modifica HTML productivo. Próximo: continuar clasificación por rangos de Parte VI/VII y contrastar M2/M4/M6/M7/M8/M10.

### MAN-CP-MAN-UX115-PART-VII-BATTERY-PROCESS-AUDIT
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Candidatos revisados: Parte VII bloques 662–829 (diagnóstico de descarga), 830–855 (consumo parasitario) y 894 (criterio de aislamiento/comparación).
- Bloque 828, batería desconectada 24–48 h: BLOQUEADO por contradicción con el proceso del manual.
- Bloques 830–855: BLOQUEADOS para importación hasta disponer de procedimiento OEM/experto; no universalizar valores mA ni métodos de conexión de multímetro.
- Bloques 747–789 y 894: comparación de GPS conectado/desconectado no equivale a desconectar batería; requeriría procedimiento autorizado por vehículo/equipo, por lo que no se importa automáticamente.
- Contraste actual: M4 línea 256 recomienda método de conexión que no requiera desconectar terminal de batería/chasis; M8 prohíbe pruebas genéricas de desconexión de batería y mediciones no autorizadas. No se detectó contradicción en esos pasajes.
- No se modificó contenido productivo. Próximo: continuar la clasificación restante de Parte VI/VII y mantener MAN-UX115 abierta.

### MAN-CP-MAN-UX115-CONTEXTUAL-REVIEW-2
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD previo verificado: `3346983a6d0433f1c05d8eb3bbc7dcee03034521`.
- Se amplió la revisión contextual de Parte VI (bloques 21–134) y Parte VII (21–660) con contraste de M4/M5/M6/M7/M8.
- Parte VI: cortes, señales de apertura, manipulación de sensores y afirmaciones de compatibilidad por modelo quedan bloqueados sin evidencia OEM; empalmes/alimentación presentan solapamiento con M4.
- Parte VII: pinouts de periféricos bloqueados sin fichas exactas; requisitos generales 57–366 presentan solapamiento con módulos actuales; desinstalación/reactivación 368–486 requiere cotejo granular con M6; diagnóstico 487–660 con M5/M7/M8.
- No se modificó HTML productivo. MAN-UX115 permanece EN CURSO. MAN-UX-SAFETY-011 sigue bloqueado. La rama main no se modificó.
- Próximo: cotejo bloque a bloque de Parte VII 368–660, después 57–366 y candidatos restantes de VI/VII; continuar sin cerrar la tarea antes de completar clasificación y pruebas.

### MAN-CP-MAN-UX115-PART-VII-DIAGNOSTIC-REVIEW
- Fecha: 2026-12-03. HEAD previo: `04a7931954dba649089c6ca5d3e8dadb18d5bbb1`.
- Cotejados bloques 368–660 de Parte VII con M6/M7/M8. Desinstalación/reactivación y diagnóstico presentan cobertura temática; la matriz de subpasos sigue pendiente.
- Bloques 524–576: no importar inversión genérica de conexiones del relé (bloque 570); requiere diagrama OEM/configuración exacta. Fusibles deben conservar tipo y amperaje especificados.
- Bloques 593–634: desconectar GPS no equivale a desconectar batería. La restauración del arnés no habilita improvisar conexiones.
- Bloques 635–660: no importar colores/pines de ignición o botón de pánico sin evidencia.
- Sin cambios en HTML productivo. Próximo: cotejo granular M6/M8 y revisión de candidatos restantes. MAN-UX115 continúa abierta.

### MAN-CP-MAN-UX115-M6-IMPLEMENTATION-START
- Fecha: 2026-12-03. Rama `redesign/manual-ux-2026-11-30`.
- Inicio de implementación atómica `MAN-UX115-M6-POSTCHECK-01`.
- Archivo `modulos/modulo6.html`; respaldo previo blob SHA `2e0fcb424be91cb8ed4b38c5224a1ad2a3bb02b3`.
- Objetivo: concretar la verificación posterior a desinstalación basada en funciones realmente intervenidas (fuente Parte VII, bloques 421–430).
- Restricciones de usuario: no desconectar batería, no conducir el vehículo para apagar testigos, no alterar procesos ni introducir instrucciones no verificadas.

### MAN-CP-MAN-UX115-M6-POSTCHECK-IMPLEMENTED
- Fecha: 2026-12-03. Rama `redesign/manual-ux-2026-11-30`.
- Commit de implementación: `0879c8a3c19cb8ac373193345faf5a4a3e422479`.
- Cambio: M6 sección 6.6, verificación condicional de las funciones realmente intervenidas; sin pruebas de corte, desconexión de batería ni conducción.
- Diff GitHub: una modificación productiva (+1 línea) en `modulos/modulo6.html`; archivos restantes de gestión documental.
- Code Review manual sin blocking; HTML estructural balanceado.
- QA run `47093600136` pendiente al momento del checkpoint.
- Próximo: completar QA; corregir si falla. Continuar implementación de otras omisiones validadas y no cerrar MAN-UX115.

### MAN-CP-MAN-UX115-M6-QA-PASS-PART-VII-135-366
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- QA run `47093600136`, commit probado `0879c8a3c19cb8ac373193345faf5a4a3e422479`: SUCCESS. Responsive Chromium, navegación/teclado y axe-core WCAG completados.
- Parte VII bloques 135–366 revisados: cobertura M4/M5/M6 para tendido y protección del arnés, conectores sin tensión, reinstalación de paneles, limpieza y checklist. No duplicar.
- No importar pruebas incandescentes, asignaciones de colores/pines ni comandos de bloqueo/apagado remoto sin documentación OEM exacta y procedimiento autorizado.
- M6 6.6 queda verificado. MAN-UX115 continúa abierta; pendientes bloques de documentación/monitoreo 203–227, rangos restantes de VI/VII y las demás partes.
- Rama de trabajo HEAD documental verificado después de registrar los resultados; `main` no se modificó.

### MAN-CP-MAN-UX115-M4-MONITORING-START
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD verificado al inicio: `ad152f5668f1a3a9fd065d48b3d72336ad4c8f0e`.
- Se continúa MAN-UX115 sin reiniciar fases previas. La implementación M6 6.6 y su QA (run 47093600136) permanecen aprobados.
- Tarea atómica: MAN-UX115-M4-MONITORING-01, revisión de Parte VII bloques 203–227.
- Auditoría: M3 ya registra datos de instalación y evidencia; M4 ya contiene pruebas manuales y evidencia fotográfica. Falta el flujo formal de remisión, recepción y confirmación con monitoreo.
- Respaldo exacto de M4: `ff493182d81487365f6f6826bff366ae4ea37e48`.
- Plan: añadir 4.4.6 con canal autorizado, datos mínimos, confirmación de recepción, coordinación de pruebas y registro de resultados/incidencias; sin duplicar pruebas manuales ni introducir métodos no aprobados.
- Próximo: implementar, revisar diff y ejecutar Chromium/axe. No modificar `main`; lista Beta independiente no localizada.

### MAN-CP-MAN-UX115-M4-MONITORING-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit documental de inicio: a355a27f578022912ce0de1b8a43124be8b35c3a.
- Se implementa MAN-UX115-M4-MONITORING-01 en modulos/modulo4.html, sección 4.4.6.
- Se documentan remisión de Orden de Trabajo/evidencias por canal autorizado, confirmación de recepción, coordinación con monitoreo, pruebas de funciones instaladas y registro de incidencias.
- Respaldo exacto M4: ff493182d81487365f6f6826bff366ae4ea37e48.
- Comparación contra respaldo y revisión estática preliminar: PASS; el conteo relativo de etiquetas no cambia y los IDs siguen siendo únicos. El archivo base ya tenía una diferencia preexistente en etiquetas p.
- QA Chromium responsive, navegación/teclado, axe-core e inspección de artefactos: PENDIENTE.
- Próximo: revisar workflow disparado por este commit, corregir hallazgos y continuar clasificación de Parte VII/VI.

### MAN-CP-MAN-UX115-M4-MONITORING-QA-COMPLETE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de implementación: ab23ecb963c200378f8d7c63675ff18cd43097ed.
- MAN-UX115-M4-MONITORING-01 completada en M4 4.4.6.
- Workflow 47096601308 SUCCESS: responsive 63/63, navegación/teclado 105/105, axe 22 escaneos/0 violaciones; M4 sin incomplete en 390/1366. Pages run 47096599254 SUCCESS.
- Capturas M4 móvil/escritorio inspeccionadas sin overflow.
- Reporte axe global REVIEW por iframe cross-origin M7 y un incomplete M10 móvil; lector de pantalla y Beta no ejecutados.
- MAN-UX115 global sigue EN CURSO. Siguiente: cotejar Parte VII 57–134, luego candidatos restantes VI/VII y otras partes.

### MAN-CP-MAN-UX115-POWER-PERIPH-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio: f4f9349924c43782aeaabce01394ef94d48b0bfb.
- MAN-UX115-M4-MONITORING-01 está completada y probada (QA run 47096601308).
- Nueva tarea: MAN-UX115-POWER-PERIPH-01, revisión Parte VII 1–134.
- Hallazgos: falta descripción general de buzzer/sensores de temperatura y combustible en M2; M4 no explicita selección de fuente sin sensores/circuitos críticos ni capacidad suficiente del circuito.
- Respaldos M2/M4: d1c61890d32d340c7894edc1d0590d63b52617bb / 05f9b280b73493a714e48b52605eabcffcd28623.
- Implementar solo contenido general y verificable. Pinouts, colores, compatibilidad/modelos y configuraciones concretas permanecen bloqueados sin documentación OEM exacta. No importar reglas de micrófono 6–16 ni cambiar proceso de batería.
- Próximo: editar M2 2.3.5–2.3.6 y M4 4.1; ejecutar Code Review y QA.

### MAN-CP-MAN-UX115-POWER-PERIPH-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: 4620a2ddceeab060d6dbb3825a89b668f64d544a.
- Se implementa MAN-UX115-POWER-PERIPH-01 en M2 2.3.5–2.3.6 y M4 4.1.
- M2: explicación general de buzzer y sensores de temperatura/nivel de combustible; sin pinouts, colores, compatibilidad por modelo ni calibraciones universales.
- M4: criterio para no usar líneas de sensores/circuitos críticos como fuente y comprobar capacidad de circuito según documentación técnica.
- Respaldos M2/M4: d1c61890d32d340c7894edc1d0590d63b52617bb / 05f9b280b73493a714e48b52605eabcffcd28623.
- Code Review estático preliminar PASS. QA Chromium responsive, navegación/teclado, axe-core y Pages pendientes.
- Próximo: validar diff, etiquetas/IDs y ejecutar workflow QA; revisar artefactos antes de cerrar.

### MAN-CP-MAN-UX115-M6-RESTORE-FINISH-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit previo verificado: 3e17ddf9b3a6d87f6b2cb7020f5852314325eb40.
- MAN-UX115-POWER-PERIPH-01 completada: QA 47097659924 SUCCESS (responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones); Pages 47097657166 SUCCESS.
- Nueva tarea: MAN-UX115-M6-RESTORE-FINISH-01, Parte VII bloques 368–486.
- Brechas validadas: retirar fijaciones exclusivas del GPS sin afectar aislamiento/protección original; asegurar conductores y evitar cables expuestos/sueltos/innecesarios; confirmar con monitoreo el retiro del servicio cuando el proceso lo requiera.
- Respaldo exacto M6: 124812e0d48df4da139b7601f4c1dd6f2dc6b7a1.
- Próximo: implementar en M6 6.6, revisar diff/Code Review y ejecutar QA.
- Restricciones: no añadir pasos genéricos de relé/corte, no desconectar batería, no conducir para pruebas, no importar método de localización por botón de pánico ni reglas REC/tiempo no validadas.

### MAN-CP-MAN-UX115-M6-RESTORE-FINISH-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de auditoría/inicio: 9d1079242f3635eebe9e949de801b972a9ad6ec2.
- Se implementa MAN-UX115-M6-RESTORE-FINISH-01 en M6 6.6.
- Se limita el retiro a fijaciones exclusivas del GPS que no formen parte del aislamiento/protección original; se asegura el cableado original y se comprueba ausencia de cables sueltos, expuestos o innecesarios.
- Se añade confirmación con monitoreo cuando el proceso vigente lo requiera.
- Respaldo M6: 124812e0d48df4da139b7601f4c1dd6f2dc6b7a1.
- Code Review estático preliminar PASS: cambio acotado, IDs únicos y sin cambios relativos de etiquetas.
- QA Chromium responsive, navegación/teclado, axe-core y Pages pendiente.
- Próximo: ejecutar workflow y revisar artefactos antes de cerrar.

### MAN-CP-MAN-UX115-M8-POWER-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit previo verificado: 4e7400fbfc4a29002284a75be04ca069a193605b.
- MAN-UX115-M6-RESTORE-FINISH-01 completada. QA 47098438059 SUCCESS (responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones); Pages 47098435074 SUCCESS.
- Nueva tarea: MAN-UX115-M8-POWER-01, revisión Parte VII 487–660.
- Hallazgo: M8 8.2.1 no contempla interrupción de alimentación como posible causa de ausencia de ubicación.
- Decisión: añadir causa general y derivar la comprobación eléctrica a personal autorizado/procedimiento aprobado, sin reconectar ni manipular conductores durante triage.
- Mantener bloqueados métodos de fusibles/relés, pines, cortes, REC/modelos no validados y reubicación oculta. MAN-UX-SAFETY-011 P0 sigue bloqueada.
- Próximo: respaldar e implementar en M8 8.2.1, Code Review y QA.

### MAN-CP-MAN-UX115-M8-POWER-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: 24e75edb90c8cf4140668b86787f26672cd8a85b.
- Se implementa MAN-UX115-M8-POWER-01 en M8 8.2.1.
- Se añade interrupción de alimentación como causa posible de ausencia de ubicación y se deriva la comprobación eléctrica a personal autorizado/procedimiento aprobado, sin reconectar ni manipular conductores durante triage.
- Respaldo M8: f1bdb3292a86b14774ab601f0d1fa37e6bb0036c.
- Code Review estático preliminar PASS; QA Chromium responsive, navegación/teclado, axe-core y Pages pendientes.
- Próximo: ejecutar workflow y revisar artefactos; mantener MAN-UX-SAFETY-011 P0 bloqueada.

### MAN-CP-MAN-UX115-M8-BATTERY-CAUSES-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit previo verificado: 81ee45ff502419ccc6c3aebcd7aa8d171e801404.
- MAN-UX115-M8-POWER-01 completada. QA 47099228637 SUCCESS (responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones); Pages 47099227142 SUCCESS.
- Nueva tarea: MAN-UX115-M8-BATTERY-CAUSES-01, revisión Parte VII 856–924.
- Se añade un resumen breve de causas alternativas de descarga de batería, sin métodos de medición ni intervención eléctrica.
- Respaldo M8: pendiente de crear antes de editar.
- No importar valores de mA/voltaje, alternador, multímetro, pinza, desconexión de batería ni comparación GPS conectado/desconectado. Bloque 894 permanece bloqueado.
- Próximo: respaldar M8, implementar párrafo en 8.3, Code Review y QA.
