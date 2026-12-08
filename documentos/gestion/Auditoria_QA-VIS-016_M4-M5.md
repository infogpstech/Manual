# Auditoría de contenido — QA-VIS-016-M4/M5

## Alcance
Revisión textual focalizada de dos afirmaciones sobre métodos de empalme y medidas de herramientas en M4/M5. No es auditoría visual.

## Respaldo
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD previo: `540630a3d716cec86948e5e64def62d14aa7d737`.
- Blob previo M4: `2a677c59a1dca8d718e3c08489de54f5ebc740e0`.
- Blob previo M5: `ae29b7d36be2ba59419cd27842fb9293791b41ca`.
- Registro de origen: `documentos/gestion/Matriz_backlog_correctivo_M1-M12.md`, P2, QA-VIS-016-M4/M5.

## Hallazgos
1. M4 etiquetaba como «Norma Técnica» una recomendación que priorizaba el empalme Western Union. La evidencia disponible no acredita que ese método sea una norma universal ni que prevalezca sobre el procedimiento del fabricante.
2. M5 asociaba cubos de 5.5 mm a Ford Escape 2008–2012 y presentaba 7 mm/10 mm como medidas comunes. No se localizó respaldo verificable para esa asociación de modelo/año en las fuentes consultadas para esta tarea.

## Implementación
- M4: se sustituyó «Norma Técnica» por «Criterio de selección» y se aclaró que Western Union no es una norma universal ni reemplaza un procedimiento del fabricante.
- M5: se conservaron las familias de herramientas, pero se retiraron las medidas y la asociación específica a Ford Escape; la selección se condiciona a la fijación real y documentación del vehículo.

## Exclusiones
No se alteró la descripción de los empalmes Western Short ni se añadieron métodos de unión, medidas, calibres o especificaciones nuevas. No se modificaron procedimientos eléctricos.

## Verificación
Revisión estática de las dos sustituciones y de su contexto. Sin navegador ni QA visual.
