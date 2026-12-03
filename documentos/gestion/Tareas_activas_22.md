# Tareas activas — continuación 22

Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
Rama base protegida: main (NO MODIFICAR).

## Cierre previo
- MAN-UX-NAV-INDEX-001: COMPLETADA; Chromium navigation run 47120405152, 110/110 PASS. Retorno desde M1 a index.html en 1366 px conserva sidebar visible (280 px), TOC 10 grupos/60 enlaces, sin overflow ni errores JS.
- MAN-UX-INDICATORS-001: COMPLETADA; EPC M3 y testigo de motor M7 visibles en su contexto a 390/1366.
- Responsive global: 67/67 PASS. Pages run 47120403215 SUCCESS. axe-core 0 violaciones/0 fatales, pero REVIEW por 3 nodos incomplete (M7 iframes y tablas M8/M10).

## MAN-UX-IMG-LOCK-001 — corrección visual M7
- Estado: EN CURSO; hallazgo confirmado.
- M7 §7.2.1 paso 4 contiene «Accione el cierre remoto» sin icono lock. M7 §7.2.2 ya tiene unlock. El mockup M7 sí incluye ambos.
- Respaldo exacto M7: blob 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971.
- Asset lock original: assets/images/m7_sleep_mode_locks.png, blob 3fddedb439eec12475725e66aa8ce292cfea5b01, PNG RGBA 385×496 px.
- Asset unlock existente: blob 1ef42c5543ada7d9be67a98716709639e3c96e12.
- Cambio autorizado: insertar el icono lock inline inmediatamente después de «Accione el cierre remoto», clase remote-control-icon y alt «Icono del botón de cierre de seguros».
- No cambiar texto, procedimiento, orden, condiciones OEM ni mockup (ya contiene el icono).
- Aceptación: referencias M7 lock/unlock correctas; alt presentes; CSS conserva 24 px y proporción; Chromium 390/1366 PASS; sin imágenes rotas/overflow/errores; checkpoint en commit.


### Implementación MAN-UX-IMG-LOCK-001 — 2026-12-03
- Se inserta únicamente el PNG original lock en M7 §7.2.1 paso 4, inmediatamente después de «Accione el cierre remoto».
- Clase: remote-control-icon; alt: «Icono del botón de cierre de seguros».
- M7 antes del cambio: blob 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971. Asset lock: blob 3fddedb439eec12475725e66aa8ce292cfea5b01. Asset unlock existente: blob 1ef42c5543ada7d9be67a98716709639e3c96e12.
- El texto técnico, la secuencia, las condiciones OEM y el mockup no se modifican.
- QA estático inicial: referencias lock/unlock presentes, alt contextual y clase CSS existente; Chromium responsive pendiente.


## Cierres QA — 2026-12-03
- MAN-UX-IMG-LOCK-001 y MAN-UX-PARTV-IMG-006C: COMPLETADAS; M7 lock/unlock, Sleep Mode y testigo de motor visibles en 390/1366.
- MAN-UX-WARN-CLASS-002: COMPLETADA; 17 cuadros (13 advertencias, 4 notas), iconos correctos.
- MAN-UX-DOC-CONTROL-001: COMPLETADA; M10 §10.5 cuatro registros/dos columnas; M1 sin tabla histórica.
- MAN-UX-RECEPTION-012: COMPLETADA en responsive/teclado; lector de pantalla queda como Beta posterior al despliegue.
- MAN-UX-INDICATORS-001: COMPLETADA CON LIMITACIÓN; EPC sin asset/fuente dedicada, no se equipara con Check Engine.
- QA run 47121400697: responsive 67/67 PASS, navigation 110/110 PASS, Pages run 47121400273 SUCCESS; axe 0 violaciones/0 fatales, estado REVIEW por 3 nodos incomplete (M7 iframes, M8/M10 tablas).
- Siguiente tarea: MAN-UX-RECEPTION-IMG-009F, mejorar legibilidad del formulario de recepción en móvil con enlace al recurso original.
