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


## Inspección visual directa complementaria — páginas 63–74 (2026-12-08)

### Método y alcance de la sesión

Se recuperaron las páginas PNG originales mediante `fetch_file` con `encoding: "base64"` y se visualizaron directamente. Este método evitó la limitación de las rutas binarias de GitHub Fetch. También se visualizaron recursos individuales del repositorio y se cotejaron sus referencias en `modulos/modulo7.html`.

Páginas fuente renderizadas e inspeccionadas:
- p.63 `manual063.png` — SHA `27e14484bb9383c1d6f8f8c67bfb1682bdc0c05a`.
- p.64 `manual064.png` — SHA `687080bfa0b70413167c8671508df47cae0571ce`.
- p.65 `manual065.png` — SHA `8a55dbf9055c26be89a3a30d34536201a7f6e586`.
- p.66 `manual066.png` — SHA `07a72da98dbe0a8b5b3a9f5ea20239a7481f1685`.
- p.67 `manual067.png` — SHA `5db714290ca4592b1e8e80b1bc97a5e302600668`.
- p.68 `manual068.png` — SHA `c08630aac2c0cc8a7e78b7e112b855a77b4fd7c4`.
- p.69 `manual069.png` — SHA `439fd89a82d0d69c3ee4e7160bd72690110a49f5`.
- p.70 `manual070.png` — SHA `68c4e396a454cd552bee15316b2a07e4406025f3`.
- p.71 `manual071.png` — SHA `ada6850378a9718b73691422cff275cde822d124`.
- p.72 `manual072.png` — SHA `2e7d5df5b487bb494e3c7adb6f8f6e2fc6ebeba6`.
- p.73 `manual073.png` — SHA `b70fc148528f91c99000d4e4bb2e45906589eccc`.
- p.74 `manual074.png` — SHA `49e2e04657bddba0513e1d2ab569fb917c5ba8b5`.

La revisión permitió localizar diagramas de relé, fusileras, arneses, ejemplos de motocicletas, cinco contextos QR documentados históricamente, iconos Lock/Unlock, EPC y triángulos de advertencia. Esta inspección de las fuentes no sustituye la captura renderizada del módulo web. No se obtuvo en esta sesión una captura del navegador para escritorio/móvil ni el render correspondiente del DOCX; por ello no se declara paridad visual completa y esos datos quedan como no disponibles.

### Correspondencias de recursos verificadas a nivel de archivo

- La fotografía fuente de p.70 del cable mecánico coincide en contenido con `assets/images/m7_bloqueo_arranque_cable_mecanico.png` (SHA `687f6dab750439c502a5f1d8bb95a07677848bc0`), referenciada en M7 alrededor de la línea 643. La ubicación y escala renderizadas en web siguen pendientes de captura.
- El diagrama de relé de p.70 coincide en contenido con `assets/images/m7_rele_ignicion_bobina_diagrama.png` (SHA `0c87c205c0b7c7900fae9b45428d3ebf884bd364`). La presentación renderizada sigue pendiente.
- `assets/images/m7_advertencia_circuito.png` (SHA `7bf02631e95bf3f79c3cb17e78051ed12fab71b8`) es un triángulo amarillo. En M7 se referencia dos veces, alrededor de las líneas 650 y 653.
- `assets/images/warning_icon.png` (SHA `31a64c3601f644cda91b3b2b2358d28c7f5de32e`) es amarillo; `assets/images/warning_icon1.png` (SHA `fe1e9f005f0c9e44abd81290afbd5bfae349ae30`) es rojo. El recurso rojo de la línea 34 acompaña una advertencia técnica general; no se contabiliza como sustituto automático de los triángulos amarillos de la fuente.

### M7-IMG-003 — EPC: confirmación del recurso no incorporado

La p.66 (`manual066.png`) contiene dos referencias visuales EPC: una etiqueta EPC y otra junto al símbolo de avería del motor. En M7, alrededor de las líneas 599–601, se encuentra `m7_testigo_motor.webp` (SHA `96effad4fee578dc9abc95b58b71b97d71468da2`) y la mención textual EPC, pero no una imagen EPC independiente. El recurso `assets/images/EPC_CHECK.png` sí existe (SHA `611ba93b95f1ba3e7086ea00b5059d7ac1826f16`), aunque no está referenciado en `modulos/modulo7.html`. Se confirma la brecha de representación gráfica ya registrada; no se modifica el HTML durante la auditoría.

### M7-IMG-005 — posible omisión de triángulo amarillo en el contexto de p.70

- **Módulo/apartado:** M7, bloque de relé y referencia de cable mecánico.
- **Fuente:** PDF, p.70, `manual070.png`; triángulo amarillo situado debajo del diagrama de relé.
- **Web:** `modulos/modulo7.html`, bloque de cable mecánico/diagrama alrededor de la línea 643.
- **Recursos:** `m7_advertencia_circuito.png` (amarillo; dos referencias en M7, líneas aproximadas 650 y 653); `warning_icon1.png` (rojo; línea 34, en un bloque distinto).
- **Descripción:** la fuente p.70 muestra un triángulo amarillo junto al diagrama de relé. En el bloque web que contiene la fotografía del cable mecánico y el diagrama no se localiza una referencia amarilla adyacente. Las dos referencias amarillas encontradas aparecen posteriormente, en los bloques de motocicletas. El icono rojo general de la línea 34 tiene otro color y contexto, por lo que no se considera equivalencia.
- **Dimensiones fuente/web, relación de aspecto renderizada, márgenes y viewport:** no disponibles; no se obtuvo captura del navegador.
- **Impacto/clasificación:** posible omisión de iconografía de advertencia; requiere confirmar la correspondencia exacta con el fragmento Word y la captura web antes de corregir.
- **Recomendación para fase posterior:** verificar la figura/advertencia de p.70 en el DOCX y la vista web; si se confirma la omisión, recuperar el triángulo amarillo en el contexto original, sin alterar el significado del bloque.
- **Estado:** hallazgo abierto; sin cambios productivos.

### Límites de esta actualización

El cotejo figura por figura de las 52 imágenes no está terminado. Se registran únicamente las correspondencias y diferencias respaldadas por las páginas fuente renderizadas, los archivos visualizados y las referencias HTML inspeccionadas. La secuencia siguiente es completar el mapeo individual restante de M7, obtener capturas web a viewports de escritorio y móvil, cotejar el DOCX aplicable y después continuar con M8. Los cinco contextos QR y los seis iframes (cinco QR más Sleep Mode) se mantienen conforme a la rectificación histórica; la reproducción real continúa pendiente de Beta.


## Cotejo individual adicional — páginas 63–74 (2026-12-08)

### Correspondencias de contenido confirmadas a nivel de archivo

La comparación directa entre las páginas PDF renderizadas y los recursos de imagen permitió identificar estas correspondencias:

