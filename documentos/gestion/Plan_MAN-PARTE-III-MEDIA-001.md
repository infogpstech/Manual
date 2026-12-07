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
