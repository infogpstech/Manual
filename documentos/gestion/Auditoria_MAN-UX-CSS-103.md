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


## Primer intento CI — 2026-12-05
- Commit: `335b5d63e79c20fa215574f55ff73273ff3dd29e`; run `47540704965`; job `145738096227`.
- Nu HTML Checker: exit 0; 154 mensajes informativos, 0 errores y 0 warnings. JS node --check PASS; tinycss2 0 errores.
- Stylelint se ejecutó y generó JSON válido con `errored=false` y `warnings=[]`, pero la salida se emitió por stderr y el workflow redirigió solo stdout. El parser leyó un archivo vacío y produjo `JSONDecodeError`.
- El step quedó SUCCESS de forma incorrecta porque el script terminó con el código 0 de Stylelint tras fallar el parser. La validación semántica no se considera aprobada hasta corregir la captura y hacer que el fallo del parser detenga el job.
- No se detecta por este resultado ningún defecto CSS confirmado; el reporte debe procesarse antes de cerrar.


## Corrección del reporte y QA final — 2026-12-05
- Se corrige el workflow para capturar stdout y stderr por separado, analizar el canal que contenga JSON válido y fallar ante salida ilegible, advertencias Stylelint, opciones inválidas o parse errors. Ya no se oculta el fallo del parser con el código de salida del linter.
- Run `47540902420`, job `145738712617`: SUCCESS.
- Stylelint: `files=1 warnings=0 invalid_options=0 parse_errors=0 stylelint_exit=0`.
- tinycss2: 0 errores de sintaxis CSS.
- Nu HTML Checker: exit 0, 154 info, 0 errores y 0 warnings.
- JavaScript: `node --check` 3/3 PASS.
- Code Review: favorable; config limitada a nueve reglas semánticas objetivas; sin reglas de formato/orden; CSS productivo intacto.
- **Estado:** COMPLETADA en alcance automatizado. UX013 global continúa abierta por accesibilidad manual/Beta.
