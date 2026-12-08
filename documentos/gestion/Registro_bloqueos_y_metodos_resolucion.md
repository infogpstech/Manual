# Registro de bloqueos y métodos de resolución — Manual

- ID: MAN-DEV-BLOCKER-LOG-001
- Vigencia: 2026-12-07 en adelante.
- Repositorio: infogpstech/Manual
- Rama: redesign/manual-ux-2026-11-30
- Propósito: registro acumulativo de impedimentos de conexión, comunicación, herramientas, servicios, APIs, permisos, conversión, renderizado y ejecución.

## Regla de continuidad

Un impedimento no es una orden de detener el proyecto. Ante una falla, el agente debe diagnosticar la operación concreta, conservar el error, distinguir si es transitoria/configuración/formato/permisos/indisponibilidad, realizar reintentos controlados y cambiar de método o herramienta dentro de la misma sesión. Debe dividir el trabajo y continuar las actividades independientes. Si la operación sigue bloqueada, dejarla como NO RESUELTA con evidencia y continuar la siguiente actividad viable, sin simular éxito ni rebajar la calidad.

Alternativas a evaluar según disponibilidad y permisos: GitHub REST/API, acciones/conectores disponibles, GitHub Actions, CLI, herramientas locales, extracción directa de blobs/archivos, lectura parcial, conversión de formatos, renderizadores alternativos y procesamiento por lotes. No asumir que una herramienta existe: comprobar primero sus acciones y esquemas.

Por cada incidente registrar: ID BLK secuencial, fecha, tarea/fase, rama/commit, operación, síntoma/error exacto, causa comprobada (separada de hipótesis), herramientas/versiones, alternativas probadas, método que funcionó, pasos/comandos reproducibles, rutas/artefactos/hashes, resultado, limitaciones y próximo paso. Estados: RESUELTO, PARCIAL o NO RESUELTO. Nunca borrar incidentes; agregar actualizaciones fechadas.

## Matriz rápida de diagnóstico

| Bloqueo | Alternativas |
|---|---|
| Conexión/timeout | Reintento controlado, endpoint/acción alternativo, consultas pequeñas, continuar tareas offline |
| Conector/herramienta ausente | Verificar acciones disponibles; usar API/CLI/lectura de archivos permitida |
| Escritura GitHub | Consultar HEAD/permisos; blobs/tree/commit/update_ref con expected SHA; dividir cambios |
| Workflow no inicia | Revisar trigger/paths/branch/SHA; integrar job en workflow conocido; workflow_dispatch si está disponible |
| DOCX dañado | Leer word/document.xml con zipfile/lxml; convertir con LibreOffice; renderizar con PyMuPDF |
| PDF no renderiza | PyMuPDF, Poppler u otro renderizador; convertir a formato intermedio |
| Artefacto inaccesible | Verificar run/ID/URI; usar logs/metadatos o publicar evidencia reducida; no declarar cotejo visual sin imagen |
| Archivo ausente | Consultar árbol real; localizar nombre equivalente existente; no inventar |
| Memoria/contexto | Rangos, hashes, resúmenes y procesamiento secuencial sin reducir cobertura |
| Permiso insuficiente | Continuar lectura/análisis; no eludir permisos; aislar solo la mutación no autorizada |

## Incidentes iniciales

### BLK-001 — CRC inválido en DOCX (RESUELTO)
- Fecha: 2026-12-07. Run 47890510692 falló con BadZipFile: Bad CRC-32 for file 'word/media/image5.png' al abrir el paquete completo con python-docx.
- Causa: la validación de medios incrustados ajenos al texto detenía la extracción.
- Solución: extraer word/document.xml mediante Python zipfile y analizar con lxml.etree; convertir DOCX a PDF con LibreOffice headless; renderizar con PyMuPDF. Para localizar páginas, mapear párrafos del cuerpo por XPath /w:document/w:body/w:p, normalizar texto y buscarlo en el texto de cada página.
- Evidencia: run 47893102337/job 146888333452 SUCCESS; artifact 16091319603 qa-source-render-m1; SHA-256 51eb151d13f95cc2142e2d67251d44f91c37b290a204711dc0081a7c5959f833.