| Fuente PDF | Recurso del repositorio | SHA del recurso | Observación |
|---|---|---|---|
| p.63, esquema de relé con señal positiva y aviso de no cortar | `m7_rele_interfaz_senal_positiva.png` | `fba8f374192e2b29ff6c8014505e3fe48dfeb1e7` | Coincide el contenido del esquema. |
| p.64, leyenda Kia FUEL PUMP | `m7_bomba_fusible_diagrama.png` | `6fc742157e05a12b86b1dc6ad788173c74396a82` | Coincide la leyenda y el señalamiento. |
| p.64, fotografía de conectores/cableado detrás de fusilera | `m7_bomba_fusible_parte_posterior.jpeg` | `9a0b2cf97f896c7a7451038ab9d7896d07b9c9f5` | Coincide la fotografía. |
| p.65, fotografía del habitáculo rojo y arnés | `m7_bomba_cableado_baic_x55.jpg` | `18e265ef0919fc497c94b9e522e8d815e421a0e4` | Coincide la composición fotográfica. |
| p.67, tabla RY02 | `ford-territory-2025-rele-encendido-ry02.webp` | `7d953d10a47beb036076d958bc78071c2dfa6235` | Coincide la tabla y el resaltado. |
| p.67, tabla F29 y distribución de fusilera | `ford-territory-2025-fusible-encendido-f29.webp` | `b19f4e8c2f52bbd8e1998db7f9e5217533ce10aa` | Coincide la tabla y el esquema de ubicación. |
| p.70, fotografía del cable mecánico | `m7_bloqueo_arranque_cable_mecanico.png` | `687f6dab750439c502a5f1d8bb95a07677848bc0` | Coincide la fotografía. |
| p.70, esquema de relé | `m7_rele_ignicion_bobina_diagrama.png` | `0c87c205c0b7c7900fae9b45428d3ebf884bd364` | Coincide el contenido del esquema. |
| p.71, conjunto de fusilera bajo asiento | `m7_moto_ignicion_fusilera.png` | `29bee7d598b2d5143c307478e70046b1a1b7837d` | Coincide la composición. |
| p.71, mando Kill Switch | `m7_moto_kill_switch_mando.png` | `87154cc22437addea4b4bd45c49db96f8bd91492` | Coincide la fotografía. |
| p.71, conductores de entrada/salida del botón | `m7_moto_kill_switch_cables.png` | `a0f5b6e02c28abb655733640b6d6c7037321fa35` | Coincide la fotografía anotada. |
| p.72, arnés de Yamaha WR155 | `m7_moto_kill_switch_arnes.png` | `03228e4e5e4aeef0b69026746c941aa672689edf` | Coincide la composición fotográfica. |
| p.73, conector y señal de apagado | `m7_moto_cdi_senal_apagado.jpg` | `7424c0a8a436bd6206dc4c0893787b56d7de812d` | Coincide la fotografía de conector/arnés; confirmar el texto de modelo en DOCX. |
| p.74, fusilera Honda Africa Twin 2022 | `honda-africa-twin-2022-fusible-bomba-combustible.webp` | `2a397a72b0f658e566da466472deef0935ab4499` | Coincide la fotografía y la leyenda FUEL PUMP. |

Estas correspondencias acreditan identidad/contenido de archivos, no tamaño, posición o presentación renderizada en el sitio. Para estas últimas comprobaciones siguen faltando capturas web y render Word.

### M7-IMG-006 — posibles figuras de fusilera Volvo omitidas

- **Fuente:** PDF p.63, `manual063.png`, SHA `27e14484bb9383c1d6f8f8c67bfb1682bdc0c05a`.
- **Contenido:** fotografía de una fusilera/leyenda Volvo y figura de distribución de fusibles/relés.
- **Web:** no se encontró mención a Volvo en `modulos/modulo7.html` ni una imagen Volvo identificable entre sus 52 referencias `img`. Los ejemplos web localizados son Kia, Ford Territory, Ford Escape y Honda, con contextos distintos.
- **Impacto/clasificación:** posible omisión de dos elementos gráficos fuente o decisión editorial no documentada.
- **Dimensiones y ubicación renderizada:** no disponibles.
- **Consulta necesaria:** comprobar la Parte V DOCX y la trazabilidad histórica para determinar si las dos figuras se conservaron, fueron sustituidas por una equivalencia autorizada o quedaron omitidas. No incorporar por suposición.
- **Estado:** abierto, pendiente de cotejo DOCX.

### M7-IMG-007 — posible fotografía de fusilera con relés omitida

- **Fuente:** PDF p.68, `manual068.png`, SHA `c08630aac2c0cc8a7e78b7e112b855a77b4fd7c4`.
- **Contenido:** fotografía vertical de una fusilera con varios relés señalados.
- **Web:** no se identificó una fotografía con la misma composición entre las 52 referencias `img` de M7. Las imágenes de relés ProLink/GV58LAU y las fotografías de la parte posterior de una fusilera muestran objetos y contextos diferentes.
- **Impacto/clasificación:** posible omisión de fotografía fuente; no confundirla con diagramas o fotografías de relés independientes.
- **Dimensiones y ubicación renderizada:** no disponibles.
- **Consulta necesaria:** cotejar el DOCX Parte V y las fuentes de extracción antes de determinar si la figura debe estar en M7 o si existe una decisión de exclusión documentada.
- **Estado:** abierto, pendiente de cotejo DOCX.

### M7-IMG-008 — posible omisión de figura de bobina Italika Z125

- **Fuente:** PDF p.74, `manual074.png`, SHA `49e2e04657bddba0513e1d2ab569fb917c5ba8b5`.
- **Contenido:** fotografía compuesta titulada «Corte de bobina de alta Italika Z125», con la bobina y el arnés señalados.
- **Web:** no se encontró referencia a Z125 en `modulos/modulo7.html`. La figura `m7_moto_cdi_senal_apagado.jpg` está vinculada en su pie a un caso Italika DM150/ahogador (Shock), por lo que no se considera equivalente a la imagen de bobina de alta Z125.
- **Impacto/clasificación:** posible omisión de figura de modelo específico; sustituirla por una imagen de otro modelo alteraría el contexto.
- **Dimensiones y ubicación renderizada:** no disponibles.
- **Consulta necesaria:** confirmar si la figura Z125 aparece en el DOCX Parte V y preservar su contexto exacto si corresponde. No reutilizar la imagen DM150 como sustituto.
- **Estado:** abierto, pendiente de cotejo DOCX.

### Alcance pendiente

Las páginas 63–74 se han revisado visualmente como fuente PDF y se han confirmado varias correspondencias a nivel de archivo. Los hallazgos M7-IMG-006/007/008 son candidatos sujetos a confirmación con Word; no se consideran omisiones definitivas. La captura web de escritorio/móvil y la medición de tamaño, proporción y posición permanecen pendientes. No se modificó contenido productivo.


## Rectificación de método y fuente prioritaria — 2026-12-08

Se localizó la fuente HTML que ya existe en el repositorio:

