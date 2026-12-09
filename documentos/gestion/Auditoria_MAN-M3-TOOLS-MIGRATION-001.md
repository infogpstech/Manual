# MAN-M3-TOOLS-MIGRATION-001 — migración de herramientas al orden fuente

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`; rama protegida `main` sin modificaciones.
- HEAD auditado antes de implementar: `0cecb230d21d6226247938f628f220ba5847aa29`.
- Fuente normativa de contenido: `documentos/fuentes/manual/manual.html`, sección III, páginas 14–20; inicio de sección IV en página 21.
- Evidencia gráfica fuente: `documentos/fuentes/manual/manual014.png` a `manual020.png` (páginas renderizadas e inspeccionadas; 918×1188 px por página).
- Alcance: reubicar el catálogo y las instrucciones de herramientas desde M5 a M3; conservar el contenido de seguridad en M5 y alinear las figuras con el orden fuente.

## Hallazgos confirmados

1. `modulos/modulo5.html`, antiguo §5.1, contenía el catálogo general, descripción y uso de herramientas. Su posición no respetaba la secuencia fuente: la sección III de herramientas aparece después de los modelos GPS (páginas 9–13) y antes del protocolo de trabajo (sección IV, página 21).
2. M3 ya contenía una lista logística de herramientas y materiales al inicio de la recepción. Esa lista coincide con el cierre de la sección III, «Preparación logística y materiales» (página 20), y se conserva como §3.1.1 para evitar duplicar listas.
3. M5 contiene además medidas de seguridad, prevención de accidentes y prevención de cortocircuitos. Esos procedimientos permanecen en M5; solo se retira el catálogo general y su listado repetido de materiales.
4. El orden visual de las páginas fuente es: multímetro (p.14), probador de línea (p.15), destornilladores (p.16), navaja/cúter (p.17), pelacables/desguarnizador (p.18), remachadora (p.19), otras herramientas y materiales (p.20).

## Implementación aplicada

- M3 se organiza ahora en este orden: §3.1 Herramientas y equipamiento técnico; §3.1.1 Preparación logística y materiales; §3.2 Recepción y preparación para la instalación; §3.3 Consideraciones de preinstalación.
- El contenido de herramientas y medición se trasladó desde el antiguo M5 §5.1 a M3 §3.1, conservando las explicaciones y precauciones específicas de cada herramienta.
- Las figuras se ordenaron conforme a las páginas 14–20 y permanecen como figuras individuales intercaladas con su explicación; no se agruparon en una galería.
- Se corrigió la asociación del pelacables: el recurso `m1_herramientas_necesarias_5.png` (p.18) queda junto a «Pelacables o desguarnizador». Se retiró de la publicación la referencia a `m5_pelacables.webp`, que mostraba una pinza de corte diagonal y no correspondía a esa figura fuente. El archivo no se elimina del repositorio.
- La figura `m1_herramientas_necesarias_6.png` se coloca en la posición de la página 19; se conserva su descripción visual actual. La ilustración parece una pinza de corte diagonal aunque la sección fuente está titulada «Remachadora»; se registra como discrepancia de la propia fuente y no se reinterpretó.
- La figura de otras herramientas `m1_herramientas_necesarias_3.png` y las figuras de materiales `m1_inspeccion_de_vehiculo_1.png`, `_2.png` y `_3.png` quedan después de sus textos, en el orden correspondiente a la página 20.
- El checklist logístico de M3 se conserva como lista principal. Se elimina del antiguo M5 §5.1 la lista equivalente para evitar duplicación.
- M5 pasa a contener únicamente seguridad: tres acordeones numerados 5.1–5.3. Las referencias a herramientas que permanecen en M5 son advertencias de uso seguro y prevención de daños, no el catálogo ni sus instrucciones generales.
- Se añadió CSS aislado `.m3-tools-module .m3-tool-figure` para conservar proporción, centrado y reducción responsive sin agrupar las figuras.

## Correspondencia de imágenes

| Página fuente | Tema | Recurso web ubicado |
|---|---|---|
| 14 | Multímetro digital | `m5_multimetro_digital.svg` |
| 15 | Probador de línea | `m1_herramientas_necesarias_1.png` |
| 16 | Destornilladores | `m1_herramientas_necesarias_2.png` |
| 17 | Navaja o cúter | `m1_herramientas_necesarias_4.png` |
| 18 | Pelacables/desguarnizador | `m1_herramientas_necesarias_5.png` |
| 19 | Remachadora (rótulo fuente) | `m1_herramientas_necesarias_6.png` |
| 20 | Otras herramientas | `m1_herramientas_necesarias_3.png` |
| 20 | Cinta, fajillas y cinta doble cara | `m1_inspeccion_de_vehiculo_1.png` |
| 20 | Terminales | `m1_inspeccion_de_vehiculo_2.png` |
| 20 | Adhesivo | `m1_inspeccion_de_vehiculo_3.png` |

## Respaldos exactos previos

- `modulos/modulo3.html`: `9b0daea9c45b039db04fe589eea2158aa468ec8b`.
- `modulos/modulo5.html`: `3daeecf6974e5588be5de8d0cef1559cd0336098`.
- `assets/css/style.css`: `be234fe181fc47c2e59a546f7c08ec252dc4a069`.

## Verificación

- PASS: orden de las siete figuras de herramientas en M3 coincide con páginas 14–20.
- PASS: los recursos referenciados por M3 existen en `assets/images/`; cero rutas de imagen inexistentes.
- PASS: IDs HTML únicos en M3.
- PASS: contenedores `div` balanceados en M3 y M5.
- PASS: acordeones/paneles M3 = 4/4; M5 = 3/3.
- PASS: no quedan referencias al catálogo ni a sus imágenes en M5.
- PASS: CSS añadido con llaves balanceadas y selectores limitados a M3.
- Pendiente: captura renderizada del manual web en escritorio y móvil; no se dispone de navegador verificable en esta ejecución. No se declara equivalencia visual web aprobada.
- Pendiente: localizar la figura independiente exacta del relé de la página 20. El checklist mantiene el elemento textual; no se sustituyó por una fotografía de otro apartado.
- Pendiente: confirmar técnicamente la discrepancia visual/textual de la figura de la página 19.

## Estado

Migración estructural y de contenido aplicada; QA estático PASS. La tarea permanece abierta únicamente para las verificaciones visuales y discrepancias de imagen indicadas.

- Commit de implementación: `c4cb0180e5380a36ac4b0a2759d6d79e9a164c80`.


## QA renderizado y actualización de pruebas — 2026-12-09

- El job `Chromium · QA focalizado de imágenes M3` del run `48329733183` terminó PASS en 7 anchos (320, 360, 390, 430, 768, 1024 y 1440 px); cero fallos de carga, alt ausentes o desbordamiento horizontal.
- Se inspeccionaron capturas completas en 390 y 1440 px. La sección 3.1 conserva flujo vertical, imágenes centradas y proporción; el checklist logístico aparece después del catálogo.
- El job de secuencia de baterías falló por una expectativa obsoleta: el test todavía buscaba `m3_giro_llave_y_testigos.webp`, imagen conjunta que ya había sido sustituida en la tarea previa por `m3_giro_llave_y_testigos1.jpg` y `m3_giro_llave_y_testigos2.jpg`. El reporte confirma que el resto de sus verificaciones pasó en los tres anchos.
- Se actualizó `m3-battery-sequence.cjs` para comprobar ambas imágenes separadas y se amplió `m3-image-layout.cjs` para verificar orden, carga, alt, proporción y apilado de las siete figuras de herramientas en siete anchos. No se eliminan comprobaciones existentes.
- La imagen `m1_inspeccion_de_vehiculo_10.png` permanece en 3.3.3: su nota CSS la identifica como referencia de la página 35, por lo que no se reutiliza como sustituto de la figura de relé de la página 20. La figura independiente exacta de p.20 sigue pendiente de localizar.
- Respaldos de pruebas: `m3-battery-sequence.cjs` `f3ae326dfadc5aeb2bd8167706843197232cbf83`; `m3-image-layout.cjs` `c84d7a3eb1902797b1b9cab516213fcbef93ef3f`.

- Accesibilidad del nuevo acordeón de herramientas: botón identificado y panel con `role="region"` y `aria-labelledby`; añadido para navegación asistida sin alterar la presentación.
- Commit de pruebas actualizado: `58358d71f2885a6f9cf4daf5fcbc092f579871ac`.

- La primera ejecución de la nueva aserción de herramientas detectó que el auto-layout aplicaba tamaños distintos a figuras individuales y permitía que el collage de otras herramientas llegara a 790 px. Se añadió `data-image-layout="static"` a las siete figuras para evitar agrupación automática y limitar cada contenedor a 560 px; la prueba ahora valida también contenedor y atributo static.
- Backup previo a esta corrección: M3 `580ba90dec2f62f667ee71e0ad560d62434497a7`; QA `219b0c47cebac8e315b508462dd536577a455270`.

- El workflow de extracción detectó un segundo test obsoleto: `integrar_imagenes_vectoriales_m3.py` aún exigía el WebP combinado del paso 4. Se actualizó para validar el hash del vector fuente `image18.wmf` y las dos salidas JPEG actuales, con formato, alt, figura semántica y referencia única. El recurso combinado ya no es un requisito de publicación.
- Backup del script previo: `e5e3fded26e0a5f9e5ae7f77abb954c852a87149`.

- El extractor validó el vector original y las dos imágenes JPEG separadas. Después falló el integrador heredado porque aún exigía los recursos en M5. Se reemplazó su lógica por una validación de solo lectura: orden, panel, `static`, alt y archivos en M3; ausencia del catálogo en M5; permanencia de los tres apartados de seguridad.
- El paso del workflow se renombró para reflejar su función. Backups: script `719c9db8a59dff0376c11345a0708c7ded04a205`; workflow `865ba4a492dc0b0bfb6144f2284b5096c8c8aa61`.

- El QA de navegación falló porque el test seleccionaba el primer acordeón de M3 suponiendo que era recepción. Con la nueva sección 3.1, el primer acordeón es herramientas. Se actualizó el test para abrir y verificar explícitamente 3.1 y después abrir recepción por su `aria-controls` estable. No se detectó fallo funcional de navegación; era una expectativa de orden obsoleta.
- Backup del test de navegación: `293f19ba0c5414465ef303a78d85a8602004563e`.

- La ejecución del validador heredado falló porque el parser leía `data-image-layout` desde la etiqueta `img`, aunque la norma lo asigna al contenedor `.m3-tool-figure`. El test Chromium confirmó que las siete figuras sí tienen el atributo static. Se corrigió el parser para propagar el estado del contenedor a cada imagen; no se modificó el HTML.
- Backup del validador previo: `92befe8f09679e857fc3ce1139bd1df7b3f006dd`.


## MAN-M1-TOOLS-RELOCATION-002 — corrección de ubicación por estructura web (2026-12-09)

- El responsable confirmó que la numeración romana/ordinal de la fuente no determina la numeración ni la agrupación de los módulos web.
- Se corrige la decisión anterior de ubicar el catálogo en M3 por corresponder a la sección III de la fuente. La coincidencia numérica no era criterio suficiente para definir el módulo web.
- Nueva ubicación autorizada: después del conjunto de presaberes/contenidos introductorios de M1, como apartado 1.4 «Herramientas y equipamiento técnico».
- Se conserva íntegro el contenido trasladado: explicaciones, precauciones, checklist logístico y figuras del catálogo/materiales. No se eliminan ni recrean recursos.
- M3 queda dedicado a recepción y preparación para la instalación: 3.1 recepción y 3.2 consideraciones de preinstalación. M5 conserva sus tres apartados de seguridad.
- El orden visual de las figuras continúa cotejado con las páginas fuente 14–20; la ubicación web responde a la estructura didáctica solicitada, no a la numeración romana de la fuente.
- Respaldos exactos: M1 `2c7d407de1311f8c44a5849c3a411febe73e3d14`; M3 `71e8f84baa96a019f33c4049e13e0df6282a2549`; CSS `ce033d28222146d0d195edd847cb541ab4937190`.
- Commit de implementación: `8fa6edd46c79cdad5aaa9576559e8c1fe41f8e05`.
- Revisión renderizada M1/M3 en 390/1440 px y ejecución del verificador actualizado: pendientes de inspección; no se declara QA visual PASS.
