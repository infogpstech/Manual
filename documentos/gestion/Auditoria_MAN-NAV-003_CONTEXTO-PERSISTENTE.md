# Auditoría — MAN-NAV-003 / conservación del contexto del panel lateral

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Archivo principal: `assets/js/navigation.js`.
- Alcance: persistencia de la ubicación temática y posición de navegación al cerrar/abrir el panel, recargar o desplazarse entre módulos.

## Hallazgos

1. El script define `manual-sidebar-context-v1`, `readSidebarState()` y `saveSidebarState()`, pero la función de guardado no se invoca en el flujo actual.
2. `openMenu()` intenta restaurar `state.lastLinkText`, pero ningún punto escribe esa propiedad. Por ello no existe una referencia fiable al tema activo.
3. `setActiveLink()` solo actualiza `aria-current="location"`; el tema que el usuario está leyendo no se guarda.
4. La restauración actual se limita a `scrollTop` cuando se vuelve a construir el TOC. No garantiza que el enlace del tema actual vuelva a quedar visible ni enfocado.
5. El estado del buscador y la ubicación activa no se sincronizan con una referencia estable de URL/hash.

## Causa

La persistencia está parcialmente preparada, pero quedó desconectada del seguimiento de sección y de los eventos de navegación. La lectura de `lastLinkText` no tiene una escritura correspondiente.

## Diseño de solución

- Guardar la URL relativa/absoluta del enlace activo, módulo, hash, texto y `scrollTop` en `sessionStorage`.
- Actualizar el estado al cambiar el enlace activo por hash, scroll o selección desde TOC/búsqueda.
- Al abrir el panel, resolver el enlace por href (no solo por texto, que puede repetirse), restaurar su visibilidad dentro del panel y enfocar sin desplazar el documento.
- En navegación a otro módulo, guardar el destino seleccionado antes de abandonar la página; al cargar el destino, el hash y el seguimiento de scroll deben actualizar el contexto.
- Conservar el comportamiento actual de ARIA, Escape, foco, historial, búsqueda y navegación responsive.

## Criterios de aceptación

1. El tema visible actual queda registrado con href/hash estable.
2. Al cerrar y reabrir el panel, se destaca y enfoca el tema correspondiente y permanece visible sin volver a buscarlo.
3. Tras recargar o navegar atrás/adelante, se restaura el contexto correspondiente al hash/tema visible.
4. La navegación entre módulos no conserva como activo un tema de otro módulo cuando el destino ya define un tema nuevo.
5. No se altera el contenido ni el CSS del panel; sin errores JS, pérdida de foco ni overflow en 360/768/1366 px.

## Exclusiones

No cambiar la jerarquía ni el contenido del TOC, los IDs de los módulos, rutas, CSS, diseño del drawer o estilos de los enlaces.
