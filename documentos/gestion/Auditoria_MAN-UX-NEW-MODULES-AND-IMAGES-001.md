


## Registro inicial de nuevas solicitudes — 2026-12-03
Rama auditada: redesign/manual-ux-2026-11-30. HEAD previo: d2d2b2e262ece745dd898411d863627e30ada3c6.
- Se registran ocho tareas atómicas en documentos/gestion/Tareas_activas_26.md: retirada de comandos SMS/programación interna GPS; módulo ST-907; módulo Dashcam JC371; normalización de tamaño de cuatro imágenes; sustitución del formulario duplicado; altura de dos imágenes; retirada de una frase redundante lock/unlock; alineación horizontal de imágenes 21/22 sin reducir tamaño.
- Fuentes declaradas presentes: documentos/fuentes/GPS Tracker ST.docx/.pdf y Dashcam_JC371_Manual_v2.docx/.pdf. La extracción en run 47129713277 confirmó TXT y carpetas de medios para ambos pares, con 15 páginas PDF JC371 y 2 páginas PDF ST; los artefactos no se publicaron porque un integrador posterior falló.
- No se cambia aún contenido productivo. Las dimensiones, ubicación exacta del texto SMS, consumidores de imágenes y duplicados se auditarán antes de editar.
- Requisito de seguridad de contenido: no convertir comandos de un modelo en instrucciones universales; el futuro módulo ST-907 deberá expresar separación física de la unidad principal y alimentación constante/segura, con cada detalle contrastado con la fuente.
- El README.md indicado no se encuentra en la raíz de la rama; existe README.txt. Se debe revisar README.txt en la siguiente lectura de contexto.
- Evidencia: run 47129713277, job extract. Extracción textual, mapa de imágenes (296 referencias) e inventario de medios (645 filas, 0 errores) PASS; bloqueo posterior en scripts/integrar_imagenes_seguridad_m3.py: ancla de encendido ausente o duplicada.



## Auditoría MAN-EDITORIAL-GPS-COMMANDS-001 — 2026-12-03
- M1 contiene el único bloque de programación SMS con comandos AT: APN, servidor/IP y frecuencia.
- M6/M10 contienen menciones generales de reprogramación autorizada y comandos remotos, sin pasos ni parámetros internos; se conservan.
- Se respalda M1 con blob 5f694327d8831e39875a4ffb3971d54d9881e274.
- Plan y auditoría específicos creados; implementación pendiente.
