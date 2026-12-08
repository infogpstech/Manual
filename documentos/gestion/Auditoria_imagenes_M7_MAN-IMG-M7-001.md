# Auditoría de imágenes y QR — M7 (en curso)

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Archivo inspeccionado: `modulos/modulo7.html`, blob `8f562ccfed3e1e4bb3dc873c98211face7cdd410`.
- Fase: verificación de imágenes módulo por módulo, posterior a migración.
- Estado: **PARCIAL / EN CURSO**. No se modificó HTML, CSS, JavaScript ni recursos.

## Inventario estático inicial

- 52 elementos `img`.
- 49 rutas de imagen distintas.
- Rutas inexistentes: 0.
- Imágenes sin atributo alt: 0.
- Imágenes con alt vacío: 1; revisar cuáles son iconos decorativos acompañados de texto.
- Se identifican iconos Lock y Unlock independientes: `m7_sleep_mode_locks.png` (línea 239) y `m7_sleep_mode_unlocks.png` (línea 344).
- Se identifica iconografía EPC/testigo de motor dentro del bloque de indicadores; su correspondencia y presentación en línea quedan pendientes del cotejo visual detallado.

## Códigos QR de las fuentes

La representación visual de las páginas fuente contiene cuatro códigos QR con el texto «Escanea este código QR para ver el video»: dos en `manual065.png` (p. 65), uno en `manual066.png` (p. 66) y uno en `manual072.png` (p. 72). La página 67 contiene una tabla y un diagrama de fusibles, no un QR.

## Reproductores encontrados en M7

Se localizaron seis elementos `iframe` de YouTube en las líneas 252, 573, 581, 589, 673, 704:
- Línea 252: `https://www.youtube-nocookie.com/embed/qtF-RcteLsk` — Video: identificación de líneas y Sleep Mode
- Línea 573: `https://www.youtube-nocookie.com/embed/gukqmK_ywoU?list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&amp;index=6` — Video: bomba de combustible — método tradicional
- Línea 581: `https://www.youtube-nocookie.com/embed/Cn7qpCiL9WU` — Video: bomba de combustible — método tipo ignición
- Línea 589: `https://www.youtube-nocookie.com/embed/qtF-RcteLsk?list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&amp;index=2` — Video: alimentación temporizada de la bomba
- Línea 673: `https://www.youtube-nocookie.com/embed/IfSSr1jprfs` — Video: ejemplo Yamaha WR155 — método de apagado
- Línea 704: `https://www.youtube-nocookie.com/embed/IfSSr1jprfs` — Video: métodos de apagado en motocicletas

Los seis elementos usan 4 identificadores de video únicos: `qtF-RcteLsk`, `gukqmK_ywoU`, `Cn7qpCiL9WU`, `IfSSr1jprfs`. Dos destinos aparecen repetidos en dos contextos editoriales: `qtF-RcteLsk` (líneas 252 y 589) e `IfSSr1jprfs` (líneas 673 y 704). El test automatizado del run 48062029944 esperaba cuatro iframes exactos y detectó seis; la diferencia puede ser por reutilización contextual, no se declara defecto hasta cotejar cada QR con su destino real.

La asociación preliminar por ubicación es:
- p. 65: dos QR junto al contenido de bomba tradicional y bomba tipo ignición.
- p. 66: un QR junto al contenido de alimentación temporizada.
- p. 72: un QR junto al contenido de apagado en motocicleta/Yamaha WR155.

**Pendiente obligatorio:** decodificar individualmente los cuatro QR de las páginas fuente y verificar que cada destino coincide con el video embebido, confirmar disponibilidad y título, revisar la necesidad de los dos embeds repetidos y validar carga integrada sin usar el enlace externo como flujo principal. La asociación anterior es solo contextual y no sustituye la decodificación.

## Riesgos técnicos/editoriales detectados para cotejo posterior

El registro maestro ya mantiene bloqueadas instrucciones de relés, L200, cortes de ignición y motocicletas que dependen de diagrama OEM/aprobación técnica. Esta auditoría de imágenes no valida esos procedimientos ni autoriza a corregirlos.

## Pendiente de cierre

- Cotejar visualmente las 52 imágenes con las figuras fuente por página/sección, incluyendo tamaño, proporción, secuencia, posición y relación con texto.
- Revisar iconos Lock/Unlock, EPC y testigo de motor en contexto, tamaño, alineación y legibilidad.
- Decodificar y mapear los cuatro QR con evidencia de destino.
- Verificar los seis reproductores existentes y decidir, con evidencia de fuente, si los dos duplicados contextuales son pertinentes.
- QA responsive y comparación visual directa PDF/DOCX pendiente. Esta nota no declara M7 completado.


## Rectificación del inventario QR — contraste con registro histórico (2026-12-08)

Se rectifica el conteo preliminar de cuatro QR fuente indicado arriba. La auditoría histórica `MAN-M7-QR-VIDEO-EMBED-001` (commit `cb9b5c72c7b49560c8ba0ab49879c32238bfa085`) documentó **cinco apariciones QR**: bomba tradicional, bomba tipo ignición, alimentación temporizada, ejemplo Yamaha WR155 y métodos de apagado en motocicletas. Estas cinco apariciones corresponden a cuatro IDs únicos: `gukqmK_ywoU`, `Cn7qpCiL9WU`, `qtF-RcteLsk` e `IfSSr1jprfs`. El sexto iframe actual es el video Sleep Mode que ya existía antes de reemplazar los QR.

Por tanto, los seis iframes actuales no representan seis QR: son cinco contextos de QR convertidos más un reproductor Sleep Mode preexistente. Se conservan reproductores separados cuando el mismo video se utiliza en dos contextos diferentes. El test del run 48062029944 que esperaba cuatro iframes exactos utiliza una expectativa obsoleta; no debe usarse para concluir que sobran reproductores.

La auditoría histórica indica que los destinos/IDs fueron cotejados y que la implementación preservó los cinco contextos fuente. Aun así, la reproducción real no fue certificada: el registro previo marca `playbackVerified=false` y deja pendiente la prueba Beta de Play/audio/video. La asociación por página que se había inferido en esta revisión se retira como no confirmada; el mapeo por contexto de la auditoría histórica prevalece.
