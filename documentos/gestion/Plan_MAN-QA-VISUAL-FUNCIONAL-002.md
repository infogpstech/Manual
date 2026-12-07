# Plan MAN-QA-VISUAL-FUNCIONAL-002 — auditoría visual y funcional del Manual

- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **HEAD de inicio:** `fb2bcd14051d3cbe804fdbd3358fac93da68bd7c`.
- **Fase:** auditoría documental/visual; sin cambios de código ni recursos productivos.
- **Auditoría única:** `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- **Registro maestro:** `documentos/gestion/Tareas_activas_39.md`.

## Objetivo
Cotejar el manual web actual con el PDF consolidado y las siete partes DOCX, verificando contenido, secuencia, recursos gráficos, jerarquía, navegación, comportamiento y adaptación responsive. Registrar únicamente hallazgos sustentados por evidencia actual.

## Criterios editoriales vinculantes
1. La portada es independiente y precede al contenido de los módulos.
2. La introducción se presenta de forma breve en el panel lateral y de forma completa al inicio de M1, después de la portada.
3. La tabla de contenido del PDF no se reproduce como página web; la navegación del manual corresponde al panel lateral, con jerarquía y enlaces propios.
4. El panel lateral debe reflejar la sección visible, incluso cuando el usuario se desplaza manualmente, además de responder a enlaces y hashes.
5. El glosario al final de los módulos es la ubicación correcta.
6. No se marcan como defectos diferencias que sean adaptaciones intencionales de la experiencia web frente a la composición del PDF.

## Secuencia de trabajo
### Fase A — estructura y navegación
- [x] Verificar HEAD de rama de trabajo y confirmar que main no se modifica.
- [x] Leer las dos normas vigentes, README y registros de gestión.
- [x] Inspeccionar portada, panel lateral, introducción y glosario de M1.
- [x] Registrar QA-VIS-001: sincronización del estado activo durante scroll manual.
- [ ] Probar en navegador enlaces profundos, scroll, apertura contextual, acordeones y panel lateral en móvil/escritorio.
- [ ] Continuar el análisis de estructura módulo por módulo.

### Fase B — paridad de contenido y medios
- [x] Cotejar M1 con PDF pp. 5–8 y DOCX Parte I párrafos 109–182: introducción, presaberes, conocimientos y glosario; registrar QA-VIS-002/003/004. Medios fuente de esos pasajes: ninguno identificado.
- [ ] Completar cotejo de los demás bloques de Parte I en sus módulos de destino; M1 no cierra la paridad integral de Parte I.
- [ ] Continuar con M2 y repetir para M3–M10 con sus fuentes correspondientes.
- [ ] Mantener M11/M12 como manuales complementarios diferenciados.
- [ ] Clasificar cada recurso como icono, fotografía, infografía, diagrama, formulario u otro.
- [ ] Registrar toda omisión, duplicación o diferencia confirmada con evidencia precisa.

### Fase C — responsive y funcionamiento
- [ ] Revisar móvil como prioridad y escritorio como contraste.
- [ ] Comprobar navegación lateral, estados activos, acordeones, enlaces profundos, animaciones y desbordamiento.
- [ ] Registrar viewport, navegador y módulo de cada observación.
- [ ] Mantener pendientes las pruebas que requieran el entorno Beta y declararlas expresamente.

### Fase D — cierre
- [ ] Completar el cotejo de las siete partes y PDF.
- [ ] Consolidar hallazgos y correcciones requeridas en el único informe.
- [ ] Cerrar solo cuando cada área tenga evidencia y estado explícito.

## Avance de M1 (2026-12-07)
- Introducción PDF p. 5: coincide con el bloque introductorio web.
- Presaberes PDF p. 6: contenido principal conservado; se registra una diferencia terminológica en «Triangulación/Trilateración».
- Conocimientos PDF p. 7: se registran condensaciones/omisiones en QA-VIS-002.
- Glosario PDF p. 8: se registran definiciones abreviadas y cambio de «Ubicación (Pooling)» en QA-VIS-003; la ubicación del glosario al final de M1 es correcta.
- No se identificaron imágenes fuente en los pasajes de M1 cotejados.
- Pruebas de navegador y responsive pendientes.

## Restricciones
- No modificar HTML, CSS, JavaScript ni recursos productivos durante la auditoría.
- No crear auditorías paralelas por módulo.
- No copiar hallazgos de informes históricos eliminados sin verificarlos.
- No inferir contenido fuente ni aprobar figuras sin cotejo directo.
- Actualizar tareas, pruebas Beta, changelog y checkpoint al registrar avances.


## Avance de M2 (2026-12-07)
- Cotejo textual PDF pp. 9–13 y DOCX Parte I, párrafos 199–395: texto de modelos y tablas de pines revisado.
- QA-VIS-005: precauciones específicas GV58LAU incompletas en web.
- QA-VIS-006: contradicción de método de conexión GV75W entre fuente y web; decisión técnica pendiente.
- QA-VIS-007: IP67 y uso en maquinaria pesada añadidos sin respaldo en el pasaje fuente cotejado.
- QA-VIS-008: pin 6 de tierra pierde puntos de conexión fuente.
- QA-VIS-009: se omite diferencia física entre versiones GV58LAU.
- Figuras, recortes, escala y fuentes de periféricos/CAN-LIN pendientes.


## Avance de M3 (2026-12-07)
- Texto de preparación, formulario, recepción, inspección y comienzo de preinstalación cotejado con PDF pp. 20–35 y DOCX Parte II.
- QA-VIS-010: secuencia de recepción reordenada y saludo duplicado.
- QA-VIS-011: discrepancia interna de la fuente en secuencia Smart Key; la web remite al procedimiento OEM y queda pendiente validación técnica.
- QA-VIS-012: la fuente propone estimar voltaje por brillo del probador de línea; la web lo prohíbe y prioriza multímetro; validar criterio técnico.
- Figuras fuente image15/image16/image17 coinciden visualmente con los recursos web; las demás figuras y el formulario siguen pendientes.


## Complemento de M3 — revisión de medios (2026-12-07)
- Se confirma que la fotografía de baterías reales en serie/paralelo (DOCX Parte III, imagen 14) no aparece en M3; la web utiliza esquemas explicativos. QA-VIS-013 registra la omisión y deja pendiente la decisión editorial.
- Se amplía QA-VIS-012: las imágenes fuente 18 y 19 de uso del probador de línea tampoco están referenciadas en M3, en coherencia con el cambio del método de medición que requiere validación técnica.


## Avance de M4 (2026-12-07)
- Se cotejó texto de arnés, calibres 16/22, puntos de conexión, tendido, empalmes, encintado y terminales contra DOCX Parte III/IV.
- Se verificaron visualmente cuatro imágenes fuente: puntos de conexión (image39), recorrido del arnés (image40), calibres (image41) y empalmes escalonados (image42); coinciden con los recursos web.
- QA-VIS-014: advertencia general contra soldadura contradice la recomendación fuente específica para micrófono.
- QA-VIS-015: faltan detalles de conexión y ubicación del micrófono en su sección web.
- QA-VIS-016: «Norma Técnica» sobre Western Union carece de referencia normativa identificada.
- Resto de imágenes, pruebas, periféricos y responsive pendientes.


## Avance de M5 (2026-12-07)
- Texto de multímetro, probador de línea, desarmadores, cúter, pelacables, remachadora, herramientas y materiales cotejado con PDF pp. 14–20 y DOCX Parte II.
- QA-VIS-016: medidas Torx/hex y sockets 5.5/7/10 mm, incluida referencia Ford Escape 2008–2012, sin respaldo en el pasaje fuente.
- QA-VIS-017: contradicción entre M3 (no usar brillo para determinar voltaje) y M5 (brillo como referencia aproximada).
- QA-VIS-018: duplicación de identificación coaxial/fibra óptica entre M4/M5 y desmontaje entre M5/M6; definir ubicación canónica.
- Imágenes fuente y responsive pendientes.


## Avance de M6 (2026-12-07)
- Texto de reinstalación, limpieza, desinstalación y reactivación cotejado con PDF pp. 100–108 y DOCX Parte VII.
- QA-VIS-019: omisión del método fuente de localización por botón de pánico y su figura.
- QA-VIS-020: falta el umbral de un mes y las condiciones de reemplazo por unidad REC en reactivación.
- QA-VIS-021: procedimiento detallado de desmontaje/almacenamiento es contenido adicional sin fuente directa identificada en los pasajes cotejados.
- Figuras y responsive pendientes.


## Reanudación secuencial M1 — cobertura pendiente (2026-12-07)
- El informe vigente incorpora QA-VIS-023: la sección M1 1.2.1–1.2.10 no tiene páginas PDF ni párrafos DOCX trazados en el cotejo registrado (PDF pp.5–8 / DOCX Parte I párrs.109–182 solo acreditan los otros bloques revisados). Es una brecha de evidencia, no una omisión confirmada.
- Inventario estructural de M1: cuatro acordeones, diez subsecciones en 1.2, dos tablas en 1.2, una tabla de glosario y dos iconos de advertencia; no se encontraron formularios ni reproductores.
- M1 permanece abierto. Próximo: obtener el mapeo fuente de 1.2.1–1.2.10, cotejarlo y completar revisión visual/responsive antes de M2. No se modificó código ni assets.


## M1 — trazabilidad de fundamentos eléctricos (2026-12-07)
- Se consultó el artefacto fuentes-texto-trazabilidad del run 47842603679 (artifact 16070121595; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19) y se verificaron los blobs de las siete partes DOCX y del PDF en la rama.
- La sección web M1 1.2 no existe como sección equivalente en Parte I; algunos temas tienen correspondencia distribuida en Parte III, VI y VII (voltaje/baterías, fusibles/relés, alimentación/ignición, tierra y alternador). Se documentaron rangos de párrafos y páginas en QA-VIS-023.
- No se localizaron «Ley de Ohm», «P = V × I», «PWM» ni la clasificación de señales analógicas/digitales en las siete partes principales/PDF. Manuales complementarios quedan excluidos como fuente para este cotejo.
- Se detectó diferencia de fuente: DOCX Parte VII desarrolla alternador/sistema de carga (párrs.1266–1291), pero el texto extraído del PDF consolidado no contiene el término «alternador».
- M1 sigue abierto: falta cotejo frase por frase, revisión visual de tablas/avisos y responsive. No avanzar a M2.


## M1 — hallazgos adicionales de sección 1.2 (2026-12-07)
- QA-VIS-024: se confirma que Ley de Ohm, P=V×I, PWM, clasificación analógica/digital y explicación del sentido de electrones no tienen correspondencia directa localizada en las siete fuentes principales/PDF. Aprobación técnica pendiente; no retirar durante auditoría.
- QA-VIS-025: DOCX Parte VII, párrs.1266–1291, desarrolla diagnóstico de alternador/sistema de carga; el PDF consolidado no contiene ese bloque en su extracción textual. Prevalencia documental pendiente.
- Mantener QA-VIS-023 abierto para cerrar la matriz completa de 1.2. M1 no está cerrado; no avanzar a M2.


## M1 — inventario visual de figuras, iconos y tablas (2026-12-07)
- Parte I DOCX párrs.109–182 y PDF pp.5–8 no contienen figuras didácticas asociadas a los bloques cotejados; los medios de Parte I se ubican en portada y secciones posteriores.
- M1 web contiene dos warning_icon.png, inspeccionados visualmente como triángulos amarillos de advertencia; CSS 34×34 px, object-fit:contain. Se clasifican como iconos, no como imágenes didácticas.
- Dos tablas de M1 usan .table-scroll y overflow-x:auto; .control-table width:100%; no tienen min-width explícito de la variante --wide.
- Pendiente prueba en navegador a 360/390/768/1366 px y validación de legibilidad/scroll/foco. M1 sigue abierto y bloquea M2.


## Continuidad de M1 — QA-VIS-027 (2026-12-07)
- Cotejar propósito/introducción y presaberes 1.1 con PDF p.5–6 y DOCX Parte I párrs.109–138.
- Registrar correspondencia fuente-web y diferenciar ampliaciones de omisiones; conservar la corrección «trilateración».
- Dejar sin aprobación las afirmaciones ampliadas sobre transmisión sin cobertura/SIM, método LBS y seguridad universal del corte remoto hasta disponer de evidencia técnica de fabricante.
- Inventariar medios de estos bloques: sin figuras didácticas de fuente en los párrafos; medios de portada fuera del alcance técnico.
- No modificar el manual durante la auditoría. Continuar con cotejo de tablas/avisos y revisión de todos los bloques restantes de M1; M2 no inicia hasta cerrar M1.
- Limitación: no hay navegador ni consulta externa en esta conexión; no afirmar QA visual o investigación externa.


## QA-VIS-028 — tablas, iconos y revisión estática M1
- Clasificar la tabla de ubicaciones como ampliación orientativa y no como figura fuente omitida; conservar advertencia de variación por modelo.
- Confirmar que `warning_icon.png` es icono de advertencia y no imagen didáctica. Revisar la regla Add-a-Fuse junto con QA-VIS-024, sin aprobar universalidad.
- Inspeccionar estáticamente acordeones, navegación, carga del índice, foco/teclado y contenedores de tabla. Registrar expresamente que la revisión de código no reemplaza la prueba de navegador.
- Pendiente: obtener renderizado real móvil/escritorio y verificar interacción/scroll/foco. No cerrar M1 ni iniciar M2 hasta resolver pendientes.


## QA-VIS-029 — consistencia de alineación editorial M1
- Verificar si existe aprobación expresa para la alineación izquierda de `#m1-introduccion`.
- Si no existe, ajustar en implementación la regla local para respetar el texto justificado requerido por `Normas_repositorio.md`.
- No alterar CSS durante la auditoría; mantener el hallazgo abierto hasta resolución.


