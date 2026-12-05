# Tareas activas — continuación 13

Repositorio: `infogpstech/Manual`
Rama de trabajo: `redesign/manual-ux-2026-11-30`
Rama base protegida: `main` (no modificar).
Continuación de `Tareas_activas_12.md`; no sustituye ni elimina los registros anteriores.

## Estado recuperado

### MAN-UX110/111 — presentación visual de procedimientos M3
- Estado: EN CURSO para revisión global. La implementación M3 integra texto e imágenes por paso, corrige los límites de infografías y EPC, y el workflow QA ha validado 63 ejecuciones responsive sin incidencias en el HEAD `f9132aaf`.
- Pendiente: inspección visual de capturas finales y confirmar que la presentación sigue consistente en el resto de módulos.

### MAN-UX114/117 — tipografía, títulos y tarjetas
- Estado: EN CURSO. La segunda ronda se implementó y el run 47023437636 pasó responsive 63/63, navegación 105/105 y axe 22 escaneos/0 violaciones.
- Pendiente: revisión global de títulos, imágenes, tablas y tarjetas de M1–M10; cerrar solo con evidencia visual.

### MAN-UX115 — paridad documental Word→HTML y seguridad editorial
- Estado: EN CURSO. Comparador completado en run 47031072302, artefacto 15683977547: 1,649 bloques; 79 exactos, 327 probables, 464 paráfrasis y 779 posibles omisiones heurísticas.
- Parte III: 97 candidatos contextualizados contra M3/M4/M6/M7. No importar duplicados. M3 corrigió serie/paralelo, indicador de tablero y método de medición con multímetro (commit `aaa5f078`).
- Parte VI: M7 distingue instalación GPS de bloqueo remoto, exige método validado por variante y prohíbe cortar el motor en movimiento (commit `cabbf6d2`). El procedimiento Sleep Mode fue reemplazado para evitar retirar/desconectar sensores o forzar pestillos, condicionar cierre remoto a OEM y respetar el tiempo de reposo específico (commit `68508256`).
- Parte VII: M2 añade requisito de privacidad/aviso/consentimiento o base legal aplicable, prohíbe captación encubierta (commit `f9132aaf`) y añade 2.3.4 Servicio de parlante sin pinouts no verificados (commit actual de esta continuación).
- Contenido bloqueado: listas de modelos sin ficha OEM, métodos de corte CDI/bobina de alta, instrucciones de ocultamiento/secreto del micrófono, pinouts/colores no verificados y reglas universales de desconexión de batería.
- QA del HEAD anterior `f9132aaf`: run 47034009615 SUCCESS; navegación 105/105; responsive 63/63 con 0 incidencias; axe 0 violaciones/0 críticas, pero REVIEW por iframes M7 y contraste incompleto M10; Pages build/deploy SUCCESS.
- Pendiente: QA del apartado de parlante; continuar revisión contextual de Parte VI y VII, luego Partes I/II/IV/V; verificar fichas OEM y derechos de medios.

## Restricciones permanentes
- Trabajar solo en la rama indicada; no modificar `main`.
- Registrar respaldo exacto por blob SHA antes de cada edición.
- No importar contenido técnico, modelo, pinout o método de corte sin evidencia verificable.
- No publicar instrucciones de captación de audio encubierta.
- Actualizar checkpoint, auditoría y changelog en cada commit.


## Actualización MAN-UX115 — 2026-12-02
- Partes I/II/IV/V: triage inicial de 375 candidatos (129/76/58/112); todavía no hay cierre candidato por candidato.
- Parte VII: M4 pruebas y reinstalación; M6 desinstalación/reactivación; M8 diagnóstico/reclamos; M10 glosario. No incorporar consumo parasitario sin procedimiento OEM/experto.
- MAN-UX-SAFETY-011 en M7 sigue bloqueado P0: no editar prueba de cortar cable sospechoso e intentar arrancar sin diagrama OEM y autorización.
- QA HEAD 551c8ba9: run 47034575309 SUCCESS (63/63 responsive, 105/105 navegación, 0 violaciones axe y 0 críticas; REVIEW por incomplete iframe M7 y contraste M10); Pages run 47034572851 SUCCESS.
- Revisión visual de M2/M7 productivos a 390/1366 px: legibles y sin overflow horizontal observado. M2 y M7 sin IDs duplicados ni desequilibrio de tags.
- GitHub API reporta `main.protected=false`; no se modifica main, pero el administrador debe habilitar protección real.
- No existe lista Beta independiente en las 147 entradas de gestión.


### MAN-EDITORIAL-NOLEGAL-001 — fidelidad editorial y límites de interpretación
- Estado: NORMA REGISTRADA; aplicación obligatoria en futuras tareas editoriales y técnicas.
- Requisito: no introducir términos, obligaciones ni interpretaciones legales que no estén expresamente en el manual o hayan sido solicitadas por el responsable.
- Requisito técnico: se permite ampliar y aclarar explicaciones técnicas, siempre que se mantengan los términos, el alcance y el sentido del manual.
- Si falta información, registrar la ambigüedad y consultar; no completar con supuestos legales o personales.
- Micrófono: el técnico trata el servicio exclusivamente con el titular del vehículo/contrato o contratante indicado. No debe mencionar el micrófono a conductores, usuarios ni personas ajenas al contrato. No agregar explicaciones legales ni autorizaciones individuales no establecidas en el manual.

