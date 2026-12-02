# Plan UX052 — mejorar legibilidad responsive de la introducción M1

**Tarea:** MAN-UX-INTRO-IMG-001 (objetivo 1)  
**Checkpoint:** MAN-CP-UX-INTRO-READABILITY-START  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 8493cff9431145848afab484aa4adb55f4143f4a

## Fuente y estado actual
Los cuatro párrafos de la introducción del PDF maestro p.5 ya están incorporados en M1 y aparecen antes del primer acordeón. El texto no se modifica. La prueba responsive inicial no encontró recorte ni overflow, pero el bloque hereda justificación y ocupa un ancho excesivo en escritorio.

## Cambio propuesto
Añadir reglas específicas para `#m1-introduccion`: ancho máximo 90ch, alineación izquierda y márgenes de párrafo/line-height adecuados. No aplicar cambios globales a otros módulos. Mantener encabezados, párrafos y orden intactos.

## Respaldo
- `modulos/modulo1.html` → `documentos/gestion/respaldo/2026-12-01_MAN-UX-INTRO-READABILITY/modulos__modulo1.html` (blob 6930f0d7d15e40e23e0407bec4931270306ec667).
- `assets/css/style.css` → `documentos/gestion/respaldo/2026-12-01_MAN-UX-INTRO-READABILITY/assets__css__style.css` (blob b13c87384db129c6738e3b6dc1c239c4eab0d08f).

## Pruebas
Chromium/Playwright a 1440×1000, 768×1024 y 390×844; verificar ancho de documento, scroll horizontal, altura del bloque, texto inicial/final y alineación. No cambiar contenido fuente ni imágenes. La tarea global continúa abierta para presaberes e imágenes.


## Resultado de implementación y prueba
Se añadió CSS específico para #m1-introduccion (90ch, alineación izquierda, line-height 1.7 y separación entre párrafos). Chromium/Playwright confirma cuatro párrafos completos y sin overflow horizontal en escritorio, tablet y móvil. El HTML y el texto fuente no cambiaron. La prueba se hizo en harness aislado con la sección real y estilos relevantes; QA del sitio completo sigue pendiente.
