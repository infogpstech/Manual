# Auditoría — MAN-UX-GLOBAL-IMG-009, inventario preliminar M9–M12

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `24ea15524b947964b237d4c7e861b4cf2affce1a`.
- Alcance: inventario estático de referencias visuales en M9, M10, M11 y M12 para extender la matriz global DOCX/PDF→módulos. Esta fase no confirma aún la correspondencia de cada imagen con su fuente ni sus derechos.
- Fuentes fuente identificadas en el repositorio: `documentos/fuentes/GPS Tracker ST.docx/.pdf` y `documentos/fuentes/Dashcam_JC371_Manual_v2.docx/.pdf`.

## Inventario HTML

| Módulo | Blob auditado | Referencias visuales | Observación inicial |
|---|---|---:|---|
| `modulos/modulo9.html` | `ed8624efcdf9fee70fe7e8ede50201e3a66aa15a` | 1 | Solo icono decorativo `warning_icon1.png` (alt vacío). No hay figura técnica informativa en el HTML. |
| `modulos/modulo10.html` | `b8ab67a707390d746a98ff8184701ea6b9f08b11` | 0 | No contiene etiquetas `img`. |
| `modulos/modulo11.html` | `582d4efd6328fbd3798a626bc1bced54266d6ec9` | 2 | `st907_referencia_arnes.webp` y `st907_orden_trabajo.webp`; ambos tienen alt descriptivo. |
| `modulos/modulo12.html` | `ee311e8ac661061c3700653f7f47529b6123284d` | 26 | Imágenes de JC371, accesorios, instalación, cámaras adicionales, indicadores y registro. Se detecta una referencia repetida al mismo asset `dashcam_3e069ce2677dd5c8.webp` (líneas 88–89). |

## Hallazgos preliminares

1. M9 y M10 no presentan brechas de figuras informativas detectables por inventario HTML; confirmar en sus fuentes si se espera alguna figura específica.
2. M11 parece tener dos recursos relacionados con el manual GPS Tracker ST. La correspondencia exacta con párrafo/relación DOCX, integridad, derechos y ausencia de datos identificables debe comprobarse contra la fuente.
3. M12 tiene un conjunto amplio de imágenes y requiere cotejo con los documentos DOCX/PDF de Dashcam JC371. El inventario no permite concluir que las 26 referencias sean 26 medios únicos: existe al menos una repetición explícita.
4. Varios alt de M12 son genéricos (por ejemplo, «Ilustración relacionada con 4.2 Preparación de la instalación» o «4.3 Diagrama») y algunos reproducen texto largo de paso; necesitan contraste visual antes de proponer corrección.
5. Este registro no autoriza cambios en M11/M12. No se debe reordenar ni eliminar imágenes por similitud, nombre de archivo o repetición de referencia sin cotejar los bytes y el contexto fuente.

## Próxima fase

- Recuperar los originales de `GPS Tracker ST.docx` y `Dashcam_JC371_Manual_v2.docx` y sus mapas de relaciones.
- Inspeccionar cada imagen única y comparar SHA/dimensiones con los assets web.
- Cotejar las posiciones y leyendas con M11/M12; comprobar alt, licencias y posibles datos personales.
- Si hay brecha real, crear una tarea atómica y un plan antes de cambiar producción. Ejecutar QA responsive y accesibilidad después de cualquier integración.



