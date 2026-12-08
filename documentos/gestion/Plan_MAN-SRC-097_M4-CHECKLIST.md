# Plan de implementación — MAN-SRC-097 / checklist 8.8 M4

## Objetivo
Incorporar en M4 el checklist único de verificación post-instalación de Parte VII §8.8.

## Fuente
`documentos/fuentes/Manual Borrador_parte VII.docx`, blob SHA `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`. La extracción de `word/document.xml` confirma cinco bloques y 27 puntos.

## Cambios
1. Insertar el checklist después de las tres fotos de certificación y antes de la orientación de verificación final.
2. Conservar cinco bloques: pruebas manuales; dispositivo y componentes; reinstalación de paneles; inspección visual de paneles; herramientas y limpieza.
3. Conservar 27 puntos y condicionales «cuando aplique».
4. Ajustar únicamente las frases que podrían sugerir ocultamiento universal; no introducir ubicaciones concretas ni procedimientos nuevos.
5. Mantener un solo checklist final en M4, sin replicarlo en M3/M6/M8.

## Archivos
- Producción: `modulos/modulo4.html`.
- Auditoría: `documentos/gestion/Auditoria_MAN-SRC-097_M4-CHECKLIST.md`.
- Matriz: `documentos/gestion/Matriz_requisitos_instalacion_UX035.md`.
- Continuidad: `documentos/gestion/checkpoint.md`.
- Registro: `documentos/gestion/Registro_maestro_tareas_planes.md`, `documentos/gestion/CHANGESLOGS.md`.

## Respaldo
Blob previo M4: `5eca4e2c90b586d40a24008db90d7becca17d042`.

## Aceptación
- 27 puntos exactos en cinco bloques.
- El checklist aparece una sola vez en M4 y no se duplica en otros módulos.
- La redacción no prescribe ocultamiento ni ubicación universal.
- Los puntos condicionales conservan «cuando aplique».
- Auditoría, matriz, registro, changelog y checkpoint se actualizan en el mismo commit.

## Pruebas
Revisión estática del HTML, conteo 27 (6/6/5/5/5) y revisión de estructura. QA visual/responsive se ejecutará en la fase final, después de completar el resto de implementaciones.