- **HTML fuente:** `documentos/fuentes/manual/manual.html`, blob `c2727b9ef46d6fd9f78c4e6ebd6eac3185fbc035`, 920,066 bytes según el árbol Git.
- **Representación:** HTML del mismo manual PDF; contiene páginas `page63-div` a `page74-div`, con imágenes de página `manual063.png`–`manual074.png` y texto extraído/posicionado.
- **Manual web:** `modulos/modulo7.html`, blob `8f562ccfed3e1e4bb3dc873c98211face7cdd410`; inventario estático de 52 elementos `img`.

A partir de esta rectificación, el cotejo M7 debe usar primero el HTML fuente para revisar información, orden y distribución de figuras. No se debe exigir renderizar PDF/Word ni descargar artefactos de render si el HTML ya proporciona la referencia. Los originales solo se consultan ante ausencia, contradicción o necesidad de verificar procedencia.

La comparación no exige igualdad de estructura: el Manual web conserva su propio diseño, navegación, animaciones y funciones. Se evalúa la presencia del contenido, la identidad y el contexto de las imágenes, su secuencia y su relación con el texto. El diseño editorial del HTML fuente es una referencia documental, no una plantilla obligatoria para la web.

Se inspeccionó estructuralmente el HTML fuente en las páginas 63–74 y se extrajo texto de esas páginas. Una comparación automatizada preliminar de términos arrojó solapamientos variables y contiene falsos positivos por diferencias de redacción/HTML; no se convierte en hallazgo ni certifica paridad. Continuar con cotejo semántico y visual por sección y por figura. Los candidatos M7-IMG-006/007/008 deben verificarse contra este HTML antes de confirmarse.

Esta nota sustituye el requisito anterior de renderizar la Parte V DOCX/PDF para poder continuar el cotejo. La evidencia responsive existente sigue siendo útil para revisar el Manual web, pero no sustituye la comprobación de cada figura.


## Cotejo directo HTML fuente → M7: confirmación de tres figuras faltantes — 2026-12-08

Se inspeccionaron directamente las imágenes de página que utiliza el HTML fuente (`documentos/fuentes/manual/manual.html`) y se contrastaron con las 52 referencias `img` de `modulos/modulo7.html`. La fuente HTML contiene la representación de las páginas 63–74 mediante `manual063.png`–`manual074.png`. El Manual web no necesita reproducir la maquetación de esas páginas; se evalúa si conserva los elementos informativos y gráficos que correspondan.

### M7-IMG-006 — dos figuras de fusilera Volvo no presentes en M7

- **Fuente HTML:** página 63, imagen `manual063.png`, SHA `27e14484bb9383c1d6f8f8c67bfb1682bdc0c05a`.
- **Elementos visibles:** (1) fotografía de la fusilera/leyenda Volvo con ubicaciones señaladas; (2) diagrama de distribución de fusibles/relés Volvo con tabla de circuitos.
- **Distribución en la fuente:** ambas figuras aparecen juntas en la zona inferior de la página, debajo del diagrama de relé de la parte superior.
- **Manual web:** no contiene referencia textual a Volvo ni imágenes Volvo identificables entre sus 52 elementos `img`. Los diagramas/fotografías de otras marcas no son equivalentes.
- **Resultado:** ausencia gráfica confirmada en la versión actual de M7. Mantener el registro como brecha de cobertura fuente; no sustituir por fusileras de Kia/Ford/Honda.
- **Ubicación de contenido para la revisión de migración:** sección de identificación de fusibles/relés relacionada con la explicación de la página fuente 63; validar el contexto del bloque antes de definir el destino exacto.

### M7-IMG-007 — fotografía de fusilera con varios relés no presente en M7

- **Fuente HTML:** página 68, imagen `manual068.png`, SHA `c08630aac2c0cc8a7e78b7e112b855a77b4fd7c4`.
- **Elemento visible:** fotografía vertical de una fusilera con varios relés y fusibles señalados mediante flechas; debajo aparece el diagrama explicativo de relé.
- **Distribución en la fuente:** fotografía en la zona superior derecha; diagrama de relé en la zona inferior de la misma página.
- **Manual web:** no se identificó la misma fotografía ni una imagen equivalente entre los 52 elementos `img`. Las fotografías de fusileras/relés de otros modelos o los diagramas independientes no sustituyen esta evidencia.
- **Resultado:** ausencia de la fotografía fuente confirmada en la versión actual de M7. El diagrama de relé que acompaña la página se debe evaluar por separado y no se contabiliza como sustituto de la fotografía.
- **Ubicación de contenido para la revisión de migración:** bloque de selección/intervención sobre fusible o relé, dentro del contenido relacionado con corte de ignición; confirmar el punto de inserción al revisar la secuencia textual.

### M7-IMG-008 — fotografía compuesta de bobina de alta Italika Z125 no presente en M7

- **Fuente HTML:** página 74, imagen `manual074.png`, SHA `49e2e04657bddba0513e1d2ab569fb917c5ba8b5`.
- **Elemento visible:** figura compuesta titulada «Corte de bobina de alta Italika Z125», con vista de la zona de bobina/arnés, recuadros y flecha que relacionan la vista general con el detalle del cableado.
- **Distribución en la fuente:** zona central derecha de la página; comparte página con la figura de fusilera Honda Africa Twin en la parte superior izquierda y el diagrama de relé/advertencia en la zona inferior.
- **Manual web:** no existe referencia a Z125 ni imagen con esa composición entre las 52 referencias. La imagen web asociada a Italika DM150/ahogador (Shock) representa otro modelo y otro procedimiento; no es equivalente.
- **Resultado:** ausencia de la figura Z125 confirmada en la versión actual de M7. No sustituirla por la imagen DM150.
- **Ubicación de contenido para la revisión de migración:** subsección de apagado remoto en motocicletas, en el contexto de bobina de alta; mantener separada de la explicación de ahogador/Shock.

### Estado actualizado de los tres hallazgos

M7-IMG-006, M7-IMG-007 y M7-IMG-008 dejan de ser candidatos pendientes de cotejo DOCX: el HTML fuente ya permite confirmar que las figuras existen en la fuente y no están representadas en el inventario actual de imágenes de M7. Queda pendiente revisar la cobertura textual exacta y registrar la ubicación final de migración en la matriz correspondiente. No se realizaron cambios productivos ni se declara M7 cerrado.


## Cotejo semántico complementario — contexto de figuras e iconografía (2026-12-08)

### M7-IMG-006 — ubicación contextual precisada

El texto extraído de la página 63 enlaza la zona de identificación de la línea de la bomba de combustible con la consulta del diagrama de la caja de fusibles. Las dos figuras Volvo observadas en la zona inferior de esa página deben revisarse como ejemplos de identificación de fusibles/relés dentro de ese contexto. En M7, el bloque funcional equivalente se encuentra en **7.5, «Métodos de Apagado Remoto: Criterios y Restricciones»**, subsección **«Corte a la bomba de combustible / Cómo localizar el fusible o relé de la bomba»**. No se debe insertar automáticamente sin confirmar primero si el ejemplo Volvo corresponde a la misma versión fuente y si existe una decisión histórica de selección de imágenes.