## Restricción de alcance confirmada por el responsable (2026-12-07)
Esta etapa es exclusivamente una auditoría visual comparativa del manual web contra PDF y Word. Se deben registrar los hallazgos en el archivo único de auditoría y continuar con el siguiente bloque. No modificar código, contenido web, estilos, recursos, imágenes ni estructura. No aplicar correcciones ni implementar ampliaciones. La revisión estática de código no sustituye la comparación visual del renderizado. Si no se dispone de vista renderizada, dejar ese control pendiente y no declararlo aprobado. La implementación solo podrá comenzar en una fase posterior con autorización expresa.


## QA-VIS-030 — cotejo visual de introducción M1
- Alcance: PDF pp.5–8, Word Parte I párrs.109–182 y web `modulos/modulo1.html`.
- Registrar que las dos imágenes del inventario Word de Parte I están en los párrafos preliminares 1 y 3; no se localizaron medios fuente en los párrafos 109–182. Los iconos warning del HTML son iconos, no imágenes fuente.
- Comparación visual directa pendiente por falta de vista renderizada web y renders PDF/Word. No usar inspección estática como sustituto.
- No modificar manual. M1 abierto y M2 bloqueado hasta evidencia visual comparativa y resolución de pendientes.


## QA-VIS-031 — recuperar evidencia visual del manual web M1
- Recuperadas desde GitHub Actions las capturas reales de M1 generadas con Chromium/Playwright en ocho anchos (320–1440 px). El informe registra HTTP 200, cero overflow horizontal, dos imágenes cargadas, cero imágenes rotas/sin alt y cero errores JS/consola.
- Se inspeccionaron capturas móvil y escritorio: navegación compacta en móvil y panel lateral en escritorio; no se aprecia recorte lateral del contenido.
- La ejecución corresponde al commit 77d4caf; la comparación Git con HEAD actual confirma que después solo cambiaron documentos de gestión/históricos, no el manual productivo.
- Falta el render de PDF pp.5–8 y de las páginas Word correspondientes a Parte I párrs.109–182. Por tanto, queda pendiente la comparación visual fuente-web; no declarar paridad ni PASS.
- Continuar buscando alternativas de renderizado local/automatizado de las fuentes, sin pedir al responsable archivos ni intervención y sin modificar el manual o las fuentes.