### MAN-PROCESS-FIDELITY-001 — prevalencia de procesos y criterio de batería
- Estado: NORMA REGISTRADA; aplicación obligatoria en todas las explicaciones, revisiones y ampliaciones técnicas.
- Ninguna explicación puede contradecir, sustituir ni alterar los procesos del manual. Se pueden aclarar conceptos, pero los pasos y restricciones operativas prevalecen. Ante una discrepancia, señalarla y consultar antes de cambiar el proceso.
- Batería: respetar la recomendación del manual de no desconectarla. En determinados modelos, desconectar y reconectar puede encender testigos; en algunos Honda, estos solo se apagan después de conducir el vehículo, acción que el técnico no tiene permitido realizar.
- El ejemplo Honda es un caso que debe tenerse presente, no una generalización a todos los vehículos. No recomendar desconectar la batería ni indicar que el técnico conduzca para apagar testigos.
- No se modifica el procedimiento del manual en esta actualización; se registra el criterio para futuras tareas.

### MAN-UX115 — QA de periféricos M2
- Estado: QA AUTOMATIZADO PASS; M2 revisado tras los cambios de micrófono y parlante.
- Commit probado: `828ed9c6fcd1fd294a8cd21331ba07e6717d5b18`; workflow `47036520778` SUCCESS.
- Jobs: Chromium axe-core, navegación/teclado y responsive, todos SUCCESS. Artefactos: accesibilidad `15685743688`, visual `15686252295`, navegación `15686401271`.
- Reporte axe: M2 en 390 y 1366 px, HTTP 200, 0 violaciones, 0 hallazgos críticos/serios/moderados/menores e incomplete 0. El estado global del reporte permanece REVIEW por iframes externos M7 y un elemento incomplete de M10; no se atribuye a M2.
- Captura M2/390 inspeccionada: no se observa desbordamiento horizontal en el módulo. El QA automatizado no sustituye pruebas reales del servicio de audio ni valida compatibilidad OEM.
- Próximo: continuar clasificación contextual de Parte VI y VII. MAN-UX115 sigue ABIERTA; mantener bloqueado MAN-UX-SAFETY-011 y no importar pinouts, cortes o datos de modelos sin evidencia.

### MAN-UX115 — revisión contextual adicional de Partes VI/VII (tramo inicial)
- Parte VI: 121 bloques; 106 candidatos heurísticos (69 posibles omisiones, 37 paráfrasis). La clasificación heurística no equivale a omisión real.
- Bloques 1–16: incluyen corte CDI/bobina de alta y lista de vehículos no aptos. Decisión: BLOQUEADO para instrucciones de corte y listas por marca/modelo sin ficha OEM de variante exacta y validación técnica. El criterio general de separar aptitud GPS/ubicación y bloqueo ya está en M7; no duplicar.
- Bloques 18–20 y 42–44: separación entre servicio de ubicación y bloqueo remoto; cobertura actual en M7, sin necesidad de importar duplicados.
- Bloques 135, 139 y 142: antena discreta y conexiones de micrófono. Conservar la ubicación de antena condicionada por recepción y no importar colores/pines sin ficha OEM.
- Parte VII: 816 bloques; 665 candidatos heurísticos. Bloques 2, 6, 8, 10–15 sobre ubicación oculta/confidencialidad del micrófono: no importar instrucciones de ocultamiento; la comunicación del servicio se rige por MAN-EDITORIAL-NOLEGAL-001 (solo titular/contratante indicado, no personas ajenas), sin agregar explicaciones legales.
- Bloque 18 describe el parlante como comunicación de voz entre operador y conductor. No asumir audio bidireccional: mantener la descripción actual de M2 y exigir verificación funcional por modelo/servicio antes de afirmar capacidades.
- Bloque 828 recomienda esperar 24–48 horas con la batería desconectada para diagnosticarla. BLOQUEADO: contradice el proceso/recomendación del manual de no desconectar la batería. Aplicar MAN-PROCESS-FIDELITY-001; el ejemplo Honda no autoriza conducir el vehículo ni cambiar el proceso.
- No se modifica contenido productivo. Continúa la clasificación detallada de candidatos de Parte VI/VII y su cotejo con M2/M4/M6/M7/M8/M10.

### MAN-UX115 — auditoría de candidatos de batería en Parte VII
- Se amplió el filtro de Parte VII a los bloques 662–855 y 894, relativos a descarga de batería, consumo parasitario, comparación GPS conectado/desconectado y pruebas de batería.
- Bloque 828: prueba de 24–48 h con batería desconectada; BLOQUEADO por contradecir el proceso del manual.
- Bloques 830–855: procedimiento de consumo parasitario y valores de referencia. No importar como procedimiento universal: faltan límites OEM por vehículo, herramientas/resolución y condiciones de prueba específicas. El plan previo ya los mantenía bloqueados hasta contar con procedimiento OEM/experto.
- Bloques 747–789 y 894: comparación con GPS conectado/desconectado. No equivale a desconectar la batería; solo puede considerarse bajo procedimiento autorizado para el vehículo y el dispositivo. No importar en bloque ni convertirlo en método universal.
- Contraste actual: M4, línea 256, recomienda utilizar un método de conexión que no requiera desconectar la terminal de batería o chasis. M8 mantiene advertencia contra pruebas genéricas de desconexión de batería y mediciones no autorizadas. No se detecta contradicción en estos pasajes actuales.
- Se mantiene la norma: no sugerir desconexión de batería. El ejemplo Honda no se generaliza y no autoriza al técnico a conducir.
- Sin cambios productivos; revisión MAN-UX115 sigue abierta.
