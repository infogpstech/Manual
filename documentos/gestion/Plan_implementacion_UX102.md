# Plan UX102 — corregir iconos individuales de cierre/apertura en M7

**Fecha:** 2026-12-02  
**ID:** MAN-UX-IMG-074  
**Rama:** `redesign/manual-ux-2026-11-30`

## Objetivo
Representar los botones de cierre y apertura de seguros mediante sus iconos individuales, asociados directamente a las acciones que describen, y retirar la imagen compuesta de candados que se extrajo incorrectamente.

## Evidencia auditada
- `modulos/modulo7.html` §7.2.1, línea 218: icono lock inline en la instrucción de pulsar el botón de cierre.
- `modulos/modulo7.html` §7.2.1, líneas 227–230: imagen WebP independiente con múltiples candados, incorrecta para el uso previsto.
- `modulos/modulo7.html` §7.2.2, línea 320: icono unlock inline en la nota de apertura.
- `documentos/gestion/mockups/mockup_editorial_m7.html`, línea 9: el mockup muestra el unlock como bloque independiente y presenta lock + WebP compuesto en una fila de medios.
- `assets/css/style.css`: `.remote-control-icon` ya define visualización inline compacta (24 px); no requiere modificación.
- Recursos individuales verificados: `assets/images/m7_sleep_mode_locks.png` (cierre) y `assets/images/m7_sleep_mode_unlocks.png` (apertura).

## Fase A — respaldo y alcance
1. Conservar los blobs exactos de M7 y mockup indicados en el registro de tarea.
2. No modificar CSS ni procedimientos técnicos.
3. No borrar el archivo WebP físico hasta comprobar que no existen referencias adicionales.

## Fase B — implementación mínima
1. Retirar de M7 únicamente el contenedor independiente que presenta `m7_sleep_mode_locks.webp`.
2. Mantener el icono lock junto a la acción de cierre en §7.2.1.
3. Mantener el icono unlock junto a la acción de apertura en §7.2.2.
4. En el mockup, representar ambos iconos inline dentro de los textos/acciones correspondientes; eliminar la galería compuesta y los bloques de medios aislados.

## Fase C — validación
- Comparación inversa con los respaldos: únicamente eliminación del bloque WebP y reubicación semántica de iconos en el mockup.
- Comprobar 1 referencia lock y 1 referencia unlock en el módulo; rutas existentes y alt descriptivos.
- Comprobar 0 referencias al WebP compuesto en M7 y mockup.
- Validar estructura HTML, IDs y estilos existentes; confirmar que no se modificaron CSS ni instrucciones eléctricas.
- Code Review estático sin bloqueantes.
- QA visual real en navegador queda pendiente si no existe entorno autorizado; no declarar PASS por la sola validación estática.

## Fuera de alcance
No modificar contenido técnico de ignición, bomba, relés, cableado, mediciones, señales, instrucciones OEM ni otros activos. No tocar `main`.


## Resultado — 2026-12-02
- Implementación completada en M7 y mockup M7.
- M7 elimina únicamente el bloque de imagen compuesta; conserva los dos iconos individuales inline en sus acciones.
- Mockup representa lock/unlock inline y elimina la galería de candados.
- Comparación inversa exacta en ambos archivos; rutas/alt/IDs/responsive y CSS productivo verificados estáticamente.
- Code Review estático: sin bloqueantes ni no bloqueantes.
- Pendiente: QA visual en navegador real; búsqueda global de referencias al WebP antes de considerar su eliminación física.


### Limpieza del recurso compuesto — 2026-12-02
- Rastreo global en HTML, mockups, CSS y JavaScript: 0 referencias restantes al WebP compuesto.
- Eliminado `assets/images/m7_sleep_mode_locks.webp` en commit `786431b9712167b1e1303ae3e864eaca59a8b180`; se conservan ambos PNG individuales.
- La limpieza estática queda completada. QA visual real sigue pendiente.
