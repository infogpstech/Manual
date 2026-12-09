# MAN-M4-CONTENT-ORDER-004 — verificación visual y QA

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificaciones.
- Estado: contenido y orden implementados; test focalizado actualizado; reejecución pendiente.
- Fuente: `documentos/fuentes/manual/manual.html`, página 37 y páginas 40–52.

## Hallazgo de QA
El test `m4-visual-layout.cjs` esperaba el título antiguo `4.4.5. Higiene y limpieza`. La auditoría de fuente y el HTML actual establecen que el bloque de p.37 debe ir después de cables especiales y antes del ensamble, con el encabezado «Higiene y limpieza durante y después de la instalación». La implementación vigente es correcta; la expectativa del test estaba desactualizada.

## Cambio
- El test ahora comprueba el título actual y el orden DOM: cables sensibles → higiene/limpieza → ensamble.
- Se mantienen las comprobaciones del aviso amarillo de calibre, figuras estáticas, imágenes, secuencia y responsive.
- No se modificó `modulos/modulo4.html`.

## Pendientes
- Reejecutar QA focalizado M4 en 7 viewports.
- Localizar el recurso original de la secuencia fotográfica de página 51; no sustituirlo por imágenes aproximadas.
- Continuar el cotejo visual de M4 con páginas 37 y 40–52.

## Respaldo
- Test previo: `f74d39057a2014432054e1b35dc750aa9075713d`.
- Auditoría: `Auditoria_MAN-M4-CONTENT-ORDER-004.md`.
- Plan: `Plan_MAN-M4-CONTENT-ORDER-004.md`.

## Resultado QA M4 — 2026-12-09
- PASS en run `48333274186`: aviso amarillo, título vigente de higiene, orden DOM y figuras estáticas en 7 viewports.
- Pendiente: localizar el recurso original de la secuencia fotográfica de página 51 y completar cotejo visual.
- En la prueba de navegación general se corrigió otra expectativa obsoleta: el primer acordeón de M3 ahora es herramientas, no recepción. El test verifica 3.1 explícitamente y abre recepción por su ID.
- Backup del test de navegación: `293f19ba0c5414465ef303a78d85a8602004563e`.


# MAN-M1-TOOLS-RELOCATION-002 — herramientas después de presaberes M1

- Fecha: 2026-12-09. Rama: `redesign/manual-ux-2026-11-30`; `main` protegida.
- Estado: IMPLEMENTACIÓN ESTRUCTURAL APLICADA; revisión renderizada y verificador focalizado pendientes.

## Requisito confirmado
La numeración del manual fuente y la numeración/agrupación del manual web son independientes. El catálogo de herramientas debe aparecer después de los presaberes/contenidos introductorios del módulo 1.

## Cambios
- M1 incorpora el apartado 1.4 «Herramientas y equipamiento técnico», conservando íntegramente explicaciones, precauciones, checklist logístico y figuras.
- M3 queda organizado como 3.1 «Recepción y preparación para la instalación» y 3.2 «Consideraciones de preinstalación».
- M5 conserva sus tres apartados de seguridad.
- Se actualizan IDs accesibles, CSS responsive, test Chromium e integrador de migración.

## Respaldos
- M1 previo: `2c7d407de1311f8c44a5849c3a411febe73e3d14`.
- M3 previo: `71e8f84baa96a019f33c4049e13e0df6282a2549`.
- CSS previo: `ce033d28222146d0d195edd847cb541ab4937190`.

## Validación estática previa al commit
- Panel 1.4 presente después de M1: PASS.
- Siete figuras del catálogo y tres figuras de materiales: PASS.
- M3 sin catálogo y con numeración 3.1/3.2: PASS.
- CSS M1 actualizado y referencias del test a M1: PASS.
- Balance de etiquetas `div` y `button` en M1/M3: PASS.

## Pendientes
- Inspeccionar capturas M1/M3 en 390/1440 px.
- Confirmar orden, proporción, alineación y legibilidad de figuras en la vista renderizada.
- Ejecutar el verificador actualizado y revisar navegación lateral.

## Commit
- Implementación: `8fa6edd46c79cdad5aaa9576559e8c1fe41f8e05`.


## Continuación MAN-M5-VISUAL-004 — verificación de seguridad y prevención

- Fecha: 2026-12-09. Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado `d6ccddf55d7672f2676a49d5f3aba5fc41a1551b`.
- Estado: AUDITORÍA PARCIAL; sin cambios productivos.
- Verificado: tres acordeones/tres paneles; 17 elementos img y 16 rutas existentes; alt presentes en figuras; secuencia p.35 arnés → diagrama; secuencia p.36 conector → cables trenzados; triángulo amarillo para IMPORTANTE y rojo para PRECAUCIÓN; CSS M5 con grid responsive y una columna hasta 520 px; iconos de advertencia con altura automática y proporción preservada.
- Hallazgos: M5-ORDER-001 (una oración de 5.3 queda partida por tres imágenes); M5-META-001 (título HTML aún dice «Seguridad y herramientas»); M5-SOURCE-001 (pendiente cotejar 5.1/5.2 con DOCX Partes II/III); M5-SOURCE-002 (confirmar en M7 la cobertura de selección de relé de p.35); M5-CONT-002 (posible solapamiento entre dos advertencias de batería).
- QA visual: pendiente. No se capturó M5 renderizado en el HEAD actual; el workflow 48336413942 no incluyó un job focalizado M5 y sus fallos corresponden a M7/QA global/navegación.
- Fuente HTML consultada: `documentos/fuentes/manual/manual.html`, páginas 35–36. El HTML compilado no contiene las frases distintivas de 5.1/5.2; esto no demuestra ausencia en los Word.
- Próximo paso: cotejar las Partes II/III de Word para 5.1/5.2 y la cobertura de relé; luego obtener capturas M5 a 320/390/1440 px y registrar las dimensiones renderizadas. Mantener esta etapa sin modificar el manual.
