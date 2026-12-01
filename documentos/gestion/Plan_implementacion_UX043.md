# Plan UX043 — corregir ordinal de revisión de herramientas en M3

**Tarea:** MAN-UX-AUD-037  
**Checkpoint de inicio:** MAN-CP-UX-AUD-037-START  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 04c9520d7ba312eb175de540c21ed3f1f065070e

## Fuente primaria
Manual Borrador.pdf, página impresa 30: 9.1 «Condiciones Generales del Interior» y 9.2 «Revisión de Herramientas».

## Hallazgo
M3 presenta «I. Condiciones Generales del Interior» y después «III. Revisión de Herramientas». Falta el ordinal II. El segundo subapartado de la fuente confirma que la numeración correcta es II.

## Alcance
Reemplazar únicamente el texto «III. Revisión de Herramientas» por «II. Revisión de Herramientas». Mantener el texto descriptivo, posición, estructura, IDs, atributos, imágenes, CSS, JS y navegación.

## Respaldo
Copia exacta de modulos/modulo3.html en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-037/modulos__modulo3.html. Blob original: 872a952e33f6ddd63cdeb271bdc863b09f134190.

## Pruebas
- Comparación inversa contra respaldo: retirar el cambio debe restaurar byte por byte el archivo original.
- Confirmar orden I/II y presencia única del encabezado II.
- Validar IDs únicos y etiquetas HTML balanceadas.
- Code Review estático; no afirmar QA de navegador ni Beta.
