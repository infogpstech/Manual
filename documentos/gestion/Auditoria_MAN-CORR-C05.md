# Auditoría focalizada — MAN-CORR-C05: botón de pánico y periféricos M2

- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint:** MAN-CP-MAN-CORR-C05-INICIO-136.
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.

## 1. Botón de pánico 2.3.1

| Orden fuente | Sujeto | Recurso web | Orden DOM actual | Acción |
|---|---|---|---|---|
| 1 | Pulsador redondo con cable | m2_boton_de_panico_2.png | 3 | Mover al primer lugar |
| 2 | Pulsador rectangular rojo | m2_boton_de_panico_1.png | 1 | Mover al segundo lugar |
| 3 | Empalme/cableado | m2_boton_de_panico_3.png | 2 | Mantener después de los pulsadores |
| 4 | Pulsador instalado discretamente | m2_boton_de_panico_4.png | 4 | Mantener al final |

La fuente corresponde a manual055.png y manual056.png (sección 5.5); QA-VIS-057/061 ya documentan el orden y las diferencias de contenido. Los cuatro recursos existen en assets/images. Se autoriza solo el reordenamiento DOM; no cambiar las imágenes, el texto ni el cableado.

## 2. Antena externa 2.3.2

- Fuente: manual084.png, página impresa 9. Se ven el conector de antena tipo F en la unidad GPS y el conjunto/cable de antena.
- Web: modulos/modulo2.html 2.3.2 conserva texto sobre compatibilidad, conector, ubicación y cable, pero no incluye figuras.
- Recurso individual equivalente: no localizado en assets/images. No se sustituye por un icono ni se recrea.

## 3. Micrófono 2.3.3

- Fuente: manual084.png–manual086.png, páginas impresas 9–11.
- Figuras: micrófono/cable; detalle de conductores rojo/dorado, asignación MICP/AGND y arnés; dos fotografías de ubicación en el vehículo.
- Web: el bloque conserva texto y ubicaciones, pero no imágenes.
- Recurso individual equivalente: no localizado. Las asignaciones de conductores/pines y los métodos de unión están documentados en QA-VIS-060; no se alteran en C05.

## 4. Parlante 2.3.4

- Fuente: manual087.png–manual089.png, páginas impresas 12–14.
- Figuras: accesorio parlante, diagrama/cableado y esquema de ubicación detrás del tablero.
- Web: texto y referencias de conductores/pines están presentes; faltan las figuras.
- Recurso individual equivalente: no localizado. Mantener las asignaciones específicas GV300W/GV310LAU y las restricciones actuales.

## 5. Buzzer y sensores 2.3.5–2.3.6

- Fuente: manual089.png–manual090.png, páginas impresas 14–15.
- Figuras: buzzer; conjunto de sensor de temperatura; sensor de nivel de combustible.
- Web: texto de los tres periféricos presente; faltan las figuras.
- Recurso individual equivalente: no localizado. No inventar pinouts, compatibilidades ni procedimientos.

## 6. Inventario de fuentes y límite de extracción

El árbol documentos/fuentes/manual/ contiene manual.html y páginas PNG completas manual001.png–manual115.png. assets/images/ contiene recursos individuales para botón de pánico y otros elementos M2, pero no se encontraron recursos individuales equivalentes para antena, micrófono, parlante, buzzer y sensores. El HTML convertido posiciona el PNG de página como fondo de cada página; no se encontraron archivos separados incrustados con nombres de figura en el árbol de recursos.

Para incorporar las figuras pendientes se requiere extracción verificable desde los DOCX originales (Partes I/VI) o desde los objetos PDF, no una reconstrucción generativa ni el uso de la página completa como si fuera una figura. Los documentos fuente no deben modificarse.

## Resultado
- Orden del botón de pánico: defecto confirmado y corregible con recursos existentes.
- Figuras periféricas: omisiones confirmadas; la extracción de recursos individuales está bloqueada hasta disponer de un método fiel y verificable.
- No se certifica diseño responsive de las nuevas figuras porque aún no existen en la web.
- No se modifica contenido técnico, pinouts ni fuentes durante esta auditoría.


## Resultado de implementación parcial — 2026-12-07

