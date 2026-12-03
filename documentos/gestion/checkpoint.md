

### MAN-CP-MAN-UX109-SEARCH-START
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio verificado: 2017b0e688ca86d43aa6dcca0fbb5c24ddb3b997; tree: c193375b3a7131dd785ccc92a3271893cf0d2346.
- Se registra MAN-UX109: barra de búsqueda en la parte superior del panel lateral de portada y módulos.
- Auditoría inicial: #manual-sidebar y #manual-toc existentes; navigation.js genera dinámicamente los temas M1–M10; CSS usa drawer móvil y sidebar sticky de escritorio.
- No se modifica código ni contenido técnico. La búsqueda por títulos/temas frente a texto completo queda por definir durante investigación.
- Plan: documentos/gestion/Plan_implementacion_UX109.md; tarea: documentos/gestion/Tareas_activas_11.md.
- Siguiente: investigación, auditoría detallada de módulos y diseño verificable antes de implementar.


### MAN-CP-MAN-UX106-INCOMPLETE-TRIAGE
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30. HEAD previo: 8bcc153a487a4716a1b07f9668e8dedd46d4570b.
- Artefacto 15673022955 inspeccionado directamente. 22/22 escaneos HTTP 200; 0 violaciones axe; 0 errores JS.
- M10: contraste triageado con estilos declarados y captura: texto 14.82:1, encabezados 13.57:1. Sin cambio CSS; incomplete se explica por detección de fondo parcialmente oculto en tabla desplazable.
- M7: cuatro iframes YouTube tienen title descriptivo; axe no accede a contenido cross-origin. Subtítulos/controles y lector de pantalla real siguen pendientes.
- UX106 permanece REVIEW; no se declara certificación WCAG ni accesibilidad integral.
- Siguiente: validación manual de reproductores y lector de pantalla; continuar tareas UX independientes sin modificar elementos sin evidencia.


### MAN-CP-MAN-UX109-AUDIT-DESIGN
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: 938a7a7e70987ccf2ba5fd5ce7994ed42f38ed83.
- Auditoría ampliada M1–M10: paneles laterales homogéneos; TOC dinámico; IDs tema-mN-i asignados en runtime; rutas relativas distintas para portada y páginas internas.
- Diseño propuesto: búsqueda local de texto completo por acordeón, normalizada sin tildes, ocho resultados, fragmento de coincidencia y navegación al acordeón; incluir bloques identificados externos a paneles.
- Integración propuesta sin editar diez HTML: formulario y resultados inyectados por navigation.js; estilos centralizados; ciclo de foco del drawer ampliado para input.
- Limitación: no hay búsqueda web general disponible; se basa el diseño en arquitectura y QA del proyecto sin atribuir fuentes externas.
- Siguiente: respaldar archivos y comenzar implementación mínima con pruebas Chromium.


### MAN-CP-MAN-UX109-IMPLEMENTATION-START
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: cd0fd311921eb3c6527a601fb1f64b8e182e06df.
- Respaldos exactos: navigation.js `7b957f4602792be39a7fc58cb56101daa70f6ae3`; style.css `9ebd45672f0674e2f9db372f644449d23376e031`; navigation-manual.cjs `6a049aa5a5fc848fe73fd2d1a4e938e7c3729f5d`.
- Se inicia implementación de búsqueda completa cliente, normalizada, con resultados por sección y enlaces hash; se integra en sidebar por JS/CSS sin editar diez módulos.
- Se amplía QA de navegación para búsqueda, foco y deep link. Pendiente ejecutar workflow Chromium, comparar respaldos y Code Review.


### MAN-CP-MAN-UX109-QA-HARNESS-FIX
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: e3cc3ad1a2c21a028ea0e0c209e62e308ca645d9.
- Run 47012765030: navegación falló por harness, al crear searchPage después de cerrar Chromium; no es defecto de producto confirmado.
- Se mueve la prueba de búsqueda dentro del try y antes del finally. Se añaden resultados por título de módulo y fragmento centrado en coincidencia.
- Próximo: repetir workflow completo; revisar navegación, responsive y axe-core.


