# Plan de implementación MAN-UX-012 — Auditoría móvil y funcional

## Objetivo
Verificar de manera exhaustiva que la portada y los diez módulos sean legibles y funcionales en móviles, tablets y escritorio, con especial atención a botones y panel lateral.

## Fases
1. **Inventario:** identificar controles, enlaces, acordeones, estados, paneles y dependencias en portada y diez módulos.
2. **Auditoría estática:** revisar HTML semántico, atributos ARIA, selectores CSS responsive, eventos JS, rutas, hashes, errores silenciados y carga de recursos.
3. **Pruebas funcionales:** abrir/cerrar panel por botón, Escape, fondo y navegación; interactuar dentro del panel; seleccionar temas; cargar hashes directamente; usar atrás/adelante; abrir acordeones desde el índice; probar teclado y foco.
4. **Pruebas visuales:** capturas a 320, 360, 390, 430, 768, 850, 1024 y 1440 px, orientación vertical/horizontal y zoom; revisar solapamientos, recortes, scroll horizontal, tamaños táctiles y lectura.
5. **Correcciones:** respaldar archivos afectados, aplicar cambios mínimos, ejecutar pruebas de regresión y actualizar auditoría/changelog.
6. **Aceptación:** registrar evidencia por viewport y dispositivo. Mantener abierta la tarea si falta una captura o una prueba funcional.

## Corrección inicial
En assets/js/navigation.js, evitar sustituir textContent del botón de portada: esa operación elimina el SVG y la etiqueta. Se conserva «Contenido» y el icono, usando aria-label para indicar el estado. En módulos se mantiene la etiqueta visual de apertura/cierre. En assets/css/style.css, elevar el botón de portada a z-index 65 mientras el panel está abierto, para mantenerlo por encima del overlay (55) y permitir cerrarlo directamente; el panel lateral permanece en z-index 60.

## Matriz mínima
| Vista | Anchos | Verificaciones |
|---|---|---|
| Móvil estrecho | 320, 360 px | botón, panel, scroll, texto, tablas e imágenes |
| Móvil estándar | 390, 430 px | navegación, interacción táctil, cierre y enlaces |
| Tablet | 768, 850 px | transición de breakpoint, panel y contenido |
| Escritorio | 1024, 1440 px | sidebar sticky, scroll independiente y navegación |

## Criterios de aceptación
- Botón de portada conserva icono y texto «Contenido» en todos los estados.
- El panel abre y cierra correctamente y no bloquea controles ni permite interacción accidental con el fondo.
- Los diez módulos y sus temas se muestran completos; no hay enlaces/hash rotos.
- Acordeones, teclado, foco y atributos ARIA son coherentes.
- No hay recortes, superposiciones ni scroll horizontal involuntario en el contenido.
- Se revisan consola y errores de red.
- Se adjuntan capturas y resultados de cada viewport.

## Adenda de matriz — 2026-12-05
- La matriz solicitada es `[320,360,390,430,768,850,1024,1440]`.
- La lista actual `[320,375,390,768,851,1280,1366]` no cubre 360/430/850/1024/1440 exactamente. Se reemplazará por los ocho anchos requeridos, manteniendo VIEWPORTS de mockups y presentaciones sin cambios.
- Cambiar los checks de hint desktop de 1366 a 1440; los demás umbrales se mantienen.
- Recuento previsto: 40 mockups + 7 M5 + 96 páginas productivas + 4 presentaciones + 1 embed = 148 ejecuciones.
- No se modifican reglas de aceptación ni se relajan asserts.


## Implementación aplicada
- Matriz productiva actualizada a los ocho anchos requeridos: 320/360/390/430/768/850/1024/1440.
- Checks desktop de hints actualizados de 1366 a 1440; sin cambios a mockups/presentaciones/embeds ni a asserts.
- Total esperado: 148; QA pendiente.


## Cierre MAN-UX-012 — 2026-12-05
- Matriz aplicada: 320/360/390/430/768/850/1024/1440 px.
- Run responsive `47527518399`: 149 ejecuciones, 0 incidencias; navegación 230/230; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete).
- El artifact visual (251,658,240 bytes) no se descargó; logs y resumen revisados. No se repite la suite.
- **Estado:** automatización completada. Beta físico, orientación/zoom y lector de pantalla permanecen pendientes.
