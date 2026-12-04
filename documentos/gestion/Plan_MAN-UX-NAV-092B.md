# Plan MAN-UX-NAV-092B — QA de subnavegación M3

1. Auditar script, navegación, HTML y CSS: completado.
2. Actualizar el conteo real de headings a 12 y definir comprobaciones de cantidad, unicidad, etiquetas y destinos.
3. Añadir pruebas Chromium en móvil y tablet para comprobar enlaces internos del sub-TOC, hash, apertura del panel y visibilidad del heading.
4. Comparar el script con el blob de respaldo y revisar que no se alteren pruebas existentes.
5. Ejecutar QA local por GitHub Actions; revisar logs y artefactos.
6. Actualizar checkpoint, tareas y changelog con resultados; si falla, corregir y repetir.