## QA-VIS-032 — clasificación de avisos M1
- En el render web, el aviso «Importante: la ubicación no es universal» y «REGLA DE FUSIBLES» utilizan el mismo triángulo amarillo `warning_icon.png`.
- Mantenerlo como cuestión pendiente de clasificación: las fuentes M1 no contienen una figura equivalente para confirmar el tratamiento. Comparar con la convención de triángulos de nota importante y advertencia en otras partes del manual.
- No cambiar recursos ni CSS durante la auditoría.

## Búsqueda adicional de fuentes visuales M1
- El artefacto GitHub Pages del HEAD actual no contiene PDF/DOCX fuente. El artefacto de extracción contiene texto y medios, y renders PDF selectivos únicamente de páginas 41, 42, 67, 68, 72 y 73; no hay renders M1.
- La búsqueda de los dos nombres fuente exactos en la biblioteca de archivos no recuperó los originales. No sustituirlos por presentaciones o manuales complementarios.
- Continuar el cotejo M1 con evidencia disponible y mantener pendiente la paridad visual fuente-web. M1 abierto; M2 bloqueado.


## QA-VIS-033 — tabla M1 1.2.10 en móvil
- Confirmada compresión de la tabla de tres columnas a 320 y 390 px: encabezados y palabras se parten en fragmentos estrechos, con filas muy altas.
- El hint de desplazamiento se muestra, pero no se detecta overflow del documento. El wrapper carece de clase `.table-scroll--wide`, única variante a la que CSS aplica `min-width:520px`.
- Registrar como defecto responsive de un complemento web, no como omisión de la fuente M1. En implementación futura, usar ancho mínimo/scroll real y condicionar el hint al overflow.
- No modificar código durante auditoría. Próximo: revisar la tabla del glosario a 320/390 px y seguir manteniendo M1 abierto.


## Actualización visual de QA-VIS-029 y glosario
- Capturas CI M1 confirman alineación izquierda del propósito en 390 y 1440 px; QA-VIS-029 queda confirmado también visualmente frente a la norma de justificación.
- Tabla 1.4 revisada a 320/390 px: sin recorte lateral aparente; texto envuelto en varias líneas. No se eleva un hallazgo separado en esta pasada; mantener observación para cotejo con render Word/PDF.
- No modificar CSS ni tablas durante auditoría.


## Requisitos ampliados de auditoría visual/editorial (2026-12-07)
- Incorporar inventario de imágenes por nombre de archivo, tipo, tamaño fuente/render, relación de aspecto, posición, alineación, distancia al texto y ajuste de texto original (en línea, cuadrado, arriba/abajo, salto, delante/detrás), además de recortes, resolución y legibilidad.
- Revisar iconos funcionales integrados en texto (Lock, Unlock, Check Engine, EPC y otros testigos): archivo, significado, posición dentro de frase, dimensiones, alineación con línea base, separación y comportamiento responsive.
- Revisar títulos por economía del lenguaje y jerarquía; navegación/índice/enlaces; menciones innecesarias a PDF/Word; metatexto sobre estructura/diseño del manual y aclaraciones redundantes. La frase «imagen para referencia visual» se considera redundante salvo distinción técnica concreta.
- Registrar dimensiones/propiedades no disponibles como tales, sin estimar. No implementar cambios durante auditoría.

## QA-VIS-034 — M1, títulos y metatexto
- Título web 1.3 («Conocimientos y habilidades básicas para la instalación») más extenso que títulos fuente; revisar si «1.3. Conocimientos y habilidades básicas» conserva sentido sin repetir contexto.
- Revisar metatexto al cierre de 1.3 («Esta sección funciona como guía de conocimientos previos…») y 1.4 («Los términos describen actividades generales…»), que describen la organización del manual y no aportan contenido técnico.
- Referencias concretas como «Consultar el M5» pueden ser útiles y no deben eliminarse automáticamente.
- Navegación: índice global y enlaces de retorno identificados; interacción/destino del índice queda pendiente de prueba funcional.
- No se identificaron iconos Lock/Unlock/Check Engine/EPC en el tramo M1 revisado. Mantener inventario para módulos posteriores. M1 abierto; M2 bloqueado.


## Corrección de trazabilidad de documentos fuente M1 (2026-12-07)
- Los originales sí existen en el repositorio: PDF `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` (13,957,866 bytes; blob 2fb4f9e…); Word Parte I `documentos/fuentes/Manual Borrador_parte I.docx` (2,213,477 bytes; blob 49f85292…).
- La búsqueda fallida fue únicamente en Library. No afirmar que los originales faltan del repositorio.
- Falta resolver su descarga/renderizado local desde esta conexión para comparar PDF pp.5–8 y Word Parte I párrs.109–182. Continuar con alternativas técnicas internas, sin intervención del responsable y sin modificar documentos.


## Criterios adicionales obligatorios incorporados el 2026-12-07