### M7-IMG-007 — ubicación contextual precisada

El texto de la página 68 corresponde al apartado de corte de ignición, específicamente a la comparación **«Relay vs Fusible»** y a los aspectos importantes de intervención sobre la bobina del relé. La fotografía vertical de la fusilera con varios componentes señalados acompaña la explicación de cómo identificar el relé/fusible y acceder a los conductores. En M7, el destino funcional equivalente está dentro de **«Corte de ignición / Cómo reconocer el fusible o relé de ignición / Consideraciones sobre la bobina del relé de ignición»**. La fotografía de Ford Territory de otra página y los diagramas genéricos no representan la misma evidencia visual.

### M7-IMG-008 — brecha de contenido y figura en bobina de alta

El cotejo del texto completo de la página 74 y del bloque «Motocicletas» de M7 confirma una brecha adicional, además de la figura ausente:

- **Fuente:** subsección «III. Corte a la alimentación de la bobina de alta». Describe el uso en motocicletas de muy baja cilindrada, la señal AC pulsante entre CDI y bobina, la variación de frecuencia con las revoluciones, la alimentación independiente de la bobina del relé (pines 85 y 86), la ubicación posible de intervención a lo largo del conductor CDI–bobina y la identificación de los tramos hacia ambos componentes.
- **Web:** M7 incluye una advertencia general de que el conductor CDI–bobina puede transportar señal AC pulsante, pero no presenta la subsección como método separado ni conserva todos los pasos/contextos de la fuente. El texto se encuentra mezclado dentro del bloque de ahogador (Shock), que no debe confundirse con el corte específico a la alimentación de la bobina de alta.
- **Figura fuente:** composición «Corte de bobina de alta Italika Z125», con vista general, detalle del arnés y señalamiento del punto de corte. No aparece entre las 52 referencias de imagen de M7.
- **Destino funcional:** subsección independiente dentro de «Apagado remoto en motocicletas», separada de «Señal al ahogador (Shock)». Mantener el modelo Z125 como contexto de la figura, sin extrapolarlo a otros modelos.
- **Estado:** brecha de texto e imagen confirmada en el cotejo actual; pendiente de migración posterior. No corregir durante la auditoría.

### Iconografía inline — confirmación estática adicional

La inspección de las 52 referencias `img` de M7 y de sus menciones textuales confirma:

- Los iconos de apertura y cierre de seguros están presentes en `m7_sleep_mode_unlocks.png` y `m7_sleep_mode_locks.png`, usados junto a las instrucciones de Sleep Mode.
- El símbolo de testigo de motor está presente en `m7_testigo_motor.webp`.
- El texto del módulo menciona «EPC», pero no se encontró un recurso gráfico EPC independiente entre las 52 referencias `img`. Se mantiene la brecha M7-IMG-003 ya registrada; no se debe asumir que el texto «EPC» sustituye al icono fuente.
- Esta revisión es estática del HTML; no acredita dimensiones, posición ni apariencia renderizada en navegador.

### Límite de esta revisión

Las ubicaciones anteriores identifican el contexto funcional para la futura migración, pero no cierran la auditoría completa de M7. Siguen pendientes el mapeo integral de las figuras restantes, la validación visual del DOM en escritorio/móvil y el cotejo de la totalidad del contenido de las páginas fuente. No se modificó `modulos/modulo7.html` ni ningún recurso productivo.



## Cotejo visual completo de las páginas fuente 63–74 — matriz de cobertura y hallazgos (2026-12-08)

### Alcance y método

Se inspeccionaron visualmente las doce páginas PNG enlazadas por `documentos/fuentes/manual/manual.html` (`manual063.png`–`manual074.png`) y se contrastaron con las referencias de imagen, captions, títulos y bloques de contenido de `modulos/modulo7.html`. La fuente HTML se mantiene como referencia prioritaria. La estructura web es independiente; se cotejan identidad, función, secuencia, relación con el texto y presencia de cada elemento visual.

### Matriz de cobertura fuente → módulo web

| Página fuente | Elementos gráficos observados | Resultado del cotejo con M7 |
|---|---|---|
| 63 | Diagrama de relé; fotografía/leyenda de fusilera Volvo; tabla/diagrama de distribución Volvo | El diagrama de relé tiene una correspondencia funcional en los diagramas de relé del módulo. Las dos figuras Volvo no están en M7: M7-IMG-006. |
| 64 | Leyenda de fusibles Kia con FUEL PUMP; fotografía de arnés/conexiones detrás de fusilera | Hay recursos web para la leyenda Kia (`m7_bomba_fusible_diagrama.png`) y acceso a la parte posterior de la fusilera (`m7_bomba_fusible_parte_posterior.jpeg`). La posición y escala renderizadas quedan pendientes de captura comparativa. |
| 65 | Fotografía compuesta de ubicación/arnés; dos QR de videos | El módulo contiene un ejemplo fotográfico de arnés BAIC X55 y los dos contextos de video correspondientes. La equivalencia de contenido se identifica por contexto; falta revisar captura renderizada para certificar posición, tamaño y secuencia. |
| 66 | QR de video; dos iconos de cierre/apertura; dos representaciones EPC, una junto al testigo de motor | Lock/Unlock están representados mediante recursos inline. El recurso `EPC_CHECK.png` existe, pero no está referenciado en M7; brecha M7-IMG-003. El contexto QR se conserva como reproductor integrado según el registro histórico. |
| 67 | Composición única Ford Territory 2025 con tabla RY02, tabla F29 y esquema de fusilera | La imagen original compuesta existe como `ford-territory-2025-rele-encendido-ry02.png` (SHA `ced0b044cff9eb331ade7944ece423d838bee1c5`). M7 la divide incorrectamente en dos recursos WEBP y los coloca como dos figuras. Hallazgo M7-IMG-009. |
| 68 | Fotografía vertical de fusilera con varios relés/fusibles señalados; diagrama explicativo de relé en la zona inferior | Falta la fotografía de la fusilera; M7-IMG-007. El diagrama de relé tiene recurso relacionado en el módulo, pero no sustituye la fotografía. |
| 69 | Tres fotografías compuestas de ubicación de arnés, fusilera/conectores y zona de trabajo | M7 contiene recursos de ubicación de ignición, conectores y comprobación del arnés. La asignación individual exacta y la secuencia visual de las tres figuras no se certifican sin captura renderizada comparativa; mantenerlo como verificación de presentación pendiente, no como ausencia confirmada. |
| 70 | Fotografía de cable mecánico; diagrama de relé; triángulo amarillo de advertencia | Se encuentran recursos web correspondientes: `m7_bloqueo_arranque_cable_mecanico.png`, `m7_rele_ignicion_bobina_diagrama.png` y `m7_advertencia_circuito.png`. La posición/escala final requiere cotejo de captura. |
| 71 | Fotografía de fusilera de motocicleta; mando Kill Switch; detalle de conductores | M7 contiene recursos correspondientes de fusilera, mando y conductores Kill Switch. Confirmar escala, orden y alineación en render. |
| 72 | Fotografía compuesta del arnés Yamaha WR155; QR de video; triángulo amarillo | M7 contiene el recurso del arnés WR155, el contexto de video integrado y el triángulo amarillo. Confirmar posición/escala en render. |
| 73 | Fotografía de conector/cableado; diagrama de relé | M7 contiene imágenes del conector/arnés y diagramas de relé para los métodos de motocicleta. La correspondencia individual exacta y su orden renderizado quedan pendientes de captura. |
| 74 | Fusilera Honda Africa Twin 2022; composición de bobina de alta Italika Z125; diagrama de relé; triángulo amarillo | La fusilera Honda, el diagrama y la advertencia tienen recursos web. Falta la composición Z125 y su subsección independiente; M7-IMG-008. La imagen DM150/ahogador no es equivalente. |

