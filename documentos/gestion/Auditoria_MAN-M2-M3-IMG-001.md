# Auditoría visual — MAN-M2-M3-IMG-001

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD de inicio: `50e40ad8f08aae5533a5a9ace938948f220a0117`.
- Alcance: presentación responsive de imágenes en M2 y M3; correcciones prioritarias de M3 solicitadas por el responsable.
- Fuentes web: `documentos/fuentes/manual/manual.html`; auditoría previa M2 `Auditoria_imagenes_M2_MAN-IMG-M2-001.md`; auditoría visual previa M3 `Auditoria_MAN-M3-VISUAL-001.md`.
- Archivos inspeccionados: `modulos/modulo2.html`, `modulos/modulo3.html`, `assets/css/style.css`.
- Estado: auditoría estática de estructura y reglas CSS; la comparación visual renderizada de esta nueva tarea queda pendiente de captura web lado a lado y no se declara aprobada.

## Evidencia y estado de M2

- `modulos/modulo2.html`: 36 elementos `img`, 33 rutas únicas; las referencias inspeccionadas existen. La auditoría previa registra siete galerías de periféricos y 18 figuras con correspondencia contextual, además de QA responsive previo PASS en ocho anchos.
- Los grupos de imágenes de periféricos están diseñados como galerías y no deben alterarse por esta corrección.
- No se confirmó en esta inspección una nueva omisión de imágenes ni una causa concreta de scroll horizontal en M2. Se conserva el HTML/CSS de M2 y sus hallazgos pendientes previos (validación OEM de ubicaciones de micrófono y política de privacidad).
- Requisito de protección: cualquier regla nueva debe limitarse a clases de M3 y no modificar la galería `.m2-peripheral-gallery`, `.m2-peripheral-figure` ni las reglas globales de imágenes.

## Hallazgos M3

### MAN-M2-M3-IMG-001-A — grupo de materiales demasiado alto
- Archivo: `modulos/modulo3.html`, líneas aproximadas 63–71.
- Elementos: `m1_inspeccion_de_vehiculo_1.png`, `_2.png`, `_3.png`.
- Estado: cada figura usa un `.img-container` genérico; hereda `height:var(--manual-editorial-image-height)` (260 px) de `assets/css/style.css` y no tiene límite de altura específico.
- Riesgo: ocupa demasiado espacio vertical y puede producir una presentación desproporcionada para imágenes de apoyo.
- Requisito: conservar una figura por fila, ancho automático, altura reducida, `max-width:100%`, proporción original y sin contenedor/flujo horizontal.

### MAN-M2-M3-IMG-001-B — EPC como bloque independiente
- Archivo: `modulos/modulo3.html`, líneas aproximadas 253–264; CSS líneas 352–371 y 288–290.
- Estado: `EPC_CHECK.png` está dentro de `.dashboard-warning-layout__epc` y `.img-container.img-testigo-epc`; aunque el archivo tiene límite de 30 px de alto, el contenedor participa en una columna propia de la cuadrícula.
- Riesgo: el indicador se separa del texto que lo menciona y reserva espacio de layout que no corresponde a un icono inline.
- Requisito: insertar la imagen directamente en el párrafo de «Indicador EPC», sin `.img-container` ni wrapper; tamaño proporcional a la línea de texto, alineación vertical y sin exceder la altura de línea.

### MAN-M2-M3-IMG-001-C — figuras 14 y 15 sin escala de ancho completo
- Archivo: `modulos/modulo3.html`, líneas aproximadas 277–282.
- Elementos: `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png`.
- Estado: están en contenedores separados, pero heredan la altura fija de 260 px y ancho automático de la normalización global.
- Requisito: mantener cada figura en una fila horizontal independiente; la imagen debe ocupar el ancho disponible del contenido, mantener proporción (`height:auto`, `object-fit:contain`) y nunca crear desplazamiento horizontal.

## Dependencias y límites

- No modificar los documentos fuente ni la rama protegida `main`.
- No cambiar reglas globales de `.img-container`, `img`, `.image-sequence` o galerías M2.
- El icono EPC conserva su significado y texto; solo cambia su composición visual.
- No se elimina ni sustituye ninguna imagen.
- No se ha generado una captura Chromium nueva en esta fase de auditoría; no afirmar validación visual de producción sin ella.

## Respaldo Git previo a implementación

