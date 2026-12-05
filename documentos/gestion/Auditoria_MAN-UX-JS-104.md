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
