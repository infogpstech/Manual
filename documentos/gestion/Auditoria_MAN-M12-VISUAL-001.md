# Auditoría visual M12 — MAN-M12-VISUAL-001

## Alcance
Revisión estática y de presentación del módulo `modulos/modulo12.html` (Dashcam JC371), con inventario de imágenes, calidad de textos alternativos y trazabilidad con la fuente HTML disponible.

## Inventario actual
- Archivo: `modulos/modulo12.html`, blob `df3bd37d05e2fbc2201adfd1bc25bade57469718`.
- 28 elementos `img` distribuidos entre descripción del equipo, accesorios, preparación, diagramas, instalación, cámaras adicionales, indicadores LED, aplicación móvil y orden de trabajo.
- El módulo incluye secuencias visuales en los pasos 1, 3, 5 y 7; parejas de fotografías en desmontaje y medición de fusibles.
- No se certifica la correspondencia visual de las 28 figuras contra la fuente OEM porque no se encontró una referencia JC371 en `documentos/fuentes/manual/manual.html`.

## MAN-M12-SOURCE-001 — fuente OEM no localizada
- Se buscaron «JC371», «Dashcam», «AI Dashcam», «Jimi IoT» y «Cámara frontal» en `manual.html`; no hay coincidencias.
- El módulo parece ser una ampliación especializada del manual principal. Las imágenes parecen proceder de una guía de instalación de la JC371, pero no se puede certificar su ubicación, secuencia, dimensiones ni fidelidad sin la guía OEM/archivo de origen correspondiente.
- Se debe identificar y registrar la guía oficial JC371 utilizada para redactar el módulo y extraer las imágenes. No inventar una equivalencia con páginas de otros módulos.
- Estado: ABIERTO para trazabilidad y cotejo visual con la fuente correcta.

## MAN-M12-IMG-001 — textos alternativos genéricos o no descriptivos
Se detectaron 10 imágenes con alt genérico o insuficiente:
- Línea 56: «Ilustración relacionada con 2.1 Accesorios».
- Líneas 66–67: «Ilustración relacionada con 4.2 Preparación de la instalación» (dos imágenes distintas con el mismo alt).
- Línea 72: «4.3 Diagrama».
- Línea 79: «Ilustración relacionada con 4.4 Instalación».
- Línea 82: «Ilustración relacionada con 4.4 Instalación».
- Línea 87: «Ilustración relacionada con 4.4 Instalación».
- Líneas 104 y 107: «Ilustración relacionada con 4.5 Instalación de cámaras adicionales…» (dos imágenes distintas con el mismo alt).
- Línea 147: alt genérico que describe la operación de registrar IMEI, no el contenido gráfico.
Acción propuesta: describir el contenido real de cada imagen y su función en el paso correspondiente, no repetir el título de la sección.

## MAN-M12-IMG-002 — alt duplicados y logo mal descrito
- Líneas 90–92: tres imágenes distintas comparten el mismo alt largo que reproduce casi toda la instrucción del paso 5; cada alt debe describir la escena concreta de tendido/aseguramiento del cable.
- Líneas 97–98: dos imágenes distintas comparten el mismo alt largo del paso 7; describir por separado preparación de superficie, adhesión de base y montaje, según lo que realmente muestre cada figura.
- Línea 149: `dashcam_f13fc07518582860.webp` muestra un logotipo Tracklink, pero el alt contiene el texto de «Consideraciones finales» concatenado. Corregir el alt para describir el logotipo o retirar la imagen si es decorativa y redundante.
- Estado: ABIERTO.

## Observación editorial
- Línea 24: «Este módulo reúne únicamente…» y la referencia a las secciones del manual describen la organización del sitio. Reescribir como alcance operativo directo, sin anunciar la estructura del módulo.
- Línea 84: «la nota de la fuente indica que…» debe convertirse en instrucción directa para Monitoreo, siempre que el alcance de validación exclusiva de ubicación esté respaldado por la documentación OEM.
- La discrepancia del fabricante sobre la ubicación de montaje en líneas 78–80 es una advertencia técnica pertinente; conservarla hasta obtener confirmación formal de la variante JC371, no suprimirla como metatexto.

## QA disponible
- Workflow run `48134449441`: job «Chromium · estructura y figuras M12» success; job global `chromium-responsive` success.
- Job de offset sticky M1–M12 también success.
- El resultado de estructura/figuras no sustituye el cotejo visual contra el manual OEM, ni certifica por sí solo la calidad descriptiva de cada alt.
- Estado general M12: QA técnico parcial aprobado; auditoría visual de fuente abierta hasta localizar la guía OEM.

## Implementación M12 — alt y metatexto — 2026-12-08

- En `modulos/modulo12.html`, la imagen `dashcam_f13fc07518582860.webp` conserva su ubicación y ahora tiene alt «Logotipo de Tracklink.» en lugar del párrafo de consideraciones finales.
- Se corrigió la comilla duplicada del atributo alt.
- Se reformuló el párrafo metatextual sobre «Este manual constituye una guía…» como instrucción directa para configuraciones no contempladas.
- Inventario: 28 imágenes antes/después.
- Commit final: `3dc231551c52e43ebcf60f9a709eaa3aba0d4fb2`.



