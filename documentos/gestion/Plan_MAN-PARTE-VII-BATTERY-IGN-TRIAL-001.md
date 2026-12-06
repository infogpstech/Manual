# Plan de implementación MAN-PARTE-VII-BATTERY-IGN-TRIAL-001

## Fase 1 — Preparación
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` sin cambios.
- Archivo objetivo: `modulos/modulo8.html`.
- Ubicación: §8.4.4, después de la interpretación de la comparación de consumo y antes de §8.4.5.
- Respaldo: blob previo `8e2760edec760546ff3ef772affdaad57bae9bb1`.

## Fase 2 — Implementación
Añadir un bloque opcional que:
- permita evaluar temporalmente alimentación desde una línea de ignición verificada solo cuando el modelo y el procedimiento autorizado lo permitan;
- advierta que algunas funciones requieren alimentación permanente;
- coordine con Monitoreo los comandos de ahorro energético cuando corresponda;
- condicione cualquier ajuste permanente al servicio contratado y a la autorización;
- exija restaurar las funciones necesarias y comprobar el funcionamiento completo antes del cierre.

No describir cortes, pines, colores ni conexiones físicas; no cambiar la alimentación de manera permanente por defecto.

## Fase 3 — Revisión
- Comparar M8 con el respaldo y confirmar que el único cambio sea el bloque nuevo.
- Code Review focalizado: coherencia con la advertencia de no desconectar batería/GPS sin autorización y con el alcance de §8.4.
- Inspección estática manual de HTML.
- Beta visual/práctica pendiente; no declarar pruebas físicas.

## Fase 4 — Registro y continuidad
Actualizar auditoría, tarea, changelog y checkpoint; commit final y continuar con los candidatos restantes de Parte VII.