### Hallazgo M7-IMG-009 — composición Ford Territory dividida y mal distribuida

- **Archivo:** `modulos/modulo7.html`.
- **Referencias actuales:** `ford-territory-2025-rele-encendido-ry02.webp` (línea aproximada 504) y `ford-territory-2025-fusible-encendido-f29.webp` (línea aproximada 507).
- **Recurso original correcto:** `assets/images/ford-territory-2025-rele-encendido-ry02.png`, SHA `ced0b044cff9eb331ade7944ece423d838bee1c5`.
- **Verificación visual del recurso:** la imagen PNG contiene en una sola composición la tabla de relés con RY02 resaltado, la tabla de fusibles con F29 de 10 A resaltado y el esquema de ubicación de la fusilera. Por tanto, las dos WEBP no son figuras independientes: son una división errónea de una misma figura.
- **Problema de distribución:** M7 presenta dos figuras separadas, con captions distintos, en vez de conservar la composición completa. La figura debe aparecer una sola vez junto al texto que explica conjuntamente RY02 y F29, dentro de «Ejemplo de identificación: Ford Territory 2025», después de la explicación de ambas referencias y antes de continuar con la fotografía física de la fusilera.
- **Acción solicitada por el responsable:** sustituir las dos referencias WEBP por una sola referencia PNG y retirar la duplicación. La ejecución queda para la fase de corrección, una vez cerrado el registro de auditoría conforme al proceso normativo.
- **Estado:** hallazgo confirmado; corrección específica solicitada, aún no aplicada en esta fase de auditoría.

### Revisión de QA Chromium y límites de evidencia

- Se consultó el run `48062029944`, probado sobre el commit `ebfd9a78cb49a4f0b63fe5e9fb55884a977de057`. El job `chromium-responsive` terminó FAIL: 149 ejecuciones y 99 incidencias en el conjunto del manual.
- El informe previo de ese run registra para M7 ocho anchos (320, 360, 390, 430, 768, 850, 1024 y 1440 px), 52 imágenes cargadas, cero imágenes rotas, cero alt ausentes y cero overflow horizontal del documento. También registra dos grupos de galerías horizontales en §7.1 con anchos internos de 2692 y 2934 px en viewport de 390 px y una diferencia vertical de 11 px entre filas.
- El mismo QA registra el icono rojo `warning_icon1.png` en una caja de 34×34 px pese a que el recurso tiene proporción 1798×1963, lo que lo deforma (M7-IMG-002).
- El artefacto `qa-visual-manual-336` pesa 387,414,984 bytes. No se descargó por su tamaño, siguiendo las normas de gestión de recursos. Por ello no se inspeccionaron las capturas individuales del módulo web en esta sesión. La evidencia automatizada no permite certificar por sí sola la ubicación, proporción, alineación y relación visual de cada figura en el DOM.
- El HTML del módulo conserva el mismo blob SHA `8f562ccfed3e1e4bb3dc873c98211face7cdd410` en el HEAD actual; el resultado anterior es útil como evidencia del mismo contenido HTML, pero no equivale a una nueva captura del HEAD actual.

### Estado consolidado de M7

Hallazgos visuales confirmados: M7-IMG-001 (galerías horizontales/filas desalineadas), M7-IMG-002 (proporción del triángulo rojo), M7-IMG-003 (EPC gráfico no incorporado), M7-IMG-005 (ubicación del triángulo amarillo), M7-IMG-006 (dos figuras Volvo ausentes), M7-IMG-007 (fotografía de fusilera con relés ausente), M7-IMG-008 (figura y procedimiento Italika Z125 ausentes) y M7-IMG-009 (composición Ford dividida y mal colocada). M7-IMG-004 se conserva como nota de expectativa obsoleta del test, no como defecto de contenido.

**La auditoría de las páginas fuente 63–74 queda completada en cuanto a inspección de fuente y detección de brechas. M7 NO se declara cerrado en QA visual renderizado:** quedan pendientes la captura/inspección del DOM web en escritorio y móvil, la medición exacta de las figuras, la comprobación de los grupos de imágenes y la verificación posterior de las correcciones. No se deben convertir las correspondencias temáticas en certificación de presentación visual.


## Implementación de brechas de fuente M7 — 2026-12-08
- **M7-IMG-006:** se añadieron `m7_volvo_fusilera_leyenda.png` (927×550 px) y `m7_volvo_distribucion_fusibles_reles.png` (recorte de `manual063.png`) dentro de «Cómo localizar el fusible o relé de la bomba», agrupadas bajo el título breve «Ejemplo Volvo».
- **M7-IMG-007:** se añadió `m7_fusilera_reles_foto_fuente.png` (755×947 px) después de la comparación «Relé frente a fusible» y antes de las consideraciones sobre la bobina.
- **M7-IMG-008:** se añadió `m7_italika_z125_bobina_alta.png` (999×1072 px) y se recuperó el método como subsección independiente, separada del apartado de ahogador (Shock). Se incluyó la nota de compatibilidad para motocross de dos tiempos.
- **Estado de implementación:** cambios incorporados en HTML y recursos. La verificación visual renderizada y las medidas reales en 390×844 y 1440×1000 siguen pendientes; no se declara cierre de QA visual hasta revisar el artefacto focalizado.








## Revisión renderizada del HEAD actual y plan de corrección — 2026-12-08

### Evidencia de captura
- Run: `48103950197`; job `147610468941`; artefacto `16186954747` (`qa-rendered-m7-397`).
- Ocho viewports: 320, 360, 390, 430, 768, 850, 1024 y 1440 px.
- 59 imágenes cargadas; cero rotas; cero alt ausentes; cero overflow horizontal.
- `fordCompositionCount=1`, `fordLegacyCount=0`: la composición PNG RY02/F29 está integrada y las dos WEBP separadas ya no se referencian.
- `epcIconCount=2`, ambos iconos cargados a 19×19 px.
- Dos figuras Volvo y una composición Z125 detectadas.
- Icono de advertencia en caja: 34×37 px, proporción correcta; la antigua distorsión queda resuelta.
- El render contiene 0 grupos `.image-sequence`; no hay desbordamiento horizontal del documento.

