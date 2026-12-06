# Auditoría — MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001

Fecha: 2026-12-05  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (NO MODIFICAR).

## Fuente
- `documentos/fuentes/Manual Borrador_parte II.docx`, §V.5 «Procedimiento de Encendido», párrafo 239 y párrafos 241–245.
- Figuras: image18.wmf, image19.png, image20.jpeg, image21.emf, image22.jpeg (párrafo 239); image23.png e image24.jpeg (párrafo 245).
- Tamaños/SHA-256: image18 1,521,196 / `eb367414c3b65a8a695abbd4725ce5fe6cd461d87530aee4369fcece2e44ff52`; image19 334,473 / `721a736a085ed612cb4cc0f8a1b65ed3807c7598326fbed967e8e8779dbf99d0`; image20 40,195 / `a6eab392e1c7ad09a28f1f54addd7d825e7cd81d0a6a2f80de882e5960c69c1e`; image21 528,896 / `5ec2c1aecd8210204db816b8fddec8d3cfe8ff2ad7ee92dccfbedaf56aa92540`; image22 78,435 / `b1d2e34748d3e06abaa2aa37051ef8b0b34245e18ae393b10b8215d85545d1e6`; image23 83,003 / `993a1ce9d5caab6178ff56bf0f3caaff59d84d03cb1517430ef303918c4d5239`; image24 36,387 / `1ed9c92b1e658ca9714c45219f9a279886e4572554e30f964a62751ebe469150`.
- Dos recursos son vectoriales (WMF/EMF) y requieren conversión controlada para inspección; no sustituir los originales.

## Destino
- `modulos/modulo3.html`, §3.1.6, procedimiento de encendido.
- M3 contempla llave mecánica START y observación de testigos; Smart Key conforme al fabricante (sin número fijo de pulsaciones); freno/embrague cuando corresponda; registro de testigos persistentes tras el arranque.

## Riesgos y alcance
- Revisar secuencia, exactitud de los pasos y correspondencia de las siete figuras con recursos M3.
- No universalizar la secuencia Smart Key ni exigir embrague en vehículos que no lo tengan.
- Revisar marcas de agua, atribución y procedencia de imágenes externas antes de publicarlas.
- No cambiar producción hasta el cotejo de fuente y destino.


## Revisión estática del destino M3 y cambio de método (2026-12-05)

### Respaldo y alcance auditado
- Respaldo exacto del HTML, sin modificación: `modulos/modulo3.html`, blob `5973ec12135cc5ed603680f1ee6393ad7cf44d41`.
- Se inspeccionó el bloque §3.1.6, líneas 220–280 del archivo vigente. No se modificó producción.
- Inventario original V.5: image18.wmf (1,521,196 B; SHA `eb367414c3b65a8a695abbd4725ce5fe6cd461d87530aee4369fcece2e44ff52`); image19.png (334,473 B; `721a736a085ed612cb4cc0f8a1b65ed3807c7598326fbed967e8e8779dbf99d0`); image20.jpeg (40,195 B; `a6eab392e1c7ad09a28f1f54addd7d825e7cd81d0a6a2f80de882e5960c69c1e`); image21.emf (528,896 B; `5ec2c1aecd8210204db816b8fddec8d3cfe8ff2ad7ee92dccfbedaf56aa92540`); image22.jpeg (78,435 B; `b1d2e34748d3e06abaa2aa37051ef8b0b34245e18ae393b10b8215d85545d1e6`); image23.png (83,003 B; `993a1ce9d5caab6178ff56bf0f3caaff59d84d03cb1517430ef303918c4d5239`); image24.jpeg (36,387 B; `1ed9c92b1e658ca9714c45219f9a279886e4572554e30f964a62751ebe469150`).

### Hallazgos del HTML vigente
1. La preparación contempla freno de estacionamiento y posición P/neutral, con imágenes diferenciadas para selector automático y cambio manual.
2. La secuencia mecánica indica girar a START y observar testigos; referencia `m3_giro_llave_y_testigos.webp` y `m1_inspeccion_de_vehiculo_7.png`.
3. Smart Key queda condicionado al procedimiento del fabricante; no fija pulsaciones universales. El freno y embrague se exigen solo cuando corresponda.
4. El último paso registra testigos que permanezcan encendidos después del arranque.
5. No se detecta una omisión textual evidente en estos pasos respecto del alcance descrito por la auditoría previa. Esto no prueba equivalencia gráfica de image18–image24.

