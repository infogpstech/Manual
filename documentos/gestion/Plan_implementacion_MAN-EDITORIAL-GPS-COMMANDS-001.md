# Plan de implementación — MAN-EDITORIAL-GPS-COMMANDS-001
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
Base protegida: main (NO MODIFICAR).

## Fase 1 — auditoría
Completada. El único bloque de comandos SMS específicos está en M1, líneas 70–103. El resto de las referencias encontradas son definiciones conceptuales o procesos administrativos sin instrucciones internas.

## Fase 2 — cambio mínimo
- Respaldar el blob original 5f694327d8831e39875a4ffb3971d54d9881e274.
- Eliminar solo el encabezado «Configuración vía SMS (ejemplos estándar)», su párrafo introductorio y la lista APN/Servidor/IP/Frecuencia con comandos AT.
- Mantener la transición entre «Diferenciación de Usos» y «GPS vs. Rastreador».
- No añadir instrucciones genéricas ni reemplazar los comandos por otra forma de programación.

## Fase 3 — validación
- Diff acotado contra respaldo.
- Buscar comandos AT y configuraciones SMS en M1–M10.
- Validar HTML, IDs, estructura, navegación y responsive; ejecutar Code Review y Pages.
- Registrar el resultado y actualizar checkpoint.

## Estado
COMPLETADA — implementación, revisión de contenido y QA automatizado verificados el 2026-12-05.

## Evidencia de cierre
- Commit de implementación: `77b3320e5c31fe84950c327c3a074159463a5ec0`.
- Búsqueda M1–M10: 0 ocurrencias de `AT+APN`, `AT+SERVER`, `AT+REPORT` y «Configuración vía SMS».
- Chromium run `47135012339`: axe, navegación/teclado y responsive SUCCESS.
- Nu HTML Checker run `47522222484`: 0 errores/0 warnings. Pages run `47542200843`: SUCCESS.
- Sin cambios adicionales de producción en el cierre documental.