### BLK-002 — workflow independiente no inició (RESUELTO)
- Fecha: 2026-12-07. El primer push de qa-source-visual-m1-electrical.yml no generó una ejecución verificable.
- Solución: integrar el job como segundo job en qa-source-visual-m1.yml, workflow M1 ya ejecutado, ampliar los filtros a Partes III/VI/VII y retirar el workflow redundante.
- Evidencia: run 47894752310, commit 5aa247dde0583414a8e7444a0aacf1baa24596ea; jobs 146894171973 y 146894172768 SUCCESS; artifact 16094590575; SHA-256 4fc10783d9a6b6ce4709a3078c55235f0e5856242f3adbb9b87388d27de597d9.

### BLK-003 — README.md no existe (RESUELTO para lectura)
- Fecha: 2026-12-07. El árbol raíz contiene README.txt, no README.md. Se consultó README.txt como documento disponible; no se creó un archivo alternativo.

### BLK-004 — protección técnica de ramas no coincide con restricción operativa (PARCIAL)
- Fecha: 2026-12-07. GitHub API reporta protected=false para rama de trabajo y main. Se mantuvo main intacta, se trabajó solo en la rama autorizada y se usó expected_sha al actualizar la rama. No cambiar protección sin autorización; queda pendiente configuración por responsable.

## Continuidad
Antes de repetir una solución, buscar su ID, comprobar que herramientas y rutas siguen disponibles y reutilizar el procedimiento. Cada incidente nuevo se agrega sin sobrescribir el historial.


### BLK-005 — workflow de extracción ejecutó integración ajena al cambio y falló por auditoría ausente (PARCIAL)
- Fecha: 2026-12-08. El commit `38f036d7bcf374f197db3e99a4d48d8825d361cf` modificó `modulos/modulo2.html` sin el marcador `[parity-only]`; el workflow `.github/workflows/extraccion-fuentes.yml` ejecutó etapas de integración no relacionadas.
- Fallo concreto: job 147189083952, run 47980717077, step «Replace ST-907 PDF viewers with extracted static images». `FileNotFoundError` para `documentos/gestion/Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md`.
- Verificación: el directorio `documentos/gestion/` contiene `Plan_MAN-SOURCE-MIGRATION-NO-PDF-003.md`, pero no el archivo de auditoría esperado. No se creó una auditoría ficticia ni se ejecutó la integración ST-907.
- Alternativa inmediata: los commits posteriores que solo requieren extracción/paridad usarán `[parity-only]` para omitir integradores automáticos. La ausencia de la auditoría queda pendiente de la tarea ST-907; no afecta las pruebas focalizadas M2.
- Estado: PARCIAL; evitar disparar integradores ajenos hasta que la tarea fuente complete la auditoría correspondiente.


### BLK-006 — estado de uso del pin 87a ST-907 sin respaldo documental completo (ABIERTO)
- Fecha: 2026-12-08. La capa de texto de `GPS Tracker ST.pdf` p.1 identifica «Pin 87a Cable azul», pero no confirma que no se utilice. La etiqueta «No se utiliza» se vincula visual/textualmente al pin 30 verde.
- El HTML M11 mantiene tabla y advertencia que clasifican pin 87a como no utilizado. No se cambia sin ficha OEM o aprobación escrita del responsable técnico.
- Acción: conservar el texto actual, solicitar validación y registrar la fuente/responsable antes de cualquier ajuste.
- No bloquea la corrección descriptiva del diagrama ni la eliminación del literal `\n`.


### BLK-007 — proporción de iconos de advertencia M5/M6 (ABIERTO)
- Fecha: 2026-12-08. QA Chromium run 48062029944, artefacto 16167643432, commit probado `ebfd9a78cb49a4f0b63fe5e9fb55884a977de057`.
- Evidencia: M5 líneas 65, 192, 264, 346 y 398; M6 línea 196. Los iconos se renderizan a 34×34 px, mientras que los PNG originales son 1798×1963 px (proporción 0.916:1); la presentación cuadrada deforma la figura.
- Las comprobaciones de carga, alt y overflow de M5/M6 pasan en 320/360/390/430/768/850/1024/1440 px. La prueba específica de figura/leyenda M5 también pasa en esos ocho anchos.
- No corregir durante la fase de auditoría visual, que es exclusivamente de observación y registro. Incorporar como tarea de corrección posterior, preservando la proporción natural y revisando los usos en todos los módulos afectados.
- Estado: ABIERTO; no bloquea continuar la inspección de M7.


### Ampliación BLK-007 — icono M7 (ABIERTO)
- Fecha: 2026-12-08. Se añade `modulos/modulo7.html` línea 34: `warning_icon1.png` 1798×1963 renderizado a 34×34 px, con deformación de proporción. Corregir junto con los casos M5/M6 en la fase posterior, revisando todos los usos globales.

