# Tareas activas — continuación 36

Repositorio: infogpstech/Manual  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (NO MODIFICAR).

## MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001 — Parte I a M2
- **Estado:** MIGRACIÓN TEXTUAL IMPLEMENTADA; inspección visual y validación OEM pendientes.
- **Fuente:** `documentos/fuentes/Manual Borrador_parte I.docx`, blob `49f85292df0ae2eabe6e7ec538f9025ef462ce84`; tabla 4 del apartado GV58LAU, extracción run `47522657129`, artifact `15933674195`.
- **Hallazgo:** M2 ya enumeraba blanco/ignición, rojo/positivo, negro/negativo, naranja/pánico, amarillo/apertura y verde/bloqueo; faltaba el rango 8–32 V que la tabla fuente asocia al positivo rojo.
- **Implementación:** se añade el rango al elemento «Rojo» en M2, limitado al bloque GV58LAU y acompañado de confirmación obligatoria en etiqueta/ficha técnica de la revisión exacta.
- **Ambigüedad de origen:** el párrafo 373 introduce la tabla como «GV50Lau», mientras el encabezado/contexto identifica GV58LAU. Se conserva la discrepancia y no se presume equivalencia.
- **Respaldo exacto:** blob previo de M2 `0273c2f491102fe0b8b45c172f0004f8bc6d76e1`.
- **Auditoría:** `Auditoria_MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001.md`; **Plan:** `Plan_MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001.md`.
- **Code Review:** focalizado, sin bloqueantes; una frase en un único elemento de lista.
- **Pendiente:** inspección visual móvil/escritorio y confirmación OEM del rango para la revisión física; no se declara prueba práctica.


## MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001 — conciliación textual
- **Estado:** COBERTURA TEXTUAL CONFIRMADA; cotejo visual pendiente.
- Fuente: Parte II DOCX, párrafos 248–259; run `47522657129`, artifact `15933674195`.
- Destino: M3, bloque de testigos del tablero/funciones eléctricas anterior a §3.1.7.
- V.6: siete categorías de testigos y registro de los que persisten tras el arranque ya están en M3.
- V.7: revisar componentes eléctricos, comunicar anomalías y registrarlas ya está en M3.
- V.8: revisar funciones disponibles y registrar anomalías ya está en M3.
- Medios fuente: image25/image26 y grupos duplicados image27=image29, image28=image30. Hashes y tamaños registrados en la auditoría.
- Auditoría/plan: `Auditoria_MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001.md` / `Plan_MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001.md`.
- **Siguiente:** cotejar visualmente los originales contra los recursos M3; no añadir texto redundante ni duplicar imágenes.
