# Plan MAN-UX-A11Y-094 — decisión sobre openSection

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Revisión
1. Inspeccionar definición global y todos los puntos de entrada runtime HTML/JS.
2. Confirmar ausencia de invocaciones internas en index y M1–M12.
3. Valorar riesgo de retirar la función global sin conocer consumidores externos.
4. Verificar que la función ya cumple reduced-motion y tiene cobertura runtime.
5. Registrar decisión y cerrar sin cambios innecesarios.

## Resultado
- Se conserva `openSection(id)` como API global de compatibilidad.
- La función respeta movimiento reducido y ya pasó los cuatro casos runtime de MAN-UX-A11Y-093.
- No se elimina ni se duplica lógica de navegación.
- Estado: COMPLETADA por decisión documentada; no requiere commit de código.
