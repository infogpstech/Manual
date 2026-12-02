# Imágenes pendientes de revisión y extracción manual

**Proyecto:** Manual  
**Rama de trabajo:** `redesign/manual-ux-2026-11-30`  
**Última revisión de fuentes:** 2026-12-02  
**Workflow de extracción:** [GitHub Actions #24](https://github.com/infogpstech/Manual/actions/runs/46874465522) · [artefacto fuentes-extraidas](https://github.com/infogpstech/Manual/actions/runs/46874465522/artifacts/15600042396)

## Resultado de la extracción automática

La última ejecución procesó el PDF de 115 páginas y las siete fuentes DOCX:

- 302 imágenes incrustadas extraídas del PDF.
- 24 páginas renderizadas completas como alternativa cuando no se recuperó un objeto de imagen independiente.
- 223 medios de DOCX auditados.
- 0 errores de extracción o validación bloqueantes.
- 2 medios vectoriales WMF/EMF conservados para conversión; 7 medios de formato especial/no validado conservados sin descartarlos.

**No hay fallos de extracción que requieran una subida manual obligatoria.** La lista siguiente identifica recursos concretos cuya inspección visual o confirmación sigue pendiente en las tareas del manual. Todos fueron recuperados en el artefacto de extracción; si deseas compartirlos individualmente, usa los nombres de entrega indicados.

## Recursos concretos pendientes de cotejo

Los nombres de destino de esta tabla son los que debes usar si decides adjuntar esos recursos individualmente en el chat. Conserva también el archivo original dentro de la carpeta de extracción; no sobrescribas ni renombres el original.

| Prioridad | Imagen de origen | Documento fuente (enlace) | Ubicación/contexto identificado | Nombre para entregar |
|---|---|---|---|---|
| Alta | `image7.png` | [Manual Borrador_parte I.docx](../../documentos/fuentes/Manual%20Borrador_parte%20I.docx) | Parte I, párrafo 240; familia GV300, vista ampliada GV300W/pinout. La cobertura web actual es parcial y falta confirmar si requiere figura individual. | `ParteI_image07_GV300W.png` |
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

## Cómo ejecutar el extractor local

El script [`scripts/extraer_imagenes_fuentes_local.py`](../../scripts/extraer_imagenes_fuentes_local.py) trabaja sobre una carpeta que contenga los PDF y DOCX. No modifica los documentos originales.

1. Instala Python 3.10 o superior.
2. Para PDF, instala la dependencia: `python -m pip install pymupdf`.
3. Copia el script a la carpeta de los documentos o ejecútalo indicando la ruta.
4. Ejecuta:

```bash
python extraer_imagenes_fuentes_local.py
```

O desde cualquier ubicación:

```bash
python extraer_imagenes_fuentes_local.py --carpeta "/ruta/a/documentos/fuentes"
```

El script crea `imagenes_extraidas/`, conserva los archivos fuente, extrae imágenes DOCX (incluidos WMF/EMF/WDP sin convertirlos destructivamente), extrae imágenes PDF por página y renderiza la página completa cuando no hay objetos de imagen recuperables. También genera `inventario_imagenes.tsv` con origen, página/párrafo, contexto, nombre, tamaño y SHA-256.

Para convertir WMF/EMF a formatos de vista previa puede utilizarse LibreOffice Draw. El script conserva los originales vectoriales para que la conversión no sustituya ni degrade la fuente.
