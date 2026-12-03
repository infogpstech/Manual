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
