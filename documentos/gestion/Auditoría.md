# REGISTRO DE AUDITORÍA - SESIÓN 2

| Fecha | Archivo Afectado | Líneas | Descripción del Hallazgo | Dependencias | Impacto Potencial |
|-------|------------------|--------|--------------------------|--------------|-------------------|
| 2025-05-22 | index.html | 1487-1540 | Secciones 17 a 21 presentan contenido extremadamente minimalista que no cumple totalmente con el detalle requerido en el checklist de README.txt (ej. falta detalle de ECM, ABS, SRS en CAN BUS). | README.txt | Calidad educativa del manual. |
| 2025-05-22 | index.html | N/A | Las imágenes carecen de clases CSS responsivas globales, lo que puede causar desbordamiento en viewports pequeños. | N/A | Experiencia móvil. |
| 2025-05-22 | index.html | 600-1400 | Los capítulos de seguridad y empalmes no profundizan en los riesgos técnicos de la soldadura ni en la descarga de capacitores de SRS de forma detallada. | N/A | Seguridad técnica. |
| 2025-05-22 | index.html | N/A | El manual es un archivo único de +1500 líneas, dificultando el mantenimiento y la carga. | N/A | Rendimiento y Mantenimiento. |
| 2025-05-22 | index.html | 1029-1120 | El procedimiento de relés está duplicado o tiene explicaciones redundantes que pueden confundir al técnico. | N/A | Claridad técnica. |
| 2025-08-31 | Presentaciones/Plantilla.html | Global | La plantilla original de presentación corresponde a un instituto académico con cuestionario y referencias a clases. | Presentaciones/Capacitacion_Tecnica_GPS.html | Requiere conversión completa a presentación técnica de TRACKLINK. |
| 2025-08-31 | Presentaciones/Capacitacion_Tecnica_GPS.html | 255 | La diapositiva del Tema 3 utilizaba m1_inspeccion_de_vehiculo_1.png (materiales) en lugar del formulario de orden e inspección de vehículo. | images/m1_inspeccion_de_vehiculo_4.png | Inconsistencia visual resuelta. |
| 2025-09-01 | Presentaciones/Plantilla.html | 180, 196, 407 | La plantilla contenía rutas de imagen no existentes (`../../imagenes/...`) y referencias académicas desactualizadas. | images/tracklink_logo.png | Ruptura visual e incumplimiento de identidad corporativa TRACKLINK. |


## Auditoría P1 — 2026-11-30
| Fecha | Archivo | Hallazgo | Impacto | Estado |
|---|---|---|---|---|
| 2026-11-30 | index.html | Tarjetas y portada con estilos inline y paleta azul. | Jerarquía visual y mantenibilidad. | Modificado |
| 2026-11-30 | style.css | Estilos con azul dominante y espacios generosos. | Consistencia y móvil. | Modificado |
| 2026-11-30 | main.js | Acordeón sin sincronización ARIA. | Accesibilidad. | Modificado |
| 2026-11-30 | modulo1-10.html | Encabezados largos/genéricos. | Navegación y legibilidad. | Parcial |
| 2026-11-30 | documentos/Manual Borrador.pdf | Fuente pesada no inspeccionada visualmente desde esta sesión. | Cotejo de contenido e imágenes pendiente. | Beta |
| 2026-11-30 | documentos/manual.pdf | Archivo de 1 byte en el árbol. | Fuente ilegible. | Pendiente |