### M7-IMG-009 — estado actualizado
La composición única `ford-territory-2025-rele-encendido-ry02.png` ya está colocada después del texto que explica conjuntamente RY02 y F29, antes de la fotografía física, coincidiendo con la composición de la página fuente 67. La fotografía de fusilera corresponde a la página fuente 68. El HTML, sin embargo, referencia `ford-territory-2025-fusilera-fisica.webp` dos veces: una junto al ejemplo Ford Territory y otra más adelante en «Cómo reconocer el fusible o relé de ignición». La fuente contiene una sola fotografía física; la segunda referencia web es duplicada y debe retirarse, conservando la primera.

### M7-IMG-010 — semántica de color de triángulos
En la figura junto a la precaución sobre positivo constante y riesgo de picos de tensión se utiliza `m7_advertencia_circuito.png` (amarillo). Ignorar esa precaución puede dañar el circuito eléctrico, por lo que debe utilizarse el triángulo rojo existente `warning_icon1.png`. La figura posterior que advierte que la configuración eléctrica de motocicletas varía entre modelos debe conservar el triángulo amarillo `m7_advertencia_circuito.png`. La nota de compatibilidad de motocross de dos tiempos mantiene el triángulo amarillo `warning_icon.png`.

### Plan de corrección
1. Retirar únicamente la segunda figura duplicada `ford-territory-2025-fusilera-fisica.webp` en la sección «Cómo reconocer el fusible o relé de ignición»; conservar la primera foto después de la composición Ford.
2. Cambiar solo la primera figura `m7_advertencia_circuito.png` (precaución de positivo constante) a `warning_icon1.png` rojo.
3. Mantener amarillas las advertencias de variación de motocicletas y compatibilidad de motocross.
4. Ajustar el QA focalizado para exigir una composición Ford, cero WEBP legacy y una sola fotografía física Ford.
5. Repetir captura M7 en los ocho viewports y revisar las zonas modificadas.

### Estado
M7-IMG-009: composición combinada implementada; duplicación de foto física pendiente de retirar. M7-IMG-010: hallazgo confirmado; corrección pendiente. La auditoría visual global de M7 sigue abierta hasta completar cotejo de todas las figuras, QR/video, iconos inline y capturas finales.


## Addendum M7-IMG-001 — secuencias de imágenes y responsividad (2026-12-08)

El render de M7 confirma que no existen grupos `.image-sequence` en el HTML actual (`m7ImageSequences=0`), aunque el test focalizado define tres pares que deben permanecer agrupados: `m2_configuracion_del_relee_1/2`, `m2_configuracion_del_relee_4/5` y `m2_empalmes_1/2`. Los elementos están presentes, pero carecen de un contenedor semántico común para navegación por teclado y distribución responsive.

El CSS ya define `.image-sequence--m7`: fila horizontal en escritorio y apilado vertical en móvil/tablet (≤850 px), con imágenes limitadas en altura. El QA genérico actual no contempla esa excepción y espera alineación horizontal y hint visible a 390 px. Ajustar el test para aceptar el apilado vertical y el hint oculto de M7, sin cambiar la regla responsive aprobada.

### Plan
1. Envolver cada par indicado en `div.image-sequence.image-sequence--m7[role=region][tabindex=0]` con `aria-label` único que empiece «Imágenes relacionadas:».
2. Mantener el orden original de cada pareja y añadir el hint hermano previsto por la estructura, oculto en M7 según CSS.
3. Ajustar el QA para exigir 3 grupos, dos imágenes por grupo, horizontal en escritorio y vertical en móvil; no exigir el hint móvil para grupos M7.
4. Añadir comprobación global de una sola fotografía física Ford Territory.
5. Retirar la segunda referencia duplicada a `ford-territory-2025-fusilera-fisica.webp` y cambiar el primer triángulo de precaución eléctrica a `warning_icon1.png` rojo; conservar amarillo en la advertencia de variación de motocicletas.
6. Repetir captura M7 y responsive QA en los ocho viewports.


## Rectificación de observaciones M7-IMG-009/010 — 2026-12-08

- La composición combinada Ford `ford-territory-2025-rele-encendido-ry02.png` ya está presente una vez; los dos archivos WEBP separados RY02/F29 no aparecen en el HTML vigente. El requisito de reemplazo combinado está implementado.
- El HTML actual conserva dos recursos físicos de fusilera con nombres/extensiones distintos: `ford-territory-2025-fusilera-fisica.png` y `ford-territory-2025-fusilera-fisica.webp`. No se confirma que sean duplicados visuales; no eliminar ninguno hasta comparar los archivos fuente. La captura anterior cuenta una referencia WEBP con la clase QA dedicada.
- La iconografía de riesgo ya cumple la regla: la precaución de positivo constante/picos de tensión utiliza `warning_icon1.png` rojo; la advertencia de variación de motocicletas utiliza `m7_advertencia_circuito.png` amarillo. No requiere sustitución.
- La ausencia de grupos en el render 397 (`m7ImageSequences=0`) se corrigió envolviendo tres secuencias accesibles en el HTML. La validación de responsive y teclado está en curso en run 402; no cerrar M7-IMG-001 hasta su resultado.

## Captura renderizada M7 y refuerzo de QA geométrico — 2026-12-08

- Run `48131318690`, job `M7 · capturas renderizadas focalizadas`, artifact `qa-rendered-m7-430`, ID `16200122627`.
- Ocho viewports: 320, 360, 390, 430, 768, 850, 1024 y 1440 px. La captura registra 59 imágenes, cero rotas, cero alt ausentes y cero overflow horizontal; los EPC inline cargan a 19 × 19 px, los dos recursos Volvo y la figura Z125 están presentes, y el triángulo de advertencia conserva proporción natural.
- El HTML presenta tres secuencias M7 con 4, 2 y 4 figuras, respectivamente. CSS define fila horizontal en escritorio y apilado vertical hasta 850 px. Se amplía el job de captura para comprobar geometría real: cantidad de figuras por grupo, dirección flex, orden/filas y visibilidad del hint por viewport. La nueva aserción debe pasar en la siguiente ejecución antes de cerrar M7-IMG-001.
- M7-IMG-009: se conserva la fotografía física PNG en el ejemplo Ford y la referencia WEBP posterior; son archivos distintos y no se ha demostrado que sean duplicados visuales. No eliminar hasta comparar ambos recursos y la fuente.
- M7-IMG-010: semántica de advertencias ya correcta: rojo junto a la precaución sobre positivo constante/picos; amarillo para la variación de sistemas de motocicleta.
- Capturas inspeccionadas: móvil 390 px y escritorio 1440 px. La auditoría visual completa de M7 continúa abierta.

## Resultado de QA geométrico M7 — PASS (2026-12-08)