- `modulos/modulo3.html`: blob `987c66e9287149325077c7cd6f786e280efae248`.
- `assets/css/style.css`: blob `46a2b85a2c9b89d8ef5bb80ce91a067ef99f959f`.
- Los blobs anteriores son respaldos inmutables exactos del HEAD inicial y se utilizarán para comparar el diff.


## Implementación y revisión estructural — 2026-12-08

- `modulos/modulo3.html`: imágenes 1–3 con `.img-m3-materials`; imágenes 14–15 con `.img-m3-functions`; EPC_CHECK.png integrado en el párrafo «Indicador EPC» como imagen inline.
- `assets/css/style.css`: materiales con ancho automático y altura máxima 140 px; figuras 14–15 a ancho completo en filas separadas; EPC inline a 1em de alto.
- Se retiraron las reglas de cuadrícula EPC que dejaron de utilizarse. No se modificaron HTML de M2 ni reglas globales de imágenes o galerías.
- Revisión estructural: las cinco referencias objetivo permanecen; EPC queda en el párrafo y fuera de un contenedor; las figuras 14 y 15 permanecen en contenedores independientes.
- La captura visual lado a lado y Chromium móvil/escritorio aún no se han ejecutado; no se declara aprobación visual final.


## QA automatizado específico agregado

- Script: `scripts/qa/m3-image-layout.cjs`.
- Workflow: job `m3-image-layout-focused` en `.github/workflows/qa-visual-manual.yml`.
- Viewports: 320, 360, 390, 430, 768, 1024 y 1440 px.
- Aserciones: 3 materiales en filas independientes y ≤140 px; imágenes 14–15 a ancho de contenedor en filas separadas; EPC dentro del párrafo, sin wrapper y no más alto que la línea; cero overflow horizontal, imágenes rotas, alt ausente o errores JS/consola.
- Artefactos: capturas por viewport e informe JSON.
- Estado: prueba agregada, ejecución pendiente.


## Hallazgo adicional de QA y corrección

- Primera ejecución Chromium: FAIL por atributos `class` mal cerrados en los cinco contenedores nuevos. No se detectó overflow horizontal en ninguno de los siete viewports.
- EPC: cargó en los siete viewports; 16 px de alto frente a 26.4 px de line-height; dentro del párrafo y sin `.img-container`.
- Se corrigieron las comillas de cierre de los atributos. Repetición de QA pendiente.


## Causa raíz del apilado horizontal y corrección

- La segunda prueba Chromium encontró que el JavaScript `assets/js/image-layout.js` envolvía automáticamente cada grupo de dos o más contenedores consecutivos en `.image-sequence`, una galería horizontal con scroll interno. Por eso las figuras compartían la misma coordenada vertical aun cuando sus reglas CSS eran de bloque.
- Solución: los cinco contenedores objetivo llevan `data-image-layout="static"`; el algoritmo ahora omite esos elementos al formar grupos y los deja en el flujo vertical normal.
- El CSS ya había confirmado cero overflow de documento en los siete viewports. EPC pasó en todos: cargado, dentro del párrafo, sin wrapper y 16 px de alto frente a line-height de 26.4 px.
- Re-test Chromium pendiente para verificar que el opt-out mantenga cada figura en su propia fila.


## Resultado final de verificación — PASS

- Commit probado: `80c19f7f4b839467ca447f1eb878eb733225b00f`.
- M3 Chromium: 7 viewports (320, 360, 390, 430, 768, 1024, 1440), PASS; artifact `qa-m3-image-layout-427`, ID `16196508265`.
- Materiales 1–3: apilados en orden; alturas medidas entre 76 y 140 px según la proporción de cada recurso; ancho automático y sin ocupar artificialmente toda la fila.
- EPC: cargado y dentro del párrafo; altura 16 px, line-height 26.4 px; sin contenedor.
- Figuras 14–15: filas independientes; ancho igual al contenedor disponible, proporción preservada.
- Cero overflow horizontal en los siete anchos; cero imágenes rotas; cero atributos alt ausentes; cero errores JS/consola.
- M2 Chromium: PASS en 8 viewports; artifact `qa-m2-peripherals-427`, ID `16196108823`; 7 galerías, 18 figuras y cero overflow.
- Capturas inspeccionadas manualmente en móvil (390 px) y escritorio (1440 px).
- HTML5 conformance PASS y GitHub Pages deployment PASS.
- Estado de la tarea: cerrada. Esto no cierra la auditoría visual general de M3 ni los pendientes técnicos independientes del módulo.


## MAN-AUDIT-M1-M12-RESTART-001 — hallazgo de imágenes M2 (2026-12-08)