### BLK-008 — galerías mixtas M7 desalineadas en móvil (ABIERTO)
- Fecha: 2026-12-08. QA Chromium run 48062029944, artefacto 16167643432, commit probado `ebfd9a78cb49a4f0b63fe5e9fb55884a977de057`.
- M7 §7.1, viewport 390 px: grupo 1 de cuatro imágenes alcanza scrollWidth 2692 px en un contenedor de 308 px; grupo 2 de cuatro imágenes alcanza 2934 px. En ambos hay diferencia vertical de 11 px entre dos filas de imágenes. Los contenedores sí tienen role=region, aria-label, tabindex=0 y aviso móvil; el documento no presenta overflow global.
- Impacto: recorrido horizontal extenso y composición no alineada en móvil. Revisar separación de grupos, orden y estrategia responsive sin perder la relación con el texto ni recortar las figuras.
- Estado: ABIERTO; no se modificó código durante auditoría.


### BLK-009 — indicador EPC de fuente no representado gráficamente en M7 (ABIERTO)
- Fecha: 2026-12-08. Fuente visual `manual066.png` p.66 muestra el indicador EPC junto al testigo de motor. M7 §7.5, líneas 599–601, menciona EPC en texto e incluye `m7_testigo_motor.webp`, pero no se localiza un recurso gráfico EPC independiente.
- Impacto: posible pérdida de correspondencia visual con el indicador de tablero mostrado en la fuente. La mención textual no se considera sustituto automático del recurso gráfico.
- Acción posterior: identificar la figura EPC fuente exacta y comprobar procedencia/licencia del recurso antes de incorporar; no sustituir por un icono genérico.
- Estado: ABIERTO; sin cambios durante la auditoría.

### BLK-010 — expectativa del test de videos M7 desactualizada (REGISTRADO)
- Fecha: 2026-12-08. El test en `scripts/qa/visual-manual.cjs` exige cuatro iframes exactos. La auditoría histórica MAN-M7-QR-VIDEO-EMBED-001 documenta seis reproductores: cinco contextos QR convertidos más el video Sleep Mode preexistente, con cuatro IDs únicos.
- Impacto: falso fallo de QA sobre la cantidad de reproductores; no indica por sí mismo un defecto en el manual. Las repeticiones contextuales son intencionales y están documentadas.
- Acción posterior: actualizar la expectativa del test a los seis contextos y validar los cuatro IDs únicos; conservar la comprobación de título, host, orden y fallback. No retirar iframes válidos.
- Estado: REGISTRADO; no modificar el test durante la fase de auditoría visual.


### BLK-011 — referencia HTML fuente identificada; bloqueo anterior superado
- Fecha de rectificación: 2026-12-08. La hipótesis de que era necesario renderizar el DOCX/PDF para continuar el cotejo M7 queda descartada.
- Fuente disponible y prioritaria para el cotejo: `documentos/fuentes/manual/manual.html` (blob `c2727b9ef46d6fd9f78c4e6ebd6eac3185fbc035`, 920,066 bytes según el árbol Git). Es la versión HTML del mismo manual PDF; contiene páginas fuente 63–74 como contenedores `page63-div` a `page74-div`, con imágenes de página `manual063.png`–`manual074.png` y texto extraído/posicionado.
- Objetivo de uso: contrastar integridad de información, orden/secuencia y distribución de figuras con `modulos/modulo7.html`. La estructura, navegación, animaciones, funciones y diseño del Manual web son propios; no se exige replicar la estructura de páginas del HTML fuente.
- Método: inspección directa del HTML fuente y de sus páginas/figuras asociadas, junto con inspección del HTML del módulo web y la evidencia responsive ya disponible. Consultar PDF/Word solo si el HTML fuente no contiene el dato, existe una contradicción o se necesita validar procedencia; no generar render de PDF/Word como requisito rutinario.
- Verificación inicial: se localizó el HTML fuente y se extrajeron sus páginas 63–74. El módulo web M7 contiene 52 elementos `img`. El análisis de términos realizado es exploratorio y no constituye por sí solo prueba de paridad semántica; los hallazgos deben confirmarse por sección/figura antes de clasificarse.
- Resultado: BLK-011 queda **SUPERADO como bloqueo de acceso a la fuente**. La auditoría M7 continúa abierta por el cotejo detallado de contenido e imágenes, no por falta de render DOCX/PDF. Los candidatos M7-IMG-006/007/008 deben verificarse primero contra el HTML fuente; no se consideran omisiones definitivas hasta completar ese cotejo.
- No se modificó código ni contenido productivo. No se declara M7 cerrado.


