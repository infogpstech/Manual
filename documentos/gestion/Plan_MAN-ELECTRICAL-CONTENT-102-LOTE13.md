# Plan MAN-ELECTRICAL-CONTENT-102 — lote 13, M2 / ubicaciones del botón de pánico

1. Cotejar Parte IV §5.5 con M2 §2.3.1: completado.
2. Hallazgo: M2 incluye solo «debajo del volante»; faltan tres ubicaciones de la fuente: detrás de tapa/panel desmontable, base/lateral del asiento del conductor y consola central/apoyabrazos.
3. Archivo único previsto: `modulos/modulo2.html`, lista de ubicaciones de §2.3.1.
4. Crear backup exacto de M2 antes de editar; registrar su SHA en tarea/checkpoint.
5. Añadir solo las tres alternativas documentadas, indicando que son ejemplos orientativos y dependen del diseño del vehículo, accesibilidad del conductor y fijación segura.
6. No cambiar conexiones, polaridad, imágenes, CSS, scripts ni otros módulos. No añadir ubicaciones o instrucciones no presentes en la fuente.
7. Comparar contra backup: aceptar solo las inserciones previstas y cero eliminaciones.
8. Code Review de alcance, consistencia y semántica.
9. QA HTML5/CSS, responsive, navegación/teclado, axe-core y Pages según workflows disponibles; documentar cualquier job no ejecutado.
10. Actualizar auditoría, tarea, changelog y checkpoint; commit en rama de trabajo.
