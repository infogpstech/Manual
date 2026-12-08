# Auditoría — MAN-CORR-C11
- Fecha: 2026-12-08. Fase 3 — M12 Dashcam JC371.
- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida, NO MODIFICAR.
- Archivos: `modulos/modulo12.html`, `assets/css/style.css`.
- Fuentes: Dashcam_JC371_Manual_v2.pdf pp.3,5,8,12; DOCX render pp.4,6,9,13. Evidencia visual artifact `16116716375`.

## Hallazgos
- **QA-VIS-081:** tabla de parámetros pertenece a 03 / Información de operación (PDF p.5/Word p.6), no al acordeón 2.1 Accesorios. Encabezados 01–06 se presentaban fuera de secuencia; reubicar sin cambiar valores.
- **QA-VIS-082:** los patrones LED web eran rojos para todos; fuente p.3/p.4 distingue rojo, verde, azul y blanco.
- **QA-VIS-083:** texto de pasos duplicaba marcadores ①①, ②② y ③③④④; fuentes p.8/Word p.9 no duplican.
- **QA-VIS-084:** pares de fotografías de pasos 1 y 3 deben ir en dos columnas desde tablet/escritorio y una columna en móvil.
- **QA-VIS-085:** web duplicaba captura 340×262, la ampliaba y repetía texto OCR «XC4000-07405Live VideoG4 Jing Gang Ao Gao Su». PDF p.12/Word p.13 muestran figura compuesta equipo + app. Retirar duplicado/OCR, agrupar equipo y captura en marco, limitar a 340 px.
- **QA-VIS-086:** 4.7 debe ir después de 4.6 y antes de las cuatro verificaciones.

## Implementación
Encabezados 01–06 y tabla reubicados; LED semánticos y cromáticos; marcadores duplicados retirados; pares fotográficos agrupados; figura celular única con marco/alt/caption y límite de 340 px; 4.7 movido después de 4.6. Valores de parámetros e instrucciones técnicas permanecen intactos.

## QA
Script `scripts/qa/m12-structure-visual.cjs` y job Chromium para 390/768/1366 px verifican orden, tabla, colores, numeración, composición, captura, imágenes/alt, overflow y errores JS/consola. Resultado pendiente.
