# Plan — MAN-UX-JS-104

**Rama:** `redesign/manual-ux-2026-11-30`  
**Base protegida:** `main` (NO MODIFICAR).

1. Crear configuración ESLint temporal/reutilizable bajo `scripts/qa/`, sin package.json ni dependencia runtime.
2. Declarar globals de navegador que aparezcan realmente en los tres scripts.
3. Habilitar solo reglas objetivas de defectos; no formato ni autofix.
4. Añadir paso a `qa-html5-manual.yml`, guardar reporte y propagar errores.
5. Ejecutar CI; revisar cada hallazgo antes de modificar scripts.
6. Si hay errores reales, respaldar archivo, corregir mínimo, comparar y repetir CI.
7. Actualizar UX013, tarea, auditoría, changelog y checkpoint.


## Ajuste posterior a primer CI
- Añadir `CSS` y `DOMParser` como globals readonly, ya que navigation.js usa `CSS.escape()` y `new DOMParser()` como APIs de navegador.
- Repetir CI; mantener `no-undef` activo y no silenciar los hallazgos.


## Cierre — 2026-12-05
- ESLint 9 integrado en CI con `no-undef` y reglas objetivas de errores. Los tres scripts pasan: 0 errores, 0 warnings, 0 fatales.
- Globals de navegador `CSS` y `DOMParser` añadidas tras verificación directa; no se modificó JS productivo.
- Nu HTML, tinycss2, Stylelint y node --check PASS.
- MAN-UX-JS-104 COMPLETADA para validación automatizada.
