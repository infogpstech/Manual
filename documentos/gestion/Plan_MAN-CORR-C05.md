# Plan de implementación — MAN-CORR-C05

- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Fecha:** 2026-12-07.
- **Checkpoint:** MAN-CP-MAN-CORR-C05-INICIO-136.

## Objetivo
Restituir la secuencia fuente del botón de pánico e incorporar las figuras originales faltantes de antena, micrófono, parlante, buzzer y sensores, sin recrear recursos ni modificar instrucciones técnicas.

## Fase inmediata — completada
1. Respaldo exacto de modulos/modulo2.html: SHA 47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde.
2. Orden de figuras corregido a _2, _1, _3, _4.
3. Recursos y alt verificados; diff acotado al bloque de imágenes del botón.

## Fase inmediata — registro ejecutado
1. Crear respaldo exacto de modulos/modulo2.html.
2. Reordenar los cuatro contenedores de botón de pánico a: m2_boton_de_panico_2.png (redondo), _1.png (rectangular), _3.png (empalme), _4.png (instalado).
3. Verificar que cada alt y recurso sigan asociados al sujeto correcto.
4. Comparar el diff para confirmar que no cambió texto, pinout, colores ni otras secciones.

## Fase de extracción pendiente
1. Obtener los DOCX originales Parte I y Parte VI o los objetos de imagen originales del PDF.
2. Extraer cada imagen sin recomponer, redibujar ni alterar su contenido; conservar una copia fuente y calcular hash.
3. Comparar visualmente cada extracción con la página fuente y registrar dimensiones, proporción y ubicación.
4. Incorporar recursos individuales en assets/images con nombres descriptivos y referencias en el bloque 2.3 correspondiente.
5. Añadir alt text descriptivo y pies solo cuando aporten identificación técnica.
6. Previsualizar 390/768/1366 px y confirmar que no se recorten ni deformen.
7. Mantener cualquier diferencia de contenido/pinout bajo sus tareas QA correspondientes; no mezclar cambios.

## Criterios de aceptación
- Secuencia del botón de pánico igual a la fuente.
- Figuras individuales de antena, micrófono, parlante, buzzer, temperatura y nivel restituidas desde la fuente original.
- Cada figura queda junto al texto que la explica, con proporción intacta.
- Sin cambios a instrucciones técnicas, pinouts o documentos fuente.
- Respaldo, Code Review, responsive y trazabilidad de hashes registrados.

## Limitación actual
El repositorio expone PNG de páginas completas, no los objetos gráficos individuales. No se improvisará un recorte ni se publicará una página completa como sustituto de las figuras. C05 permanece abierta hasta resolver la extracción fiel.


## Extracción original — selección verificada
- Artefacto docx-media-verified y contexto docx_image_context.tsv inspeccionados.
- Seleccionados 14 medios originales únicos de Parte I/VI/VII, con hash SHA-256 y párrafo fuente.
- Duplicado image24 de Parte VI se resuelve reutilizando image8 de Parte I; image6 de Parte VII queda fuera hasta verificar si es único.
- Script integrador valida hash de los DOCX y de cada imagen, incorpora assets/HTML/CSS y actualiza el manifiesto/checkpoint.
- Siguiente: ejecutar el workflow con marcador dedicado; después revisar render real en 390/768/1366.


## Resultado de extracción e integración
- Método: extracción directa de miembros OOXML desde DOCX, con SHA-256 y hash Git de cada fuente.
- Medios: 14 imágenes originales incorporadas; manifest con origen, párrafo, dimensiones, bytes y hash.
- HTML: imágenes distribuidas junto a sus apartados 2.3.2–2.3.6; textos y pinouts no alterados.
- CSS: galerías grid responsive; una columna en móvil, imágenes completas y proporción preservada.
- Pendiente: QA visual integrado y verificación de sticky; no cerrar C05 hasta completar ese control.


## Estado de implementación
- Integración automática completada en commit 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- Workflow de extracción finalizó SUCCESS.
- 14 medios originales y 6 galerías integradas con manifiesto de hashes/dimensiones.
- **Pendiente para aceptación:** QA visual del sitio integrado en 390/768/1366 px; revisar orden, tamaño, captions, overflow, sticky y accesibilidad. C05 permanece abierta.


## QA visual 315 — resultado y corrección del test
- M2: ocho viewports (320–1440 px), sin overflow, imágenes rotas ni alt ausentes.
- La prueba falló por una expectativa desactualizada de iconos 34×34; los triángulos fuente son 34×37 y los tres avisos M2 escalan de acuerdo con clamp(34px,8vw,80px), preservando su proporción.
- Se ajustó scripts/qa/visual-manual.cjs para validar el ancho responsive y la proporción fuente 34:37.
- Incidencias de M4/M7/M11 quedan fuera del alcance C05 y se registran para sus tareas correspondientes.
- Siguiente: repetir QA visual con la aserción corregida.
