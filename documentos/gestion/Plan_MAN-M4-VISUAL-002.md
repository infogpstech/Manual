# Plan — MAN-M4-VISUAL-002

## Alcance
Corregir en `modulos/modulo4.html` la secuencia de contenido e imágenes de acuerdo con las páginas fuente 37 y 40–52. No modificar otros módulos, CSS global, JavaScript, botones, acordeones ni panel lateral.

## Respaldo
- HEAD de inicio: `98ddacc551f09a8e92b75ee6ad734085481332ee`.
- Blob previo de `modulos/modulo4.html`: `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55`.
- Copia exacta de respaldo: blob `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55`.

## Implementación
1. Cambiar el título 4.4.5 a «Higiene y limpieza»; conservar el texto de organización/recogida de herramientas y el checklist exigido por la fuente.
2. Colocar la advertencia de distribución antes de la extensión del arnés.
3. Ordenar el bloque de extensión, mapa, distribución/tendido y fotografía de ruta antes de la selección de cables.
4. Mover `m4_empalmes_escalonados.png` junto al contenido de calibres y añadir el triángulo amarillo al aviso de calibre 22, sin duplicar texto.
5. Reordenar las figuras de empalmes tipo T y encintado conforme a las páginas 49–50.
6. Mantener abierto el hallazgo de la secuencia fotográfica de la página 51 hasta identificar el medio original exacto; no recrear ni sustituir recursos.
7. Conservar los controles y la navegación existentes.

## Verificación
- Comparar el diff contra el blob de respaldo y confirmar que solo cambia el orden/ubicación de contenido e imágenes y el título/aviso señalados.
- Verificar rutas de imágenes, orden del DOM, conteo, etiquetas y ausencia de duplicados.
- Ejecutar QA focalizado M4 en los viewports disponibles y revisar el resultado. No declarar QA visual renderizado si no hay captura web verificable.
- Code review de alcance, semántica y estructura.

## Estado
Implementación aplicada en M4. Pendiente: localizar el recurso original de la secuencia de encintado de la página 51 y ejecutar QA renderizado de navegador. No cerrar la auditoría visual integral mientras ese recurso siga sin verificar.


### Implementación MAN-M4-VISUAL-002 — 2026-12-09

- HTML actualizado: `modulos/modulo4.html`; respaldo exacto previo: `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55`.
- El bloque de conexiones GV300 se adelantó para seguir a las figuras del arnés y preceder a la extensión.
- La advertencia de distribución se colocó antes de la extensión del arnés y del mapa de puntos.
- El apartado de distribución/tendido y la figura compuesta del recorrido se colocaron antes de la selección de calibres.
- La figura de empalmes escalonados se trasladó junto a la selección de cables; el aviso de calibre 22 ahora lleva el triángulo amarillo y no duplica la advertencia en el párrafo.
- Las figuras de empalme tipo T y encintado se reordenaron conforme a las páginas 49–50.
- El título 4.4.5 se ajustó a «Higiene y limpieza». Se conservan las referencias a organizar y recoger herramientas, así como el bloque 5 del checklist, porque aparecen en la fuente. El uso detallado de herramientas sigue en M5.
- No se modificaron CSS, JavaScript, botones, acordeones, panel lateral ni otros módulos.
- Pendiente explícito: la secuencia de imágenes de la página 51 no tiene todavía un recurso original inequívoco en la biblioteca; no se inventó ni sustituyó.
- QA visual de navegador aún no ejecutado en esta fase. Resultado estático/diff y referencias de imágenes se verifican antes del cierre.


### QA Chromium M4 — ejecución 48311976262 (2026-12-09)

- HTTP 200 en los siete viewports; cero imágenes rotas, cero alt ausentes, sin errores JS/consola reportados.
- El único fallo del informe fue la aserción obsoleta EXPECTED_IMAGE_COUNT=32: la implementación añadió el triángulo amarillo de la advertencia de calibre, elevando el total a 33. No se detectaron otras incidencias en el informe.
- La captura de escritorio mostró que image-layout.js agrupaba en una fila las figuras de calibres/empalmes escalonados y las tres fotos de encintado. Se establece data-image-layout="static" en esas cinco figuras para conservar la distribución vertical/secuencial de la fuente.
- Se actualiza el test focalizado para esperar 33 imágenes y validar explícitamente orden de páginas 42–50, ubicación del bloque GV300/advertencia y disposición estática.
- Resultado de esta ejecución: FAIL por expectativa de conteo desactualizada. Re-test pendiente.
- Respaldo del HTML: blob deae01b8aa70acb92b86186d3003e64b535300f4; respaldo del test: blob 27963484f2764f66695edf0e6e222bbd21f1695b.
