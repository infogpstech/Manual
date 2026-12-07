# Auditoría — MAN-DOCX-NONSTANDARD-MEDIA-001

## Alcance
Inspección visual de los 10 recursos DOCX no estándar publicados en el artefacto `docx-media-nonstandard` (8 WDP, 1 WMF y 1 EMF). Conversión de trabajo a PNG realizada con ImageMagick para poder inspeccionar su contenido; los originales se conservan sin alteración.

## Resultados por recurso

| Archivo fuente | Contenido observado | Correspondencia / decisión | Estado |
|---|---|---|---|
| Dashcam_JC371_Manual_v2__hdphoto1.wdp | Logotipo Tracklink | Recurso de marca decorativo; el manual ya muestra el logotipo en el encabezado. No duplicar en el cuerpo | Resuelto: duplicado |
| GPS_Tracker_ST__hdphoto1.wdp | Formato de orden de trabajo llenado como ejemplo, con datos de vehículo, seriales y campos manuscritos | M11 ya incorpora el formato de trabajo en versión limpia. No publicar el ejemplo llenado ni exponer datos/identificadores de muestra | Resuelto: no publicar ejemplo llenado |
| Manual_Borrador_parte_I__hdphoto1.wdp | Símbolo triangular de advertencia | Coincide visualmente con `m7_advertencia_circuito.png` | Resuelto: duplicado |
| Manual_Borrador_parte_II__hdphoto1.wdp | Fotografía de un relé automotriz individual gris | No se localizó contexto de párrafo en `docx_image_context.tsv` ni coincidencia visual exacta en el módulo. Pendiente comprobar relaciones XML del DOCX para saber si el recurso está realmente referenciado en el documento o es medio huérfano | Pendiente |
| Manual_Borrador_parte_II__hdphoto3.wdp | Formato de orden de trabajo anotado con leyendas de sus secciones | Coincide visualmente con `m3_formato_orden_trabajo_recepcion.webp` | Resuelto: duplicado |
| Manual_Borrador_parte_II__image18.wmf | Composición de giro de llave y tablero con testigos | Coincide visualmente con `m3_giro_llave_y_testigos.webp` | Resuelto: duplicado |
| Manual_Borrador_parte_II__image21.emf | Selector de cambios manual | Coincide visualmente con `m3_cambio_manual_velocidades.webp` | Resuelto: duplicado |
| Manual_Borrador_parte_III__hdphoto1.wdp | Probador de línea iluminado, vista amplia | Misma escena y contenido que hdphoto2, en recorte alternativo; el recurso actual `m2_prevencion_de_corto_circuito_3.png` representa esa prueba | Resuelto: variante duplicada |
| Manual_Borrador_parte_III__hdphoto2.wdp | Probador de línea iluminado, recorte cercano | Coincide visualmente con `m2_prevencion_de_corto_circuito_3.png` | Resuelto: duplicado |
| Manual_Borrador_parte_III__hdphoto3.wdp | Dos relés ProLink de 24 V con numeración/diagramas impresos | Coincide visualmente con `m1_inspeccion_de_vehiculo_10.png` | Resuelto: duplicado |

## Conversión y fidelidad
- Los 8 WDP se decodificaron a PNG con ImageMagick; los originales WDP no se modificaron.
- El WMF y EMF se pudieron representar mediante conversión a PNG; su contenido coincide con imágenes actuales, por lo que no se publican conversiones redundantes.
- Las conversiones de análisis se conservan fuera del repositorio y no se versionan.

## Resultado
- 9 recursos resueltos por duplicación visual, presencia en el encabezado o sustitución por el formulario limpio ya publicado.
- 1 recurso WDP (relé gris de Parte II) queda pendiente de confirmar si está referenciado en el DOCX o es un medio huérfano. No se descarta hasta revisar relaciones XML.
- No se declara cerrada la migración de las fuentes Word mientras este único recurso no esté resuelto.


## Auditoría de relaciones OOXML pendiente
- Se añade verificación de relaciones de todos los medios WDP/WMF/EMF, incluyendo parts document.xml, headers, footers y otros XML. El artefacto indicará REFERENCED, RELATION_UNUSED u ORPHAN_NO_RELATION.
- Objetivo: resolver `Manual Borrador_parte_II__hdphoto1.wdp` antes de cerrar la migración Word.


## Resolución final de la relación pendiente — 2026-12-07

La revisión de `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md` resuelve el único recurso que la primera auditoría había dejado sin contexto:
- Parte II `rId13`, `word/media/hdphoto1.wdp`, párrafo OOXML 151, bajo «Relay 12v o 24V» / «Otros materiales utilizados».
- La imagen del relé gris se integró en M7 como `m7_rele_carcasa_sellada.png`; el asset y su referencia se verificaron en el HEAD actual.
- Parte II `rId16`, `hdphoto2.wdp`, se identifica como duplicado SHA-256 del icono de advertencia ya publicado y no requiere un asset adicional.
- Los recursos no estándar restantes cuentan con equivalencia visual o exclusión documentada.

**Resultado:** no queda pendiente la recuperación de contexto OOXML ni la migración binaria del relé gris. La inspección visual Beta de las figuras permanece abierta.