- **Rótulos «referencia visual»:** buscar en todos los módulos web encabezados, títulos, subtítulos, pies o rótulos que anuncien «Imágenes para referencia visual», «Imagen para referencia visual» o equivalentes. Registrar ubicación y texto. La etiqueta debe desaparecer en la fase posterior de corrección porque todas las imágenes del repositorio son referencias visuales por su propia naturaleza. No retirar imágenes ni pies técnicos útiles. No editar durante la auditoría.
- **Triángulo amarillo:** nota importante que exige atención, pero que no representa por sí misma un riesgo de daño al sistema eléctrico por ignorarla.
- **Triángulo rojo:** advertencia cuyo incumplimiento puede causar daños al sistema eléctrico del vehículo.
- Recursos de referencia: `assets/images/warning_icon.png` (amarillo, verificado) y `assets/images/warning_icon1.png` (segundo triángulo, categoría roja según indicación del responsable). Clasificar cada bloque por su consecuencia técnica y registrar las discrepancias sin cambiar iconos.
- **Lock/Unlock:** comprobar uso independiente de `assets/images/m7_sleep_mode_locks.png` y `assets/images/m7_sleep_mode_unlocks.png`. Registrar ubicación, contexto, proporción, dimensiones, alineación y respuesta en móvil/escritorio. Nunca representar ambas funciones con la misma imagen.
- Estos controles se agregan al recorrido de todos los módulos. La auditoría continúa sin implementar ni corregir recursos o contenido.


## QA-VIS-036 — inventario inicial de iconografía transversal

- Se revisaron estáticamente los doce HTML de módulos para localizar rótulos genéricos de referencia visual, iconos de advertencia y Lock/Unlock.
- No se halló el texto literal «Imágenes para referencia visual». Se anotaron frases de pies M4/M7 y un texto introductorio de grupo M7 para evaluar economía editorial sin borrar contexto técnico.
- Se identificó el uso de triángulo amarillo en M1/M3 y triángulo rojo en M2–M9. La revisión semántica debe determinar, bloque por bloque, si omitir la indicación puede dañar el sistema eléctrico; no usar las etiquetas «importante» o «precaución» como único criterio.
- En M7, m7_sleep_mode_locks.png aparece con cierre remoto y m7_sleep_mode_unlocks.png con apertura de seguros. Ambos usos son independientes y coherentes en el HTML; falta comprobar su presentación renderizada.
- Mantener QA-VIS-032 abierto para revisar los dos avisos M1. No modificar iconos ni contenido.

 
## Prioridad principal y procedimiento de desbloqueo de renders (2026-12-07)

La comparación visual directa entre documentos fuente PDF/Word renderizados y el manual web renderizado es la prioridad principal de la auditoría. Se debe validar contenido, orden, figuras, posición, escala, proporción, recorte, pies, títulos, tablas, alineación y flujo del texto. El código fuente y el texto extraído son apoyo, no evidencia suficiente de equivalencia visual.

Cuando falte un render, investigar y probar soluciones en la misma sesión. Registrar la causa, el método que funcionó, herramientas, comandos, artefactos, rutas y limitaciones en el archivo único de auditoría y checkpoint. No dejar el bloqueo para que lo resuelva el usuario en otra interacción. La rama de trabajo permite herramientas auxiliares de QA; no se deben modificar los módulos productivos ni la rama protegida `main`.

**Método M1 creado:** workflow `.github/workflows/qa-source-visual-m1.yml`, ejecución #47890510692. Produce PDF pp.5–8 y páginas Word que contengan párrafos 109–182. Inspeccionar artefacto `qa-source-render-m1` cuando concluya y usar `word-page-paragraph-map.txt` para ubicar páginas Word. No cerrar M1 hasta realizar el cotejo real.


## Diagnóstico de la primera ejecución y reintento
- Run 47890510692: FAILURE en etapa de render Word. El log identifica `BadZipFile: Bad CRC-32 for file 'word/media/image5.png'` lanzado por python-docx al leer el paquete DOCX completo.
- HEAD c63ba8b sustituye esa lectura por extracción XML directa de `word/document.xml` usando zipfile/lxml; revisar el nuevo run para validar la solución.
- El workflow se configura para activarse también con cambios de `documentos/gestion/checkpoint.md`, de modo que el commit documental ejecute el código corregido.
- Criterio de cierre sin cambios: artefacto fuente disponible, mapa de páginas Word revisado, páginas PDF/Word inspeccionadas y cotejo lado a lado con capturas web M1 desktop/móvil registrado. Si falla, diagnosticar el nuevo log y probar método alternativo.


## Evidencia renderizada y avance — QA-VIS-039
- Run 47893102337 SUCCESS; artifact 16091319603 `qa-source-render-m1`. PDF pp.5–8 y Word Parte I páginas 6–9 renderizados; mapa de párrafos incluido. La causa del fallo anterior (CRC en `word/media/image5.png` al abrir el paquete completo con python-docx) se evitó leyendo únicamente `word/document.xml` con zipfile/lxml.
- Cotejo visual realizado contra capturas web M1 a 1440 y 390 px. Se registra en QA-VIS-039: bloque de introducción, presaberes, competencias y glosario presentes; no hay figuras didácticas fuente en el tramo; diferencias textuales/editoriales existentes permanecen abiertas.
- Próxima fase de auditoría M1 1.2: renderizar PDF pp.32–33 y DOCX Partes III/VI/VII en los rangos de párrafos consignados en QA-VIS-039; contrastar tablas, avisos, diagramas y flujo visual. M1 no se cierra ni se inicia M2.


## QA-VIS-040 — render y clasificación de fuentes M1 1.2
- Run 47894752310 SUCCESS; artifact 16094590575. Render PDF pp.32–33 y fragmentos Word Parte III/VI/VII. Los mapas por párrafo y PNG permiten reproducir el cotejo.
- Las figuras de batería, cableado, empalmes, ignición, fusibles, relés y alternador se clasificaron según el contexto operativo/preinstalación/diagnóstico. No trasladar imágenes a M1 fundamentos solo por semejanza temática.
- Captura web M1 a 390 px confirma compresión de tabla 1.2.10 y observación de legibilidad del glosario. Mantener QA-VIS-033 abierto.
- Siguiente cierre M1: completar tabla/avisos, navegación e interacción, y validaciones QA-VIS-024/025. No iniciar M2 hasta completar todos los controles.


## Continuidad operativa y bloqueos (2026-12-07)
- MAN-DEV-BLOCKER-LOG-001: nuevo registro acumulativo documentos/gestion/Registro_bloqueos_y_metodos_resolucion.md y norma de continuidad incorporada a Normas_repositorio.md.
- BLK-001/002 resueltos con extracción OOXML directa y consolidación del workflow M1; BLK-003 resuelto usando README.txt; BLK-004 parcial por protección técnica de ramas desactivada, sin modificar main.
- QA-VIS-041: los dos avisos de M1 1.2 usan triángulo amarillo; la clasificación debe decidirse por consecuencia técnica. Add-a-Fuse permanece sin aprobación universal bajo QA-VIS-024.
- La inspección estática de main.js/navigation.js y CSS identifica lógica de acordeones, hash, menú/foco y tabla 1.2.10; no reemplaza navegador real. Los controles específicos se añadieron a Pruebas_Beta_Manual.md.
- M1 continúa abierto. Próximo: cerrar validaciones técnicas QA-VIS-024/025, clasificación de avisos, legibilidad de tablas y prueba real de navegación/acordeones. M2 bloqueado.


