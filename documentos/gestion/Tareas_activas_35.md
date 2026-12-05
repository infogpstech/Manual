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
- **Restricción de memoria:** no descargar el ZIP completo `fuentes-extraidas` (181,774,337 bytes) para recuperar una sola imagen.
- **Acción ejecutada:** se instrumenta el workflow existente para extraer directamente `word/media/image16.png` desde el DOCX y publicar un artifact dedicado de 1.75 MB. La extracción se ejecutará en el push documental con etiqueta `[parity-only]`, que omite integradores productivos.
- **Pendiente:** verificar resultado CI, hash y tamaño; descargar solo el artifact selectivo y comparar visualmente contra el WebP publicado. No recrear ni sustituir la figura por inferencia.
- **Auditoría:** `Auditoria_MAN-ELECTRICAL-CONTENT-102-M3-V3-IMG-001.md`.
- **Plan:** `Plan_MAN-ELECTRICAL-CONTENT-102-M3-V3-IMG-001.md`.
- **Pruebas realizadas:** inspección estática del HTML y metadatos de fuente/asset. Comparación visual pendiente; no simulada.
- **Siguiente:** resolver extracción selectiva de image16.png; después continuar con la siguiente brecha fuente no bloqueada, sin reabrir lotes ya completados.


## MAN-ELECTRICAL-CONTENT-102 — Parte III §2.6–2.8 / configuración de relé (2026-12-05)
- **Estado:** EXCLUIDO POR DEPENDENCIA OEM/VARIANTE; decisión documental completada.
- **Fuente:** `Manual Borrador_parte III.docx`, párrafos 241–294; artifact `15933674195`, run `47522657129`.
- **Hallazgo:** la fuente propone una topología 30/87a, puente 30–85 y salidas específicas GV300/GV58LAU; después introduce una excepción Mitsubishi L200 2025 con llave que elimina ese puente y requiere alimentación de bobina independiente.
- **Decisión:** no publicar asignaciones de pines, puentes ni colores como reglas generales. El bloque requiere identificación exacta del GPS/arnés, relé y variante de vehículo, además de diagrama OEM y validación técnica.
- **Destino:** M7 §7.5 ya establece que el método debe seleccionarse por arquitectura y documentación específica, sin procedimiento universal. No se modifica producción ni se duplica contenido.
- **Auditoría:** `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE31-PARTEIII-RELAY.md`.
- **Plan:** `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE31-PARTEIII-RELAY.md`.
- **Pruebas:** cotejo de fuente y contraste estático con M7 §7.5; no aplican pruebas de código al no haber cambios.
- **Siguiente:** resolver extracción selectiva de la figura M3 §3.1.3 pendiente y continuar con la siguiente brecha no bloqueada.