### MAN-CP-MAN-UX109-QA-INITIAL-PASS
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: e75b2e0bada08a85b56fc9041a2f6643424142a6.
- Run 47013127136: navegación 52/52 PASS; responsive 63/63 PASS; axe-core 0 violaciones confirmadas; Pages build/deploy SUCCESS.
- Búsqueda sin tildes y deep link desde portada a M2 comprobados; acordeón destino expandido.
- Captura desktop inspeccionada: buscador aparece arriba del panel lateral. Se añade verificación focal del drawer móvil con resultados antes del cierre definitivo.


### MAN-CP-MAN-UX109-COMPLETE
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: 9b800286bd42a8fcb078e0d28f7062989e99ee7a.
- MAN-UX109 cerrada: búsqueda completa en panel lateral M1–M10 e índice.
- Run 47013527856 SUCCESS: 53/53 navegación, 63/63 responsive, axe-core 0 violaciones confirmadas, Pages build/deploy SUCCESS.
- Screenshot móvil search-open-390.png inspeccionado: buscador y resultados dentro del drawer 390px, sin overflow. Búsqueda sin tildes y navegación a acordeón M2 comprobadas.
- Artefactos: navegación 15675523022; axe 15675503328; responsive 15675392633.
- Siguiente tarea: MAN-UX106 — evaluación manual de iframes/reproductores M7 y lector de pantalla. Mantener REVIEW hasta pruebas reales.


### MAN-CP-MAN-QA-CONSOLIDATION
- Fecha: 2026-12-02. Rama redesign/manual-ux-2026-11-30. HEAD previo: ff45c7baf93ba58e6d44ca278df5cc85fd1cc70c.
- Run 47013527856 SUCCESS: 53/53 navegación, 63/63 responsive, axe-core 22 escaneos con 0 violaciones, Pages build/deploy SUCCESS.
- MAN-UX104, MAN-UX105, MAN-UX107, MAN-UX108, MAN-UX-HEIGHT-002 y QA de C2 M2/M4 cerradas en alcance automatizado; MAN-UX-IMG-074 validada visualmente en M7.
- M3/M7 remote icons 20×24 px; warnings 34×34 px; imágenes editoriales 260 px; cero discrepancias.
- MAN-UX109 cerrada en commit ff45c7baf93ba58e6d44ca278df5cc85fd1cc70c.
- MAN-UX106 sigue REVIEW por iframes cross-origin M7, incomplete M10 y lector de pantalla real. UX101/EDITORIAL-001 mantienen validación manual de lector de pantalla/reproductores.
- Próximo: avanzar UX101/UX106 solo con entorno real de lector de pantalla y revisión de reproductores; no declarar WCAG integral.