## Ampliación M11 — GPS Tracker ST-907 (2026-12-04)
- Fuente PDF `GPS_Tracker_ST.pdf`: cinco recursos raster extraídos. La hoja de contacto confirma imagen de unidad ST-907, arnés con conductores de colores, logotipo y formulario de orden de trabajo.
- M11 publica dos figuras: `st907_referencia_arnes.webp` (línea 68) y `st907_orden_trabajo.webp` (línea 78). La primera se ubica bajo la advertencia de alimentación independiente y acompaña una tabla de pines/colores específica ST-907. No reutilizar como pinout de otros modelos.
- La figura de orden de trabajo muestra campos de fecha, número de orden, vehículo, motor/chasis, serie de módulo y serie 2. Los campos de cliente/teléfono/identidad aparecen vacíos o como marcador genérico, pero hay números de muestra legibles. No se confirma que todos sean ficticios; no ampliar la redistribución hasta confirmar o anonimizar los identificadores.
- El DOCX extraído relaciona la imagen de la unidad/arnés con las recomendaciones del ST-907 y vuelve a referenciarla en el bloque de pines. El mapa DOCX identifica también la figura de la orden de trabajo en el párrafo de registro de IMEI/SIM.
- El PDF extraído presenta cinco recursos; el DOCX media no fue incluido como carpeta independiente en el artefacto, por lo que la correlación binaria DOCX↔WebP de cada figura requiere inspección de los assets publicados antes de cerrar.
- No se cambia M11. Se mantienen dos verificaciones: procedencia/variante exacta del arnés y confirmación de datos de muestra de la orden.



### Cierre MAN-UX-DASHCAM-ALT-011 — M12 verificación celular
- Se elimina una figura duplicada exacta image27/image29; se corrigen alt de la vista de carretera y del diagrama de LEDs; se retira del párrafo la cadena OCR no presente en el DOCX.
- Comparación contra respaldo exacto y revisión estática PASS; solo M12 cambia (+4/-4).
- QA run `47355223257` SUCCESS: 84 ejecuciones/0 incidencias; M12 390/768/1366 HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores JS. Navegación SUCCESS; axe 0 violaciones (M12 móvil conserva 1 incomplete no concluyente de contraste en celdas parcialmente cubiertas); Pages `47355222269` SUCCESS.
- Las advertencias automáticas en alt del DOCX no prueban por sí solas que el medio sea generado por IA; se requiere revisión visual/procedencia y validación técnica independiente.



## Hallazgo de privacidad — M12 image31 / formulario de orden de trabajo
- Fuente: `Dashcam_JC371_Manual_v2.docx_media/image31.png`, 1281×901, SHA-256 `82ecc4246868fd65728414447c34c2d7033266aa78607917bad291020941d088`.
- Referencia actual: `modulos/modulo12.html` línea 115, asset `assets/images/dashcam_82ecc4246868fd65.webp`.
- La inspección visual muestra un formulario de orden de trabajo con nombre, número de identidad, teléfonos, dirección, número de orden, datos de vehículo (marca/modelo/año/placa), motor/chasis y números de serie/IMEI legibles. No se transcriben esos valores en este registro.
- El documento parece usar datos de ejemplo, pero no hay confirmación de que todos sean ficticios. El screenshot de producción del QA confirma que el recurso se muestra en M12.
- **Decisión provisional:** no redistribuir ni volver a publicar el original fuera del estado actual; no modificar ni redaccionar el archivo sin autorización/criterio del responsable. Se requiere confirmar que todos los datos son ficticios o autorizar una versión anonimizada. El alt debe describir el formulario, nunca sus valores.
- M12 image32.png (270×35, SHA `f13fc07518582860`) se publica como `dashcam_f13fc07518582860.webp` en línea 117, pero su alt actual copia texto de «Consideraciones finales»; el medio es un logotipo Tracklink. Corrección de alt pendiente.
- image33.png (270×35, SHA `47535d446e3e004a`) es otra variante del logotipo y no tiene referencia HTML. No agregar ni sustituir sin confirmar versión oficial.
- image1.png (40×40) y `hdphoto1.wdp` no aparecen en el mapa de referencias publicado; revisar pertinencia antes de crear usos.

## Resumen de inventario Dashcam
- Paquete DOCX: 33 medios (32 raster + 1 WDP); 31 referencias resueltas en el mapa de contexto. Hay dos pares de duplicados exactos: image26/image28 y image27/image29.
- M12 actual: 28 referencias a 28 assets únicos tras la corrección MAN-UX-DASHCAM-ALT-011; todas las rutas existen.
- QA run `47355223257` SUCCESS: 84 ejecuciones, 0 incidencias; M12 a 390/768/1366 sin overflow, imágenes rotas, alt ausentes o errores JS.
