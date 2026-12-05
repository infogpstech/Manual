# Auditoría — MAN-UX-JS-104, lint estático JavaScript

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `b0e0c5d654f739252ce214adecde5ffecf60f6db`.
- Workflow: `.github/workflows/qa-html5-manual.yml`, blob `f11cf660194dc2983fd0ba0439565278afd0eeee`.

## Archivos auditados
| Archivo | Blob | Tamaño | Líneas |
|---|---|---:|---:|
| `assets/js/main.js` | `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55` | 6899 bytes | 215 |
| `assets/js/navigation.js` | `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf` | 19758 bytes | 456 |
| `assets/js/image-layout.js` | `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca` | 4348 bytes | 112 |

## Hallazgo
El workflow ejecuta `node --check` en los tres archivos y confirma sintaxis, pero no realiza lint estático. La comprobación no identifica variables no definidas, código inalcanzable, claves/casos duplicados u otros errores de estructura.

## Requisitos
- Ejecutar ESLint temporalmente en GitHub Actions, sin añadir `package.json` ni dependencia runtime.
- Declarar solo los globals de navegador realmente usados.
- Activar reglas objetivas de errores: `no-undef`, `no-unreachable`, `no-dupe-keys`, `no-duplicate-case`, `no-func-assign`, `no-irregular-whitespace`, `no-loss-of-precision`, `no-redeclare`, `no-sparse-arrays`, `no-unsafe-finally`, `valid-typeof`.
- No activar reglas de formato, estilo, orden, indentación ni autofix.

## Riesgos
- Declarar globals de más podría ocultar errores; revisar identificadores antes de añadirlos.
- El lint puede descubrir errores previos no detectados por `node --check`; clasificarlos antes de cambiar producción.
- Mantener intacto el comportamiento y la compatibilidad de scripts clásicos.

## Aceptación
1. Los tres scripts pasan ESLint con reglas de errores.
2. El workflow falla si hay errores o no puede interpretar la ejecución.
3. `node --check` continúa activo.
4. Code Review favorable; ningún cambio productivo sin respaldo.

## Estado
Auditoría completada; integración pendiente.


## Primer CI — hallazgos de globals (2026-12-05)
- Run `47541219512`, job `145739692118`: Stylelint SUCCESS; ESLint ejecutó tres scripts y reportó 2 errores `no-undef`, 0 warnings y 0 errores fatales.
- `navigation.js:178`: `CSS` usado en `CSS.escape(...)` para escapar el hash del selector.
- `navigation.js:344`: `DOMParser` usado para convertir el HTML obtenido mediante fetch a un documento de análisis.
- Inspección directa confirma que ambos son globals estándar de navegador; la configuración no los había declarado. No se trata de errores de lógica ni de nombres mal escritos.
- Corrección autorizada: añadir solo `CSS` y `DOMParser` como readonly en ESLint config. No modificar código productivo.


## Ajuste y cierre — 2026-12-05
- Se añadieron como readonly únicamente los globals estándar `CSS` y `DOMParser`, tras verificar los usos `CSS.escape()` y `new DOMParser()` en `navigation.js`. No se modificaron scripts productivos.
- Run `47541337201`, job `145740059037`: SUCCESS.
- ESLint 9: 3 archivos, 0 errores, 0 warnings, 0 fatales.
- Stylelint: 1 archivo, 0 warnings, 0 opciones inválidas, 0 parse errors.
- tinycss2: 0 errores; Nu HTML Checker: 154 info, 0 errores/0 warnings; node --check 3/3 PASS.
- Code Review: favorable; no se habilitaron reglas de formato, no se aplicó autofix ni se alteró comportamiento.
- **Estado:** COMPLETADA en alcance automatizado. UX013 global sigue abierta por lector de pantalla, frames externos M7 y Beta física.