## Implementación M12 — alts descriptivos y discrepancia JC450/JC371 — 2026-12-08

- Se inspeccionaron 18 recursos gráficos y se actualizaron sus atributos `alt` para describir el contenido visual real; se retiraron fórmulas genéricas, títulos de apartado y párrafos de instrucciones usados como alt.
- Se individualizaron descripciones repetidas de las fotografías de los pasos 5 y 7. Se mantuvo la descripción breve del logotipo.
- El diagrama del apartado 4.3 muestra la leyenda «Referencia de iconos para JC450», aunque el módulo es JC371. Se actualizó el alt para declarar la referencia visible y se añadió una advertencia roja: no aplicar sus conexiones a JC371 sin confirmación OEM. El diagrama no se sustituyó ni eliminó.
- La figura `dashcam_9c5d15ec16c5277e.webp` muestra un conjunto de brazo/escobilla de limpiaparabrisas y goma de recambio, no un montaje de cámara. El cotejo OEM confirma que corresponde a la imagen 20 y que su ubicación junto al paso de selección de ubicación es correcta.
- La imagen original de orden de trabajo contiene campos personales/vehiculares rellenados. La vista web se anonimiza mediante un SVG superpuesto; el recurso original permanece intacto y los valores no se reproducen en el alt.
- Inventario tras la anonimización: 28 etiquetas `img` con 28 alt y un SVG accesible con `aria-label` que referencia la imagen de orden de trabajo; 29 recursos visuales, cero alt duplicados no vacíos y cero patrones genéricos revisados.
- Commit: `8b9a0288e5332da11c6daa9f2929ba06dbf64a62`.
- En la auditoría inicial no se localizó la guía OEM JC371; posteriormente se recuperó mediante el paquete de trazabilidad y se cotejó. La trazabilidad principal y la privacidad del formulario quedan cerradas; render final pendiente.



## Cotejo con guía OEM JC371 — 2026-12-08

- Se localizaron y revisaron `Dashcam_JC371_Manual_v2.pdf.txt`, `Dashcam_JC371_Manual_v2.docx.txt` y los medios extraídos de la guía.
- Se cotejaron accesorios, alimentación, advertencia para vehículos de gasolina, preparación, OBD2, ubicación, diagrama, cámaras opcionales, accesorios SOS/relé no instalables, pruebas, funciones y registro de SIM/IMEI. El apartado 6.1 ya contiene los tres escenarios de SIM/IMEI y el prefijo «Dash».
- La figura de limpiaparabrisas `dashcam_9c5d15ec16c5277e.webp` corresponde a la imagen 20 del OEM; su ubicación junto a la indicación para parabrisas de vehículos grandes es correcta. MAN-M12-VISUAL-002 queda cerrado.
- El diagrama 4.3 corresponde a la imagen 8 del OEM y la propia guía JC371 lo rotula «Referencia de iconos para JC450». Se actualizó la advertencia para explicar que la figura forma parte de la guía JC371, pero se debe confirmar la correspondencia del arnés/variante y no conectar únicamente por color.
- La guía OEM presenta dos indicaciones distintas sobre la posición de la unidad (zona inferior central y zona superior detrás del retrovisor). La web conserva la advertencia y no escoge una posición por suposición.
- La imagen de orden de trabajo procede de la fuente; sus valores personales/vehiculares se ocultan en la presentación web mediante SVG.
- Resultado: trazabilidad OEM completada; mitigación visual de privacidad aplicada, pero el original sigue accesible en assets; revisión final de render pendiente.


## MAN-M12-PRIVACY-001 — anonimización de orden de trabajo (2026-12-08)

- Recurso original: `assets/images/dashcam_82ecc4246868fd65.webp`; se conserva sin modificación.
- Como no se pudo confirmar que los valores fueran ficticios, la vista web ahora usa un SVG superpuesto que oculta identidad, teléfonos, dirección, ciudad, datos del vehículo, seriales, orden y números SIM/IMEI. En los campos destacados se muestran valores Dash genéricos.
- Se mantienen visibles las etiquetas, el formato, los recuadros rojos y el llamado que indica dónde registrar los identificadores.
- La figura SVG tiene título y `aria-label`; el alt ya no reproduce ni describe valores sensibles.
- También se retiró el párrafo duplicado de «Consideraciones finales» del panel de registro y se trasladó el logotipo Tracklink al acordeón final.
- Commits: HTML `de3077661876f0669c2fef7c8e2c2376a5bc22d4` y ajuste de máscaras `92ff112ceea10c1243088cf091c48d1282003ca4`; CSS `10eaa60f4a96f77a4fe44345513c0315e21e283d`.
- Estado: PARCIAL. La vista web está enmascarada, pero el recurso original permanece accesible en assets; para cerrar el riesgo residual se requiere reemplazar/retirar esa copia pública mediante una vía binaria segura o confirmar que los datos son ficticios.


## Implementación privacidad y limpieza final — 2026-12-08