- El grupo inicial de modelos GPS reutilizaba \`m1_modelos_de_gps_y_sus_funciones_1.png\` en dos recortes CSS. El grupo se convertía en una secuencia horizontal: en 1440 px el CalAmp quedaba parcialmente fuera del contenedor; en 390 px aparecía solo la primera parte y el hint de desplazamiento.
- La reauditoría confirma que \`_1.png\` ya contiene GV55/GV100, GV300/GV300L/GV300N y CalAmp; \`_2.png\` contiene GMT100. La repetición no es necesaria para conservar el contenido.
- Se reemplaza el grupo de tres referencias por dos imágenes completas, sin recortes, en cuadrícula estática 2:1. Alt de la primera imagen actualizado para describir todos los modelos del compuesto.
- Se elimina CSS de recorte y se amplía Chromium para validar conteo exacto, carga, proporción, ausencia de secuencia/scroll y capturas enfocadas.


## MAN-AUDIT-M1-M12-RESTART-001 — segundo grupo de unidades (2026-12-08)

- Página 10 de la fuente HTML presenta GV300W, GV310LAU, GV58LAU y GV75W en un mismo bloque.
- La web tenía dos \`.img-container\` consecutivos (\`_3.png\` y \`_4.png\`) que se convertían en secuencia horizontal. En móvil aparecía el aviso de deslizar y el GV75W no quedaba visible junto al compuesto.
- Ambos recursos pasan a un segundo grupo estático \`.m2-models-overview\`, 2:1, completos y sin recorte. La misma prueba ahora valida los dos grupos de modelos.


## MAN-AUDIT-M1-M12-RESTART-001 — QA de proporción M2 (2026-12-08)

- Primer QA de dos grupos: 8 viewports; 5 pasaron todas las aserciones. Los 8 confirmaron cero overflow global e interno y carga de las cuatro imágenes.
- Fallos restantes: proporción del GV75W \`_4.png\` a 768/850/1440 px por \`width:100%\` junto con \`max-height:240px\`.
- Se cambia a \`width:auto; max-width:100%; height:auto; max-height:240px\` para conservar relación intrínseca y limitar altura sin estirar.
- Run \`48174686692\`, artefacto \`16224805532\`. Reejecución pendiente.


## Cierre M2 — MAN-AUDIT-M1-M12-RESTART-001 (2026-12-08)

- Páginas fuente HTML 9–13 contrastadas con el módulo web; grupos de modelos en páginas 9 y 10 corregidos.
- Se eliminaron los recortes front/rear y el scroll horizontal. Dos grupos estáticos 2:1, dos recursos completos por grupo; archivos \`_1.png\` a \`_4.png\` una sola vez.
- Capturas enfocadas 390/1440 revisadas: modelos GV55/GV100, GV300, GMT100, CalAmp, GV300W, GV310LAU, GV58LAU y GV75W visibles; sin recorte ni deformación.
- QA M2 run \`48175178327\`, job \`147863191320\`, artifact \`16223878738\`: PASS. Ocho viewports; cero overflow global/interno; 36 imágenes cargadas; 7 galerías; 18 figuras; cero errores.
- Error máximo de proporción: 0.000284. CSS conformance \`48175178461\` y HTML5 \`48175178414\`: PASS.
- No se modificaron las galerías de periféricos, los videos ni los QR.
- M2 queda cerrado. Siguiente módulo: M3, auditoría visual desde la primera página fuente que le corresponde.


## MAN-M3-VIS-RESTART-001 — recortes de páginas fuente (2026-12-08)

- El alcance M3 comienza en la página fuente 23; páginas 14–20 corresponden a M5 («Seguridad y herramientas»), confirmado en \`modulo5.html\` y \`integrar_herramientas_m5.py\`.
- El M3 web conserva cuatro imágenes como SVG inline recortados de páginas completas: dos de \`manual023.png\` (recepción) y dos de \`manual034.png\` (probador de línea).
- Los originales de probador están en Word Parte III: \`image19.png\` = brillo tenue/izquierda; \`image18.png\` = brillo intenso/derecha.
- Fotos originales de recepción p.23 pendientes de localizar en medios Word Parte II. Se añade extracción completa verificada con artifact \`parte-ii-media-full\`.
- Reporte previo M3: run \`48162724041\`, artifact \`16217406698\`, sin errores técnicos ni overflow; la reauditoría visual detecta el incumplimiento de no recortar imágenes fuente.