- Commit de código probado: `efdc3f59b7523eb8cbe72325b11d99fb4f57a0d7`.
- Run: `48132452293`; job «M7 · capturas renderizadas focalizadas»; artifact `qa-rendered-m7-432`, ID `16198883476`.
- PASS en ocho viewports (320, 360, 390, 430, 768, 850, 1024 y 1440 px).
- Las tres secuencias contienen exactamente 4, 2 y 4 figuras, conservan el orden, usan `column` hasta 850 px y `row` desde 1024 px; los hints hermanos existen y permanecen ocultos conforme al CSS.
- En todos los viewports: 59 imágenes, cero rotas, cero alt ausentes, cero overflow horizontal; icono de advertencia 34×37 px con error de proporción 0.00027.
- Se confirma M7-IMG-001 (agrupación y orientación responsive) corregido y verificado. EPC inline, recursos Volvo/Z125, composición Ford y advertencias mantienen los controles de integridad previos.
- Pendiente de la auditoría visual integral: cotejar el resto de las figuras contra páginas fuente y comparar visualmente los archivos PNG (1068×1658) y WEBP (755×947) de la fotografía física Ford antes de decidir si son recursos distintos o duplicación. No eliminar ninguno sin evidencia.


## QA visual y geometría responsive — PASS (2026-12-08)

- Commit de M7 revisado: `bbec1dd14b71df3ab49025508f8add45483c4ebd`; el HTML de M7 no cambió durante las correcciones M4/M6.
- Artifact: `qa-rendered-m7-429`, ID `16198999085`; 59 imágenes, cero rotas, cero alt ausentes y cero overflow horizontal.
- QA visual general `qa-visual-manual-429`: M7 sin incidencias en los ocho anchos.
- Geometría observada:
  - Grupo «identificación y componentes de relés»: cuatro imágenes; se apilan en móvil y se disponen en secuencia horizontal en escritorio.
  - Grupo de tres vistas del relé GV58LAU: secuencia horizontal con desplazamiento interno en móvil y escritorio.
  - Grupo Mitsubishi L200: dos imágenes apiladas en móvil y horizontales en escritorio.
  - Grupo Kill Switch y empalmes de motocicleta: cuatro imágenes apiladas en móvil y horizontales en escritorio.
- Los cuatro grupos mantienen `role=region`, etiqueta accesible y `tabindex=0`; el desplazamiento es interno y no produce overflow del documento.
- La captura móvil 390 px revisada confirma el apilado vertical de los grupos editoriales; la captura escritorio 1440 px confirma la composición horizontal.
- No se elimina ninguna de las variantes PNG/WebP de la fusilera Ford: no se ha demostrado que sean duplicados byte a byte ni que representen exactamente el mismo recorte. Mantener ambas hasta una comparación concluyente.
- Estado: revisión visual responsive completada; equivalencia de variantes Ford queda como observación no bloqueante.

## MAN-M7-VISUAL-011 — orden y agrupación de fotografías GV58LAU (2026-12-08)

- Fuente visual inspeccionada: `documentos/fuentes/manual/manual045.png`, complementada con páginas 44 y 46.
- HTML actual: `modulos/modulo7.html`, blob `76981e03ea238d1497819fb39c5c3805d2e87cc5`.
- En la página fuente 45, el conjunto de arnés y relé (vista lateral, lado del pin 86) aparece primero como fotografía horizontal ancha; debajo aparecen dos detalles: vista lateral y vista inferior.
- En el HTML, las figuras se presentan en este orden: vista inferior (`m7_rele_gv58lau_vista_inferior_fuente.png`), vista lateral (`m7_rele_gv58lau_vista_lateral_fuente.png`) y conjunto (`m7_rele_gv58lau_conjunto_fuente.png`). El orden está invertido respecto de la fuente y las tres figuras no comparten un contenedor de secuencia común.
- Impacto: se pierde la secuencia de lectura de la página fuente y se separa el conjunto general de sus vistas de detalle.
- Recomendación: ordenar conjunto → vista lateral → vista inferior y agrupar las tres figuras como una secuencia accesible/responsive, conservando el orden en móvil y escritorio.
- Estado: ABIERTO. No se modificó HTML/CSS/JS/assets.

## MAN-M7-EDIT-001 — referencias editoriales a fuentes y metatexto (2026-12-08)

- En `modulos/modulo7.html` se localizaron expresiones como «sección fuente», «La fuente muestra», «documentados en la fuente», «Referencia visual específica del GV58LAU», «Referencia visual de la comprobación…» y «Símbolo de advertencia incluido en el material de referencia» (líneas aproximadas 88–121, 159, 192, 391, 550, 630, 659, 666 y 669).
- Estas expresiones describen la procedencia o la función editorial de las imágenes en vez del elemento técnico mostrado. Algunas advertencias y limitaciones técnicas que acompañan las figuras sí son útiles y deben conservarse.
- Recomendación: sustituir captions/metatexto por descripciones directas del componente, posición, conexión o condición visible; eliminar etiquetas genéricas «referencia visual» y menciones a la fuente/manual, sin eliminar advertencias de compatibilidad ni restricciones técnicas.
- Estado: ABIERTO para fase de corrección autorizada. No se modificó el módulo.

## Implementación MAN-M7-VISUAL-011 / MAN-M7-EDIT-001 — 2026-12-08

- Estado: IMPLEMENTADO.
- Se reordenó la secuencia GV58LAU conforme a la página 45: conjunto → vista lateral → vista inferior.
- Las tres figuras ahora comparten una secuencia accesible con `role=region`, etiqueta descriptiva y comportamiento responsive existente.
- Se actualizaron alts/captions para describir las vistas sin metatexto de procedencia; se conservaron las advertencias técnicas de compatibilidad.
- Inventario: 59 imágenes antes/después.
- Verificación manual: índices HTML confirman el orden fuente y la secuencia tiene un solo contenedor.
- Commit: `20c3d95ef7651d9a2c0868ee0277187040d26b6f`.



## Continuidad de cotejo M7 — página fuente 45 y fotografía Ford — 2026-12-08

- Se inspeccionó visualmente `manual045.png`: la fuente muestra diagrama de relé y tres fotografías GV58LAU en el orden conjunto → vista lateral → vista inferior. La secuencia web ya coincide con ese orden por MAN-M7-VISUAL-011.
- La comparación del par Ford continúa abierta: `ford-territory-2025-fusilera-fisica.webp` (755×947) pudo inspeccionarse; el PNG (1068×1658) excede la respuesta directa del conector. Se intentó recuperar por rangos base64 hasta más de 80,000 líneas, pero el conjunto incompleto no produjo una imagen verificable.
- No se modificó ni sustituyó ninguno de los dos recursos Ford. No usar el WebP como reemplazo del PNG hasta comparar su contenido.
- Estado: orden GV58LAU completado; cotejo Ford y auditoría visual integral siguen abiertos.


## Nuevo intento de recuperación del PNG Ford — 2026-12-08

