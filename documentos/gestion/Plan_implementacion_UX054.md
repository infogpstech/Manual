# Plan UX054 — recuperación de infografía Parte II image16 para M3

**Tarea:** MAN-UX-IMG-MATRIX-004  
**Subfase:** MAN-UX-IMG-MATRIX-004B  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** c28effbb61325d32f3374ce5067b59998fa07b2b

## Objetivo
Recuperar la infografía de cinco verificaciones del área de trabajo (Parte II image16), inspeccionarla y publicarla en M3 únicamente cuando su identidad, legibilidad y autorización de uso estén verificadas.

## Estado auditado
- Los cinco controles textuales ya están incorporados en M3 desde PDF p.25.
- El árbol completo de la rama no contiene un asset publicado identificable como image16.
- Fuente DOCX: documentos/fuentes/Manual Borrador_parte II.docx; blob ca4b40a7f713224b93b77fc8923445afa6a94cf0.
- El flujo actual de lectura GitHub permite recuperar texto, pero no inspeccionar los medios binarios del DOCX. No se afirma que el archivo haya sido extraído.

## Fases
1. Recuperar el DOCX por un mecanismo binario verificable y extraer la carpeta media sin alterar el original.
2. Identificar image16 por posición/contexto y cotejarla visualmente con PDF p.25.
3. Revisar legibilidad, datos sensibles, derechos y pertinencia.
4. Optimizar el recurso sin alterar su contenido; guardar un nombre descriptivo y conservar el original de respaldo fuera de los assets publicados.
5. Añadir la referencia en M3 junto a los cinco controles, con texto alternativo descriptivo y dimensiones responsivas.
6. Comparar M3 con respaldo, comprobar ruta/recurso, HTML, IDs, accesibilidad básica y Code Review.
7. Registrar resultados, changelog y checkpoint; commit de implementación con checkpoint.

## Criterios de aceptación
- La imagen coincide con la infografía fuente, no con una recreación aproximada.
- Se puede leer en móvil y escritorio, sin recortes ni deformaciones.
- El alt describe la función y no repite innecesariamente el texto circundante.
- No se alteran los cinco controles ya publicados ni otras imágenes/navegación.
- Comparación inversa PASS y Code Review sin bloqueos.

## Bloqueo actual
La extracción binaria no está disponible mediante el flujo de lectura textual utilizado. No publicar una imagen alternativa hasta recuperar e inspeccionar el medio original.