### MAN-CP-MAN-UX110-117-REGISTER
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`. HEAD de inicio: `86ad6b2a5861f49e6869ae47b8916d2e01c3da8c`; tree: `b3669d49e5c5023baf67e69aebaf07e6e2566fec`.
- Se registran MAN-UX110–MAN-UX117 en `documentos/gestion/Tareas_activas_12.md`; plan: `documentos/gestion/Plan_implementacion_UX110.md`.
- Auditoría inicial confirmada en M3/M7, CSS global, `image-layout.js`, navegación final, pipeline DOCX y matrices existentes. Detalles y riesgos en `Auditoría.md`.
- Hallazgos clave: EPC horizontal 1280×520 hereda altura global 260 px; pasos de preparación/encendido M3 y sus imágenes están separados; CSS añade fondo oscuro/padding a PNG lock/unlock; agrupador de imágenes no reconoce listas; falta navegación anterior/siguiente común; formulario/orden tienen máximos CSS distintos; paridad de siete DOCX aún no demostrada.
- BMW/EPC queda bloqueado hasta fuente OEM/modelo exacto; no insertar nomenclatura no verificada.
- Investigación externa no disponible en herramientas de esta sesión; limitación registrada.
- No se modificó HTML/CSS/JS ni los DOCX. Próximo: MAN-UX110/111, inventario visual y respaldo exacto antes de implementar.


### MAN-CP-MAN-UX110-111-M3-IMPLEMENTATION
- Fecha: 2026-12-03. Rama `redesign/manual-ux-2026-11-30`. HEAD previo: `f45417d343283e76c64550d20319ee0758ead22c`.
- Respaldos exactos: M3 `01164f22af7367038ec88d84877c3d8140f6a7e9`; CSS `dbc4b97219c5247c99c1b913650d36121c5710ec`; QA visual `b4ce6953c539718160d9dd18763076464cba4d34`.
- MAN-UX110/111 iniciadas en M3: pasos de preparación/encendido enlazan texto e imágenes dentro del mismo elemento de lista; orden de medios verificado en harness; figuras compactas 120px escritorio/88px móvil.
- Orden de trabajo y procedimiento de recepción comparten límites CSS 680×900; EPC limitado a 112×46px.
- BMW/EPC no se modifica sin evidencia OEM.
- QA Chromium pendiente; no declarar aprobado hasta inspeccionar capturas y obtener workflow PASS.


### MAN-CP-MAN-UX112-IMPLEMENTATION
- Fecha: 2026-12-03. HEAD previo: `89a0711beac06c1ce84bc2f803401b075af2863d`.
- Respaldo CSS `45e781867c0aec2d9f73214fcaaad17c831d0ce1`; QA `a1c13fdff9553297c956f25a99082a2ece73c6cb`.
- MAN-UX112: eliminado fondo oscuro/padding/radio de los PNG Lock/Unlock mediante CSS; se conserva 24px inline. Harness verifica transparencia y tamaño. PNG originales intactos.
- QA Chromium y revisión visual pendientes.


### MAN-CP-MAN-UX110-111-SIZE-REVIEW
- Revisión del diff detectó que el override final del formulario aún fijaba max-height 1100px. Corregido a 900px para igualar la infografía de recepción; QA ahora compara ambos límites.
- Pendiente repetir workflow con el HEAD actualizado.


### MAN-CP-MAN-UX113-IMPLEMENTATION
- Fecha: 2026-12-03. HEAD previo: `f28321855c9fa5a4ba40ffeaa66764b206977e92`.
- Respaldos: navigation.js `f640dcc5d44ecdd8afb43e557f358ddec1c87acd`; CSS `2ae8d12962b20dfe66cb7e50fab742498eddba49`; QA `feb98bb0a972278659bde7c4f08a9b6bd8a0323b`.
- MAN-UX113 implementada en `navigation.js`: barra dentro de `main`, labels «Anterior», «Volver al inicio», «Siguiente»; M1/M10 ocultan dirección no aplicable. Se eliminan bloques antiguos duplicados.
- QA valida 10 módulos y navegación M5→M6→M5. Resultado de workflow pendiente.


### MAN-CP-MAN-UX110-111-QA-TRIAGE
- Run 47021246910: 63 ejecuciones, 3 fallos M3 (EPC contado como estándar; max-width móvil distinto para procedimiento/formulario).
- Capturas M3 móvil y escritorio inspeccionadas: las imágenes están asociadas a sus pasos; EPC está visualmente reducido; sin overflow observado.
- Ajustes: EPC añadido a excepciones de tamaño estándar; reglas compartidas de procedimiento/formulario aplican límites idénticos en móvil y escritorio.
- Repetir suite completa antes de cerrar.


### MAN-CP-MAN-UX112-113-COMPLETE
- Fecha: 2026-12-03. HEAD validado: `3ca871c1249e4598f36933057c67a7ce13ccb30c`.
- Run 47021804830 SUCCESS: responsive 63/63 PASS; navegación/teclado 105/105 PASS; axe-core 22 escaneos, 0 violaciones confirmadas; Pages build/deploy SUCCESS.
- MAN-UX112 cerrada: iconos Lock/Unlock transparentes sin fondo/padding/radio CSS.
- MAN-UX113 cerrada: anterior/siguiente/volver al inicio en diez módulos; M5→M6→M5 probado; M1/M10 sin enlaces de extremo inválidos.
- Capturas M3 390px y 1366px inspeccionadas. MAN-UX110/111 continúan en curso para revisión de otras imágenes/procedimientos.
- MAN-UX114/117 inician segunda ronda de tipografía/títulos; QA pendiente.


### MAN-CP-MAN-UX114-117-SECOND-PASS
- Fecha: 2026-12-03. HEAD previo al registro: `23d1ce44c1f85d150c787a923952b2a81f7bc419`.
- MAN-UX112 y MAN-UX113 cerradas según run 47021804830: 63/63 visual, 105/105 navegación, axe 22 escaneos/0 violaciones, Pages SUCCESS.
- MAN-UX114/117 avanzan: títulos M4/M7/M8/M9 simplificados; tarjetas de pasos M3/M8/M9 alineadas a izquierda; párrafos mantienen justificación y guionado.
- Commit de producto `23d1ce44c1f85d150c787a923952b2a81f7bc419`; QA completo pendiente.


### MAN-CP-MAN-UX114-117-115-PROGRESS
- Fecha: 2026-12-03. HEAD previo: `eafc0b15972564444b689fe613438a12fa9528f4`.
- MAN-UX114/117: commit 23d1ce4; run 47023437636 PASS (63 responsive, 105 navegación, axe 22/0); Pages SUCCESS en 47023560829. Capturas M3/M9 móviles inspeccionadas.
- MAN-UX115: comparador Word→HTML añadido. SHA de los siete DOCX fuente coinciden con commit c3307d8 del artefacto extracción #29. Run inicial 47023860214 se bloqueó en integrador de infografía M3 por CSS no relacionado; extracción había terminado 549 filas/0 errores.
- Workflow ajustado con modo [parity-only] para saltar integradores y generar el reporte; run 47024196537 pendiente.


### MAN-CP-MAN-UX115-PARITY-OPT
- Fecha: 2026-12-03. HEAD previo: `4953cfed99f4da69a53262a28d1b0be31dab1b4c`.
- La primera ejecución del comparador quedó más tiempo del previsto en el cálculo difuso. Se optimiza el algoritmo: normalización y tokens precalculados por bloque HTML; cobertura de términos en lugar de SequenceMatcher repetido.
- El reporte mantiene estados candidatos y requiere revisión humana; no cambia los umbrales ni importa contenido automáticamente.
- Run parity-only anterior 47024196537 sigue ejecutándose sobre su SHA inmutable; esta optimización se probará en la nueva ejecución.


### MAN-CP-MAN-UX115-PARITY-OPT-2
- Fecha: 2026-12-03. HEAD previo: `9df547040a117fa51a0058eac5f1127065a8c1fa`.
- Se optimizó el comparador para precalcular tokens y medir cobertura de términos, eliminando SequenceMatcher repetido sobre cientos de miles de pares.
- Se amplía la condición parity-only para reconocer el término «paridad» en el mensaje del commit, evitando que se ejecuten integradores de imágenes ajenos a la auditoría documental.
- Próxima ejecución con commit [parity-only] pendiente.


### MAN-CP-MAN-UX115-PARITY-FIX
- Fecha: 2026-12-03. HEAD previo: `0a6afef4f4f8047e4f7f590280ca01ac35584276`.
- Run 47024825809 llegó a la nueva auditoría, pero falló con NameError: tokens no definido debido a una sustitución incompleta del optimizador. Se corrigen las referencias a words() y se reemplaza el cálculo difuso por cobertura de términos precalculados.
- Run parity-only nuevo con commit [parity-only] pendiente. El comparador sigue siendo candidato y exige revisión humana.


### MAN-CP-MAN-UX115-PARITY-RUN
- Fecha: 2026-12-03. HEAD de código: 3ce7e93bac558840aefcbb772798ea41c2aaf256.
- Se corrigió el TypeError del resumen del comparador Word→HTML convirtiendo el índice de bloque a cadena.
- El run 47030790947 confirmó extracción correcta (549 filas, 0 errores), pero ejecutó integrador M3 y falló antes del comparador.
- Se incorporó marcador [parity-only] reconocido por el workflow para omitir integradores; run 47031072302 pendiente.
- No cerrar MAN-UX115 hasta obtener TSV/Markdown y revisar manualmente candidatos.
- Próximo: completar auditoría de paridad, después continuar la revisión contextual y dimensional de imágenes M1–M10.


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