### Referencia secundaria y discrepancia pendiente
- Se inspeccionó la diapositiva 8 de `Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx` (archivo de biblioteca, 8,811,538 bytes). Es una presentación derivada y NO sustituye el DOCX normativo.
- La diapositiva agrupa cuatro pasos visuales y muestra una secuencia Smart Key concreta (dos pulsaciones para ignición y una acción de arranque), mientras M3 evita fijar un número de pulsaciones y remite al fabricante.
- No se cambia M3 por esta diferencia: debe resolverse contra el DOCX original V.5 y las figuras image18–image24. No trasladar instrucciones de la presentación derivada como si fueran texto fuente.

### Limitación y decisión
- Los intentos de workflow `47571712792` y `47571842258` fallaron antes de crear jobs; no produjeron artefactos. Conforme a `Normas_repositorio.md`, no se dependerá de GitHub Actions para continuar.
- La extracción visual primaria de los siete medios sigue pendiente de acceso local al DOCX binario. El inventario de tamaños/SHA ya está disponible para validar cualquier extracción alternativa.
- Estado: auditoría estática del HTML completada; cotejo visual primario abierto. Sin cambios productivos. Mantener los recursos y el procedimiento actual hasta resolver la discrepancia con la fuente primaria.


## Inspección visual secundaria de recursos M3 (2026-12-05)
- Se recuperaron y visualizaron los recursos vigentes: `m3_freno_estacionamiento.webp` (blob `25942d9c278fc1d6db5a9b8a50e11bd5053104c3`), `m3_selector_cambios.webp` (`50094a0763b5d0014c895df726fea3790fa2342f`), `m3_cambio_manual_velocidades.webp` (`66da4b84af7968820a68794ead1dff47f32a3875`), `m3_giro_llave_y_testigos.webp` (`9f894faf0736f8d1a72ff75387963039638d8d37`), `m1_inspeccion_de_vehiculo_7.png` (`ccce3eca59d64454f8d56e56fe1197a4bcfb4128`), `m3_pedal_freno_arranque.webp` (`ff3a27ccab5175048244ebfc2736a61d0994874c`) y `m3_boton_start_stop.webp` (`9a7942ed9e815800cf10a96d5ef29097da29ac4c`).
- Las imágenes cubren visualmente los pasos que M3 describe: freno de estacionamiento, selector P, palanca manual, llave/indicadores, posiciones LOCK/ACC/IGN/START, pedal y botón Start/Stop.
- Comparación con la diapositiva 8 de la presentación derivada: los recursos M3 corresponden a las mismas familias de acciones/ilustraciones. No se detecta una omisión visual obvia en esta referencia secundaria.
- La presentación derivada presenta una secuencia Smart Key concreta; M3 conserva la instrucción dependiente del fabricante. No modificar el texto por esta referencia.
- Límite: esta comparación no incluye los siete originales DOCX image18–image24; no demuestra fidelidad, procedencia, marcas de agua ni equivalencia exacta.
- Estado: inspección visual secundaria de assets M3 completada; cotejo primario de figuras DOCX pendiente. Sin cambios productivos.


## Cotejo visual primario DOCX — 2026-12-05
- Se extrajeron image18.wmf, image19.png, image20.jpeg, image21.emf, image22.jpeg, image23.png e image24.jpeg desde el artifact de medios `15933803623`.
- Los siete archivos coinciden en tamaño y SHA-256 con el inventario de esta auditoría. WMF/EMF se convirtieron únicamente en copias PDF/PNG para inspección; los originales no se alteraron.
- Correspondencia visual con recursos vigentes M3: image18 → `m3_giro_llave_y_testigos.webp` (llave y tablero); image19 → `m3_freno_estacionamiento.webp`; image20 → `m3_pedal_freno_arranque.webp`; image21 → `m3_cambio_manual_velocidades.webp`; image22 → `m3_selector_cambios.webp`; image23 → `m1_inspeccion_de_vehiculo_7.png` (posiciones LOCK/ACC/IGN/START); image24 → `m3_boton_start_stop.webp`.
- La inspección visual no detecta omisiones ni diferencias relevantes en la representación de cada paso; no se observaron marcas de agua en los siete recursos inspeccionados. La comparación es visual, no identidad binaria entre formatos fuente y WebP.
- M3 §3.1.6 conserva el contenido y las referencias adecuadas. No se justifica duplicar ni reemplazar imágenes; no se modifica HTML/CSS/assets.
- La discrepancia con la presentación derivada queda resuelta en cuanto a alcance: no se adopta una secuencia fija de pulsaciones Smart Key; prevalece el criterio de M3 de seguir las instrucciones OEM del vehículo.
- **Estado:** cotejo visual primario de image18–image24 COMPLETADO; sin cambio productivo. Beta responsive/práctica real pendiente.