## Continuación M1 — cotejo visual de fuentes y triángulos (2026-12-07)
- QA-VIS-042: inspección directa de PDF p.33 (1224×1584) y Word Parte III p.4 (1024×1448). Coinciden en dos diagramas serie/paralelo arriba y dos fotografías de baterías abajo, con pies integrados. Son figuras de preinstalación; no se duplican en M1. La paridad web debe comprobarse en M3.
- QA-VIS-043: Word Parte VII p.56 muestra visualmente el apartado 2.5.7 de diagnóstico de alternador; el PDF consolidado pp.32–33 no lo incluye. M1 1.2.5 es introductorio y remite el diagnóstico al módulo correspondiente. QA-VIS-025 permanece pendiente de prevalencia de fuentes y cotejo del módulo destino.
- QA-VIS-044: el aviso de ubicación no universal debe ser rojo por el riesgo de dañar circuitos al intervenir sin confirmar el diagrama; Add-a-Fuse queda sin clasificación hasta validar su alcance. No cambiar recursos durante auditoría.
- No se modificó código ni fuentes. M1 permanece abierto por QA-VIS-024/025, QA-VIS-033/034, navegación, acordeones y responsive.


## QA-VIS-045 — prueba automatizada de navegación M1 (2026-12-07)
- Artefacto 16076068382 del run 47858867300: report.md PASS 230/230.
- M1: deep link, hash, expansión de acordeón, ubicación activa, retorno al índice, Enter/Espacio y autoavance contextual verificados. No hay excepciones JS en los escenarios M1.
- Pendiente: scroll manual y sincronización del panel lateral (QA-VIS-001), prueba manual de los cuatro acordeones y visual responsive. No cierra M1.


## QA-VIS-046 — revisión del reporte responsive automatizado (2026-12-07)
- Run 47858867300/job 146767196119, artifact 16077667877: 149 ejecuciones, 34 incidencias, FAIL; cero errores de consola.
- M1: 8 viewports con HTTP 200, sin overflow global, imágenes rotas, alt ausente ni errores JS. QA-VIS-033 confirmado por tabla 1.2.10 comprimida, sin scroll interno y con mensaje de desplazamiento visible.
- M4/M7/M11: las señales del script se registran como pendientes de cotejo fuente. El test impone 260 px a imágenes de proporciones diversas, exige alineación de imágenes con tolerancia 1 px y espera exactamente dos figuras ST-907; estas expectativas deben contrastarse con la fuente antes de declarar defectos.
- M7: seis iframes observados frente a cuatro esperados, con IDs repetidos y títulos/contextos distintos; revisar con fuente y no retirar.
- Mantener la auditoría secuencial: M1 abierto; no iniciar M2 hasta resolver sus pendientes.


## QA-VIS-047 — accesibilidad automatizada M1
- Artefacto 16077167032 del run 47858867300; axe-core en Chromium 390/1366 px.
- M1: HTTP 200 en ambos tamaños, cero violaciones y cero nodos incomplete. PASS automatizado.
- Límite: no reemplaza prueba manual de lector de pantalla, contenido alternativo ni interacción. M1 continúa abierto por otros hallazgos.


## QA-VIS-048 — cotejo visual M1 1.3 y 1.4
- Renders inspeccionados: PDF pp.7–8, Word Parte I pp.8–9; capturas web Chromium 390 y 1440 px.
- 1.3: siete competencias y orden general conservados, pero la web incluye texto introductorio/cierre y condensa detalles ya registrados en QA-VIS-002. Sin figuras fuente omitidas.
- 1.4: doce términos fuente presentados en lista numerada; web los convierte en tabla de dos columnas y añade entradas complementarias. Las pérdidas/cambio terminológico se mantienen en QA-VIS-003. La tabla móvil es larga y estrecha, sin recorte lateral observado.
- M1 no se cierra: QA-VIS-002/003 continúan pendientes de corrección autorizada y validación Beta.


## QA-VIS-049 — cotejo visual de presaberes M1
- PDF p.6 y Word Parte I p.7 comparados visualmente con capturas web 390/1440.
- 1.1.1–1.1.4 conservan orden; 1.1.2 amplía dos viñetas fuente a tres bloques web, cambia «Triangulación» por «Trilateración» y no explicita altitud en la frase de coordenadas.
- QA-VIS-004 sigue abierto para validación técnica; sin cambios productivos.


## QA-VIS-050 — comparación visual de M1 1.2.1–1.2.10 (2026-12-07)
- Se inspeccionaron visualmente los PNG de PDF pp.32–33 y Word Parte III/VI/VII, y la captura Chromium M1 móvil 390 px completa por tramos, con referencia de escritorio 1440 px.
- Se clasificaron las coincidencias temáticas sin equivalencia editorial directa: batería/serie-paralelo (preinstalación), fusibles, relés, arnés, alimentación y alternador (procedimientos de instalación/diagnóstico). No se consideran figuras omitidas en M1 por aparecer en otro contexto.
- M1 1.2.10 conserva QA-VIS-033: tabla móvil estrecha, fragmentación de palabras y mensaje de scroll sin scroll interno real. La fase actual sigue siendo observacional; no se cambia código ni contenido.
- Siguiente: mantener M1 abierto, resolver QA-VIS-024/025/033/034 y pruebas manuales; al llegar a los módulos de destino, hacer la comparación visual de las figuras fuente antes de aceptar el contenido.


## QA-VIS-051 — cotejo visual de la introducción general M1 (2026-12-07)
- PDF p.5 y Word Parte I p.6 comparados con capturas web 390/1440 px.
- Los cuatro párrafos fuente se conservan en orden; «Propósito del manual» es un subtítulo editorial adicional. No hay figuras fuente en esa página.
- La web fragmenta palabras con guiones al final de línea, con mayor impacto visual en móvil y presencia también en escritorio. Se registra como hallazgo tipográfico/responsive, sin atribuir causa técnica ni ejecutar corrección.
- La auditoría continúa siendo observacional: solo registrar hallazgos, sin modificar código, estilos, recursos o contenido.


- Ampliación QA-VIS-051: se revisaron los recortes de M1 en 320/360/390/430/768/1024/1440 px. La fragmentación tipográfica aparece en todos los anchos; se acentúa en los móviles más estrechos. Sin cambios productivos.


## QA-VIS-052 — fuente HTML original como referencia de auditoría
- Se localizó `documentos/fuentes/manual/manual.html` con 115 páginas y 115 PNG asociados. Se verificó la coexistencia de imágenes de página y texto HTML posicionado; los PNG casi blancos no implican ausencia de contenido.
- Se utilizará para cotejar contenido y ubicación original de imágenes frente al manual web actual, junto con PDF/Word. No se utilizará como plantilla ni se convertirá el manual web al formato de la fuente.
- Se documentó el método alternativo de extracción/visualización de PNG mediante GitHub base64 cuando falle el renderizador habitual.
- Auditoría exclusivamente observacional: no se tocó código, contenido ni recursos productivos.


