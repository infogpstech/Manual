# Tareas activas — continuación 35

Repositorio: infogpstech/Manual  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (NO MODIFICAR).

## MAN-ELECTRICAL-CONTENT-102 — M3 §3.1.3 / validación de figura de área de trabajo (2026-12-05)
- **Estado:** PARIDAD TEXTUAL PRESENTE; VALIDACIÓN VISUAL PENDIENTE.
- **Fuente:** `Manual Borrador_parte II.docx`, encabezado en párrafo 224 y figura `word/media/image16.png` en párrafo 226; SHA-256 `61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad`, 1,751,641 bytes.
- **Trazabilidad:** artifact `15933674195`, run `47522657129`. El TSV registra índice de párrafo 240 para la misma figura; la diferencia de indexación queda documentada.
- **Destino:** `modulos/modulo3.html`, §3.1.3; figura actual `assets/images/m3_aseguramiento_area_trabajo.webp`, blob `1d18362f106989747527ef2bc2da527ad0391a1b`, 163,410 bytes.
- **Hallazgo:** M3 contiene las cinco verificaciones textuales de preparación del área. No se dispone del binario individual de la figura fuente dentro del artefacto pequeño de trazabilidad, por lo que no puede afirmarse que la figura WebP sea visualmente equivalente.
- **Restricción de memoria:** no descargar el ZIP completo `fuentes-extraidas` (181,774,337 bytes) para recuperar una sola imagen. Buscar extracción selectiva del DOCX o artefacto ligero.
- **Acción:** recuperar solo image16.png y comparar visualmente contra el WebP publicado; si existe diferencia confirmada, abrir corrección separada con backup/diff/Code Review. No recrear ni sustituir la figura por inferencia.
- **Auditoría:** `Auditoria_MAN-ELECTRICAL-CONTENT-102-M3-V3-IMG-001.md`.
- **Plan:** `Plan_MAN-ELECTRICAL-CONTENT-102-M3-V3-IMG-001.md`.
- **Pruebas realizadas:** inspección estática del HTML y metadatos de fuente/asset. Comparación visual pendiente; no simulada.
- **Siguiente:** resolver extracción selectiva de image16.png; después continuar con la siguiente brecha fuente no bloqueada, sin reabrir lotes ya completados.
