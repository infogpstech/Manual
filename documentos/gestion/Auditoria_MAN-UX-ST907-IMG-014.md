# Auditoría — MAN-UX-ST907-IMG-014, correspondencia de imagen del arnés M11

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`.
- Módulo: `modulos/modulo11.html`, sección 11.2 «Alimentación y asignación de pines».
- Respaldo exacto de M11: blob `582d4efd6328fbd3798a626bc1bced54266d6ec9`.

## Evidencia fuente

- DOCX `GPS Tracker ST.docx`, medio `image2.jpeg`, 500×500, SHA-256 `a90f2e57436920630ca3b0ddd428b21c1d7c8cd6ebc11bc5428485c14a2f7934`: muestra la unidad ST-907 junto con el arnés y sus conductores.
- Asset gráfico ya presente en el repositorio: `assets/images/imagen st907_referencia_arnes2.png`, blob `e8e377577aaefe415655c080b823f43d1dadead9`, 2155×1450; representa el conector y los conductores con referencias visuales de pin/color. Sus referencias de pin/color coinciden con el apartado fuente; el pin 87a continúa descrito explícitamente en la tabla HTML.
- PDF `GPS_Tracker_ST.pdf`, página 1, contiene una fotografía del arnés/conector y una figura con asignación de pines; ambas corresponden al apartado de conexiones.
- En M11, la figura publicada como `st907_referencia_arnes.webp` muestra la unidad GPS, pero no el arnés que describe su alt y pie de figura. El diagrama ya existente `imagen st907_referencia_arnes2.png` sí representa el arnés y corresponde a la sección 11.2.
- La tabla HTML de pines 86/85/30/87a permanece separada y no se modifica en esta tarea.

## Hallazgo y alcance

Existe una discrepancia entre la figura publicada y su descripción: el recurso actual muestra solo la unidad, mientras que el alt y el pie indican unidad y arnés. La fuente DOCX contiene una imagen que representa ambos elementos.

Se sustituye únicamente el `src` por el diagrama existente `../assets/images/imagen%20st907_referencia_arnes2.png`; se ajustan alt y pie para describir el diagrama real. No se añaden bytes ni se modifica el texto técnico, tabla de pines o posición.

## Validación

- Comparar visualmente el diagrama existente con el medio DOCX y el contexto PDF.
- Confirmar integridad de la imagen, ruta, dimensiones y referencia única.
- Comparar M11 contra el blob de respaldo y revisar que el único cambio HTML sea el `src`.
- Ejecutar QA responsive, navegación y axe; revisar Pages si existe workflow asociado.


## Implementación
- M11 §11.2 ahora utiliza el diagrama existente `imagen st907_referencia_arnes2.png` en lugar de la fotografía de la unidad.
- Alt actualizado a «Diagrama del arnés ST-907 con referencias de pin y color.» y pie a «Diagrama de conexiones del arnés ST-907».
- La tabla de pines y el texto técnico permanecen intactos. QA pendiente.


## Ajuste de presentación detectado en QA visual
- La primera ejecución midió el diagrama a solo 86 px de ancho en viewport 390 porque estaba como hijo flex de `.warning-box`.
- Se reubica la figura como elemento independiente inmediatamente después del cuadro de advertencia, conservando orden, alt, pie, ruta y bytes del asset. Se busca que aproveche el ancho disponible.
- Nueva comparación y QA requeridos.


## Code Review y QA final (2026-12-04)
- Comparación inversa y Code Review favorables: el cambio de producción en M11 se limita a la referencia visual, su alt/pie y su ubicación fuera del contenedor flex de advertencia. La tabla de pines y el texto técnico no cambian.
- QA run `47365727349`: responsive 84/84 PASS, 0 fallos; navegación/teclado 156/156 PASS; axe 26 escaneos, 0 violaciones y 0 hallazgos fatales.
- M11 axe: 0 violaciones y 0 incomplete en 390 y 1366 px.
- M11 responsive: sin imágenes rotas, alts ausentes, errores de página ni overflow horizontal. El diagrama se muestra a 308×234 px en 390, 670×478 px en 768 y 914×538 px en 1366.
- axe global mantiene REVIEW por 7 comprobaciones incomplete en M2, M7, M8, M10 y M12; no son violaciones confirmadas.
- GitHub Pages build/deploy SUCCESS para el commit funcional.
- MAN-UX-ST907-IMG-014 completada para implementación y QA automatizado.
