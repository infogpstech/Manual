# Auditoría MAN-UX-NAV-075 — foco después de navegación desde TOC

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Revisión estática
- `navigation.js` cierra el drawer al activar un enlace de TOC.
- La navegación al mismo módulo ejecuta `navigateToHash(true)`; los enlaces a otro módulo dependen de la carga del destino y del TOC del módulo.
- El código tiene listeners `hashchange` y `popstate` para restaurar el foco al destino.
- Al hacer clic fuera del sidebar, el código prioriza el control pulsado y solo devuelve foco al toggle si el foco estaba dentro del sidebar y el clic no seleccionó otro control.
- Los errores de carga del TOC se exponen mediante elementos `role=status`.

## Brecha de QA encontrada
La prueba anterior registraba «enfoca destino» pero solo comprobaba hash, visibilidad del encabezado y panel abierto; no comprobaba `document.activeElement`, el estado `aria-hidden` del sidebar ni que el foco quedara fuera del drawer oculto.

## Cambio de pruebas
Se amplió `scripts/qa/navigation-manual.cjs` para verificar:
1. Navegación desde TOC a M3: drawer cerrado, foco real en destino y foco fuera del sidebar.
2. Hash directo y recarga: acordeón abierto y foco en el destino.
3. Atrás/adelante: hash y foco restaurados.
4. Clic fuera: drawer cerrado y foco conservado en el control seleccionado.
5. Fetch fallido: aviso de índice con `role=status`.

No se modificó `navigation.js` hasta ejecutar el nuevo QA y observar resultados.
