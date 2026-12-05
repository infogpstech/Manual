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
