# Plan — MAN-UX-WARN-CLASS-002

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

1. Inventariar los 21 bloques `.warning-box` de M1–M10 y clasificar por consecuencia: completado.
2. Respaldar M4 exacto (blob `51a23c246381778f6809b887f563bc4ca528f403`).
3. Añadir `warning_icon1.png` a los dos bloques de riesgo de M4 que no tenían icono: completado.
4. Confirmar 21/21 cuadros con icono: 17 advertencias y 4 notas: completado.
5. Comparar contra respaldo y realizar Code Review: PASS; diff de producción limitado a dos inserciones de icono.
6. QA responsive 84/84 PASS; navegación/teclado 156/156 PASS; axe 0 violaciones/0 fatales (REVIEW por incompletos ajenos a M4); Pages build/deploy SUCCESS.
7. Registrar resultados y cerrar la tarea: completado.


## Implementación
- Completada: se insertó `warning_icon1.png` en los dos cuadros de M4 identificados.
- No se modificaron textos, procedimientos, CSS ni otros módulos.
- Comparación/Code Review y QA responsive, navegación, axe y Pages pendientes.


## Resultado final
Tarea cerrada. Los 21 cuadros M1–M10 tienen icono semánticamente correcto. No se alteró contenido técnico; QA M4 pasa en móvil, tablet y escritorio.