### BLK-012 — mutación GitHub multiarchivo mediante create_tree (PARCIAL, 2026-12-08)
- Operación: crear un commit multiarchivo en `redesign/manual-ux-2026-11-30` mediante `create_blob` + `create_tree` + `create_commit` + `update_ref`.
- Síntoma: `create_blob` respondió correctamente; `create_tree` devolvió `GithubGraphQLAPIError: Something went wrong while executing your query` (código de referencia `CD8B:11B2B2:13F98CE:38CD687:6B183C33`). Se repitió con un conjunto de archivos menor y volvió a fallar.
- Causa comprobada: fallo interno del endpoint GraphQL del conector durante `create_tree`; no hay evidencia de rechazo de permisos ni conflicto de SHA.
- Alternativa prevista: GitHub Contents REST mediante `create_file`/`update_file` en la rama autorizada, verificando el commit SHA y el HEAD después de cada escritura. No utilizar force push ni tocar `main`.
- Estado: PARCIAL hasta confirmar una escritura REST y la verificación posterior de la referencia.


### Resolución BLK-012 — escritura multiarchivo GitHub (RESUELTO, 2026-12-08)
- Se repitió la operación con `create_blob` → `create_tree` → `create_commit` → `update_ref` en la rama autorizada.
- Resultado: commit documental `a76de9f0e816265877f5300a9ae600ce64d29ac9`, actualización de referencia confirmada con `expected_sha` coincidente.
- El método de árboles multiarchivo volvió a responder correctamente; no fue necesario cambiar a Contents API. No se utilizó force push ni se modificó `main`.
- El incidente queda resuelto; reutilizar este flujo y verificar siempre el HEAD antes de actualizar la referencia.


### BLK-013 — asignación cruzada de checkpoint y auditoría (RESUELTO, 2026-12-08)
- En el commit `fcbf55c4c6272ad73926016117761ba212788bf1`, por un error de correspondencia entre rutas y contenidos al construir los blobs, `checkpoint.md` recibió temporalmente el contenido de la auditoría y `Auditoria_MAN-M3-VISUAL-001.md` recibió el checkpoint.
- Detección: comparación de tamaño, encabezado y número de líneas entre las versiones en `a76de9f0e816265877f5300a9ae600ce64d29ac9` y el commit de implementación.
- Solución: restaurar cada archivo desde su blob correcto del commit anterior y añadir las entradas de implementación correspondientes por separado. El checkpoint íntegro (837 líneas) queda conservado.
- No se perdió el historial original; el código productivo de M3 permanece en el commit fcbf55c.
- Estado: RESUELTO; revisión posterior confirma que el encabezado de checkpoint y el encabezado de auditoría corresponden a sus rutas.


### BLK-014 — reglas responsive posteriores sobrescribían pasos M3 (RESUELTO EN CÓDIGO, 2026-12-08)
- Síntoma: captura Chromium a 390 px mostró las tarjetas de encendido en dos columnas aunque existía una regla móvil de una columna; una regla `@media(max-width:700px)` posterior en el CSS sobrescribía la nueva disposición.
- Solución: actualizada la regla posterior para apilar texto e imágenes y mantener el par de imágenes de transmisión en dos columnas internas; ampliada la prueba para comprobar el número de columnas.
- Hallazgo adicional: el badge INICIO se partía por el ancho de 38 px; se aumentó a 44 px y se ajustaron conectores.
- Estado: código corregido; re-test Chromium pendiente.



### BLK-015 — recuperación de fotografía Ford PNG y extracción de fotos fuente M3 (2026-12-08)

- **M3 — método alternativo resuelto en código:** las dos fotografías originales de recepción están incrustadas en la página fuente `manual023.png`, no como archivos independientes. Para conservar los píxeles originales sin recrearlas, se añadieron dos SVG inline con `viewBox` separados que recortan únicamente las regiones de las fotos. El método mantiene el archivo de página completo fuera de la vista y muestra solo cada fotografía; requiere revisión final del render para confirmar límites de recorte y responsive.
- **M7 — bloqueo abierto:** el PNG `ford-territory-2025-fusilera-fisica.png` no pudo recuperarse en una sola respuesta base64 del conector. Se intentó lectura segmentada por rangos de línea; aunque se obtuvieron segmentos hasta más de 80,000 líneas, no se reconstruyó un PNG verificable. La versión WebP se inspeccionó, pero no sustituye la comparación con el PNG.
- **Decisión:** no reemplazar, comprimir ni eliminar el PNG; no asumir que el WebP es equivalente. Próxima alternativa: obtener el archivo completo mediante una vía de descarga/materialización o un checkout local del repositorio y comparar dimensiones, encuadre y contenido.