## QA-VIS-053 — jerarquía/numeración del HTML fuente y M1
- La fuente HTML muestra p.6 con presaberes 1.1–1.4; web M1 los numera 1.1.1–1.1.4. Las siete competencias aparecen bajo 2.1 en p.7 fuente y bajo 1.3 en web. El glosario figura como capítulo 3 en p.8 fuente y 1.4 en web.
- Se confirma correspondencia temática, pero la numeración/jerarquía no es idéntica. Pendiente cotejar PDF y Word vigentes antes de atribuirlo a una versión u otra.
- Páginas 5–8 del HTML no contienen imágenes de contenido; p.9 tiene cuatro GPS rotulados, material de Parte II.
- Solo registro de hallazgo; sin correcciones de código ni contenido.


### Control de versiones de QA-VIS-053 (2026-12-07)
- Se verificó que las dos rutas del PDF consolidado tienen el mismo blob SHA; no existe evidencia de dos PDF diferentes.
- La evidencia ya registrada de PDF p.6 y Word Parte I p.7 confirma temas y secuencia, pero no documenta la numeración individual. La diferencia numérica se mantiene entre HTML convertido y web, sin decidir cuál jerarquía prevalece.
- No modificar código ni contenido; M1 continúa abierto y M2 sigue bloqueado.


## QA-VIS-054 — cotejo complementario de M1 1.2.8–1.2.10 (2026-12-07)
- Inspeccionar la capa HTML fuente p.5–9 y el marcado actual de M1. Confirmar 1.2.8–1.2.10 como ampliaciones editoriales web sin equivalentes directos/figuras en páginas fuente 5–8; p.9 corresponde a Parte II.
- Reutilizar el hallazgo QA-VIS-033 para la tabla 1.2.10: no duplicar el defecto ni declarar corregido el scroll sin prueba real.
- Mantener separados QA-VIS-024 (Add-a-Fuse pendiente de validación técnica) y QA-VIS-044 (aviso de ubicación con clasificación roja requerida). No cambiar iconos durante auditoría.
- Evidencia limitada a inspección estática de HTML/CSS y capturas anteriores QA-VIS-033/050; no se creó render nuevo ni se ejecutó prueba manual. M1 sigue abierto.


## Corrección del criterio de cierre por módulo — instrucción expresa del responsable (2026-12-07)
- La auditoría visual es observacional: comparar el manual web contra las fuentes y registrar hallazgos. No resolver, corregir ni implementar durante esta fase.
- **Cierre por módulo:** se cierra cuando todas sus secciones y medios dentro del alcance fueron comparados con las fuentes disponibles y los hallazgos quedaron registrados. La existencia de defectos, discrepancias técnicas, tareas correctivas o pruebas Beta pendientes no bloquea el cierre de la auditoría visual.
- Las incidencias permanecen abiertas con su prioridad/estado individual y se atienden en una fase de corrección separada. Las comprobaciones no realizadas se identifican expresamente; no se declaran aprobadas.
- **M1:** cerrado visualmente por QA-VIS-055. **M2:** auditoría visual iniciada por QA-VIS-056; falta cotejo renderizado de M2 y de las secciones restantes.


## QA-VIS-057 — M2, figuras de periféricos (2026-12-07)
- Se cotejaron visualmente las páginas fuente manual055/056 y manual084–090 con el inventario de imágenes de M2.
- Botón de pánico: los cuatro sujetos visuales están representados, pero los tres primeros aparecen en orden DOM distinto al de la fuente.
- Antena, micrófono, parlante, buzzer y sensores de temperatura/combustible: las fuentes contienen imágenes/diagramas en sus apartados; no hay referencias equivalentes en el HTML de M2. Registrar como omisiones visuales confirmadas.
- No se dispone de captura renderizada M2; no evaluar aún ubicación final, escala ni responsive. No incorporar recursos durante la auditoría.


## QA-VIS-058 — refinamiento del inventario visual M2 (2026-12-07)
- Se verificó que las vistas de etiquetas GV300W y GV300LAU sí están presentes como archivos web independientes; se descarta la sospecha provisional de omisión de QA-VIS-056.
- Se identificó correspondencia de las imágenes de arnés GV300/GV58 con la sección fuente de ensamble de arnés (HTML p.40), aunque M2 las ubica dentro de las descripciones de modelo.
- El recurso GV58 con portafusible 5A no tiene equivalente exacto identificado en las páginas fuente revisadas y se presenta junto al aviso de que la unidad no cuenta con fusible aéreo; registrar ambigüedad de contexto, sin resolverla.


## QA-VIS-059 — estructura y tablas de M2 (2026-12-07)
- Comparar jerarquía fuente p.9 (introducción, clasificación/capacidades, unidades descontinuadas) con la separación web en acordeones 2.1/2.2; registrar la expansión de la introducción y la conservación de cuatro grupos de capacidades.
- Comparar tablas fuente de p.11–13 con la representación web mediante diagramas y listas. La web enumera los pines 1–16; la diferencia registrada es de formato/jerarquía, no una omisión automática.
- No declarar validada la presentación final ni responsive sin captura Chromium M2.


## QA-VIS-060 — cotejo detallado de periféricos M2 (2026-12-07)
- Fuente visual/textual: páginas impresas 9–15 del HTML convertido (manual084–manual090), comparadas con 2.3.2–2.3.6 de M2.
- Se registraron: ausencia de figuras y triángulos amarillos; omisión de la asignación de micrófono rojo→pin 1 MICP y dorado→pin 2 AGND; diferencias en detalles de antena y alimentación/preparación del parlante; formulación de módulo de temperatura como posibilidad frente al requisito fuente; contenido CAN/BCM añadido en sensor de combustible sin correspondencia textual en esa sección.
- La compatibilidad, ubicación y fijación de varios periféricos sí están recogidas; no clasificar todo el texto como omitido.
- Sin captura Chromium M2; posición, escala y responsive siguen sin evidencia. No corregir durante auditoría.


## QA-VIS-061/062 — cotejo complementario de M2 2.2 y 2.3.1 (2026-12-07)
- Botón de pánico: cotejadas pp.55–57; se conservan los cuatro lugares sugeridos, pero M2 omite la condición de posible pulsador dañado, condensa detalles y añade «Naranja en la mayoría de modelos» sin respaldo explícito en esa sección.
- GV300: diferencia confirmada en pin 10 (fuente morado/línea blanca; web morado/línea negra); pin 6 pierde la indicación de chasis o borne negativo de batería.
- GV58LAU: M2 omite distinción de versiones y precaución fuente de ausencia de fusible aéreo/conectar negativo primero en versiones sin conector.
- GV75W: fuente indica empalmes directos al arnés sin retirar conector y protección contra humedad; M2 desaconseja empalmes directos como solución general. Mantener como discrepancia que requiere validación, sin resolver.


## QA-VIS-063 — triángulos amarillos de precaución M2
- Fuente p.12–13: triángulos amarillos de aproximadamente 75–80 px sobre página de 918 px, junto a marcos horizontales de aviso.
- Web M2: `.warning-icon` se limita a 34×34 CSS px y el aviso utiliza recuadro gris con borde lateral. Se registra diferencia declarada de escala y tratamiento, sin captura renderizada.
- No confundir este triángulo amarillo con iconografía roja de riesgo eléctrico; la función concreta se interpreta según el texto de cada precaución.


