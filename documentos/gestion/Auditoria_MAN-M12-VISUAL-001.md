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
- La figura `dashcam_9c5d15ec16c5277e.webp` muestra un conjunto de brazo/escobilla de limpiaparabrisas y goma de recambio, no un montaje de cámara. Se actualizó el alt; su ubicación junto al paso de selección de cámara queda pendiente de validación OEM.
- La imagen de la orden de trabajo `dashcam_82ecc4246868fd65.webp` contiene campos personales/vehiculares rellenados. Se abrió revisión de privacidad para confirmar que los datos sean ficticios o reemplazar el recurso por una copia anonimizada; no se reprodujeron los datos en el alt.
- Inventario tras el cambio: 29 etiquetas img (28 recursos originales y el icono de advertencia), 29 atributos alt, cero duplicados no vacíos y cero patrones genéricos revisados.
- Commit: `8b9a0288e5332da11c6daa9f2929ba06dbf64a62`.
- En la auditoría inicial no se localizó la guía OEM JC371; posteriormente se recuperó mediante el paquete de trazabilidad y se cotejó. La trazabilidad principal queda cerrada; privacidad del formulario y render final permanecen pendientes.



## Cotejo con guía OEM JC371 — 2026-12-08

- Se localizaron y revisaron `Dashcam_JC371_Manual_v2.pdf.txt`, `Dashcam_JC371_Manual_v2.docx.txt` y los medios extraídos de la guía.
- Se cotejaron accesorios, alimentación, advertencia para vehículos de gasolina, preparación, OBD2, ubicación, diagrama, cámaras opcionales, accesorios SOS/relé no instalables, pruebas, funciones y registro de SIM/IMEI. El apartado 6.1 ya contiene los tres escenarios de SIM/IMEI y el prefijo «Dash».
- La figura de limpiaparabrisas `dashcam_9c5d15ec16c5277e.webp` corresponde a la imagen 20 del OEM; su ubicación junto a la indicación para parabrisas de vehículos grandes es correcta. MAN-M12-VISUAL-002 queda cerrado.
- El diagrama 4.3 corresponde a la imagen 8 del OEM y la propia guía JC371 lo rotula «Referencia de iconos para JC450». Se actualizó la advertencia para explicar que la figura forma parte de la guía JC371, pero se debe confirmar la correspondencia del arnés/variante y no conectar únicamente por color.
- La guía OEM presenta dos indicaciones distintas sobre la posición de la unidad (zona inferior central y zona superior detrás del retrovisor). La web conserva la advertencia y no escoge una posición por suposición.
- La imagen de orden de trabajo procede de la fuente, pero contiene campos rellenados; sigue abierta la revisión para confirmar datos de prueba o anonimizar.
- Resultado: trazabilidad OEM principal completada; quedan abiertos únicamente privacidad del formulario y revisión final de render.


## MAN-M12-PRIVACY-001 — inspección visual de orden de trabajo (2026-12-08)

- Recurso: assets/images/dashcam_82ecc4246868fd65.webp, utilizado en la figura de orden de trabajo de modulos/modulo12.html.
- Inspección visual directa: la imagen contiene campos rellenados de identificación personal y contacto, dirección, además de identificadores del vehículo y del dispositivo. No se reproducen los valores en este registro.
- No existe evidencia suficiente en el repositorio para determinar si los datos son ficticios o corresponden a una persona/vehículo real.
- Riesgo: exposición de datos personales y de identificación vehicular en un recurso publicado.
- Recomendación: confirmar documentalmente que todos los datos son ficticios o sustituir la imagen web por una copia anonimizada que conserve el formato y las indicaciones visuales. No modificar el documento OEM fuente ni alterar el recurso original sin respaldo.
- Estado: ABIERTO — requiere confirmación o versión anonimizada antes de cerrar la revisión de privacidad. No se modificó la imagen en esta actividad.
