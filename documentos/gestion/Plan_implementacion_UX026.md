# Plan de implementación UX026 — inspección de textos incrustados en imágenes

**Tarea:** MAN-UX-A11Y-076  
**Checkpoint de inicio:** MAN-CP-UX-AUD-128  
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Revisar los 84 PNG del manual para identificar gráficos, diagramas, tablas y fotografías con etiquetas/texto incrustado que puedan afectar legibilidad o accesibilidad.

## Inventario
- 84 PNG en `assets/images/`.
- Tamaño conjunto: 34,768,748 bytes.
- Workflow actual: `.github/workflows/extraccion-fuentes.yml`, blob `e4458224038fe1da4569e4bd7dcd5cb92385fd8b`.
- El artifact `fuentes-extraidas` se conserva cinco días.

## Extracción
1. Sustituir la lista fija de ocho PNG por el inventario dinámico de los 84 archivos PNG de `assets/images/`.
2. Copiar los originales sin transformación a `extraccion/web_assets/`.
3. Crear manifiesto TSV con nombre, tamaño, SHA-256 y estado.
4. Mantener la extracción DOCX/PDF y la retención del artifact.
5. El commit al workflow dispara la ejecución mediante el trigger push existente.

## Inspección
- Crear hojas de contacto por grupos para inventariar el contenido visual.
- Revisar en detalle cada diagrama/tabla/imagen con texto, etiquetas de pines/cables, advertencias y rótulos.
- Registrar si el texto es legible dentro del archivo original y si el contraste es suficiente.
- Distinguir contenido informativo de texto decorativo; no inventar descripciones.
- No modificar imágenes ni HTML en esta fase.

## Límites
- La inspección de archivo no reemplaza una prueba de escala real a 320/375 px.
- No se declarará conformidad WCAG de texto incrustado sin medir los colores/áreas concretos y considerar tamaño y renderizado.
- Cualquier modificación técnica de diagramas requiere validación editorial/técnica autorizada.

## Aceptación
Artifact contiene los 84 PNG con manifiesto SHA-256; revisión visual clasifica los recursos con texto incrustado y registra problemas/acciones sin alterar originales.


## Implementación de extracción — MAN-129
- Workflow actualizado para copiar dinámicamente todos los PNG de `assets/images/`.
- Se mantiene el manifiesto TSV con tamaño, SHA-256 y estado.
- No se modifican los originales; artifact temporal con retención de cinco días.
- Ejecución y revisión visual pendientes.


## Corrección de manifiesto — MAN-130
- Se detectó que el manifiesto del run 46725421732 tenía separadores escapados literalmente, aunque los 84 PNG y sus hashes se copiaron correctamente.
- El workflow ahora genera tabuladores y saltos de línea reales con `chr(9)` y `chr(10)`.
- Se repetirá extracción; aceptación exige 84 filas TSV parseables y 84/84 hashes válidos.


## Resultado verificado — MAN-131
- Run 46726135924 success; artifact ID 15528437913.
- 84 PNG copiados; manifiesto TSV estándar con 84 filas y cuatro columnas.
- Tamaños y SHA-256 verificados 84/84.
- Hojas de contacto creadas para los 84 recursos; inspección ampliada de diagramas, formularios y etiquetas.
- Se registran discrepancias técnicas y brechas de descripción en Auditoría.md; no se modifican originales ni procedimientos eléctricos.
- Pages build/deploy run 46726134231: success.
