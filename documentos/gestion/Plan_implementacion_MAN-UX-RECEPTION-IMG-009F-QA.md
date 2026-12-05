# Plan QA — MAN-UX-RECEPTION-IMG-009F — legibilidad móvil del formulario

Fecha: 2026-12-03  
Rama: redesign/manual-ux-2026-11-30

## Hallazgo
- Recurso: assets/images/m3_formato_orden_trabajo_recepcion.webp, 1200×1031 px.
- En Chromium a 390 px, el contenedor muestra 308×265 px. Los campos y etiquetas pequeñas pierden legibilidad en la vista previa.
- No hay imagen rota ni alt ausente; el problema es de acceso al detalle, no de integridad del asset.

## Cambio propuesto
Añadir debajo de la vista previa un enlace accesible «Ver formulario ampliado» al mismo WebP original, con target=_blank y rel=noopener noreferrer. No editar ni redibujar el formulario y no modificar el texto técnico.

## Pruebas
1. Verificar href exacto y target seguro.
2. Abrir el enlace con Playwright y comprobar popup/HTTP 200 y que el contenido sea el WebP original.
3. Chromium M3 390/1366: enlace visible, foco teclado, sin overflow ni errores JS.
4. Comparación inversa: único cambio funcional es el enlace.


## Implementación — 2026-12-03
- En modulos/modulo3.html se añade el enlace «Ver formulario ampliado» debajo de la vista previa, apuntando al mismo WebP original.
- Atributos: target=_blank, rel=noopener noreferrer y aria-label descriptivo. No se modifica la imagen ni el texto técnico.
- Se amplía scripts/qa/navigation-manual.cjs con pruebas de enlace visible, atributos accesibles, apertura en popup, content-type image/webp y dimensiones 1200×1031.
- Backups: M3 blob 346443f3b66d5a981fe65b30f7b9004f885bc64a; script blob af219ab22cced139d88d802169071763f5f5b032.
- QA Chromium pendiente.


## Corrección de accesibilidad — 2026-12-03
- El run 47123754804 encontró dos violaciones serias label-content-name-mismatch en M3 (390/1366): el aria-label «Abrir el formulario…» no contenía el texto visible «Ver formulario ampliado».
- Se eliminará el aria-label redundante y se conservará el texto visible como nombre accesible nativo. El test Playwright comprobará el texto y que cualquier aria-label, si existe, incluya ese texto.
- Backups: M3 85a70a233bb11c0ed68ca42606d6e1a406c7288c; script df14e15148b60b40c1a4941fb41369f695b1f9d9.


## Corrección aplicada — nombre accesible nativo — 2026-12-03
- Se retira aria-label que no contenía el texto visible «Ver formulario ampliado»; el texto visible pasa a ser el nombre accesible.
- La aserción Playwright verifica texto, visibilidad real, tabIndex nativo, target/rel seguros y popup con WebP original 1200×1031.
- Backups: M3 85a70a233bb11c0ed68ca42606d6e1a406c7288c; script df14e15148b60b40c1a4941fb41369f695b1f9d9.
- Ejecutar nuevamente responsive, navegación y axe; resultado pendiente.


## Resultado final — 2026-12-03
- Navigation run 47125309976: 115/115 PASS; el enlace es visible, tabIndex nativo 0, texto «Ver formulario ampliado», target=_blank y rel=noopener noreferrer.
- Popup abre assets/images/m3_formato_orden_trabajo_recepcion.webp con content-type image/webp y tamaño natural 1200×1031.
- Responsive run: 67/67 PASS en 360/390/768/1366; 0 imágenes rotas, alt ausentes, overflow, errores JS o consola.
- axe-core: 0 violaciones/0 hallazgos críticos o serios; estado REVIEW por tres nodos incomplete (iframes M7, tablas M8/M10), cubiertos en lista Beta.
- Pages run 47125307949 SUCCESS. MAN-UX-RECEPTION-IMG-009F COMPLETADA.
