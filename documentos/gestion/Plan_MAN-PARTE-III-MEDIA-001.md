# Plan — MAN-PARTE-III-MEDIA-001

## Objetivo
Revisar las 13 imágenes originales de Parte III que no obtuvieron coincidencia perceptual cercana y determinar cuáles deben integrarse en M1–M12.

## Ejecución
1. Ejecutar el workflow `Extraccion de fuentes del manual` desde la rama de trabajo mediante un commit `[parity-only]`; evitar que se ejecuten integradores automáticos no relacionados.
2. Descargar el artefacto `parte-iii-media-selective` y verificar el índice, el contexto y los hashes.
3. Crear hojas de contacto para inspección y revisar individualmente las imágenes originales.
4. Comparar con los assets actuales de los módulos y clasificar: coincidencia exacta, equivalente visual, duplicado, decorativo, figura faltante o formato no compatible.
5. Integrar solo las figuras faltantes, con bytes originales, alt y pie contextual, conservando orden y ubicación.
6. Comprobar que cada ruta referenciada exista y que no se haya alterado el contenido fuente.
7. Actualizar auditoría, tareas, Beta y checkpoint en cada commit.

## Respaldo
Workflow previo: blob `ad409925a7992fe9ab4c73bc5511298748869d3e`.

**Estado:** workflow preparado; extracción y cotejo visual pendientes.


## Corrección de workflow

La primera ejecución (`47738899788`) detectó que el paso selectivo estaba antes de la generación del inventario. Se movió después de `extraer_medios_fuentes.py`. El siguiente run debe confirmar que se publica el artefacto `parte-iii-media-selective`.


## Clasificación y ejecución preparada

- 13 candidatos inspeccionados: 11 figuras independientes seleccionadas para integración; 2 equivalentes visuales (coaxial/fibra y guantes) no se duplican.
- Destinos: 5 figuras M3, 3 M2 y 3 M7.
- Se creó el script idempotente `scripts/integrar_medios_parte_iii_visuals.py` con verificación de SHA Git del DOCX, SHA-256/tamaño de cada medio y anclas HTML.
- Workflow: se ejecutará solo con etiqueta `[part-iii-media-only]`; los demás integradores quedan excluidos mediante `[parity-only]`.
- Backup del workflow: blob `27dbe1ce1ca755ee37a7ee302349492c52a0aea0`.

**Siguiente:** commit del script/workflow y ejecución del dry-run; luego integración y Code Review.


### Ejecución de integración visual
- [x] Verificar SHA-256 y tamaño de 11 imágenes fuente.
- [x] Integrar 5 figuras en M3, 3 en M2 y 3 en M7.
- [x] Clasificar imágenes 22 y 26 como equivalentes visuales ya representados.
- [x] Mantener bytes originales, proporciones y contexto; no recrear ni recortar.
- [ ] Ejecutar Beta visual móvil/escritorio.

**Estado:** integración implementada; Beta pendiente.


## Verificación de ejecución

- Commit generado: `6c3e22b9a7f8c396059b6075209b9791570941b0`.
- Workflow run `47740334163`: success, 0 fallos.
- Se copiaron 11 medios originales y se actualizaron M2/M3/M7; el inventario de imágenes referenciadas se generó correctamente.
- Pendiente: Beta visual móvil/escritorio y revisión final de composición.

**Estado:** integración completada; aceptación visual pendiente.
