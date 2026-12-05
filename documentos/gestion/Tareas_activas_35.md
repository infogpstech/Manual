# Tareas activas — continuación 35

Repositorio: infogpstech/Manual  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (NO MODIFICAR).

## MAN-ELECTRICAL-CONTENT-102 — M3 §3.1.3 / validación de figura de área de trabajo (2026-12-05)
- **Estado:** VALIDACIÓN DE FIGURA COMPLETADA; ACEPTACIÓN PRÁCTICA/RESPONSIVE BETA PENDIENTE.
- **Fuente:** `Manual Borrador_parte II.docx`, encabezado en párrafo 224 y figura `word/media/image16.png` en párrafo 226; SHA-256 `61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad`, 1,751,641 bytes.
- **Trazabilidad:** artifact `15933674195`, run `47522657129`. El TSV registra índice de párrafo 240 para la misma figura; la diferencia de indexación queda documentada.
- **Destino:** `modulos/modulo3.html`, §3.1.3; figura actual `assets/images/m3_aseguramiento_area_trabajo.webp`, blob `1d18362f106989747527ef2bc2da527ad0391a1b`, 163,410 bytes.
- **Hallazgo y resultado:** M3 contiene las cinco verificaciones textuales. La extracción selectiva obtuvo el PNG original con SHA/tamaño exactos; la comparación visual confirmó los cinco bloques, textos, iconos, fotografías, marca y orden con el WebP publicado. No se detectan omisiones ni añadidos.
- **Restricción de memoria:** no descargar el ZIP completo `fuentes-extraidas` (181,774,337 bytes) para recuperar una sola imagen.
- **Acción ejecutada:** se instrumenta el workflow existente para extraer directamente `word/media/image16.png` desde el DOCX y publicar un artifact dedicado de 1.75 MB. La extracción se ejecutará en el push documental con etiqueta `[parity-only]`, que omite integradores productivos.
- **Pendiente:** verificar resultado CI, hash y tamaño; descargar solo el artifact selectivo y comparar visualmente contra el WebP publicado. No recrear ni sustituir la figura por inferencia.
- **Auditoría:** `Auditoria_MAN-ELECTRICAL-CONTENT-102-M3-V3-IMG-001.md`.
- **Plan:** `Plan_MAN-ELECTRICAL-CONTENT-102-M3-V3-IMG-001.md`.
- **Pruebas realizadas:** workflow `47561905399` SUCCESS; artifact selectivo `15950236500`; SHA-256/tamaño verificados; cotejo visual fuente→WebP completado. Sin cambios productivos.
- **Siguiente:** continuar la siguiente actividad editorial/UX no bloqueada; mantener aceptación responsive y práctica real como Beta independiente.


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


## MAN-MEDIA-FUEL-IGNITION-001 — image17 Parte V / cotejo selectivo
- **Estado:** extracción e inspección visual completadas; image17 permanece excluida por correspondencia OEM/variante no demostrada.
- **Fuente:** `Manual Borrador_parte V.docx`, `word/media/image17.png`, índice 151; 1,105,773 bytes; SHA-256 `f1c89c5d4dc981ccd2d375139a0dacc01bce748d80de321da736fad4d3ecd131`.
- **Hallazgo previo:** fotografía de caja de fusibles en contexto Ford Territory 2025; no se ha demostrado que la variante fotografiada corresponda exactamente a la tabla image15 y al esquema image16.
- **Acción:** workflow extrae solo el PNG y publica artifact `parte-v-image17-selectiva`; el commit usa `[parity-only]` para omitir integradores productivos.
- **Criterio:** inspeccionar la fotografía y el texto/contexto fuente; mantener excluida si la identificación de variante no es demostrable. No publicar por inferencia.
- **Plan:** `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE19-PARTEV-BOMBA-IGNICION.md`; **Auditoría:** `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE18-PARTEV-FUSIBLES.md`.
- **Resultado:** run `47562251079` SUCCESS; artifact `15951310143`; PNG 1,105,773 bytes, 755×947 px, SHA-256 coincidente. La foto muestra una caja de fusibles/relés y flecha naranja, pero no identifica de forma legible vehículo, variante o referencia de caja. El encabezado contextual Ford Territory 2025 no demuestra por sí solo la correspondencia exacta con image15/image16.
- **Decisión:** mantener excluida. No se modifica M7 ni se publica la fotografía por inferencia. Reconsiderar solo con evidencia OEM/identificación verificable.


## MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001 — cotejo de figura M3 §3.1.5
- **Estado:** COTEJO VISUAL COMPLETADO; recurso M3 fiel a la fuente. Sin cambios productivos; Beta responsive/práctica pendiente.
- **Fuente:** Parte II DOCX, §V.4, párrafo 234; `word/media/image17.png`; 9,103,894 bytes; SHA-256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`.
- **Destino:** `modulos/modulo3.html`, §3.1.5; `assets/images/m3_protocolo_inspeccion_visual_interior.webp`.
- **Hallazgo:** el HTML cubre componentes, pertenencias y evidencia fotográfica. El contexto de la figura registra cuatro pasos asociados a inspección/preparación; falta cotejo visual para confirmar correspondencia y evitar confusión con §3.1.6/V.5.
- **Criterio:** no cambiar producción hasta inspeccionar el PNG original; mantener instrucciones Smart Key sujetas al fabricante.
- **Auditoría:** `Auditoria_MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001.md`.
- **Plan:** `Plan_MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001.md`.
- **Instrumentación:** workflow añade extracción aislada de Parte II image17, validación de SHA-256/tamaño y artifact `parte-ii-image17-selectiva`; ejecutar mediante commit `[parity-only]`.
- **Siguiente:** revisar resultado y comparar visualmente el PNG original con el WebP M3.


## MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001 — figura de identidad del vehículo
- **Estado:** auditoría completada; extracción y cotejo visual pendientes.
- **Fuente:** Parte II DOCX §V.2, párrafo 219; `word/media/image15.png`; 1,386,998 bytes; SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`.
- **Destino:** M3 §3.1.6.1; `m3_identificacion_vehiculo.webp` (blob `95cf1e1c30e5e83c949f73a2da30f256ef61b82c`).
- **Alcance:** comparar campos, textos, iconos, orden y datos de ejemplo. No añadir requisitos ni modificar producción antes del cotejo.
- **Auditoría:** `documentos/gestion/Auditoria_MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001.md`; **Plan:** `documentos/gestion/Plan_MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001.md`.
- **Instrumentación:** workflow añade extracción aislada y artifact `parte-ii-image15-selectiva`, con validación estricta de tamaño/SHA; activar mediante `[parity-only]`.
- **Siguiente:** revisar artifact y cotejar con el WebP publicado.


## MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001 — identidad del vehículo
- **Estado:** EXTRACCIÓN Y COBERTURA SEMÁNTICA VERIFICADAS; COTEJO VISUAL PENDIENTE.
- Workflow `47563230602` SUCCESS; artifact `15950883092`; PNG 1,386,998 bytes, SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`.
- La fuente muestra seis datos (marca, modelo, color, año, placa y VIN) y la regla de comparar orden/documentación con el vehículo físico, reportando discrepancias. El bloque M3 y su alt cubren los seis campos y la detención/registro/reporte previo a intervenir.
- No se pudo recuperar el WebP destino para cotejo gráfico; no se afirma coincidencia de iconos, orden visual ni datos de ejemplo. Sin cambios productivos.
- Auditoría/plan actualizados. **Siguiente:** recuperar el binario WebP y completar comparación lado a lado; después avanzar V.5–V.8.


## 2026-12-05 — inicio Parte II V.5 / procedimiento de encendido
- Se registra auditoría/plan para cotejar siete figuras originales (image18–image24) con M3 §3.1.6.
- Se añade extracción selectiva con validación estricta de bytes/SHA-256 y artifact dedicado. Sin cambios productivos.


## MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001 — procedimiento de encendido
- **Estado:** AUDITORÍA/PLAN Y EXTRACCIÓN SELECTIVA INSTRUMENTADOS; CI y cotejo visual pendientes.
- Fuente: Parte II DOCX §V.5, párrafo 239 y párrafos 241–245; image18.wmf, image19.png, image20.jpeg, image21.emf, image22.jpeg, image23.png, image24.jpeg.
- Destino: M3 §3.1.6, procedimiento de encendido.
- Alcance: verificar secuencia mecánica/Smart Key, testigos y registro posterior; revisar procedencia y marcas de agua. No universalizar procedimientos Smart Key ni requisitos de embrague.
- Auditoría: `Auditoria_MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001.md`; Plan: `Plan_MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001.md`.
- Siguiente: validar CI, descargar artifact selectivo y cotejar cada figura antes de cualquier cambio productivo.


### Incidencia de instrumentación V.5 (2026-12-05)
- Los runs `47571712792` y `47571842258` fallaron antes de crear jobs; no existe artifact V.5. Se retira el bloque de workflow añadido y se restaura la versión anterior válida.
- No se han validado ni descargado las siete figuras. Mantener tarea abierta y rediseñar la extracción.
