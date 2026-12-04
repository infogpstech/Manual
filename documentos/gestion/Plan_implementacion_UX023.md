# Plan de implementación UX023 — normalización semántica de encabezados

**Tarea:** MAN-UX-SEM-077  
**Checkpoint de inicio:** MAN-CP-UX-AUD-119  
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Corregir saltos de jerarquía en M2, M3, M4, M5, M7 y M8. Conservar literalmente los títulos técnicos, IDs, data-toc-label, contenido, clases y estructura de acordeones.

## Mapa de cambios
- M2: siete h3 de secciones principales → h2.
- M3: dos h3 de secciones principales → h2; siete h4 principales → h2; «Formulario de Tracklink» permanece como h3 subordinado. Separar de los headings las descripciones y subtítulos existentes:
  - «Datos de la orden de instalación» → h3 bajo «Formulario de Orden de Trabajo».
  - «Disponibilidad del Vehículo para la Instalación» → h3 bajo «Recepción del Vehículo».
  - Descripción de «Aproximación Inicial con el Cliente» → párrafo; «Saludo y Presentación Personal» → h3.
  - Descripción de «Procedimiento estándar de Inspección» → párrafo; «I. Confirmación de Identidad del Vehículo» → h3.
  - «I. Condiciones Generales del Interior» → h3.
  - «1. Revisión de la Carrocería» → h3.
  - «I. Informe de Observaciones» → h3.
- M4: tres h3 principales → h2.
- M5: siete h4 principales de herramientas/materiales → h2.
- M7: cuatro h3 principales → h2; tres h4 numerados → h3; tres h5 subordinados → h4.
- M8: «Tabla de Fallas Comunes» h4 → h2.
- navigation.js: ampliar el selector de sub-TOC M3 para reconocer h2, h3 y h4 con id/data-toc-label.

## Respaldos exactos
Los blobs anteriores a la implementación, recuperables en la rama:
- M2: 103f9a67a1f4c0771c2fabde1b06311ca871d645
- M3: 22238001a35d9e85830ca86a57ae01e90fdadeea
- M4: d530e79fa164ca2646d441929431fbefdfa27de2
- M5: 08167ae34b7251336370d72b1ff2a04cd3f31f32
- M7: c813ee8f2d2d0a685e61b668136ac553dcaede06
- M8: 6538e5b338e09a0fa711b27e0f50e44d8c8080d0
- navigation.js: 3b2681613b854a33dafb8076311ebaefe1626c6d

## Alcance y exclusiones
- No modificar palabras, numeración ni afirmaciones técnicas.
- No modificar IDs, data-toc-label, enlaces, clases, estilos CSS, imágenes, acordeones ni orden de bloques.
- No modificar M1, M6, M9 o M10.
- No editar los procedimientos técnicos sensibles ni aprobar contenido OEM.

## Pruebas
1. M2: siete secciones principales h2; no quedan h3 directos bajo el h1 de contenido.
2. M3: secciones principales h2, subtítulos subordinados h3, «Formulario de Tracklink» h3; descripciones fuera de headings.
3. M4: tres secciones principales h2.
4. M5: siete secciones principales h2.
5. M7: niveles h2/h3/h4 coherentes, sin salto h1→h3 ni h1→h4.
6. M8: tabla de fallas h2.
7. Preservar todos los IDs/data-toc-label y conservar los diez subenlaces del TOC M3.
8. Validar HTML5, sintaxis JS y diff contra los blobs de respaldo.
9. Navegador/lector de pantalla real: pendiente de entorno autorizado; no declarar aceptación runtime.

## Aceptación
La jerarquía semántica no presenta saltos en los seis módulos; los textos técnicos se conservan; el sub-TOC M3 mantiene sus diez enlaces; pruebas estáticas y Code Review favorables.


## Resultado de implementación — MAN-120
- Se aplicó el mapa semántico en los seis módulos y se amplió el selector del sub-TOC M3.
- La comparación de texto visible normalizado contra los blobs de respaldo fue idéntica en los seis HTML.
- Todos los IDs y data-toc-label permanecen en el mismo orden y con los mismos valores.
- Los diez headings con data-toc-label de M3 continúan detectables; selector ahora incluye h2/h3/h4.
- No se modificó CSS ni el contenido técnico.
- Pruebas estáticas PASS. Code Review y runtime/browser pendientes.


## Code Review — MAN-121
- Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c.
- Blocking issues: 0. Non-blocking: browser/lector de pantalla pendiente. Nitpicks que requieran cambio: 0.
- Secuencia de headings revisada en los seis módulos: sin saltos de nivel en main.
- IDs duplicados: 0. IDs y data-toc-label preservados.
- Sub-TOC M3: diez headings detectables por selector h2/h3/h4.
- Texto visible: comparación normalizada idéntica contra respaldos.
- GitHub Pages build/deploy run 46722001446: success.
- Resultado: favorable; no requiere cambios adicionales de código.


## Verificación final de jerarquía (2026-12-04)

| Módulo | Headings | h1 | h2 | h3 | h4 | h5 | Vacíos | IDs duplicados | Saltos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| M2 | 18 | 1 | 2 | 10 | 5 | 0 | 0 | 0 | 0 |
| M3 | 31 | 1 | 11 | 19 | 0 | 0 | 0 | 0 | 0 |
| M4 | 28 | 1 | 10 | 14 | 3 | 0 | 0 | 0 | 0 |
| M5 | 19 | 1 | 8 | 10 | 0 | 0 | 0 | 0 | 0 |
| M7 | 21 | 1 | 4 | 9 | 7 | 0 | 0 | 0 | 0 |
| M8 | 17 | 1 | 2 | 14 | 0 | 0 | 0 | 0 | 0 |

- M3 conserva «Formulario de Tracklink» en h3; sub-TOC M3 12 enlaces únicos y ordenados.
- El HTML vigente no tiene h4 «Tabla de Fallas Comunes» en M8; no hay conversión pendiente.
- QA run `47397117165`: navegación 161/161 PASS, responsive 84/84 PASS, axe 0 violaciones/0 críticos/serios; incomplete en M2/M7/M8/M10/M12. M3/M4/M5/M6 sin incomplete.
- Estado: revisión automatizada completada; lector de pantalla manual pendiente.
