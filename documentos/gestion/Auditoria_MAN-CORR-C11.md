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


## 4. Diagnóstico de primera ejecución QA — 2026-12-08
- Run `47985431778`, job `147204603772`, artifact `16135135034`: orden 01–06, tabla bajo 03, secuencia 4.6/4.7, numeración, pares fotográficos, figura celular, límite de 340 px, imágenes/alt y overflow PASS en 390/768/1366.
- Única incidencia: el test consultaba `table[aria-label]`, pero el `aria-label` pertenece al contenedor `div.table-scroll`. El HTML muestra 13 patrones LED distribuidos en rojo/verde/azul/blanco; el selector del test no encontraba los cuatro `th scope=rowgroup`.
- Corrección: apuntar a `div[aria-label*="Estados de los indicadores LED"] table tbody th[scope="rowgroup"]`. No se modifica la tabla ni sus datos.
- Repetición Chromium pendiente.


## 5. Revisión visual de evidencia — tabla LED móvil
La captura M12 móvil (artifact `16135220043`) mostró que la tabla de cuatro columnas se comprimía demasiado y partía palabras en varias líneas, aunque no había overflow de página. Se añade ancho mínimo de 760 px al elemento table dentro del contenedor horizontal desplazable. El usuario puede desplazar la tabla en móvil/tablet y el documento mantiene ancho de viewport.


## 6. Accesibilidad detectada en axe-core — 2026-12-08
El primer escaneo M12 (run 47985648910, artifact 16135180521) encontró:
- `heading-order` moderada: los títulos principales 01–06 usaban h3 después del h1 del módulo. Se elevan a h2; los subtítulos 4.1 y 4.7 permanecen h3.
- `color-contrast` seria: figcaption dentro del marco de teléfono heredaba gris oscuro sobre fondo oscuro. Se fija color claro #f9fafb.
- `aria-prohibited-attr` quedó como incompleto, no violación: 13 patrones LED usaban aria-label en span genérico. Los patrones son decorativos porque color/estado ya están en celdas semánticas; se cambia a aria-hidden=true y se elimina aria-label.
- Se oscurece el verde LED a #15803d para mantener contraste legible.


## 7. Verificación de ancho de tabla LED
El primer ajuste añadió min-width:760px, pero la primera versión del test no incluía las métricas de ancho en el objeto reportado. Se corrige la aserción para registrar ancho de tabla/wrapper y exigir scroll interno a 390/768 px; no basta con que la página no desborde.