## QA-VIS-064 — bloque de configuración estándar M2
- Se buscó el contenido del bloque «Configuración de instalación estándar» en todo el HTML fuente convertido y no se encontraron coincidencias textuales de sus indicaciones (medidas previas, corte diagonal de conductores, longitud de reserva).
- Se clasifica como contenido añadido sin trazabilidad localizada, pendiente de cotejo DOCX antes de calificarlo como no respaldado.


## QA-VIS-065 — micrófono y parlante M2
- Fuente pp.10–11: micrófono rojo→pin 1 MICP; dorado→pin 2 AGND/cable gris línea negra. M2 no conserva la asignación específica como referencia y suaviza el requisito de micrófono oculto/no visible.
- Fuente p.12: servicio solicitado por cliente, discreción y comunicación únicamente con titular del contrato. M2 amplía a «representante formalmente autorizado», «personal autorizado» y «normativa aplicable», expresiones que deben cotejarse con la norma editorial del proyecto.
- Fuente pp.12–14: parlante rojo/positivo, negro/GND, blanco/pin 9 morado y azul/pin 10 morado línea negra. Web conserva la asignación y los criterios principales de ubicación.
- Las figuras ausentes siguen trazadas en QA-VIS-057/060; no duplicar.


## QA-VIS-066 — detalle de figuras fuente ausentes en M2
- Fuente p.14: ilustración de ubicación del parlante detrás del tablero y fotografía del buzzer.
- Fuente p.15: fotografía del conjunto sensor de temperatura (módulo/cableado/sonda) y fotografía del sensor de nivel de combustible.
- M2 2.3.4–2.3.6 no contiene referencias de imagen dentro de esos bloques. QA-VIS-057/060 conservan el registro general; este punto identifica cada figura y su función.
- Diferenciar ilustración didáctica y fotografías de componentes; no reemplazar por iconos.


## QA-VIS-067 — buzzer y sensores M2
- Buzzer: se conservan negro→GND y rojo→salida programable, referencia habitual pin 7/café; M2 añade confirmación por diagrama exacto y revisión.
- Temperatura: se conserva módulo adicional y configuración/asociación; fuente no especifica pinout en el pasaje, por lo que M2 no debía inventarlo.
- Nivel de combustible: se conservan GV300W/GV310LAU, baja frecuencia y variación de instalación/calibración; sin omisión textual sustantiva identificada.
- Las figuras ausentes permanecen en QA-VIS-066.


## QA-VIS-068 — orden de figuras de modelos GPS M2
- Fuente p.9 ordena GV55/GV100, GV300/GV300N/GV300L, GMT100 y CalAmp. La web agrupa GV55/GV300/CalAmp en la primera figura y coloca GMT100 en la segunda, invirtiendo los dos últimos grupos.
- Fuente p.10: GV300W, GV310LAU, GV58LAU y GV75W; web conserva los cuatro modelos en dos recursos.
- Tamaño responsive pendiente de captura renderizada; no reordenar durante auditoría.


## Complemento M2 — QA-VIS-069
- Las siete extracciones DOCX (artefacto run 47842603679; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19) no contienen las instrucciones generales del bloque «Configuración de instalación estándar».
- Parte IV, párr.155, solo recomienda elegir la ubicación del botón de pánico antes de cortar/ajustar el cable de ese pulsador; no respalda el bloque general.
- QA-VIS-064 complementado. Sin cambios web. Cierre M2 pendiente únicamente de evidencia visual renderizada móvil/escritorio, no de corregir hallazgos.


## Cierre visual de M2 y continuidad M3 (2026-12-07)
- M2 se cierra en auditoría visual mediante QA-VIS-070. Evidencia PDF/HTML: 15 páginas renderizadas (índices 9–13, 55–57 y 84–90); evidencia Word: Parte I páginas 10–15; evidencia web: 390, 768 y 1366 px.
- Se confirma responsive sin overflow horizontal, carga correcta de 21 imágenes y cuatro acordeones expandidos. Se registra el solapamiento sticky del control «Contenido» con el encabezado 2.3.6 en móvil/tablet.
- Los hallazgos permanecen en la auditoría única y no se corrigen durante esta fase.
- Siguiente módulo: M3, fuente PDF pp.20–35 y DOCX Parte II, con QA-VIS-010–013 y QA-VIS-042 como antecedentes a revalidar.


## Avance M3 — evidencia inicial QA-VIS-071 (2026-12-07)
- Se renderizaron PDF/HTML pp.20–35, Word Parte II párrafos 155–259 (páginas 6–15) y manual web M3 en 360, 390, 768 y 1366 px.
- Resultados técnicos de render: 38 imágenes cargadas, 0 rotas, 0 alt ausentes, 3 alt vacíos decorativos, 0 overflow horizontal y 0 errores JS/consola.
- QA-VIS-013 se cierra: las fotografías reales de baterías sí están en la imagen compuesta. QA-VIS-042 permanece por el orden de fotografías/diagramas.
- M3 sigue abierto por diferencias de secuencia, Smart Key/voltaje, orden de medios, herramientas/relé y defectos responsive.


## Cierre M3 y apertura M4 (2026-12-07)
- M3 queda CERRADO mediante QA-VIS-072. La inspección visual renderizada cubrió PDF/HTML pp.20–35, Word Parte II párrs.155–259 y web en 360/390/768/1366 px.
- QA-VIS-013 se cierra: la imagen compuesta m1_inspeccion_de_vehiculo_8.png contiene las dos fotografías reales de baterías. QA-VIS-042 sigue abierto por el orden distinto de fotos/diagramas.
- La verificación cruzada localizó las herramientas manuales y la figura coaxial/fibra óptica en M5; el relé general 12/24 V permanece sin imagen equivalente identificada.
- M4 es el siguiente módulo: arnés, conexiones, calibres, tendido, empalmes, encintado, terminales y periféricos. Fuentes previstas: PDF/HTML pp.10–12, 35–50 y 84–90; DOCX Parte III párrs.194–236 y Parte IV párrs.21–138.


## Cierre M4 y apertura M5 (2026-12-07)
- M4 queda CERRADO mediante QA-VIS-073. Evidencia: HTML/PDF índices 10–12, 35–50 y 84–90; Word Parte III párrs.194–236 y Parte IV párrs.21–138; web a 360/390/768/1366 px.
- Se confirma la brecha de medios/detalles en 4.5 periféricos, la contradicción de soldadura en micrófono y la afirmación normativa Western Union sin referencia. El relé general 12/24 V sigue sin imagen equivalente; M4 solo contiene un esquema específico para motocicleta.
- M5 es el siguiente módulo: PDF pp.14–20 y Word Parte II párrs.1–151. Revalidar QA-VIS-016/017/018 y revisar ubicación canónica de contenido compartido con M4/M6.