- La lectura segmentada de 1,000 y 2,000 líneas devuelve fragmentos base64 parciales válidos; los rangos de 10,000 y 18,000 líneas también se pudieron consultar individualmente.
- La concatenación del archivo completo en una sola ejecución excedió el límite RPC y no produjo un PNG verificable. No se modificó el archivo ni se utilizó el WebP como reemplazo.
- La diferencia de dimensiones conocidas (PNG 1068×1658; WebP 755×947) impide asumir que ambos son equivalentes o que solo cambia la compresión.
- Estado: BLOQUEADO. Mantener ambos recursos hasta disponer de descarga/materialización binaria completa y cotejo visual.


## M7-IMG-011 — duplicación y figura Ford mal asignada en el bloque Honda (2026-12-08)

- Ubicación: modulos/modulo7.html, bloque «Cómo reconocer el fusible o relé de ignición», antes de «Consideraciones sobre la bobina del relé de ignición».
- Hallazgo: el bloque repetía el texto que presenta la fusilera Honda Africa Twin 2022 y añadía una segunda figura con el recurso ford-territory-2025-fusilera-fisica.webp y pie/alt de Ford. El ejemplo Honda ya tiene su imagen correcta en el paso «Sistema EFI» anterior; el ejemplo Ford conserva su propia fotografía PNG en su sección.
- Corrección: se retiraron únicamente el párrafo Honda repetido y la figura Ford mal asignada. Se conservó el párrafo «Relé frente a fusible», el resto del procedimiento, la imagen Honda original del bloque Sistema EFI y la fotografía PNG del ejemplo Ford. No se eliminó ningún archivo de assets ni se modificó CSS.
- Respaldo: blob previo da8eebd36b427b050ce3e15d2f68ea89674e37a7.
- Verificación estática: 1 referencia a la imagen Honda correcta; 0 referencias al WEBP Ford incorrecto; 1 referencia al PNG Ford; texto técnico «Relé frente a fusible» conservado.
- QA visual focalizado posterior: pendiente; la evidencia previa de M7 no certifica este cambio.
- Estado: IMPLEMENTADO; QA visual pendiente.


## Corrección del método de recuperación — 2026-12-08

- Se logró recuperar el PNG completo mediante una sola lectura base64 de 90,000 líneas: 5,483,623 caracteres, firma PNG válida y dimensiones 1068×1658 (relación 0.644).
- El intento de enviar el data URI completo al visor de imágenes falla por límite RPC; fragmentos parciales no constituyen un PNG válido. No se pudo materializar el archivo localmente con las herramientas disponibles.
- El WebP mide 755×947 (relación 0.797); la diferencia de proporción impide asumir equivalencia o simple compresión.
- Estado: BLOQUEADO para cotejo visual. Mantener ambos archivos sin cambios hasta disponer de materialización binaria local.


## MAN-M7-IMG-002 — composición responsive de la secuencia GV58LAU (2026-12-08)

- Fuente renderizada: `documentos/fuentes/manual/manual045.png` (918×1188 px). La página muestra el diagrama del relé en la zona superior; después, una fotografía ancha del conjunto arnés/relé; debajo, dos detalles separados en una fila: vista lateral y vista inferior.
- Web: `modulos/modulo7.html`, contenedor `.image-sequence.image-sequence--m7` con los tres recursos en el orden correcto ya implementado por MAN-M7-VISUAL-011: conjunto → vista lateral → vista inferior.
- Capturas web de M7: `production-module-m7-390.png` y `production-module-m7-1440.png`, artifact `qa-visual-manual-477` ID `16218987177`; métricas del mismo informe.
- En 390 px, el grupo se apila verticalmente: tres imágenes de 286×128, 286×137 y 286×242 px; contenedor 308 px, sin scroll horizontal. En 1440 px, las tres imágenes se presentan en una sola fila: 804×360, 662×316 y 342×289 px; el contenedor tiene 988 px y `scrollWidth` 2241 px. En 1024 px el contenedor tiene 575 px y `scrollWidth` 2241 px.
- Diferencia frente a p.45: en escritorio la web no conserva la composición de una imagen ancha arriba y dos detalles debajo; las tres figuras quedan en una sola fila desplazable. La secuencia se ordenó correctamente, pero la agrupación visual no coincide con la fuente y requiere scroll horizontal incluso en escritorio.
- Dimensiones individuales de las figuras dentro del PNG fuente: no disponibles como metadato independiente; se registra el tamaño de página 918×1188 px y la disposición relativa descrita, sin estimar píxeles de cada objeto.
- Clasificación: composición / escala / desplazamiento horizontal. Estado: ABIERTO para fase de corrección autorizada. No se modificó HTML/CSS/JS/assets.

## MAN-QA-EXPECTATIONS-002 — clasificación de incidencias M7 del run 48162724041

- El global reporta 24 fallos M7 repetidos en ocho viewports. Dos expectativas son obsoletas: la prueba espera tres grupos y un inventario anterior, mientras que la estructura actual documentada tiene cuatro grupos 4/3/2/4; la corrección de Ford/Honda ya eliminó la figura WEBP Ford mal asignada. No se debe restaurar ese recurso ni el inventario anterior.
- El tercer fallo es real y queda asociado a MAN-M7-IMG-002: el grupo GV58LAU se convierte en fila horizontal desplazable a partir de 1024 px (`scrollWidth` 2241 frente a 575/988 px disponibles), cuando la fuente p.45 presenta una imagen ancha seguida por dos detalles debajo.
- La consola reporta además un error externo de YouTube `compute-pressure` en `youtube-nocookie.com`; no se clasifica como error JS local.


## Corrección M7-IMG-007 — foto posterior de fusilera verificada (2026-12-08)

- Se cotejó Word Parte V `word/media/image8.jpeg` (párrafo 55, 1626×3629 px), correspondiente a la nota de inspección de la parte posterior de la fusilera.
- El recurso web `assets/images/m7_bomba_fusible_parte_posterior.jpeg` es visualmente la misma fotografía y tiene las mismas dimensiones naturales 1626×3629 px. El HTML M7 la referencia una vez, dentro del procedimiento de inspección posterior de la fusilera.
- El artifact `qa-rendered-m7-484` ID `16220807386` confirma que carga en los ocho viewports, con alt descriptivo y sin overflow global. `relayFusePhotoCount=0` mide un selector de clase separado y no indica ausencia de esta fotografía.
- Se corrige la referencia de nombre anterior `m7_fusilera_reles_foto_fuente.png`: el archivo productivo vigente es `m7_bomba_fusible_parte_posterior.jpeg`. M7-IMG-007 queda CERRADO en cuanto a presencia y correspondencia de esta fotografía.
- El único fallo M7 del run 48169423135 fue el ancho de la figura de distribución Volvo (432 px naturales renderizados a 442 px en 1024); corrección CSS registrada en MAN-IMG-LAYOUT-004E/004F, re-test pendiente.
