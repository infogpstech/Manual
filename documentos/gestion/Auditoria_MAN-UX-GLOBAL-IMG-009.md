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
