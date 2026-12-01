# Plan de implementación UX020 — tipo explícito de botones

**Tarea:** MAN-UX-SEM-082
**Checkpoint de inicio:** MAN-CP-UX-AUD-112
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Evitar que los botones de acordeón actúen como submit si el marcado se incorpora a un formulario.

## Auditoría
- 30 botones accordion en M1–M10 carecen de type.
- 10 botones manual-nav-toggle ya tienen type="button".
- No se modificará ningún toggle.

## Respaldos
- M1 b939d21de19aac9f56b43b831e785221cc12a1b4
- M2 6eb1d955974f9ed15b13165ea72ada6bc3136184
- M3 89693c744f57834b02424634efcf5ea83c12a497
- M4 04226575ff952760a2ab09d2b6284ae4dcc64f92
- M5 b1b14c3a26a888b2bc04274f48b6ffdc21bb1afc
- M6 a251d200296adcf079f3333d678717625ad72da0
- M7 80ae224210b243b4299221f91c7a080eaf3694c9
- M8 c2a0da06b73a1a6bfe06ffb6184dc879fee20011
- M9 a325245bb299218732a5fe322827d3835d279325
- M10 7b38a69e25e4979742772e259c5116a6c339d775

## Cambio delimitado
Añadir type="button" únicamente a cada botón con clase accordion. No cambiar los diez toggles ni otros botones.

## Pruebas
1. Contar 30 botones accordion y confirmar type=button en todos.
2. Confirmar 10 manual-nav-toggle con type=button sin cambios.
3. Confirmar cero botones objetivo sin type y diff sin cambios adicionales.
4. Browser test real pendiente; no se altera lógica JS.

## Aceptación
30/30 acordeones y 10/10 toggles con type=button; sin cambios de contenido ni comportamiento.

## Resultado de implementación — 2026-12-01
- Se añadió type="button" a los 30 acordeones.
- Los diez toggles conservaron su type="button" previo.
- Conteos por módulo verificados: 3,4,1,4,4,3,5,1,2,3 (total 30).
- 30/30 acordeones y 10/10 toggles con type=button.
- No se modificaron textos, ARIA, clases ni JS.


## Code Review — 2026-12-01
- Diff revisado en M1–M10: solo se añadió type="button" a 30 botones accordion.
- Los diez toggles permanecen intactos y correctamente tipados.
- Code Review favorable; no se requieren cambios adicionales.