- Respaldo exacto de modulos/modulo2.html: SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- Orden DOM corregido a m2_boton_de_panico_2.png (redondo), _1.png (rectangular), _3.png (empalme), _4.png (instalado).
- Verificación estática: las cuatro imágenes y sus textos alternativos siguen asociados; no se modificaron textos, pinouts, colores, CSS, JS ni otras secciones.
- Las figuras originales individuales de 2.3.2–2.3.6 siguen pendientes por extracción fiel. C05 permanece abierta.


## Mapeo de extracción — artefacto DOCX verificado

Se descargó y revisó el artefacto docx-media-verified del workflow 47840500125 y su índice contextual. Se inspeccionaron hojas de contacto de Parte I, VI y VII. Se identificaron 14 medios originales únicos:
- Parte I: image8.png, conector GV300 de 16 posiciones (párrafo 281).
- Parte VI: image20.jpeg, image21.png, image22.png, image23.png, image25.png (antena, conector, micrófono, conductores y tabla MICP/AGND).
- Parte VII: image1.png, image2.png, image4.jpg, image5.png, image7.png, image8.png, image9.jpeg, image10.jpeg (ubicaciones de micrófono, parlante, cableado, ubicación, buzzer y sensores).
- Parte VI image24 se registra como duplicado exacto de Parte I image8; se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y no se añade sin demostrar que aporta una figura distinta.

El script scripts/integrar_perifericos_m2.py valida hashes Git de las fuentes y SHA-256 individual de cada medio, conserva bytes originales, genera manifiesto con dimensiones y coloca figuras junto a las secciones 2.3.2–2.3.6. No se modifica texto técnico ni documentos fuente.


## Resultado de extracción e integración — 2026-12-08
- Se localizaron medios originales en DOCX Parte I (párrafo 281), Parte VI (párrafos 254–289) y Parte VII (párrafos 12–126).
- Se incorporaron 14 archivos originales con validación de blob de fuente, SHA-256, formato y dimensiones; el manifiesto individual está en Manifest_medios_MAN-CORR-C05.tsv.
- El duplicado del conector de 16 pines entre Parte I y Parte VI se conserva una sola vez.
- La web ahora presenta figuras en los apartados 2.3.2–2.3.6. No se cambiaron instrucciones, colores, pines ni compatibilidades.
- Galerías responsive CSS: dos columnas adaptables en escritorio/tablet ancho y una columna en móvil; object-fit:contain y límites de altura, sin alterar archivos fuente.
- Pendiente: revisar render real en 390/768/1366 px y confirmar que no haya solapamiento con el sticky (MAN-CORR-A02).


## Resultado de integración automatizada — 2026-12-08

- Workflow 47971849430: SUCCESS.
- Commit: 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- Se añadieron 14 medios originales, 6 galerías y 14 referencias HTML; cada recurso aparece una vez y su hash/dimensiones constan en Manifest_medios_MAN-CORR-C05.tsv.
- Se conservó una sola copia del conector de 16 pines duplicado entre Partes I y VI.
- El orden de micrófono sigue la fuente: accesorio, conductores, conector de 16 pines, tabla MICP/AGND y dos ubicaciones.
- Se corrigió el orden del botón de pánico en la fase previa.
- C05 no se cierra todavía: falta validar render integrado a 390/768/1366 px, altura/alineación de figuras, ausencia de overflow y relación con el control sticky.


## QA visual 315 — análisis por módulo
- Producción M2 comprobada a 320/360/390/430/768/850/1024/1440 px: HTTP 200, ancho de documento igual al viewport, sin overflow horizontal, cero imágenes rotas y cero alt ausentes.
- Las 8 incidencias M2 reportadas se originan en una aserción antigua que exigía 34×34 px. Los triángulos originales tienen proporción 34:37; el modifier aplica clamp(34px,8vw,80px) al ancho y conserva altura automática.
- Se corrigió la aserción de QA para validar el ancho esperado según viewport y la proporción 34:37. Se repetirá el workflow.
- Las incidencias restantes corresponden a M4 (altura editorial fija), M7 (secuencias/medidas y 6 iframes frente a expectativas antiguas) y M11 (figuras ST-907 faltantes); no son regresiones de C05 y deben atenderse en tareas propias.
