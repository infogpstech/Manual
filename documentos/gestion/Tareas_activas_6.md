# MAN-M2-M3-SCOPE-002 — cotejo de contenido M2 y ubicación de imagen M3

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`.
- Fase: implementación focalizada.

## Requisitos
1. Verificar contra `documentos/fuentes/manual/manual.html` si falta contenido entre el inicio del módulo 2 y el inicio del módulo 3.
2. No añadir ni trasladar contenido de M2 si no se demuestra una omisión.
3. En M3, ubicar `m1_inspeccion_de_vehiculo_23.png` en 3.1.10, antes de 3.1.11.
4. Mantener intactos texto, archivo, alt, dimensiones y demás recursos.

## Resultado
- M2, páginas fuente 9–13: los temas y bloques de información revisados están representados en `modulos/modulo2.html`; no se detectaron omisiones que requieran migración. No se modificó M2.
- M3: imagen movida desde después de 3.1.11 al cierre de 3.1.10, después de la confirmación y firma del cliente.
- Respaldo M3: blob `26c94f02a4b305f84cb2bbf4fe77ce1cfbb28693`.
- Validación estática: una sola referencia al recurso y ubicación entre 3.1.10 y 3.1.11.
- Pendiente: inspección renderizada focalizada para confirmar presentación visual; no se declara ejecutada.
