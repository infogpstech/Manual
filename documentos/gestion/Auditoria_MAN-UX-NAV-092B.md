# Auditoría inicial — MAN-UX-NAV-092B, TOC interno de M3

- Fecha: 2026-12-04.
- HEAD: `f20c4c96045b1e0bad1fd7b0c9ec8c05749f1921`; rama `redesign/manual-ux-2026-11-30`.
- Alcance: añadir cobertura runtime específica a la suite de navegación para los enlaces internos de M3 ya implementados.
- No se modificará la navegación de producción en esta subfase; solo el test `scripts/qa/navigation-manual.cjs`.

## Archivos auditados
- `scripts/qa/navigation-manual.cjs`, SHA `8ff8c3f3eafd662d2162b3fcf21dd7aea974f242`, 19,353 caracteres. Ya prueba menú, búsqueda, deep links de primer acordeón M1–M12, paginación, formulario ampliado y teclado; no valida el sub-TOC específico de M3.
- `assets/js/navigation.js`, SHA `6b4c410c1bd7e3907e6f3bade6660d0c64bac22b`. Construye `.toc-sublist` para M3 a partir de headings h2/h3/h4 con id y data-toc-label; `navigateToHash` abre el panel ancestro antes del scroll.
- `modulos/modulo3.html`, SHA `7604d76307f9be1e535455397e0528713b431339`. Tiene 12 headings etiquetados dentro del panel (10 h2 y 2 h3) que deben aparecer en el sub-TOC; la cifra antigua de diez enlaces no refleja el HTML actual.
- `assets/css/style.css`, SHA `92ea3ae1f91dc11f5332fb890a6c32c83a61618d`. Ya contiene reglas `.toc-sublist`; no requiere cambio para esta prueba.

## Hallazgos
1. La funcionalidad de producción estática existe, pero la suite actual no verifica que los 12 enlaces internos se generen con destino único y etiqueta correcta.
2. La suite no prueba específicamente que un enlace de sub-TOC abra el panel M3 y sitúe el hash en el heading hijo.
3. El conteo registrado históricamente como diez subenlaces está desactualizado: el selector de producción incluye 12 headings con IDs/data-toc-label.

## Dependencias e impacto
- Depende de M3, navigation.js, estilos del sub-TOC y servidor local del workflow.
- Un fallo impediría cerrar MAN-UX-NAV-092; no afecta el contenido del manual.
- No se detecta necesidad de modificar el código de producción.

## Respaldo
- Copia exacta del test almacenada como Git blob no referenciado: `8ff8c3f3eafd662d2162b3fcf21dd7aea974f242`.
- No se versiona un archivo temporal de respaldo.


## Resultado parcial de QA — run 47338830681
- Code Review del diff: solo se agregan 20 líneas al test de navegación; sin cambios en producción ni en las suites existentes.
- Chromium navegación/teclado: SUCCESS, 156/156 comprobaciones PASS.
- Sub-TOC M3: 12/12 enlaces generados; 12 IDs únicos, orden y etiquetas coinciden con los headings fuente; el primer enlace en móvil y el último en tablet abren M3, conservan hash, muestran heading y expanden panel.
- axe-core: job SUCCESS; reporte pendiente de inspección final, no se declara accesibilidad global.
- Responsive job del mismo run continúa en ejecución al registrar este checkpoint. No cerrar aún hasta resultado final de workflow.


## Resultado final de QA — MAN-UX-NAV-092B (2026-12-04)
- Workflow QA run `47338830681`: SUCCESS.
- Navegación/teclado: `156/156 PASS`. Sub-TOC M3: 12/12 enlaces, IDs únicos, orden y etiquetas iguales a la fuente. Primer sublink probado en móvil y último en tablet: hash correcto, heading visible y panel expandido.
- Responsive: `83 ejecuciones PASS, 0 incidencias`.
- axe-core: `0 violaciones`, 0 hallazgos críticos/serios; M3 sin incomplete en 390/1366. El informe global conserva REVIEW por incomplete en M2/M7/M8/M10/M12; no declarar accesibilidad global cerrada.
- Pages del commit de test `ceea1df5bc01ba70e0c716aad81701f73d2db155`: run `47338830193` SUCCESS.
- Code Review: 0 blocking, 0 non-blocking y 0 nitpicks; el diff solo amplía la suite de pruebas.
- Estado: sub-TOC M3 validado en Chromium y tarea de prueba cerrada. Lector de pantalla sigue pendiente de Beta manual.
