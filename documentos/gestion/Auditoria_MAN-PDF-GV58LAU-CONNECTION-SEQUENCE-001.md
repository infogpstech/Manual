# Auditoría MAN-PDF-GV58LAU-CONNECTION-SEQUENCE-001 — advertencia de fusible y orden de conexión

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `be8e7ba907615eadfb008f8f0bd273d7978f2413`.
- Fuente: `Manual Borrador.pdf`, sección GV58LAU, página 13; texto extraído del artifact `fuentes-texto-trazabilidad`.
- Destino evaluado: M2, sección GV58LAU.

## Hallazgo

El PDF consolidado contiene una advertencia que no aparece en el DOCX Parte I ni en M2:

> «Esta unidad no cuenta con fusible aéreo, además en las versiones sin conector, asegurarse de conectar primero la terminal negativa del GPS antes de cualquier otra terminal.»

La advertencia se encuentra dentro del bloque GV58LAU, pero la tabla de pines inmediatamente posterior introduce el nombre «GV50Lau», discrepancia ya registrada en `Auditoria_MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001.md`.

## Evaluación de riesgo

- La ausencia de fusible en línea afecta la protección del circuito y no debe convertirse en recomendación para omitir una protección adicional sin validar especificación eléctrica y revisión exacta.
- El orden «terminal negativa primero» es ambiguo: la fuente no precisa con claridad si se refiere a terminales del arnés del GPS, al conector de la unidad o a los bornes de batería del vehículo. No se debe reinterpretar ni publicar como instrucción de conexión a batería.
- La secuencia puede entrar en conflicto con prácticas de seguridad eléctrica si se interpreta de forma distinta a la prevista por el fabricante.
- No hay ficha técnica OEM ni manual oficial GV58LAU en el repositorio que permita validar el texto. Las búsquedas internas de documentación adicional no encontraron una fuente primaria del fabricante.

## Decisión

**No migrar todavía a M2.** Conservar el hallazgo como candidato de omisión del PDF y solicitar validación con manual/ficha técnica oficial de la variante exacta, incluyendo versión con/sin conector, protección por fusible y secuencia de conexión. No inferir que el dispositivo carece de toda protección ni que debe conectarse primero a la batería negativa del vehículo.

## Estado

PENDIENTE DE VALIDACIÓN OEM. No se modificó contenido productivo.
