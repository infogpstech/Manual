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


## Suplemento de inspección visual y QA responsive — M7 (2026-12-08)

### Fuentes revisadas

Se inspeccionaron las páginas visuales de referencia 63–74: diagramas de relé, fusileras/leyendas de fusibles, arneses, puntos de conexión, Kill Switch, ejemplo Yamaha WR155, ejemplo Honda Africa Twin 2022, iconografía EPC/testigo de motor y advertencias. Las páginas 75–76 son imágenes vacías de marcador y no aportan figuras para M7. La comparación detallada figura por figura con cada bloque web sigue en curso; no se declara equivalencia completa solo por haber inspeccionado las páginas.

### QA Chromium del sitio productivo

- Evidencia: run 48062029944, artefacto 16167643432, commit probado `ebfd9a78cb49a4f0b63fe5e9fb55884a977de057`.
- Viewports: 320, 360, 390, 430, 768, 850, 1024 y 1440 px.
- En los ocho anchos: HTTP 200; 52 imágenes cargadas; cero imágenes rotas; cero imágenes sin atributo alt; cero overflow horizontal del documento.
- Lock y Unlock son recursos independientes y están insertados en línea: `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png`. El CSS los presenta a 24 px de alto; el ancho observado es 19 px. Su tamaño y separación requieren cotejo final de legibilidad con la página fuente.
- El test general terminó FAIL por múltiples módulos. En M7, además del aviso cuadrado, las comprobaciones detectan grupos de imágenes con filas desalineadas y alturas variables; se documentan abajo.

### Hallazgo M7-IMG-001 — grupos mixtos de relés/motocicletas

En el viewport móvil de 390 px, los grupos de «7.1. Configuración y Conexión de Relés» presentan:
- Grupo 1: `m2_configuracion_del_relee_1.png` (202×260), `m2_configuracion_del_relee_2.png` (249×260), `m7_rele_carcasa_sellada.png` (960×1426) y `m7_reles_prolink_12v_24v.png` (1201×1117). El contenedor mide 308 px y su contenido horizontal alcanza 2692 px; dos imágenes quedan 11 px más abajo que las otras.
- Grupo 2: `moto_kill_switch_referencia.webp` (1039×589), `moto_rele_pulso_negativo.webp` (1135×1329), `m2_empalmes_1.png` (222×260) y `m2_empalmes_2.png` (458×260). El contenedor mide 308 px y su contenido alcanza 2934 px; también hay una diferencia de 11 px entre las filas.
- Ambos contenedores tienen `role=region`, nombre accesible, `tabindex=0` y aviso móvil «Desliza horizontalmente…»; el documento no presenta overflow global. Sin embargo, las imágenes de gran tamaño requieren desplazamiento horizontal extenso y las filas no quedan alineadas. Se recomienda revisar su agrupación/maquetación móvil en la fase de corrección.

En escritorio (1440 px), los mismos grupos conservan galerías horizontales con contenido de 2704 y 2946 px respectivamente. Los grupos 4 y 5 de relés y los grupos Ford/BCM de §7.5 presentan secuencias distintas y no se deben fusionar con estos hallazgos.

### Hallazgo M7-IMG-002 — proporción del triángulo de advertencia

El icono rojo `warning_icon1.png` de la línea 34 de `modulos/modulo7.html` se renderiza a 34×34 px. El recurso fuente mide 1798×1963 px (proporción 0.916:1), por lo que la caja cuadrada lo deforma. Se incorpora a BLK-007, junto con los casos ya identificados en M5/M6. No se corrigió durante la auditoría.

### Videos y QR

Se mantiene la rectificación de cinco contextos QR convertidos más el reproductor Sleep Mode preexistente: seis iframes, cuatro IDs únicos. El registro histórico cotejó los destinos; la prueba Beta de reproducción real sigue pendiente (Play/audio/video). El QA automatizado que exige cuatro iframes exactos no representa la estructura aceptada.

### Estado de M7

- Inventario de rutas y carga responsive: completado estáticamente/Chromium.
- Cotejo visual de las 52 imágenes, iconos funcionales y correspondencia fuente→web: parcial.
- QR/IDs: cotejo histórico disponible; reproducción real Beta pendiente.
- Hallazgos abiertos: M7-IMG-001 y M7-IMG-002.
- No se modificó código productivo durante esta auditoría.


### Hallazgo M7-IMG-003 — indicador EPC no reproducido como elemento gráfico

La página visual fuente 66 muestra el indicador EPC en dos ubicaciones junto al testigo de avería del motor. En `modulos/modulo7.html` línea 599–601 se menciona «EPC» en el texto del procedimiento y se incluye `m7_testigo_motor.webp` para el testigo de avería del motor, pero no se localiza un recurso gráfico EPC independiente ni una representación en línea equivalente. Se registra como posible omisión gráfica: la mención textual no sustituye necesariamente el indicador visual que aparece en la fuente. Verificar la imagen original, su procedencia y su ubicación exacta antes de decidir la incorporación. No modificar código durante la auditoría.

### Hallazgo M7-IMG-004 — prueba automatizada de embeds con expectativa obsoleta

El job de QA espera cuatro iframes exactos; la auditoría histórica MAN-M7-QR-VIDEO-EMBED-001 y el código actual documentan seis: cinco contextos QR convertidos y el reproductor Sleep Mode preexistente. Cuatro IDs únicos, con repeticiones contextuales válidas. Registrar la necesidad de actualizar el criterio del test en la fase de QA, sin eliminar reproductores ni alterar el código productivo durante esta auditoría.