- La orden de trabajo se muestra mediante SVG con máscaras blancas sobre valores personales, vehiculares y de identificación. Los dos campos Dash conservan sus recuadros y muestran identificadores genéricos.
- El archivo WebP original no se alteró ni eliminó; el SVG lo referencia directamente.
- Se eliminó el bloque de «Consideraciones finales» duplicado dentro del panel de SIM/IMEI. El logotipo Tracklink se movió al acordeón final, donde corresponde por secuencia.
- Inventario actualizado: 28 elementos `img` con 28 alt y un SVG accesible con `aria-label`; 29 recursos visuales en total.
- Resultado: mitigación web aplicada; MAN-M12-PRIVACY-001 sigue parcial por exposición del recurso original; QA de render pendiente.


## MAN-M12-VISUAL-003 — cotejo visual completo con guía OEM (2026-12-08)

- Fuentes: `Dashcam_JC371_Manual_v2.docx`, `Dashcam_JC371_Manual_v2.pdf`; medios extraídos y verificados en artifact `device-docx-media` ID 16213391642 y `device-pdf-unique-media` ID 16214976077. Índices de contexto y SHA en artifact `fuentes-texto-trazabilidad` ID 16214746499.
- Se generó hoja de contacto y cotejo de los medios de Word/PDF con los 27 recursos WebP actuales. Los recursos web coinciden con los medios OEM por SHA-256/prefijo de contenido:
  - Word `image2` a `image25`: 24 recursos visuales presentes en el HTML en el orden correspondiente (vistas del equipo, diagramas, accesorios, alimentación, preparación, fusibles, tendido, montaje y cámaras adicionales).
  - Word `image27`: muestra de video de la aplicación; presente como `dashcam_3e069ce2677dd5c8.webp`.
  - Word `image30`: diagrama de indicadores LED; presente como `dashcam_fae3a425bd805255.webp`.
  - Word `image31`: orden de trabajo original; se presenta mediante SVG accesible con máscaras, conservando formato, etiquetas, campos y ubicación de registro.
  - Word `image32`: logotipo Tracklink presente al final del módulo.
- Medios que no se muestran como figuras del contenido: `image1` es un icono de PDF; `image26` es un marcador de 742 bytes sin contenido didáctico identificable; `image33` es un duplicado del logotipo sin referencia de párrafo en el índice. No se retiran ni alteran los originales de fuente. Los pequeños objetos del PDF p.12 asociados a los estados LED se representan en la tabla HTML mediante patrones CSS accesibles; no se identifican como imágenes didácticas omitidas.
- Orden visual cotejado: dispositivo y vistas identificativas → tabla de identificación/LED → accesorios → diagrama JC450 con advertencia → alimentación/OBD → ubicación y pasos 1–7 → cámaras adicionales y camiones → indicadores y video → registro SIM/IMEI/orden de trabajo → consideraciones finales. No se identificó inversión de secuencia ni figura principal omitida.
- Capturas manuales inspeccionadas: desktop 1366 px (secciones de accesorios, diagrama, instalación, cámaras, pruebas y orden de trabajo) y móvil 390 px (mismas secuencias apiladas). El flujo conserva las parejas de imágenes: una columna en 390 px y dos columnas en 768/1366 px. La tabla LED se desplaza dentro de su contenedor en móvil.
- QA automatizado: run 48159504574, job «Chromium · estructura y figuras M12» SUCCESS; artifact `qa-m12-structure-474` ID 16214002891. PASS en 390/768/1366 px: 28 imágenes, cero rotas, cero alt ausentes, cero overflow, cero errores JS/consola; orden de secciones/figuras correcto; 2 parejas con columnas 1/2/2; tabla LED con scroll en móvil.
- Resultado: MAN-M12-VISUAL-001 CERRADO para correspondencia, cobertura y orden visual de figuras.
- Pendiente separado: MAN-M12-PRIVACY-001 continúa PARCIAL. El formulario original `dashcam_82ecc4246868fd65.webp` sigue presente en el repositorio y accesible por URL directa aunque la presentación web usa SVG con máscaras. No declarar eliminado el riesgo de exposición ni modificar el original sin una estrategia de privacidad aprobada.


## MAN-QA-EXPECTATIONS-003 — M12 tras añadir el glosario final (2026-12-08)

- Commit productivo `1c2b5c803a5ce01f260e4c75f6bac60733f55faf`: glosario trasladado desde M1 al final de M12, después de Consideraciones finales; se conservan 31 términos y se añaden cinco.
- Run dedicado `48164736932`, artifact `qa-visual-render-m12-dashcam-16` ID `16219257121`: capturas 360/390/768/1366 px generadas; cuatro fallos, todos `acordeones esperados 19, encontrados 20`. La única diferencia es el nuevo acordeón de glosario.
- El job general «Chromium · estructura y figuras M12» en run `48164736819` terminó SUCCESS. La inspección de captura móvil confirma glosario después de Consideraciones finales; tabla visible y sin overflow.
- Clasificación: expectativa de conteo obsoleta, no defecto visual. M12 mantiene pendiente MAN-M12-PRIVACY-001 por acceso público al recurso original de orden de trabajo.
