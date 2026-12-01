# Plan de implementación UX018 — foco tras navegación TOC

**Tarea:** MAN-UX-NAV-075
**Checkpoint de inicio:** MAN-CP-UX-AUD-106
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Evitar que el foco quede dentro del sidebar móvil después de navegar a un destino que lo oculta; moverlo al control o destino correspondiente.

## Auditoría
- openMenu enfoca el primer enlace.
- Escape y toggle cierran el sidebar y restauran foco al toggle.
- Clic exterior cierra sin restaurar foco; mantener.
- El clic TOC cierra sidebar y resuelve hash, pero no mueve foco.
- La carga de otro módulo resuelve el hash inicial sin enfocar destino.
- Fetch fallido muestra aviso role=status; preservar.

## Respaldo
- navigation.js blob: c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f

## Cambio delimitado
1. Permitir que navigateToHash reciba una opción para mover foco.
2. Si el destino es un panel, enfocar su botón accordion inmediato.
3. Si es heading u otro destino no naturalmente enfocable, asignar tabindex=-1 y enfocarlo con preventScroll.
4. Aplicar al clic TOC mismo módulo, hash inicial, hashchange y popstate.
5. En navegación entre módulos, el hash inicial del nuevo documento enfoca el destino.
6. No cambiar el comportamiento de clic exterior, Escape, toggle ni el aviso role=status.

## Pruebas
- Sintaxis JS.
- Simulación de elección de focus target para panel, accordion y heading.
- Confirmar que tabindex=-1 solo se añade cuando el destino no es naturalmente enfocable.
- Confirmar que focus se ejecuta después de closeMenu y que scroll mantiene reduced-motion.
- Confirmar listeners de hashchange/popstate y hash inicial llaman navigateToHash con moveFocus.
- Browser real, teclado, foco visible, atrás/adelante, recarga, navegación intermodular y fetch fallido pendientes de entorno autorizado.

## Aceptación
El foco nunca queda en el sidebar oculto después de navegación TOC; destino correcto recibe foco; Escape/toggle y clic exterior mantienen su comportamiento; role=status sigue disponible.