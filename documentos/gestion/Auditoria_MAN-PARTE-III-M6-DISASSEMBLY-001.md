# Auditoría — MAN-PARTE-III-M6-DISASSEMBLY-001

Fecha: 2026-12-06  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD de auditoría: `89f906966e5e0b827c7e98aaefda6db20958d836`  
Fuente: `documentos/fuentes/Manual Borrador_parte III.docx`, párrafos 174–177; candidatos de paridad 91–94.  
Destino: `modulos/modulo6.html`, §6.2 y §6.5.

## Hallazgos

1. **Localización de fijaciones (bloque 92 / párrafo 175).** M6 §6.2 ya indica localizar tornillos ocultos bajo tapas, alfombras o molduras, pero no conserva los ejemplos concretos de manijas, portavasos y otros accesorios ni la acción de retirar las tapas para exponer los tornillos. Cobertura parcial.
2. **Orientación y posición de piezas (bloque 93 / párrafo 176).** M6 organiza las piezas por orden y zona, pero no explicita que se debe conservar como referencia su orientación y posición original. Omisión confirmada.
3. **Registro fotográfico durante el desmontaje (bloque 94 / párrafo 177).** M6 §6.2 pide fotografiar la orientación de conectores cuando sea necesario; no extiende ese registro a la posición de paneles, clips y tornillos para facilitar el reensamble. Omisión confirmada.
4. **Lubricante en clips rígidos (bloque 89 / párrafo 172).** La fuente propone aplicar lubricante en aerosol. M6 §6.2 actualmente indica no aplicar lubricantes genéricos y consultar el método de liberación del fabricante. No se añadirá el aerosol como recomendación general porque contradice la restricción vigente y no se identifica un producto compatible. La discrepancia queda trazada; no se elimina ni altera la fuente original.

## Alcance mínimo propuesto

- Ampliar la inspección de fijaciones con los ejemplos de manijas, portavasos y accesorios.
- Añadir el registro de orientación/posición original y fotografías de referencia de piezas, clips y tornillos.
- No modificar estilos, imágenes, scripts, otros apartados ni la regla actual sobre lubricantes genéricos.

## Respaldo y riesgos

- Respaldo exacto previo de M6: blob `a5fc86155170e2c22e2f5e6087f539d6146df82d`.
- Riesgo bajo: ampliación textual en procedimiento de desmontaje.
- Riesgo de regresión: duplicar instrucciones fotográficas existentes o sugerir lubricantes incompatibles; el cambio debe mantenerse limitado a los puntos anteriores.

**Estado:** auditoría completada; implementación pendiente.


## Implementación y Code Review — 2026-12-06

- M6 §6.2: se añadieron los ejemplos de manijas, portavasos y accesorios al localizar fijaciones ocultas; se condicionó el uso de desarmador pequeño a tapas diseñadas para esa herramienta.
- M6 §6.5: se incorporó el registro previo de orientación/posición y las fotografías de paneles, clips y tornillos cuando sean necesarias.
- Comparación con respaldo exacto `a5fc86155170e2c22e2f5e6087f539d6146df82d`: dos reemplazos de texto; no se modificaron etiquetas, estructura, estilos, imágenes ni scripts.
- Revisión estructural estática: conteos de etiquetas div, p, li, ol, ul, button, section y figure sin cambios respecto del respaldo.
- Code Review focalizado: PASS. Las ampliaciones son coherentes con M5 (uso de herramientas adecuadas) y M6 (liberación gradual, documentación y almacenamiento).
- No se recomienda lubricante genérico; se conserva la advertencia vigente. No se realizó prueba visual en navegador/dispositivo; queda en Beta.

**Estado:** migración textual completada; Beta visual pendiente.
