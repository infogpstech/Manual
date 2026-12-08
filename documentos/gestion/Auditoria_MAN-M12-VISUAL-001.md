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