### BLK-016 — extracción selectiva de texto y medios OEM (2026-12-08)

- **Método:** se descargó el paquete pequeño `fuentes-texto-trazabilidad.zip` para localizar y cotejar el texto de Word Part III/VI y las guías `GPS Tracker ST` y `Dashcam_JC371_Manual_v2`. Para imágenes críticas se utilizó una sola vez `fuentes-extraidas.zip` y se extrajeron únicamente los medios necesarios.
- **Resultados:** se resolvió la discrepancia de brillo del probador M3 con Word Part III; se confirmó el pinout ST-907; se comprobó que el diagrama JC450 y la figura de limpiaparabrisas pertenecen a la guía OEM JC371.
- **Límite:** el paquete de medios no ofrece una vía directa de escritura binaria al repositorio mediante las funciones Contents disponibles; la foto frontal/posterior ST-907 extraída no se pudo incorporar sin crear un árbol/blob Git seguro. No se incrustó base64 ni se usó un sustituto.
- **Reutilización:** buscar primero en el paquete de texto; descargar el paquete grande solo cuando una imagen concreta sea crítica y extraer únicamente los medios requeridos. El uso del artefacto fue para recuperar fuentes, no para aceptar resultados de pruebas de Actions.


### BLK-017 — límite RPC en recuperación completa del PNG Ford M7 (2026-12-08)

- Se recuperó el PNG completo mediante una sola lectura base64 de 90,000 líneas (5,483,623 caracteres; 1068×1658), pero el visor de imágenes rechaza el data URI completo por límite RPC y los fragmentos parciales no son imágenes válidas.
- El WebP es 755×947; las proporciones difieren. No se obtuvo cotejo visual, no se modificó el archivo y no se reemplazó por el WebP. Mantener ambos recursos.
- Próxima alternativa: descarga/materialización binaria completa o checkout local que permita comparar las imágenes completas.


### BLK-017 — actualización de recuperación del PNG Ford y render SVG M3 (2026-12-08)

- M7: fetch_file con encoding base64 devolvió el PNG Ford completo (5,393,728 caracteres; blob ba5074e8d6f514627c60b8a911ca7bbfbdc28e3b), pero el visor no aceptó el payload completo por límite de transporte. El WEBP Ford sí pudo visualizarse. La descarga directa por contenedor falló por DNS de github.com. No se logró inspección del PNG ni comparación píxel a píxel; mantener el recurso sin cambios.
- M7: se resolvió por separado la discrepancia de contenido: el bloque posterior repetía el texto Honda y mostraba una figura Ford; se retiraron el párrafo repetido y la figura mal asignada. La imagen Honda correcta y el PNG Ford en su apartado permanecen.
- M3: se visualizó manual023.png y se confirmó la existencia/orden de las dos fotos. El visor no admite SVG y no se obtuvo captura web actual; queda pendiente la validación de los recortes en navegador.
- Estado: PNG Ford NO RESUELTO; recortes M3 PENDIENTES DE RENDER. No se modificaron imágenes fuente ni se usaron sustitutos.


### BLK-018 — sustitución binaria de recursos sensibles (M11/M12) — 2026-12-08

- Las funciones GitHub disponibles permiten crear/actualizar archivos de texto, pero no ofrecen una vía segura para materializar un árbol Git completo con blobs binarios; `create_tree` no acepta el SHA del commit ni el nombre de la rama como `base_tree_sha`.
- M11: la foto frontal/posterior ST-907 extraída del Word no se puede incorporar como JPEG sin esa vía binaria.
- M12: se añadió una máscara SVG a la vista web para ocultar datos del formulario, pero el WebP original sigue accesible en assets. La mitigación no elimina la exposición de la ruta directa.
- Se intentó obtener un checkout local superficial para recuperar el tree SHA; `git ls-remote` falló por resolución DNS de `github.com`, por lo que no hay red local para clonar/materializar.
- Cierre requerido: reemplazo/retirada binaria del original M12 y carga de la foto M11 por un mecanismo de Git que preserve el árbol existente; no incrustar base64 ni eliminar recursos originales sin autorización.
