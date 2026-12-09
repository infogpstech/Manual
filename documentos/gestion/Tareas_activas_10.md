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


# MAN-M5-CLOSE-001 — terminar y ordenar M5

- Fecha: 2026-12-09. Rama: `redesign/manual-ux-2026-11-30`. Estado: INICIADO; auditoría y respaldos previos completados.
- Requisitos: terminar la oración de 5.3 antes de las imágenes; agrupar las dos figuras de p.36 como en la fuente; consolidar avisos de batería dentro de 5.2 sin perder consecuencias; actualizar título M5; cubrir selección de relé 12/24 V en M7; corregir H1 de M3 después del traslado de herramientas; QA Chromium focalizado M5 y code review.
- Evidencia fuente visual: `manual.html` p.35–36 y PDF `Modulo 1.pdf` páginas 15–16 (páginas impresas 35–36). El par conector amarillo → cables entrelazados aparece junto en p.36.
- Hallazgo adicional: el CSS anterior de `.m5-module .image-sequence` no aplicaba porque el HTML no tenía ese wrapper.
- Backups inmutables: M5 `e9f79d106d664a7a7232f41ae04163b039d90ab4`; M7 `d389d52c87faba67c525a59fa073ee2c212e8dfc`; M3 `0271c8d1e0c935d90c1af0df9af4deb4e254dbc0`; CSS `8d42d4af2896706ef0758d0a25352dc750089d6d`; integrador `9c65b95d612583ae730e39466379431809401441`; workflows extracción `09fcb76be3941b76eee2f3cd6f21b37473abda1f` y QA `1fc7f451f2afc80ef33864b8ef69d0d63286b9dd`.
- Próxima fase: implementar correcciones controladas, cotejar DOCX Partes II/III mediante el extractor del repositorio, ejecutar pruebas focalizadas y cerrar hallazgos con evidencia.


## MAN-M5-SRC-003 — recuperar criterios de suspensión de intervención
- Estado: HALLAZGO CONFIRMADO; implementación pendiente.
- M5 5.3 no conserva los criterios de suspensión aprobados previamente en MAN-SRC-097. Debe recuperar la falta de diagrama/documentación, señal desconocida o multiplexada, método no autorizado, posible afectación de sistemas críticos/redes y acceso a alta tensión en híbridos/eléctricos.
- No añadir procedimientos OEM, valores, pinouts ni puntos de prueba. Detener y derivar cuando corresponda.
- Backup previo M5: `a734ad739172e21407234a12ffd0afaaeff0306d`; QA M5: `f88d0a806363e039ddab09fd9fcf71e6c904cb01`.


- MAN-M5-SRC-003: restaurado en §5.3 el bloque de criterios de suspensión aprobado previamente: señal desconocida/multiplexada, falta de diagrama/documentación, método no autorizado, sistemas críticos/CAN-LIN/airbags/salidas de módulos y alta tensión híbrida/eléctrica. QA debe verificar la advertencia roja, 3 avisos y 17 imágenes.


- MAN-M5-ORDER-002: retirar el fragmento duplicado «intención cortar al realizar un remache o un corte.» al inicio del bloque de técnicas de 5.3; conservar el contenido que sigue y verificar ausencia del fragmento en QA.


- MAN-M5-ORDER-002: IMPLEMENTADO. Se eliminó solo el fragmento duplicado «intención cortar al realizar un remache o un corte.» después de las imágenes 1–3; se conserva la oración completa antes de las imágenes y el texto de técnicas posterior.


- MAN-M5-SOURCE-004: verificar procedencia de 5.1/5.2 incluyendo Word Parte I; cotejar contexto de medios image21/image22/image24/image25 en Parte III para documentar cualquier diferencia con la composición visual del PDF p.35–36.


- MAN-M5-CLOSE-002: mantener el detalle de multímetro y probador de línea en M1 §1.4; en M5 §5.3 dejar solo criterios de suspensión y escalamiento. Actualizar matriz de trazabilidad para reflejar la migración.


- MAN-M5-CLOSE-002: IMPLEMENTADO. M5 §5.3 conserva resumen de suspensión; detalle del multímetro y probador permanece en M1 §1.4. La matriz asigna herramientas a M1 y selección del relé por 12/24 V a M7.


- MAN-M5-IMG-003: completar cuadrículas M5 para grupos `m2_i_medidas_de_seguridad_1–3`, `m2_prevencion_de_corto_circuito_1–3` y `_4–5`; 3/2/1 columnas según ancho, pares 2/1, alt y proporciones preservados. Añadir QA de distribución y alineación móvil.


- MAN-M5-IMG-003: IMPLEMENTACIÓN APLICADA. Grupos de seguridad personal `_1–_3`, prevención de cortocircuito `_1–_3`, técnica de destornillador `_4–_5` y cables/conectores `_9–_10` usan cuadrículas responsive sin desplazamiento horizontal. M5 §5.1/5.3 se organizó con subtítulos, párrafos y listas; texto alineado a la izquierda en móvil.


- MAN-M5-IMG-003: revisión visual inicial 390/1440 px satisfactoria; QA de layout pasa en métricas de grupos, columnas, imágenes y overflow. Ajustada la aserción de la oración de prevención de cortes a la redacción final «cortar accidentalmente un conductor durante el remachado o el corte».


- MAN-M1-TOOLS-RELOCATION-002: actualizado `navigation-manual.cjs` para verificar el panel de herramientas en M1 §1.4 y luego continuar con las pruebas de recepción en M3. Corrige el selector obsoleto que causaba timeout tras la migración.


- QA navegación: selector de ampliación corregido para apuntar al enlace exacto del formulario de recepción en M3, evitando confundirlo con el enlace anterior «Ver orden ampliada». El test ya verifica primero el panel de herramientas en M1 §1.4.


## Cierre final MAN-M5 — 2026-12-09

**COMPLETADO.** Este estado sustituye los registros históricos ABIERTO/PENDIENTE de MAN-M5-IMG-002/003/ICON-001, MAN-M5-EDIT-002, MAN-M5-SRC-001/002 y MAN-M5-VISUAL-004. M5 queda con tres acordeones/paneles, 17 imágenes/16 rutas, grids 3/2/1 y 2/1, iconos amarillo/rojo correctos, advertencia de batería única, oración completa y contenido estructurado. QA M5 run 48349571762 PASS en siete viewports; navegación/teclado PASS. El detalle de herramientas está en M1 §1.4; selección de relé en M7. Hallazgos externos M7/Dashcam quedan separados.
