# Plan — MAN-UX-ST907-IMG-014

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

1. Inspeccionar M11 y el medio fuente DOCX/PDF: completado.
2. Registrar respaldo exacto M11 y SHA-256 del medio fuente: completado.
3. Reutilizar el diagrama ya existente `assets/images/imagen st907_referencia_arnes2.png` (2155×1450; blob `e8e377577aaefe415655c080b823f43d1dadead9`).
4. Actualizar el `src`, alt y pie de la figura de la sección 11.2 para que describan el diagrama del arnés; conservar posición y tabla de pines.
5. Comparar el diff con el respaldo y verificar ruta, dimensiones e integridad del asset existente.
6. Code Review y QA responsive/navegación/axe.
7. Actualizar tarea, auditoría, changelog y checkpoint con resultados; continuar con los demás medios de la matriz global.


## Implementación
- Completada: M11 §11.2 referencia el diagrama existente del arnés, con alt y pie descriptivos. No se añadieron ni modificaron archivos de imagen.
- Pendiente: Code Review final y QA responsive/navegación/axe.


## Ajuste responsive
- El QA visual detectó que la imagen se reducía a 86 px de ancho al estar dentro del contenedor flex de advertencia.
- La figura se mueve fuera del `.warning-box` y queda inmediatamente debajo, dentro del mismo bloque de contenido. No se altera la tabla ni el texto.
- Volver a validar los cuatro viewports.


## Cierre
- Revisión visual confirmó escala adecuada del diagrama tras separarlo del contenedor flex: 308×234 px (390), 670×478 px (768) y 914×538 px (1366).
- Responsive 84/84 PASS; navegación 156/156 PASS; axe 26 escaneos sin violaciones ni hallazgos fatales; M11 sin incomplete.
- Pages build/deploy SUCCESS. Code Review favorable.
- Tarea cerrada para implementación y QA automatizado.
