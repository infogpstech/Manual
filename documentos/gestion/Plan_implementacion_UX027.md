# Plan de implementación UX027 — navegación lateral desde la portada

**Tarea:** MAN-UX-NAV-131  
**Checkpoint de inicio:** MAN-CP-UX-AUD-131  
**Rama:** redesign/manual-ux-2026-11-30  
**Estado:** auditoría y registro inicial; implementación no autorizada hasta completar revisión.

## Objetivo
Corregir el botón «Contenido» de `index.html` cuando no despliega la barra lateral del portal, preservando la navegación existente de los diez módulos y los comportamientos responsive/accesibles.

## Requisitos verificables
- El botón de portada abre y cierra el panel lateral al activarlo.
- `aria-expanded`, `aria-label`, `aria-hidden` y las clases de estado reflejan el estado real.
- El clic en el botón y sus elementos internos no provoca cierre inmediato por propagación de eventos.
- El panel permanece visible por encima de la capa de fondo y el botón conserva un área interactiva adecuada.
- Escape y clic exterior cierran el panel; el foco regresa al botón cuando corresponde.
- La apertura/cierre funciona en escritorio y móvil (breakpoints existentes), sin alterar el índice generado.
- No se modifican los diez módulos ni otras funciones ajenas a la incidencia.

## Fases
1. **Auditoría:** revisar HTML, CSS, JS, cascada, propagación de eventos, inicialización DOM y dependencias; identificar la causa reproducible antes de editar.
2. **Registro:** documentar archivo/líneas, respaldo/hash, riesgos, tarea y checkpoint.
3. **Implementación mínima:** corregir solo el bloque causal identificado.
4. **Comparación:** contrastar archivos modificados con respaldos y verificar ausencia de cambios fuera de alcance.
5. **Pruebas:** sintaxis JS, pruebas deterministas del flujo click/open/close y análisis estático de selectores/ARIA; navegador real en viewports 320, 375, 768, 851 y 1280 px si el entorno autorizado lo permite.
6. **Code Review:** clasificar blocking, non-blocking y nitpicks; iterar si aparecen errores.
7. **Cierre:** actualizar auditoría, tareas, matriz, changelog y checkpoint; registrar commit y resultado de Pages si se ejecuta.

## Archivos inicialmente auditados
- `index.html`: botón `#manual-nav-toggle`, panel `#manual-sidebar`, contenedor `.manual-layout.portal-layout`.
- `assets/js/navigation.js`: inicialización DOMContentLoaded, listeners de toggle/layout, `openMenu`/`closeMenu`.
- `assets/css/style.css`: reglas `.portal-layout`, `.portal-toc-toggle`, `.portal-sidebar`, `.portal-sidebar.is-open` y capa `.portal-layout.nav-open:after`.

## Restricciones y riesgos
- No tocar `main` ni las normas del proyecto.
- No suponer la causa únicamente por inspección estática: el listener delegado y la propagación deben verificarse con un harness.
- No eliminar funciones de teclado, foco, Escape, clic exterior, carga progresiva del índice ni reduced-motion.
- El bloqueo organizacional previo de Chromium/localhost debe respetarse; no se sorteará. Las pruebas estáticas/harness no se presentarán como prueba de navegador.


## Resultado de auditoría estática — MAN-132
- IDs y contenedor en index: 1/1 de cada uno; script diferido presente.
- Selectores JS alineados con HTML.
- La lógica de click excluye el botón y sus descendientes del cierre por propagación.
- CSS: display:none → display:block al añadir `.is-open`; especificidad y z-index no muestran conflicto evidente.
- Harness determinista de flujo de eventos: PASS para abrir, cerrar, descendiente SVG, click exterior, ARIA y foco.
- **Conclusión:** causa no reproducida estáticamente; no se aplica parche especulativo.
- **Pendiente:** navegador autorizado para confirmar visibilidad computada, click/touch real, consola y red. El build de Pages no sustituye esta prueba.
