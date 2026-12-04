# Auditoría — MAN-UX-ST907-IMG-014, correspondencia de imagen del arnés M11

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`.
- Módulo: `modulos/modulo11.html`, sección 11.2 «Alimentación y asignación de pines».
- Respaldo exacto de M11: blob `582d4efd6328fbd3798a626bc1bced54266d6ec9`.

## Evidencia fuente

- DOCX `GPS Tracker ST.docx`, medio `image2.jpeg`, 500×500, SHA-256 `a90f2e57436920630ca3b0ddd428b21c1d7c8cd6ebc11bc5428485c14a2f7934`: muestra la unidad ST-907 junto con el arnés y sus conductores.
- PDF `GPS_Tracker_ST.pdf`, página 1, contiene una fotografía del arnés/conector y una figura con asignación de pines; ambas corresponden al apartado de conexiones.
- En M11, la figura publicada como `st907_referencia_arnes.webp` muestra la unidad GPS, pero no el arnés que describe su alt y pie de figura. La imagen fuente DOCX sí coincide con la descripción prevista.
- La tabla HTML de pines 86/85/30/87a permanece separada y no se modifica en esta tarea.

## Hallazgo y alcance

Existe una discrepancia entre la figura publicada y su descripción: el recurso actual muestra solo la unidad, mientras que el alt y el pie indican unidad y arnés. La fuente DOCX contiene una imagen que representa ambos elementos.

Se propone incorporar la imagen original `image2.jpeg` como `assets/images/st907_unidad_arnes.jpeg` y cambiar únicamente el `src` de la figura de M11 para que apunte al nuevo asset. Se conservan alt, pie, posición, tabla de pines y texto técnico.

## Validación

- Comparar visualmente el asset nuevo con el medio DOCX y el contexto PDF.
- Confirmar integridad de la imagen, ruta, dimensiones y referencia única.
- Comparar M11 contra el blob de respaldo y revisar que el único cambio HTML sea el `src`.
- Ejecutar QA responsive, navegación y axe; revisar Pages si existe workflow asociado.
