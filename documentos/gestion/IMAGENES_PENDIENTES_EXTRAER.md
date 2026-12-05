# Imágenes pendientes de revisión y extracción manual

**Proyecto:** Manual  
**Rama de trabajo:** `redesign/manual-ux-2026-11-30`  
**Última revisión de fuentes:** 2026-12-02  
**Workflow de extracción deduplicada:** [GitHub Actions #29 — SUCCESS](https://github.com/infogpstech/Manual/actions/runs/46878861942) · [artefacto fuentes-extraidas](https://github.com/infogpstech/Manual/actions/runs/46878861942/artifacts/15602995648)

## Resultado de la extracción automática

La última ejecución procesó el PDF de 115 páginas y las siete fuentes DOCX:

- La extracción inicial encontró 302 apariciones de imágenes incrustadas en el PDF, 24 páginas completas como alternativa y 223 medios DOCX auditados.
- La segunda ejecución deduplicada conservó **251 archivos de imagen únicos procedentes del PDF**, registró **51 apariciones repetidas** (45 reutilizaciones internas del PDF y 6 coincidencias con Word) y mantuvo las 24 páginas completas de contexto.
- Se detectaron **27 medios DOCX duplicados** en el inventario completo: 26 imágenes raster y un medio WDP repetido. El extractor local consolida estos duplicados; el pipeline conserva los archivos Word originales para no romper las referencias `imageN` utilizadas por los integradores y marca sus apariciones repetidas.
- La comparación visual normaliza las imágenes a píxeles RGBA; por eso detecta duplicados aunque PDF y Word almacenen el mismo gráfico con codificaciones PNG/JPEG distintas.
- La ejecución deduplicada [#29](https://github.com/infogpstech/Manual/actions/runs/46878861942) terminó **SUCCESS**, con 549 filas de inventario y 0 errores.
- Comprobación del artefacto: 251 archivos PDF físicamente guardados; 51 apariciones PDF apuntan a una copia ya existente (45 repeticiones internas y 6 coincidencias con Word); ninguna imagen del directorio PDF coincide visualmente con los medios DOCX. Las filas de inventario duplicadas mantienen la ruta y el SHA-256 del medio canónico.
- Los originales WMF/EMF y otros formatos especiales se conservan sin conversión destructiva. La prueba local automatizada se ejecutó con las fuentes reales: **549 referencias, 447 archivos únicos y 78 referencias duplicadas reutilizadas**.

**No hay fallos de extracción que requieran una subida manual obligatoria.** La lista siguiente identifica recursos cuya inspección visual o confirmación sigue pendiente. Los recursos ya recuperados no deben extraerse ni subirse de nuevo; las copias repetidas se referencian mediante el inventario.


## Auditoría de duplicados: PDF frente a Word

El PDF `Manual Borrador.pdf` es la versión compilada del contenido repartido entre los siete DOCX. Por eso se compararon todos los medios raster extraídos de ambos formatos, usando una huella de píxeles RGBA normalizados (no solo el SHA-256 del archivo original).

| Comparación | Archivos examinados | Repeticiones detectadas | Archivos visualmente únicos |
|---|---:|---:|---:|
| PDF, entre sus propias páginas | 302 | 45 | 257 |
| DOCX, entre sus partes | 214 | 26 | 188 |
| Coincidencias PDF ↔ DOCX | — | 6 | 6 compartidas |
| Unión sin duplicados entre ambas fuentes | — | — | **439** |

Las seis coincidencias entre formatos son:

| Página PDF / archivo Word | Recurso Word que ya contiene la imagen |
|---|---|
| PDF p. 30, imagen xref 344 | Parte III `image4.png` |
| PDF p. 65, imágenes xref 549 y 550 | Parte V `image10.png` y `image11.png` |
| PDF p. 66, imagen xref 561 | Parte V `image12.png` |
| PDF p. 72, imagen xref 610 | Parte V `image29.png` |
| PDF p. 85, imagen xref 698 | Parte VI `image25.png` |

**Decisión:** conservar como referencia principal el medio original del DOCX y no volver a guardar una segunda copia desde el PDF. Las 45 repeticiones internas del PDF también deben apuntar a una sola copia física. El artefacto #29 confirma 251 archivos PDF guardados y 51 referencias de reutilización, con cero duplicados visuales restantes dentro del directorio PDF o entre el directorio PDF y los medios Word. El inventario conserva una fila por aparición para no perder la página ni el contexto donde se utiliza. El pipeline mantiene los 214 medios raster de Word originales, incluidos sus 26 duplicados raster (más un WDP repetido), porque otras etapas del proyecto usan sus nombres imageN; el inventario marca los 27 duplicados DOCX y el script local genera una salida consolidada sin duplicarlos físicamente.

Las repeticiones internas de los DOCX corresponden a archivos de medios duplicados dentro de las propias fuentes Word. Se mantienen intactos los documentos originales y los medios de trabajo del pipeline para no romper referencias `imageN`; el inventario las marca como `DUPLICADO_REUTILIZADO`. El extractor local las consolida físicamente en su carpeta de salida.

> Las 24 páginas completas renderizadas del PDF son capturas de página para contexto, no imágenes independientes extraídas. No se cuentan como duplicados de las figuras individuales.

## Cierre de medios de Parte I — MAN-UX-IMG-MATRIX-004

La inspección visual de los 14 medios raster y el WDP de Parte I quedó completada. No hay recursos de esta parte pendientes de extracción o publicación:

- image1.jpeg: reutiliza `assets/images/intro_manual_borrador_i_2.png`, ya usada en la portada de `index.html`.
- image7.png: reutiliza `assets/images/m2_etiqueta_gv300w_redacted.webp` en M2; código de barras e IMEI ocultos.
- image14.jpeg: reutiliza `assets/images/m1_herramientas_necesarias_1.png` en M5.
- hdphoto1.wdp: reutiliza el único icono maestro `assets/images/warning_icon.png`; no añadir otra copia.
- image13.png: excluida por marca de agua «pngtree»; M5 ya cuenta con ilustración SVG original.
- Los medios restantes conservan las correspondencias documentadas en MAN-UX-IMG-MATRIX-004A (familia/modelos GPS, conectores, logo y avisos).

**Resultado:** cero assets nuevos, cero duplicados y cero cambios de código. Planes UX076 y UX077.

## Recursos concretos pendientes de cotejo

Los nombres de destino de esta tabla son los que debes usar si decides adjuntar esos recursos individualmente en el chat. Conserva también el archivo original dentro de la carpeta de extracción; no sobrescribas ni renombres el original.

| Prioridad | Imagen de origen | Documento fuente (enlace) | Ubicación/contexto identificado | Nombre para entregar |
|---|---|---|---|---|
| Resuelto | `image7.png` | [Manual Borrador_parte I.docx](../../documentos/fuentes/Manual%20Borrador_parte%20I.docx) | Parte I, párrafo 240; etiqueta GV300W, conector y tabla lateral de pines. Ya está cubierta por `assets/images/m2_etiqueta_gv300w_redacted.webp` en M2; código de barras e IMEI difuminados. No publicar el original ni duplicar el recurso. | No entregar: reutilizar el asset existente |
| Alta | `image16.png` | [Manual Borrador_parte II.docx](../../documentos/fuentes/Manual%20Borrador_parte%20II.docx) | Parte II, párrafo 240; «Asegurar el área de trabajo» y transición al protocolo de inspección visual interior. | `ParteII_image16_area_trabajo.png` |
| Alta | `image4.png` | [Manual Borrador_parte V.docx](../../documentos/fuentes/Manual%20Borrador_parte%20V.docx) | Parte V, párrafos 31 y 269; diagrama de relé asociado a los métodos de corte. No intercambiar con otros diagramas por similitud. Confirmar terminales, polaridad y aplicación antes de publicar. | `ParteV_image04_rele.png` |
| Alta | `image18.png` | [Manual Borrador_parte V.docx](../../documentos/fuentes/Manual%20Borrador_parte%20V.docx) | Parte V, párrafo 167; configuración de relé recomendada para intervenir el conductor negativo de la bobina. No usar como instrucción universal. | `ParteV_image18_rele.png` |
| Alta | `image23.png` | [Manual Borrador_parte V.docx](../../documentos/fuentes/Manual%20Borrador_parte%20V.docx) | Parte V, párrafo 223; esquemas asociados a corte de línea START y alimentación positiva del switch. Validación OEM obligatoria. | `ParteV_image23_rele.png` |
| Alta | `image5.png` | [Manual Borrador_parte V.docx](../../documentos/fuentes/Manual%20Borrador_parte%20V.docx) | Parte V, párrafo 42; referencia al diagrama de la caja de fusibles y circuito de bomba de combustible. Confirmar vehículo/aplicación. | `ParteV_image05_fusilera.png` |
| Alta | `image6.png` | [Manual Borrador_parte V.docx](../../documentos/fuentes/Manual%20Borrador_parte%20V.docx) | Parte V, párrafo 42; segundo recurso asociado a la identificación de fusible/relé de bomba. | `ParteV_image06_fusilera.png` |
| Alta | `image7.png` | [Manual Borrador_parte V.docx](../../documentos/fuentes/Manual%20Borrador_parte%20V.docx) | Parte V, párrafo 44; diagrama complementario de fusilera y circuito de bomba. | `ParteV_image07_fusilera.png` |
| Alta | `image15.png` | [Manual Borrador_parte V.docx](../../documentos/fuentes/Manual%20Borrador_parte%20V.docx) | Parte V, párrafo 125; ejemplo de interpretación de la caja de fusibles, tomado del manual del Ford Territory 2025. | `ParteV_image15_fusilera.png` |
| Alta | `image16.png` | [Manual Borrador_parte V.docx](../../documentos/fuentes/Manual%20Borrador_parte%20V.docx) | Parte V, párrafo 133; continuación del ejemplo Ford Territory 2025 y localización de fusibles/relés. | `ParteV_image16_fusilera.png` |
| Alta | `image17.png` | [Manual Borrador_parte V.docx](../../documentos/fuentes/Manual%20Borrador_parte%20V.docx) | Parte V, párrafo 151; figura asociada a la explicación de identificación del fusible/relé y conductor. | `ParteV_image17_fusilera.png` |
| Alta | `image31.png` | [Manual Borrador_parte V.docx](../../documentos/fuentes/Manual%20Borrador_parte%20V.docx) | Parte V, párrafo 284; esquema de relé asociado al método de ignición en motocicletas/CDI. | `ParteV_image31_CDI_motocicleta.png` |

> **Nota de nomenclatura:** los nombres de la columna final son alias de entrega, no los nombres internos de Word. En el DOCX los medios se guardan como `word/media/imageN.ext`; el script conserva el original y añade un índice al nombre de salida para evitar colisiones.

### Cierre de cotejo — Parte I image7 (2026-12-02)
- Fuente inspeccionada: `image7.png`, 449 × 318 px, SHA-256 `5f71d25795d8be11d2df666946ae45cdd46c4aa8f630cd041fbc6caea9125fb2`.
- Se confirma correspondencia con `m2_etiqueta_gv300w_redacted.webp` ya publicado en M2. La versión publicada conserva la etiqueta y el pinout, pero oculta el código de barras y el IMEI.
- No requiere extracción manual, publicación ni cambio de HTML. Mantener como referencia el asset redactado.

## Páginas PDF que quedaron como render completo

En estas páginas el PDF no expuso un objeto de imagen raster independiente que pudiera extraerse. El proceso guardó una imagen PNG de la página completa, por lo que **no se perdió el contenido visual de la página**. Solo hace falta un recorte manual si se necesita aislar una figura concreta.

| PDF fuente | Página | Contexto detectado | PNG ya generado | Nombre si se entrega un recorte |
|---|---:|---|---|---|
| [Manual Borrador.pdf](../../documentos/fuentes/Manual%20Borrador.pdf) | 2 | Dedicatoria / agradecimientos | `p002_pagina_completa.png` | `Manual_Borrador_p002_img01.png` |
| [Manual Borrador.pdf](../../documentos/fuentes/Manual%20Borrador.pdf) | 3–8 | Índice, introducción y apartados iniciales | `p003_pagina_completa.png` a `p008_pagina_completa.png` | `Manual_Borrador_pNNN_img01.png` |
| [Manual Borrador.pdf](../../documentos/fuentes/Manual%20Borrador.pdf) | 37 | Higiene y limpieza durante y después de la instalación | `p037_pagina_completa.png` | `Manual_Borrador_p037_img01.png` |
| [Manual Borrador.pdf](../../documentos/fuentes/Manual%20Borrador.pdf) | 75–76 | Vehículos no aptos / portada o encabezado del manual | `p075_pagina_completa.png`, `p076_pagina_completa.png` | `Manual_Borrador_pNNN_img01.png` |
| [Manual Borrador.pdf](../../documentos/fuentes/Manual%20Borrador.pdf) | 92–93 | Instalación del GPS, antena, accesorios y pruebas finales | `p092_pagina_completa.png`, `p093_pagina_completa.png` | `Manual_Borrador_pNNN_img01.png` |
| [Manual Borrador.pdf](../../documentos/fuentes/Manual%20Borrador.pdf) | 96 | Evidencias fotográficas de la instalación | `p096_pagina_completa.png` | `Manual_Borrador_p096_img01.png` |
| [Manual Borrador.pdf](../../documentos/fuentes/Manual%20Borrador.pdf) | 101–103 | Reinstalación de paneles, arnés, unidad GPS y documentación | `p101_pagina_completa.png` a `p103_pagina_completa.png` | `Manual_Borrador_pNNN_img01.png` |
| [Manual Borrador.pdf](../../documentos/fuentes/Manual%20Borrador.pdf) | 105–106 | Restauración de circuitos y registro de desinstalación | `p105_pagina_completa.png`, `p106_pagina_completa.png` | `Manual_Borrador_pNNN_img01.png` |
| [Manual Borrador.pdf](../../documentos/fuentes/Manual%20Borrador.pdf) | 108–109 | Unidades descontinuadas, dañadas o sin alimentación | `p108_pagina_completa.png`, `p109_pagina_completa.png` | `Manual_Borrador_pNNN_img01.png` |
| [Manual Borrador.pdf](../../documentos/fuentes/Manual%20Borrador.pdf) | 111–114 | Diagnóstico, botón de pánico, conectores y accesorios | `p111_pagina_completa.png` a `p114_pagina_completa.png` | `Manual_Borrador_pNNN_img01.png` |

## Recursos que no debes volver a extraer

- Parte I image13 (multímetro): no se publicará la foto fuente por su marca de agua; ya se creó una ilustración SVG original para M5.
- Parte V image13 e image14: ya integradas en M7.
- Parte V image24: duplicado exacto del icono de advertencia existente.
- QR de Parte V image10, image11, image12 e image29: ya se recuperaron; no se deben publicar hasta validar destino, contenido y autorización.
- Los medios ya integrados en M3/M5/M7 deben reutilizarse desde `assets/images/`; no pedir copias nuevas.


## Instrucciones para usar el extractor local

El script está disponible en [`scripts/extraer_imagenes_fuentes_local.py`](../../scripts/extraer_imagenes_fuentes_local.py). Procesa los PDF y DOCX de una carpeta, no modifica los documentos fuente y consolida las imágenes repetidas entre las partes Word y el PDF.

### 1. Preparar la carpeta

Coloca en una misma carpeta los documentos originales:

- `Manual Borrador.pdf`
- `Manual Borrador_parte I.docx` hasta `Manual Borrador_parte VII.docx`

Puedes descargar el script desde el enlace anterior y guardarlo dentro de esa carpeta, o ejecutarlo desde el repositorio indicando la ruta.

### 2. Instalar dependencias

Necesitas Python 3.10 o superior. Abre Terminal, PowerShell o CMD y ejecuta:

```bash
python -m pip install pymupdf pillow
```

### 3. Ejecutar

Si el script está dentro de la carpeta de documentos:

```bash
python extraer_imagenes_fuentes_local.py
```

Si estás en la raíz del repositorio:

```bash
python scripts/extraer_imagenes_fuentes_local.py --carpeta documentos/fuentes
```

También puedes indicar otra carpeta de salida:

```bash
python extraer_imagenes_fuentes_local.py --carpeta "C:/Manual/Fuentes" --salida "C:/Manual/Imagenes_extraidas"
```

### 4. Resultado

El script crea la carpeta `imagenes_extraidas` (o la ruta que indiques) con:

- Una copia física por imagen visualmente única.
- Medios DOCX extraídos primero para que el PDF reutilice esos archivos cuando contenga la misma imagen.
- Imágenes repetidas dentro del PDF o entre las partes Word registradas como `DUPLICADO_REUTILIZADO`, apuntando a la copia conservada.
- Páginas PDF completas en PNG cuando no se puede recuperar una imagen raster independiente.
- `inventario_imagenes.tsv`, con documento, página/párrafo, contexto, ruta de la copia conservada, formato, SHA-256 y estado.

Para filtrar las imágenes que realmente se guardaron una sola vez, busca el estado `EXTRAIDA_UNICA` o `EXTRAIDA_FORMATO_ESPECIAL_CONSERVADO`. Las filas `DUPLICADO_REUTILIZADO` indican otra aparición de un archivo ya extraído; no es necesario volver a subirlo.

### 5. Qué hacer si aparece un error

No envíes todas las imágenes. Revisa las filas `ERROR` del TSV: allí se indica el documento y el contexto del fallo. Solo si un recurso no pudo recuperarse, entrega ese recurso individualmente con el nombre sugerido en la lista de pendientes. Los archivos WMF/EMF/WDP se conservan en su formato original; no los conviertas ni reemplaces sin necesidad.


## Avance de asignación contextual — Parte V (MAN-UX-PARTV-IMG-006D)

Se inspeccionaron visualmente los 31 medios del DOCX Parte V y se cotejaron con el mapa `docx_image_context.tsv` del artifact 15596249451 (run 46871152142). Las 31 referencias tienen contexto resuelto (estado OK). Esta clasificación determina destino editorial, no autoriza por sí sola instrucciones de cableado.

| Grupo / destino | Medios | Estado y restricción |
|---|---|---|
| M7 — señal y encendido | image1, image2, image3, image4 | Contexto identificado. image4 es el mismo archivo usado en dos ubicaciones del DOCX. Revisión técnica previa a publicación. |
| M7 — bomba/fusilera | image5, image6, image7, image8, image9, image15, image16, image17, image19 | Contexto de fusibles, relés y ejemplos por vehículo. No presentar diagramas de aplicación específica como universales; validación OEM pendiente. |
| M7 — QR/video | image10, image11, image12, image29 | Destinos recuperados, pero sin publicación hasta verificar disponibilidad, contenido temático y autorización de distribución. |
| M7 — Sleep Mode | image13 | Ya integrada como `m7_sleep_mode_locks.webp`; la fuente la reutiliza en p98/p100. No duplicar. |
| M7 — testigo | image14 | Ya integrada como `m7_testigo_motor.webp`. No duplicar. |
| M7 — ignición/BCM/arranque | image18, image20, image21, image22, image23 | Diagramas y fotografías de aplicación distinta. Validación OEM por vehículo/módulo obligatoria; no intercambiar. |
| M7 — motocicletas/CDI | image25, image26, image27, image28, image30, image31 | Ejemplos específicos de motocicleta/CDI; revisión de seguridad y modelo obligatoria. |
| Reutilizar icono maestro | image24 | Duplicado exacto de `assets/images/warning_icon.png`; aparece en p229/p260. No publicar otra copia. |

**Resultado:** asignación contextual de los 31 medios completada; sin assets nuevos ni cambios de código. Permanecen bloqueadas las decisiones de publicación que requieren validación OEM, seguridad o autorización de los QR. Plan UX078.


## QR de Parte V — destinos extraídos, publicación pendiente (MAN-UX-PARTV-QR-010)

Los cuatro QR originales se decodificaron correctamente. La URL recuperada es evidencia del destino codificado, no prueba de que el video siga disponible, sea el correcto o esté autorizado para redistribución.

| Medio | Párrafo | Destino decodificado | Contexto | Estado |
|---|---:|---|---|---|
| image10.png | 69 | https://www.youtube.com/watch?v=gukqmK_ywoU&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=6 | Bomba tradicional; comportamiento de voltaje con motor encendido/apagado | Decodificado; verificación externa pendiente |
| image11.png | 78 | https://youtu.be/Cn7qpCiL9WU?si=B57HKXcJMvaLt-jK | QR rotulado «Escanea este código QR para ver el video»; sección siguiente bomba tipo ignición | Decodificado; verificación externa pendiente |
| image12.png | 96 | https://www.youtube.com/watch?v=qtF-RcteLsk&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=2 | Identificación de línea mediante multímetro y puertas cerradas | Decodificado; confirmar sección y verificación externa |
| image29.png | 253 | https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6 | Consideraciones de método de apagado en motocicletas | Decodificado; verificación externa pendiente |

**Validación:** 4/4 QR decodificados; URLs HTTPS de YouTube. No se verificaron títulos, disponibilidad actual, contenido del video ni permisos de redistribución. No insertar enlaces activos ni publicar imágenes QR como sustituto hasta confirmar esos puntos. Plan UX079.
