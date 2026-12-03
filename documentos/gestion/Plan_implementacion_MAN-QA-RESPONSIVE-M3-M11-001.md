# Plan de implementación — MAN-QA-RESPONSIVE-M3-M11-001

Fecha: 2026-12-03  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (no modificar).

## Objetivo
Corregir exclusivamente las tres discrepancias detectadas en el QA Chromium run 47194816151, sin alterar el manual productivo ni debilitar criterios de aceptación.

## Fases
1. Auditoría del artefacto y HTML: completada.
2. Respaldo exacto del script: blob no versionado `eb8b1741da6dc3842b2fd0d350262ef88714c7b9`.
3. Instrumentación:
   - Excluir `img-testigos-compactos` de la regla genérica de altura 260 px; conserva proporción y escala responsive.
   - Esperar seis pasos reales de procedimiento en M3; conservar la lista de siete imágenes esperadas.
   - Decodificar URL antes de filtrar únicamente `ERR_ABORTED` del PDF. Mantener respuestas HTTP >=400 como fallos.
4. Code Review: confirmar alcance exclusivo, secuencia de imágenes intacta y ausencia de supresión de errores reales.
5. QA: repetir navegación/teclado, axe-core y responsive; inspeccionar informe/capturas. Aceptación: 69/69 PASS, sin overflow, imágenes rotas, alt ausentes ni errores JS; PDF con HTTP >=400 sigue bloqueando.
6. Tras PASS, continuar lote 2 de MAN-WORD-MIGRATION-002 y auditoría visual MAN-IMG-GROUPS-AUDIT-003.

## Límites
No modificar M3/M11 productivos, CSS, imágenes ni texto técnico. No tocar `main`.


## Iteración 2 — listener de módulos y presentaciones
- [x] Diagnosticar el run 47196707030 y el artefacto qa-visual-manual-99: quedan solo dos abortos PDF M11.
- [x] Identificar listeners independientes en las pruebas productivas y de presentaciones que no usaban el filtro del listener inicial.
- [x] Respaldar el script actualizado: blob no versionado `85c81927a0aa2598aca749bedaa725e123aee81c`.
- [x] Aplicar filtro equivalente a ambos listeners; mantener fallos HTTP como bloqueantes.
- [ ] Repetir Actions y revisar 69 ejecuciones y capturas.


## Resultado de validación
- Run `47197732692`: 69/69 ejecuciones PASS; responsive, navegación/teclado y axe-core SUCCESS.
- Se confirma que los dos listeners adicionales de módulos y presentaciones aplican el filtro de aborto esperado del PDF. El listener de respuestas HTTP >=400 permanece activo.
- La corrección de instrumentación queda validada para el commit probado. No afecta las modificaciones M5 lote 2C posteriores.


## Cierre QA — 2026-12-03
- Run `47198693799`, commit `59306d848f2e5948bdc85d90cb12872e78d68d5e`: responsive, navegación/teclado y axe-core SUCCESS; artefacto `qa-visual-manual-104` PASS 69/69.
- El filtro de aborto PDF se valida en listeners inicial, productivo y presentaciones. Las respuestas HTTP >=400 permanecen bloqueantes.
- Estado de la corrección MAN-QA-RESPONSIVE-M3-M11-001: COMPLETADA.


## Confirmación final
- Run `47200306280`, commit `a3f3591cca19d9e1290b4e145aa474d1b1059685`: PASS 69/69; navegación/teclado y axe-core SUCCESS.
- Corrección de responsive M3/M11 completada. Respuestas HTTP PDF >=400 continúan bloqueantes.