## Cierre M5 y apertura M6 (2026-12-07)
- M5 queda CERRADO mediante QA-VIS-074. Evidencia: PDF/HTML pp.14–20, Word Parte II párrs.1–151 y web a 360/390/768/1366 px.
- QA-VIS-016 confirma que los tamaños específicos y el ejemplo Ford Escape 2008–2012 no tienen respaldo en las fuentes. QA-VIS-017 confirma que M5 sigue la fuente p.15 sobre brillo aproximado, pero contradice M3. QA-VIS-018 se cierra como no duplicación sustantiva: los bloques M4/M5/M6 son complementarios.
- M6 es el siguiente módulo: PDF pp.100–108 y Word Parte VII párrs.555–721; revalidar QA-VIS-019/020/021.


## Cierre M6 y apertura M7 (2026-12-07)
- M6 queda CERRADO mediante QA-VIS-075. Evidencia: PDF/HTML pp.100–108, Word Parte VII párrs.555–721 y web 360/390/768/1366 px.
- QA-VIS-019 confirma omisión del método/figura de seguir el cable del botón de pánico hasta el arnés GPS. QA-VIS-020 confirma omisión del umbral de un mes o más y del reemplazo por unidad REC. QA-VIS-021 se cierra: el contenido de desmontaje/reinstalación y limpieza está respaldado por PDF pp.25–28.
- M7 es el siguiente módulo: señales, relés, corte de ignición, bomba de combustible, BCM, apertura de seguros y motocicletas. Fuentes previstas: HTML/PDF índices 35, 40–50, 60, 63–72, 80–83, 94–98 y 115; Word Parte III/IV/V/VI.


## Cierre M7 y apertura M8 (2026-12-07)
- M7 queda CERRADO mediante QA-VIS-076. Evidencia: 33 páginas PDF/HTML, 39 páginas Word de Partes III/IV/V/VI y web a 360/390/768/1366 px.
- Se confirma trazabilidad de relés, Mitsubishi L200, Ford Escape/Territory, bomba de combustible, BCM, bloqueo de arranque, motocicletas y señales. M7 incluye imágenes de relé general 12/24 V; se cierra la brecha QA-VIS-072.
- M7 mantiene defectos visuales: sticky superpuesto en móvil/tablet, galerías con espacios verticales excesivos y reproductores iframe negros en captura automatizada (enlaces alternativos presentes).
- M8 es el siguiente módulo: diagnóstico técnico, fallas comunes, revisión de unidad GPS y atención de reclamos. Se revisará como contenido web ampliado y se cotejarán referencias con M6/M7 y PDF/HTML índices109–115; no se presupone una fuente Word específica.


## Cierre M8 y apertura M9 (2026-12-07)
- M8 queda CERRADO mediante QA-VIS-077. Evidencia: PDF/HTML índices109–115 y web 360/390/768/1366 px.
- El capítulo fuente X «Revisión por falla» respalda el contenido M8. La tabla principal es horizontal en móvil con aviso visible; no hay overflow global. Sticky «Contenido» se solapa en móvil/tablet.
- M9 es el siguiente módulo: casos especiales, híbridos/start-stop, vehículos restringidos, desinstalación y reactivación. Fuentes Word: Parte VI párrs.23–75 y Parte VII párrs.555–721; reutilizar evidencia PDF M6 pp.100–108 para desinstalación/reactivación. Investigar la sección 9.2 de parabrisas térmicos y la duplicación M6/M9.


## Cierre M9 y apertura M10 (2026-12-07)
- M9 queda CERRADO mediante QA-VIS-078. Se cotejó Word Parte VI párrs.23–75 y Parte VII párrs.555–721, más contexto PDF/HTML índices100–108 y web en cuatro viewports.
- 9.2 se registra como incompleto: solo presenta el título del caso de parabrisas térmico, sin desarrollo ni fuente Word localizada.
- 9.3 coincide sustancialmente con la lista de modelos restringidos de Word Parte VI. 9.4/9.5 son versiones ampliadas de M6 §§6.6–6.7; conservan detalle específico y el umbral de un mes/REC.
- La web no reproduce el método completo del botón de pánico de Word Parte VII pp.22–23 (seguir el cable hasta el arnés GPS).
- M10 es la siguiente etapa: fabricantes, glosario y control documental. Fuentes específicas aún por localizar; índices PDF 66–73 y 94–98 son contexto, no atribución directa.


## Cierre M10 y apertura M11 (2026-12-07)
- M10 queda CERRADO mediante QA-VIS-079 con alcance limitado: se renderizó web y PDF/HTML contextual 66–73/94–98, pero esos índices corresponden a M7 y no son fuente directa de fabricantes/glosario/control documental. No se identificó DOCX/PDF específico para M10.
- M11 es la siguiente etapa: cotejar modulos/modulo11.html con GPS Tracker ST.docx y GPS Tracker ST.pdf, incluyendo diagramas, pines, imágenes, independencia del ST-907 y pruebas.


## Cierre M11 y apertura M12 (2026-12-07)
- M11 cerrado mediante QA-VIS-080. Se comparó GPS Tracker ST.pdf (2 páginas), GPS Tracker ST.docx (3 páginas, con una página en blanco intermedia) y web en cuatro viewports.
- Pinout de tabla y contenido de registro/pruebas coincide. El diagrama web no muestra la etiqueta del pin 87a azul que sí aparece en PDF. HTML contiene «\\n» literal antes de la primera imagen. Sticky se superpone en móvil/tablet.
- M12 es la siguiente etapa: comparar modulos/modulo12.html con Dashcam_JC371_Manual_v2.docx y .pdf; incluye 19 acordeones y 29 imágenes.

## Cierre de M12 — QA-VIS-088 (2026-12-07)
- [x] Renderizar PDF JC371 y DOCX JC371; inspeccionar 15 páginas PDF y 16 páginas Word convertidas.
- [x] Renderizar M12 web en 360/390/768/1366 px y expandir los 19 acordeones.
- [x] Comparar texto, tablas, secuencia, diagramas, fotografías, cableado, pruebas y ubicación de figuras.
- [x] Registrar hallazgos en la auditoría única como QA-VIS-081–087.
- [x] Cerrar M12 en fase observacional, sin modificar el manual productivo.
- **Resultado:** 29 referencias de imagen (28 archivos WebP únicos), 0 rotas, 0 alt ausentes/vacíos, 0 overflow, 0 errores JS/consola y 0 solicitudes fallidas. El sticky se superpone en 360/390/768 px.
- **Siguiente fase:** consolidar hallazgos M1–M12 y preparar correcciones por prioridad únicamente cuando el responsable autorice la fase de implementación. Las pruebas Beta físicas permanecen pendientes.

## Adenda M12 — reejecución tras corregir el identificador de capturas (2026-12-07)
- El auxiliar `scripts/qa/visual-m12.cjs` se modificó en dos literales de nombre de archivo, sin alterar lógica ni rutas. Respaldo previo conservado fuera del repositorio; diff de dos líneas y `node --check` sin errores.
- Workflow run 47948110709, job render-m12 SUCCESS. Cuatro capturas web M12, cero fallos. Artifact 16116703377, SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1.
- Cierre observacional M1–M12 confirmado. Los defectos permanecen registrados; no se modificó el manual productivo.

