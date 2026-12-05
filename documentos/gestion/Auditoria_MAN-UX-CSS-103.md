# Auditoría — MAN-UX-CSS-103, validación semántica CSS

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `649afd04ed4a73a516e20a10e3442768b0e935af`.
- Archivo QA: `.github/workflows/qa-html5-manual.yml`.
- Hoja CSS: `assets/css/style.css`, blob `68ce91ef7a76ef094f92082922e594f37addf151`, 24,341 bytes, 372 líneas.
- Respaldo workflow: `d041a1f1f4fbf8f9e9847498d77a9b408c266265`.

## Hallazgo
El workflow ya ejecuta tinycss2 sobre la hoja CSS y registra cero errores sintácticos en ejecuciones recientes. Esta comprobación no equivale a lint semántico ni identifica nombres de propiedades, at-rules, media features, pseudo-selectors, funciones/unidades desconocidas, colores hex inválidos o declaraciones duplicadas.

## Inventario
La carpeta `assets/css/` contiene únicamente `style.css`. No existe configuración Stylelint ni otro linter CSS en el repositorio. El sitio no contiene `package.json` ni dependencia CSS runtime.

## Requisito técnico
Integrar Stylelint como herramienta temporal del runner de GitHub Actions, sin añadir dependencia al sitio. Limitar reglas a defectos objetivos:
- `at-rule-no-unknown`
- `color-no-invalid-hex`
- `declaration-block-no-duplicate-properties`
- `function-no-unknown`
- `media-feature-name-no-unknown`
- `property-no-unknown`
- `selector-pseudo-class-no-unknown`
- `selector-pseudo-element-no-unknown`
- `unit-no-unknown`

No activar reglas de formato, orden, convenciones de nombres o estilo visual. Mantener tinycss2 como verificación sintáctica y Nu HTML Checker con `--also-check-css`.

## Riesgos y alcance
- Una regla puede necesitar excepciones justificadas por custom properties o sintaxis CSS válida; no desactivar globalmente reglas ante un hallazgo aislado.
- No reformatear ni optimizar la hoja de estilos.
- Solo corregir errores confirmados, después de backup y diff.
- No alterar apariencia, breakpoints, dimensiones, layout, animaciones ni accesibilidad.

## Aceptación
1. Stylelint se ejecuta en CI y publica resultado.
2. Cero errores objetivos o correcciones mínimas documentadas.
3. tinycss2 y HTML5 permanecen activos.
4. Code Review favorable y checkpoint/changelog actualizados.

## Estado
Auditoría completada. Integración pendiente.
