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
- Cotejar las posiciones y leyendas con M11/M12; comprobar alt, licencias y correspondencia visual.
- Si hay brecha real, crear una tarea atómica y un plan antes de cambiar producción. Ejecutar QA responsive y accesibilidad después de cualquier integración.



## Ampliación M11 — GPS Tracker ST-907 (2026-12-04)
- Fuente PDF `GPS_Tracker_ST.pdf`: cinco recursos raster extraídos. La hoja de contacto confirma imagen de unidad ST-907, arnés con conductores de colores, logotipo y formulario de orden de trabajo.
- M11 publica dos figuras: `st907_referencia_arnes.webp` (línea 68) y `st907_orden_trabajo.webp` (línea 78). La primera se ubica bajo la advertencia de alimentación independiente y acompaña una tabla de pines/colores específica ST-907. No reutilizar como pinout de otros modelos.
- La figura de orden de trabajo muestra un ejemplo de registro de servicio con campos de fecha, vehículo, motor/chasis y números de serie. Se conserva como formulario ilustrativo.
- El DOCX extraído relaciona la imagen de la unidad/arnés con las recomendaciones del ST-907 y vuelve a referenciarla en el bloque de pines. El mapa DOCX identifica también la figura de la orden de trabajo en el párrafo de registro de IMEI/SIM.
- El PDF extraído presenta cinco recursos; el DOCX media no fue incluido como carpeta independiente en el artefacto, por lo que la correlación binaria DOCX↔WebP de cada figura requiere inspección de los assets publicados antes de cerrar.
- No se cambia M11. Se mantienen dos verificaciones: procedencia/variante exacta del arnés y correspondencia de la orden con su contexto documental.



### Cierre MAN-UX-DASHCAM-ALT-011 — M12 verificación celular
- Se elimina una figura duplicada exacta image27/image29; se corrigen alt de la vista de carretera y del diagrama de LEDs; se retira del párrafo la cadena OCR no presente en el DOCX.
- Comparación contra respaldo exacto y revisión estática PASS; solo M12 cambia (+4/-4).
- QA run `47355223257` SUCCESS: 84 ejecuciones/0 incidencias; M12 390/768/1366 HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores JS. Navegación SUCCESS; axe 0 violaciones (M12 móvil conserva 1 incomplete no concluyente de contraste en celdas parcialmente cubiertas); Pages `47355222269` SUCCESS.
- Las advertencias automáticas en alt del DOCX no prueban por sí solas que el medio sea generado por IA; se requiere revisión visual/procedencia y validación técnica independiente.



## Formulario de orden de trabajo M12
- La figura corresponde a un formulario de ejemplo de la documentación Dashcam; se conserva en su ubicación actual y se describe por su función, sin reproducir los campos como texto alternativo.
- M12 image32 es el logotipo Tracklink, cuyo alt ya fue corregido por MAN-UX-DASHCAM-LOGO-ALT-013. image33 es una variante no referenciada y no se incorpora sin confirmar su versión oficial.
- image1 y `hdphoto1.wdp` no aparecen en el mapa de referencias publicado; revisar pertinencia antes de crear usos.


## Resumen de inventario Dashcam
- Paquete DOCX: 33 medios (32 raster + 1 WDP); 31 referencias resueltas en el mapa de contexto. Hay dos pares de duplicados exactos: image26/image28 y image27/image29.
- M12 actual: 28 referencias a 28 assets únicos tras la corrección MAN-UX-DASHCAM-ALT-011; todas las rutas existen.
- QA run `47355223257` SUCCESS: 84 ejecuciones, 0 incidencias; M12 a 390/768/1366 sin overflow, imágenes rotas, alt ausentes o errores JS.


## Cierre de figura ST-907 M11 (2026-12-04)
- M11 §11.2 ahora utiliza el diagrama existente `assets/images/imagen st907_referencia_arnes2.png`, con alt y pie específicos.
- La figura se presenta fuera del cuadro flex de advertencia para ocupar el ancho disponible; la tabla de pines y el contenido técnico permanecen sin cambios.
- QA responsive 84/84 PASS; navegación 156/156 PASS; axe 26 escaneos sin violaciones ni hallazgos fatales; M11 sin incomplete.
- Pages build/deploy SUCCESS. La corrección de correspondencia visual queda cerrada.
