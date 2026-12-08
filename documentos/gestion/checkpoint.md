## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.


## MAN-CP-MAN-CORR-C11-INICIO-164 (2026-12-08)
- **HEAD anterior:** 01aabe0af98965b789c36965ada869e77bbefacf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** PASS M1–M12, 24 páginas, 448 encabezados, gap mínimo 31 px, artifact 16133677196.
- **C10:** PASS descriptivo/HTML M11; alt/caption pin87a azul, literal \n eliminado, QA M11 4/4, artifact 16134895107. BLK-006 sigue abierta sobre uso/no uso de pin87a.
- **C11 M12:** QA-VIS-081–086 implementadas según fuentes PDF pp.3/5/8/12 y Word pp.4/6/9/13. Reordenados 01–06, tabla parámetros bajo 03, LED cromático, pasos 1–3 sin numeración duplicada, pares de fotos, figura celular sin duplicado/OCR y 4.7 tras 4.6.
- **QA C11:** script `scripts/qa/m12-structure-visual.cjs` y job Chromium añadido; 390/768/1366 pendiente.
- **C07/QA-VIS-090:** permanecen bloqueadas por validación técnica; no se cambian sus instrucciones.
- **Siguiente paso:** revisar artefacto M12, corregir fallos de QA y continuar backlog P2 independiente.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.


## MAN-CP-MAN-CORR-C11-INICIO-164 (2026-12-08)
- **HEAD anterior:** 01aabe0af98965b789c36965ada869e77bbefacf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** PASS M1–M12, 24 páginas, 448 encabezados, gap mínimo 31 px, artifact 16133677196.
- **C10:** PASS descriptivo/HTML M11; alt/caption pin87a azul, literal \n eliminado, QA M11 4/4, artifact 16134895107. BLK-006 sigue abierta sobre uso/no uso de pin87a.
- **C11 M12:** QA-VIS-081–086 implementadas según fuentes PDF pp.3/5/8/12 y Word pp.4/6/9/13. Reordenados 01–06, tabla parámetros bajo 03, LED cromático, pasos 1–3 sin numeración duplicada, pares de fotos, figura celular sin duplicado/OCR y 4.7 tras 4.6.
- **QA C11:** script `scripts/qa/m12-structure-visual.cjs` y job Chromium añadido; 390/768/1366 pendiente.
- **C07/QA-VIS-090:** permanecen bloqueadas por validación técnica; no se cambian sus instrucciones.
- **Siguiente paso:** revisar artefacto M12, corregir fallos de QA y continuar backlog P2 independiente.


## MAN-CP-MAN-CORR-C11-QA-REVISION-165 (2026-12-08)
- **HEAD anterior:** baa3a8f00a0b0b272b1f232b5c3f21b9cde5931d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C11 primer QA:** run 47985431778/job 147204603772, artifact 16135135034. Estructura 01–06, tabla parámetros bajo 03, secuencia 4.6/4.7, duplicados, pares, figura celular, 340 px, imágenes/alt y overflow PASS en 390/768/1366.
- **Única falla:** el test buscaba aria-label en el elemento table, pero está en el div.table-scroll contenedor. La tabla contiene patrones de cuatro colores; selector de test corregido para consultar div[aria-label] table tbody th[rowgroup]. No se cambia el HTML de datos.
- **Siguiente paso:** repetir Chromium M12 y revisar reporte/capturas; no cerrar C11 hasta PASS.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.


## MAN-CP-MAN-CORR-C11-INICIO-164 (2026-12-08)
- **HEAD anterior:** 01aabe0af98965b789c36965ada869e77bbefacf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** PASS M1–M12, 24 páginas, 448 encabezados, gap mínimo 31 px, artifact 16133677196.
- **C10:** PASS descriptivo/HTML M11; alt/caption pin87a azul, literal \n eliminado, QA M11 4/4, artifact 16134895107. BLK-006 sigue abierta sobre uso/no uso de pin87a.
- **C11 M12:** QA-VIS-081–086 implementadas según fuentes PDF pp.3/5/8/12 y Word pp.4/6/9/13. Reordenados 01–06, tabla parámetros bajo 03, LED cromático, pasos 1–3 sin numeración duplicada, pares de fotos, figura celular sin duplicado/OCR y 4.7 tras 4.6.
- **QA C11:** script `scripts/qa/m12-structure-visual.cjs` y job Chromium añadido; 390/768/1366 pendiente.
- **C07/QA-VIS-090:** permanecen bloqueadas por validación técnica; no se cambian sus instrucciones.
- **Siguiente paso:** revisar artefacto M12, corregir fallos de QA y continuar backlog P2 independiente.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.


## MAN-CP-MAN-CORR-C11-INICIO-164 (2026-12-08)
- **HEAD anterior:** 01aabe0af98965b789c36965ada869e77bbefacf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** PASS M1–M12, 24 páginas, 448 encabezados, gap mínimo 31 px, artifact 16133677196.
- **C10:** PASS descriptivo/HTML M11; alt/caption pin87a azul, literal \n eliminado, QA M11 4/4, artifact 16134895107. BLK-006 sigue abierta sobre uso/no uso de pin87a.
- **C11 M12:** QA-VIS-081–086 implementadas según fuentes PDF pp.3/5/8/12 y Word pp.4/6/9/13. Reordenados 01–06, tabla parámetros bajo 03, LED cromático, pasos 1–3 sin numeración duplicada, pares de fotos, figura celular sin duplicado/OCR y 4.7 tras 4.6.
- **QA C11:** script `scripts/qa/m12-structure-visual.cjs` y job Chromium añadido; 390/768/1366 pendiente.
- **C07/QA-VIS-090:** permanecen bloqueadas por validación técnica; no se cambian sus instrucciones.
- **Siguiente paso:** revisar artefacto M12, corregir fallos de QA y continuar backlog P2 independiente.


## MAN-CP-MAN-CORR-C11-QA-REVISION-165 (2026-12-08)
- **HEAD anterior:** baa3a8f00a0b0b272b1f232b5c3f21b9cde5931d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C11 primer QA:** run 47985431778/job 147204603772, artifact 16135135034. Estructura 01–06, tabla parámetros bajo 03, secuencia 4.6/4.7, duplicados, pares, figura celular, 340 px, imágenes/alt y overflow PASS en 390/768/1366.
- **Única falla:** el test buscaba aria-label en el elemento table, pero está en el div.table-scroll contenedor. La tabla contiene patrones de cuatro colores; selector de test corregido para consultar div[aria-label] table tbody th[rowgroup]. No se cambia el HTML de datos.
- **Siguiente paso:** repetir Chromium M12 y revisar reporte/capturas; no cerrar C11 hasta PASS.


## MAN-CP-MAN-CORR-C11-LED-WIDTH-166 (2026-12-08)
- **HEAD anterior:** e68c7f374fccdf383fa4819f940007475956a919. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C11 QA:** run 47985648910/job 147205329752 PASS: orden 01–06, tabla bajo 03, secuencia 4.6/4.7, colores LED, marcadores, pares, figura celular, captura 340 px, imágenes/alt y overflow en 390/768/1366. Artifact 16134032747.
- **Hallazgo visual:** artifact render M12 16135220043 mostró tabla LED comprimida en móvil; se añade min-width 760 px dentro del wrapper horizontal y aserción de scroll interno en 390/768. Repetición pendiente.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.


## MAN-CP-MAN-CORR-C11-INICIO-164 (2026-12-08)
- **HEAD anterior:** 01aabe0af98965b789c36965ada869e77bbefacf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** PASS M1–M12, 24 páginas, 448 encabezados, gap mínimo 31 px, artifact 16133677196.
- **C10:** PASS descriptivo/HTML M11; alt/caption pin87a azul, literal \n eliminado, QA M11 4/4, artifact 16134895107. BLK-006 sigue abierta sobre uso/no uso de pin87a.
- **C11 M12:** QA-VIS-081–086 implementadas según fuentes PDF pp.3/5/8/12 y Word pp.4/6/9/13. Reordenados 01–06, tabla parámetros bajo 03, LED cromático, pasos 1–3 sin numeración duplicada, pares de fotos, figura celular sin duplicado/OCR y 4.7 tras 4.6.
- **QA C11:** script `scripts/qa/m12-structure-visual.cjs` y job Chromium añadido; 390/768/1366 pendiente.
- **C07/QA-VIS-090:** permanecen bloqueadas por validación técnica; no se cambian sus instrucciones.
- **Siguiente paso:** revisar artefacto M12, corregir fallos de QA y continuar backlog P2 independiente.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.


## MAN-CP-MAN-CORR-C11-INICIO-164 (2026-12-08)
- **HEAD anterior:** 01aabe0af98965b789c36965ada869e77bbefacf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** PASS M1–M12, 24 páginas, 448 encabezados, gap mínimo 31 px, artifact 16133677196.
- **C10:** PASS descriptivo/HTML M11; alt/caption pin87a azul, literal \n eliminado, QA M11 4/4, artifact 16134895107. BLK-006 sigue abierta sobre uso/no uso de pin87a.
- **C11 M12:** QA-VIS-081–086 implementadas según fuentes PDF pp.3/5/8/12 y Word pp.4/6/9/13. Reordenados 01–06, tabla parámetros bajo 03, LED cromático, pasos 1–3 sin numeración duplicada, pares de fotos, figura celular sin duplicado/OCR y 4.7 tras 4.6.
- **QA C11:** script `scripts/qa/m12-structure-visual.cjs` y job Chromium añadido; 390/768/1366 pendiente.
- **C07/QA-VIS-090:** permanecen bloqueadas por validación técnica; no se cambian sus instrucciones.
- **Siguiente paso:** revisar artefacto M12, corregir fallos de QA y continuar backlog P2 independiente.


## MAN-CP-MAN-CORR-C11-QA-REVISION-165 (2026-12-08)
- **HEAD anterior:** baa3a8f00a0b0b272b1f232b5c3f21b9cde5931d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C11 primer QA:** run 47985431778/job 147204603772, artifact 16135135034. Estructura 01–06, tabla parámetros bajo 03, secuencia 4.6/4.7, duplicados, pares, figura celular, 340 px, imágenes/alt y overflow PASS en 390/768/1366.
- **Única falla:** el test buscaba aria-label en el elemento table, pero está en el div.table-scroll contenedor. La tabla contiene patrones de cuatro colores; selector de test corregido para consultar div[aria-label] table tbody th[rowgroup]. No se cambia el HTML de datos.
- **Siguiente paso:** repetir Chromium M12 y revisar reporte/capturas; no cerrar C11 hasta PASS.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.


## MAN-CP-MAN-CORR-C11-INICIO-164 (2026-12-08)
- **HEAD anterior:** 01aabe0af98965b789c36965ada869e77bbefacf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** PASS M1–M12, 24 páginas, 448 encabezados, gap mínimo 31 px, artifact 16133677196.
- **C10:** PASS descriptivo/HTML M11; alt/caption pin87a azul, literal \n eliminado, QA M11 4/4, artifact 16134895107. BLK-006 sigue abierta sobre uso/no uso de pin87a.
- **C11 M12:** QA-VIS-081–086 implementadas según fuentes PDF pp.3/5/8/12 y Word pp.4/6/9/13. Reordenados 01–06, tabla parámetros bajo 03, LED cromático, pasos 1–3 sin numeración duplicada, pares de fotos, figura celular sin duplicado/OCR y 4.7 tras 4.6.
- **QA C11:** script `scripts/qa/m12-structure-visual.cjs` y job Chromium añadido; 390/768/1366 pendiente.
- **C07/QA-VIS-090:** permanecen bloqueadas por validación técnica; no se cambian sus instrucciones.
- **Siguiente paso:** revisar artefacto M12, corregir fallos de QA y continuar backlog P2 independiente.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.
## MAN-CP-MAN-CORR-A03-IMPLEMENTACION-120 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A03 — tabla eléctrica M1 convertida en tabla ancha con desplazamiento interno; los hints ahora se muestran solo cuando hay overflow real.
- **Archivos:** modulos/modulo1.html, assets/css/style.css, assets/js/main.js.
- **Respaldos exactos:** modulo1.html SHA `3bc55e4f56c87630307653dba927d1b0a593c3c5`; style.css SHA `c43d771820e375175d7332d7499e9215747cc9bc`; main.js SHA `e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55`.
- **Cambios:** se añadió .table-scroll--wide al wrapper M1 §1.2.10; CSS muestra hint mediante .is-visible; main.js mide `scrollWidth > clientWidth` con ResizeObserver y fallback MutationObserver, y actualiza en resize/hash/popstate/accordion.
- **Code Review estático:** PASS. Texto y celdas de tablas intactos; glosario sin ancho mínimo; regiones focusables conservadas; no hay reglas duplicadas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Viewports 320/390/575/576/700/768/851/915/1366: hint eléctrico visible solo con overflow real (320/390/575/851); oculto sin overflow (576/700/768/915/1366). Glosario sin overflow/hint en todos. documentElement.scrollWidth igual al viewport.
- **Fallback:** MutationObserver sin ResizeObserver detecta apertura del panel y redimensionado; hint se activa a 390, se oculta a 576 y vuelve a activarse a 390.
- **Limitación:** mockup focalizado PASS; sitio completo no pudo cargarse por falta de red en navegador local. No se declara integración visual total.
- **Siguiente tarea:** MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto M1, con auditoría y checkpoint propios.
- **HEAD anterior:** 49fdcbf65efe4edbae7a50caf50e9a0b8af82df6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-INICIO-121 (2026-12-07)
- **Tarea:** MAN-CORR-A04 — corregir alineación del bloque Propósito del manual y reducir metatexto editorial redundante en M1.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-029 y QA-VIS-034.
- **Auditoría:** modulos/modulo1.html: sección #m1-introduccion líneas 28–34; acordeón 1.3 línea 316 y párrafo final línea 330; acordeón 1.4 línea 334 y párrafo final línea 370. assets/css/style.css: regla #m1-introduccion línea 162.
- **Decisión sobre alineación:** CHANGESLOGS registra «excepción local de alineación izquierda» como hallazgo pendiente y aclara que no se modificó CSS; no se encontró aprobación posterior. La norma de repositorio exige texto justificado. Por tanto, la excepción no está autorizada y debe eliminarse.
- **Acción editorial:** acortar título 1.3 a «1.3. Conocimientos y habilidades básicas» (la instalación ya está implícita en el contexto); conservar el listado de siete competencias y la referencia concreta a los módulos de herramientas/recepción/instalación/diagnóstico; retirar solo la segunda oración metatextual de 1.3. En 1.4 conservar el título y la primera explicación útil del glosario, retirar la frase final que repite que los procedimientos se desarrollan en otros módulos.
- **Previsualización comparativa:** mockup con los cuatro párrafos actuales a 390 y 1440 px comparó alineación izquierda y justificada. La justificada coincide con la norma; se mantiene el criterio editorial general y no se modifica el contenido de los cuatro párrafos.
- **Tarea realizada en este commit:** auditoría focalizada, confirmación de ausencia de aprobación y checkpoint de inicio; aún no se modifica HTML/CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html y style.css; cambiar únicamente la alineación y las frases/título indicados; previsualizar 390 y 1440 px.
- **HEAD anterior:** 34366738b2f62a4f64219da719ad0936a8a4d28a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A04-IMPLEMENTACION-122 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A04 — alineación del propósito y economía editorial M1.
- **Archivos:** modulos/modulo1.html y assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **Cambios:** #m1-introduccion usa text-align:justify; título 1.3 se acortó a «Conocimientos y habilidades básicas»; se mantuvo la referencia concreta a módulos y se retiró la segunda oración metatextual; se eliminó la frase final genérica de 1.4.
- **Fidelidad:** cuatro párrafos del propósito y siete competencias intactos; título y explicación útil del glosario conservados; ninguna definición modificada.
- **Code Review estático:** PASS; cambios acotados a dos archivos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1440×1000; alineación justificada, título conciso y sin overflow horizontal; capturas inspeccionadas.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red del navegador local.
- **Siguiente tarea:** MAN-CORR-A05 — revisar clasificación visual de avisos amarillos/rojos en M1/M2, sin recolorear globalmente y respetando la semántica técnica.
- **HEAD anterior:** ffd5d7ad55daee65654186e904b3f43a21892345. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-INICIO-123 (2026-12-07)
- **Tarea:** MAN-CORR-A05 — clasificar iconos de avisos por consecuencia técnica y corregir la presentación de M1/M2.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-032, 041, 044 y 063; criterio semántico QA-VIS-036.
- **Archivos auditados:** modulos/modulo1.html (avisos en líneas 234–244 y 303–305); modulos/modulo2.html (avisos en líneas 108, 229–235 y 291–299); assets/css/style.css (warning-box y warning-icon, icono fijo 34×34 px).
- **Clasificación confirmada:** M1 «Importante: la ubicación no es universal» debe ser rojo: omitir la comprobación del diagrama antes de intervenir puede dañar el sistema eléctrico. M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» permanece sin clasificación final y con icono actual sin cambios, porque QA-VIS-024 no valida la recomendación universal ni su consecuencia técnica.
- **Clasificación M2:** aviso de rango de alimentación GV300, secuencia de conexión GV58LAU y conector dañado GV75W se mantienen rojos: el incumplimiento puede provocar conexión incorrecta, cortocircuito, falso contacto o daño del equipo/circuito. La palabra PRECAUCIÓN no determina el color; se aplica la consecuencia descrita.
- **Diferencia fuente-web:** PDF M2 pp.12–13 muestra triángulo amarillo y web usa el recurso rojo warning_icon1.png. La regla semántica vigente del responsable prioriza riesgo de daño; no copiar color de fuente cuando el contenido web actualizado exige advertencia roja. No cambiar el contenido técnico.
- **Escala M2:** fuente ocupa aproximadamente 75–80 px de página de 918 px; web fija todos los marcadores en 34 px. Se propone modifier exclusivo M2 con clamp(34px, 8vw, 80px), sin alterar tamaño de otros módulos.
- **Tarea realizada en este commit:** auditoría semántica por bloque y checkpoint de inicio; aún no se modifican iconos ni CSS.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, modulo2.html y style.css; cambiar solo el icono del aviso de ubicación a warning_icon1.png y añadir escala proporcional a los tres iconos M2. Mantener Add-a-Fuse sin cambio.
- **HEAD anterior:** 107c991fe17beb42d9fa84c09e6d5f1596f17c74. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A05-IMPLEMENTACION-124 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A05 — clasificación semántica y escala de iconos M1/M2.
- **Archivos:** modulos/modulo1.html, modulos/modulo2.html, assets/css/style.css.
- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** aviso de ubicación cambia a triángulo rojo warning_icon1.png. Add-a-Fuse permanece amarillo y sin clasificación final por QA-VIS-024.
- **M2:** tres advertencias de rango GV300, secuencia GV58LAU y conector GV75W conservan rojo; clase warning-icon--m2 añadida y CSS exclusivo usa clamp(34px,8vw,80px).
- **Code Review estático:** PASS; no se modificó el marco warning-box, el texto técnico ni el tamaño global de otros iconos.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; tamaño M2 34/61.44/80 px, sin overflow de documento y texto legible. Capturas 390/1366 inspeccionadas.
- **Limitación:** mockup focalizado PASS; validación integrada del sitio completo pendiente por falta de red.
- **Siguiente tarea:** MAN-CORR-A06 — revisar galerías y video M7, con auditoría y checkpoint propios.
- **HEAD anterior:** af07c2780ff8c5f2e1b79cfae9f78c03e5f53503. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-INICIO-125 (2026-12-07)
- **Tarea:** MAN-CORR-A06 — corregir composición responsive de galerías M7, eliminar duplicación de figura Lock/Unlock y completar fallback del primer video.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-022 y QA-VIS-076.
- **Evidencia:** artefacto web M7 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb; artefacto Word M7 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Hallazgo Lock/Unlock:** modulos/modulo7.html líneas 594 y 596 referencian dos veces m7_bloqueo_seguros_iconos.png con alt idéntico y pies equivalentes. Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es suplementario y está duplicado. Mantener una sola copia; preservar iconos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png en sus contextos.
- **Galerías:** image-layout.js agrupa hijos img-container consecutivos dentro de text-block/panel. El grupo Ford Territory (M7 líneas 503/506/508) contiene imágenes de 745×232, 1581×946 y 755×947 px; el grupo BCM (líneas 638/639) contiene imágenes de 4096×2761 y 4096×4096 px. La fila horizontal adopta la altura del recurso más alto, dejando grandes áreas vacías bajo imágenes más bajas. Captura móvil 390 del artefacto muestra este espacio.
- **Fuente de composición:** Word Parte V p.8 presenta la secuencia Ford Territory en composición vertical; Parte V p.10 muestra los dos ejemplos BCM en composición lado a lado. Se propone adaptar en móvil/tablet a secuencia vertical, sin recortar ni deformar, y conservar la galería horizontal en escritorio.
- **Videos:** seis iframes, cuatro IDs únicos; IDs repetidos corresponden a contextos distintos y se conservan. Todos tienen enlaces fallback salvo el primero (qtF-RcteLsk, Sleep Mode). Añadir un fallback de YouTube. El artefacto registra 6 iframes, 0 solicitudes fallidas, 0 errores JS/consola; las capturas muestran reproductores negros y no validan reproducción real.
- **Hallazgo relacionado:** el solapamiento del sticky «Contenido» con encabezados en M7 a 360/390/768 px sigue bajo MAN-CORR-A02; no se duplica en A06 y requiere validación integrada.
- **Tarea realizada en este commit:** auditoría focalizada de HTML, JS, CSS y artefactos PDF/Word; checkpoint de inicio. No se modifica código todavía.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo7.html, style.css e image-layout.js; añadir modifier image-sequence--m7 para secuencias compuestas solo por figuras fuente M7; apilar dichas secuencias en móvil/tablet con imágenes proporcionales; retirar figura duplicada y añadir fallback faltante.
- **HEAD anterior:** a1b7128dfbbd88725b69664972385c15688cb92f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-A06-IMPLEMENTACION-126 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A06 — galerías M7, figura Lock/Unlock duplicada y fallback de video.
- **Archivos:** modulos/modulo7.html, assets/css/style.css, assets/js/image-layout.js.
- **Respaldos exactos:** modulo7.html SHA `337fb01e4a7752602aed660ff2178c0f8ba6f0e1`; style.css SHA `756bc8018217b265f1bde4e6722e504e0f0f0331`; image-layout.js SHA `e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca`.
- **HTML:** figura compuesta m7_bloqueo_seguros_iconos.png reducida de dos copias a una; iconos individuales Lock/Unlock preservados. Añadido fallback YouTube al primer iframe.
- **JS/CSS:** image-layout.js marca grupos solo M7 con image-sequence--m7; en ≤850 px se apilan verticalmente y ocultan hint horizontal; imágenes max-width100%, max-height40vh, object-fit:contain. En escritorio conservan galería horizontal, max-width80vw y max-height40vh.
- **Video:** 6 iframes, 4 IDs únicos, 6 fallback links; IDs repetidos conservados por contexto. Reproducción real no validada; artifact previo mostró reproductores negros, sin solicitudes fallidas ni errores JS/consola.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 con relaciones de aspecto fuente en 390/768/1366. Alturas Ford 854/1209/416 px; BCM 624/934/416 px; sin overflow de página. Capturas inspeccionadas.
- **Code Review estático:** PASS; secuencias mixtas y otros módulos no reciben el modifier; captions, orden y fuentes intactos.
- **Limitación:** render completo del sitio y reproducción real pendientes por falta de red.
- **Siguiente tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad de la fuente.
- **HEAD anterior:** e419ec1b95a65eea4e9f0bc02bd9c89b0886f3cc. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-INICIO-127 (2026-12-07)
- **Tarea:** MAN-CORR-B01 — restituir las competencias de instalación M1 con trazabilidad a la fuente DOCX/PDF.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-002, confirmado.
- **Fuentes verificadas:** PDF consolidado, página 7; DOCX Parte I, página renderizada 8, párrafos 140–163. Artefacto textual run 47842603679 / artifact 16070121595; artefacto render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Contenido fuente:** siete competencias: fundamentos eléctricos (V, A, Ω, flujo de energía, conexiones seguras y sobrecargas); familiaridad eléctrica/mecánica y operación de transmisiones manual/automática para pruebas de seguridad/movilidad; herramientas manuales (alicates, desarmadores, pelacables) y multímetro para validar señales antes de empalmes; lectura de diagramas/mapas y puntos B+, ACC, Ignición del fabricante; prevención de cortocircuitos, daños ECU y accidentes, con aislamiento; trato profesional, estado inicial y documentación mediante OT/fotografías; diagnóstico y resolución de fallas durante/después, manteniendo sistemas originales funcionales.
- **Diferencia web:** conserva siete viñetas, pero omite o reemplaza esos detalles por formulaciones generales. El probador de línea, referencia M5, restricciones por color universal y detención/solicitud de apoyo son aclaraciones añadidas que pueden permanecer solo como complemento, no como sustituto.
- **Cambio planificado:** reemplazar el párrafo introductorio por el sentido fuente; restaurar cada título y descripción completa; mantener aclaraciones preventivas actuales al final de la competencia correspondiente, claramente como complemento. No introducir pasos de instalación nuevos ni especificaciones eléctricas universales.
- **Tarea realizada en este commit:** auditoría de contenido y cotejo directo PDF/DOCX; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; reconstruir las siete competencias desde la fuente y comparar línea por línea; mockup/lectura en 390 y 1366 px.
- **HEAD anterior:** c54635651a8a5ae2fb945c8365ceed787b2bc85a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B01-IMPLEMENTACION-128 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B01 — restitución de las competencias de instalación M1.
- **Archivo:** modulos/modulo1.html, acordeón 1.3.
- **Respaldo exacto:** SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido:** siete títulos y detalles completos del PDF p.7/DOCX Parte I p.8 restaurados. Se conservan complementos web de seguridad y referencias al M5, sin sustituir la fuente ni introducir procedimientos/valores nuevos.
- **Code Review estático:** PASS; siete competencias, sin pinouts ni valores añadidos. Solo se modificó el acordeón 1.3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900; sin overflow horizontal, siete ítems, capturas revisadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **HEAD anterior:** 71d697d25571b97ccdaa05115af40c76a8d48de6. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-INICIO-129 (2026-12-07)
- **Tarea:** MAN-CORR-B02 — restituir definiciones del glosario y el término fuente «Ubicación (Pooling)» en M1.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgo:** QA-VIS-003, confirmado.
- **Fuentes:** PDF consolidado p.8; DOCX Parte I p.9, párrafos 166–182. Artefacto textual run 47842603679 / artifact 16070121595; artefacto de render run 47893102337 / artifact 16091319603. SHA PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; SHA DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84.
- **Hallazgos:** tabla web mantiene 14 conceptos base y 7 complementarios, pero omite atributos operativos de nueve definiciones. «Consulta de ubicación» reemplaza el término fuente «Ubicación (Pooling)». No hay dependencia técnica ni duda editorial para restaurar.
- **Acción:** recuperar todos los atributos fuente en las 14 entradas, conservando aclaraciones de compatibilidad/autorización/procedimiento ya existentes como complemento. Mantener los 7 conceptos GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID después de los 14 términos fuente.
- **Tarea realizada en este commit:** cotejo directo PDF/DOCX y auditoría de la tabla web; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** crear respaldo exacto de modulos/modulo1.html; restaurar definiciones completas y cambiar el término; comprobar scroll horizontal y legibilidad de tabla a 390/768/1366 px.
- **HEAD anterior:** 17179b5be0debf0306a8b82be7a5ad96fe735767. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B02-IMPLEMENTACION-130 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B02 — restituir glosario y terminología fuente M1.
- **Archivo:** modulos/modulo1.html, tabla 1.4.
- **Respaldo exacto:** SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Archivo actualizado:** SHA `4960333488d81084d8ddc3d23bafcb2032ca8fb8`.
- **Contenido:** 14 definiciones fuente completas en orden; «Ubicación (Pooling)» restituido. GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID permanecen como siete términos complementarios.
- **Responsive:** wrapper añade table-scroll--wide y reutiliza min-width 520 px existente; a 390 px scroll interno activo e hint visible; 768/1366 px sin necesidad de scroll. Sin overflow de página.
- **Code Review estático:** PASS; 21 filas, 14+7, precauciones actuales conservadas, otras secciones intactas.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390/768/1366; capturas inspeccionadas.
- **Fuentes:** PDF SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; DOCX I SHA `49f85292df0ae2eabe6e7ec538f9025ef462ce84`. Fuentes no modificadas.
- **Limitación:** render integrado del sitio completo pendiente por falta de red; mockup focalizado PASS.
- **Siguiente tarea:** MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») mediante decisión técnica documentada.
- **HEAD anterior:** 1d088e19858d5de7cc1589c5a28667b1e2e79131. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B03-BLOQUEO-131 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B03 — diferencia terminológica GNSS «Triangulación» (fuente) / «Trilateración» (web).
- **Hallazgo:** QA-VIS-004, corroborado visualmente por QA-VIS-049.
- **Fuente:** PDF p.6 y DOCX Parte I p.7/párrafo 122; usan «Triangulación» y mencionan latitud, longitud y altitud.
- **Web:** modulos/modulo1.html línea 48 usa «Trilateración y cálculo de posición», añade explicación por distancias/tiempo de llegada y constelaciones GNSS, pero omite altitud en la frase de coordenadas.
- **Validación técnica:** el cálculo GNSS/GPS basado en distancias a satélites se denomina técnicamente trilateración; «triangulación» es el término de la fuente, pero no describe con la misma precisión el método geométrico basado en distancias. La redacción final también debe restituir latitud, longitud y altitud.
- **Decisión:** NO modificar el texto hasta recibir aprobación del responsable técnico sobre la formulación que se publicará. Propuesta para aprobación: «Trilateración y cálculo de posición» como término técnico; indicar que la fuente utiliza «triangulación» si se desea conservar trazabilidad, y explicitar latitud, longitud y altitud.
- **Tarea realizada:** auditoría y propuesta técnica documentadas. No se modifica código.
- **Estado:** BLOQUEADA por decisión técnica requerida; no se marca como completada.
- **Siguiente tarea ejecutable:** MAN-CORR-B04 — matriz de trazabilidad de contenido eléctrico añadido en M1; clasificar cada afirmación como fuente directa, complemento aprobado o pendiente de aprobación, sin modificar contenido no validado.
- **HEAD anterior:** 6ecccac8e79521e12e419ded3e464519fd17628d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B04-MATRIZ-132 (2026-12-07)
- **Tarea realizada:** MAN-CORR-B04 — auditoría de trazabilidad de las diez subsecciones de M1 1.2 y clasificación de afirmaciones añadidas.
- **Fuentes cotejadas:** PDF consolidado y DOCX Partes I–VII, artefacto textual run 47842603679 / artifact 16070121595. PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I–VII SHA registrados en QA-VIS-023.
- **Resultado:** se creó Matriz_trazabilidad_M1_1.2.md con referencias por subsección y clasificación: respaldado, parcialmente respaldado o ampliación sin fuente directa localizada.
- **Hallazgos críticos:** Add-a-Fuse «siempre», Micro2/Mini/JCASE, PWM «no usar para reporte de ignición», rango analógico 0–12 V, Ley de Ohm y P=V×I no aparecen en las siete fuentes principales. Deben permanecer sin modificación hasta aprobación técnica. La mención de analógico/digital sí aparece en fuentes al describir probadores, no como clasificación general de señales del vehículo.
- **Correspondencias:** 12/24 V y configuraciones de batería en Parte III ¶54/59–62; BAT+ en Parte VI ¶108–116; ignición en Parte VI ¶147–170; alternador/regulador/correa/carga inteligente en Parte VII ¶1266–1291; fusibles en Parte III ¶217 y Parte VII ¶797–840; masa en Parte VII ¶159–163; relés en Parte III ¶106–107/¶246–251.
- **Inventario aclarado:** dentro de 1.2 existe una tabla (ubicación de componentes) y dos avisos; la otra tabla de M1 es el glosario 1.4, fuera del panel 1.2.
- **Código:** no se modificó. La sección 1.2 queda provisional; la auditoría/matriz se completó, no la aprobación técnica del contenido.
- **Siguiente tarea:** MAN-CORR-B05 — resolver la diferencia de cobertura del alternador entre PDF consolidado y DOCX Parte VII; determinar fuente prevalente o alcance diferenciado sin editar hasta decisión.
- **HEAD anterior:** b5959e6b9c28af7fa63e9a6c1df1292d74a82520. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-B05-BLOQUEO-133 (2026-12-07)
- **Tarea evaluada:** MAN-CORR-B05 — discrepancia de cobertura del alternador entre PDF consolidado y DOCX Parte VII.
- **PDF consolidado:** búsqueda de texto completo en Manual Borrador.pdf.txt; no se localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 desarrollan diagnóstico del sistema de carga/alternador, causas, regulador, correa, conexiones, terminales, carga inteligente y criterios de medición. 
- **Web:** M1 1.2.5 resume conversión de energía mecánica, rectificación, regulador, correa/cableado y carga inteligente; no incluye valores universales y remite diagnóstico detallado al módulo.
- **Normas:** NORMAS_DESARROLLO.md § Conservación del contenido fuente establece que Word y PDF originales son fuente de verdad; no define precedencia entre PDF consolidado y DOCX por partes.
- **Conclusión:** la web tiene respaldo directo sustantivo en DOCX Parte VII, pero no en PDF consolidado. No se puede declarar obsoleto el PDF ni prevalente el DOCX sin decisión del responsable.
- **Propuesta:** autorizar DOCX Parte VII como fuente vigente para el tema alternador y mantener 1.2.5 como síntesis introductoria; registrar que el PDF consolidado no contiene esa sección y programar su actualización. Alternativa: mantener el alcance del PDF y retener la ampliación web hasta que se actualice la fuente consolidada.
- **Estado:** BLOQUEADA por decisión editorial/técnica sobre prevalencia de fuentes. No se modifica HTML ni PDF/DOCX.
- **Siguiente tarea ejecutable:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2, tarea editorial independiente.
- **HEAD anterior:** 9d2745589148022baeeff0e87f45fb69ea564754. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-INICIO-134 (2026-12-07)
- **Tarea:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras del M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuentes:** DOCX Parte I p.9–13; texto extraído en artifact 16111492718, render visual QA artifact 16112901093.
- **Evidencia:** fuente página10 presenta la secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. Web agrupa GV55/GV300/CalAmp en una imagen compuesta y coloca GMT100 después, invirtiendo el orden relativo. Fuente coloca clasificación/capacidades antes de unidades descontinuadas, imágenes obsoletas antes del protocolo y figuras de unidades actuales inmediatamente después del encabezado «Unidades actualmente en uso».
- **Jerarquía:** se conservará el acordeón web 2.1 Introducción Técnica / 2.2 Arquitectura de Hardware como navegación digital; dentro de 2.2 se restaurará la secuencia interna 1. Clasificación y capacidades → 1.1 Unidades descontinuadas → imágenes → 1.2 Protocolo → 2. Unidades actualmente en uso → imágenes → 2.1 Funcionalidades.
- **Pinout:** los 16 pines GV300, los seis conductores GV58LAU y los cuatro GV75W están presentes en listas acompañadas de diagramas. Se conservará la presentación en listas por legibilidad móvil; no se convierte en tabla redundante.
- **Cambio planificado:** separar visualmente la imagen compuesta original mediante dos contenedores de recorte CSS (primeros 2/3 y último 1/3) para insertar GMT100 entre GV300 y CalAmp sin alterar el recurso fuente. Mover los bloques y ajustar encabezados sin reescribir datos técnicos.
- **Tarea realizada en este commit:** cotejo de la fuente, inventario de pinout/figuras y diseño de orden; checkpoint de inicio. No se modifica HTML todavía.
- **Siguiente paso inmediato:** respaldar modulos/modulo2.html y assets/css/style.css; implementar secuencia y jerarquía; mockup 390/768/1366.
- **HEAD anterior:** 0b8b5e8f49e73e1d87c27c2c3c1f58baf3c4b15a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C04-IMPLEMENTACION-135 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C04 — orden y jerarquía de tablas/figuras M2.
- **Archivos:** modulos/modulo2.html, assets/css/style.css.
- **Respaldos:** modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades, unidades descontinuadas, galería, protocolo, unidades actuales, figuras actuales y 2.1 funcionalidades en orden fuente.
- **Imágenes:** GV55/GV100 + GV300, GMT100, CalAmp. El PNG original permanece intacto (SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`); CSS recorta sus primeros 2/3 y último 1/3 para intercalar GMT100.
- **Pinouts:** listas/diagramas conservados; 16 pines GV300, 6 conductores GV58LAU, 4 GV75W.
- **Mockup:** Playwright/Chromium 390/768/1366; documentElement.scrollWidth igual a viewport; scroll interno en galerías; sin overflow de página. Capturas revisadas.
- **Code Review:** PASS; no cambios de datos técnicos ni JS.
- **Limitación:** render integrado del sitio completo pendiente por limitación de red.
- **Siguiente tarea:** MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
- **HEAD anterior:** 80257408f08e53dae58398bc9cafc9ac31781089. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INICIO-136 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — ordenar imágenes del botón de pánico y restituir figuras fuente de periféricos M2.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-057, 060, 061, 066 y 067.
- **Fuentes verificadas:** manual.html páginas impresas 9–15 (manual084.png–manual090.png) y páginas 55–56 (manual055.png–manual056.png); cotejos visuales/textuales QA-VIS-057/060/061/066/067.
- **Botón de pánico 2.3.1:** los cuatro sujetos existen como recursos m2_boton_de_panico_1–4. La secuencia fuente es pulsador redondo → rectangular → empalme → ubicación instalada. El DOM actual es rectangular (_1) → empalme (_3) → redondo (_2) → instalado (_4). Se corregirá solo el orden DOM, manteniendo los cuatro archivos y textos.
- **Periféricos 2.3.2–2.3.6:** la fuente contiene figuras de antena, micrófono/cable y pines MICP/AGND, dos ubicaciones de micrófono, parlante, esquema de cableado y ubicación, buzzer, conjunto de sensor de temperatura y sensor de nivel. No hay recursos individuales correspondientes en assets/images ni etiquetas de imagen en esos bloques; solo están los PNG completos de páginas fuente manual084–manual090. No recortar/redibujar ni usar páginas completas como sustituto de figuras individuales sin un método de extracción verificable.
- **Criterio:** incorporar únicamente figuras originales extraídas fielmente del DOCX/PDF, en el bloque y secuencia correspondientes; conservar dimensiones/proporción y pies descriptivos. No recrear iconos, diagramas ni pinouts.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint; no se modifica HTML/CSS ni recursos productivos.
- **Siguiente paso inmediato:** crear respaldo exacto de modulo2.html; reordenar los cuatro recursos del botón de pánico y dejar registrado el bloqueo de extracción de figuras individuales. Buscar método verificable de extracción sin modificar los documentos fuente.
- **HEAD anterior:** 6d4a297845c1adc455a90d29afee19899385c63d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-137 (2026-12-07)
- **Tarea realizada:** MAN-CORR-C05 — reordenamiento de las cuatro imágenes del botón de pánico M2.
- **Archivo:** modulos/modulo2.html.
- **Respaldo exacto:** SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`.
- **Cambio:** secuencia DOM pasa de _1, _3, _2, _4 a _2 (pulsador redondo), _1 (rectangular), _3 (empalme), _4 (instalado), igual que la fuente.
- **Verificación estática:** cuatro imágenes únicas y alt conservados; solo se reordenó el bloque. Sin cambios en texto, pinouts, CSS, JS u otros módulos.
- **Limitación:** no se ejecutó previsualización Chromium del sitio integrado; el cambio solo altera orden DOM. La extracción de figuras individuales para 2.3.2–2.3.6 sigue pendiente y bloquea cierre de C05.
- **Siguiente paso:** resolver extracción fiel de las figuras fuente individuales desde DOCX/PDF sin alterar documentos ni recrear imágenes.
- **HEAD anterior:** 70633b167839984fe8365bde599045b72b080702. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-EXTRACCION-138 (2026-12-07)
- **Tarea:** MAN-CORR-C05 — preparar extracción fiel de medios individuales desde DOCX/PDF.
- **Método localizado:** scripts/extraer_medios_fuentes.py + workflow .github/workflows/extraccion-fuentes.yml; produce inventario, contexto y artefacto docx-media-verified (221 medios verificados por tamaño/hash).
- **Cambio del workflow:** se añade modulos/modulo2.html a paths para que la actualización del módulo pueda disparar la extracción. Se usará mensaje [parity-only] para evitar integradores productivos.
- **Objetivo:** identificar medios de Parte I/VI correspondientes a antena, micrófono, parlante, buzzer y sensores, revisar el contexto, y extraer únicamente los recursos originales verificados.
- **Tarea realizada en este commit:** trigger de extracción documentado y habilitado; aún no se incorporan figuras.
- **Siguiente paso:** esperar el run de extracción, descargar artefacto, materializarlo, inspeccionar candidatos y mapear recursos.
- **HEAD anterior:** 36db08e2b4425e6cfcb961d22ca24f01f79ce8be. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-MAPEO-140 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — extracción y mapeo de figuras originales de periféricos M2.
- **Método:** artefactos docx-media-verified y fuentes-texto-trazabilidad; se inspeccionaron hojas de contacto y el índice docx_image_context.tsv.
- **Selección:** 14 medios originales únicos de DOCX Partes I, VI y VII; hashes/dimensiones comprobados en índice. Parte VI image24 es duplicado exacto de Parte I image8 y se reutiliza una sola vez. Parte VII image6 no aparece como medio único verificado y queda excluido hasta demostrar diferencia.
- **Integrador:** scripts/integrar_perifericos_m2.py valida blob Git de cada DOCX, SHA-256 de cada miembro, formato y dimensiones; incorpora recursos y galerías y actualiza el manifiesto/checkpoint en el mismo commit.
- **Workflow:** extraccion-fuentes.yml valida sintaxis e invoca el integrador solo con [m2-peripherals-media-only]; [parity-only] evita los integradores de otros módulos.
- **Tarea realizada:** selección/mapeo de medios y preparación del integrador; aún no se incorporan imágenes productivas en este commit.
- **Siguiente paso:** ejecutar el workflow dedicado, revisar el commit generado y ejecutar QA visual responsive de M2.
- **HEAD anterior:** 1c08ec79e6f2672f7d9e3369815da06c6c510540. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-141 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajuste final del integrador de figuras originales.
- **Cambio:** se corrigió el selector de cierre de bloques para usar la indentación real de modulo2.html; así las galerías se insertan antes del cierre del apartado correcto.
- **Verificación previa:** variables CSS --border, --surface y --muted existen; py_compile del integrador está incluido en el workflow.
- **Tarea realizada:** revisión del script y corrección del punto de inserción; no se modifican imágenes fuente ni documentos.
- **Siguiente paso:** revisar ejecución del workflow [m2-peripherals-media-only], el commit generado y QA visual.
- **HEAD anterior:** 8009243d480a8c3a1868f08961ec9f82e330f18b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-INTEGRADOR-142 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — corregir validación final del integrador.
- **Resultado de run anterior:** extracción de fuentes PASS (752 filas, 0 errores); el integrador llegó a git diff --check y falló por una línea en blanco extra al final de CHANGESLOGS.md. No hubo commit ni assets publicados.
- **Corrección:** el script ahora elimina espacios finales y deja una única nueva línea; se ordena la galería de micrófono como en la fuente (micrófono, conductores, conector 16 pines, tabla MICP/AGND, ubicaciones).
- **Siguiente paso:** reejecutar workflow dedicado y comprobar commit, manifiesto, referencias y QA responsive.
- **HEAD anterior:** 711091ba18a9f03c93373cbfba8aee30636460bd. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).






## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-143 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** 2a217756532075c1847cdc1e527c82344f21ca09. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9.





## MAN-CP-MAN-CORR-C05-POSTINTEGRACION-144 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — incorporación de figuras originales de periféricos M2.
- **Commit de implementación:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- **Workflow de extracción:** 47971849430 — SUCCESS; script validó blobs fuente, SHA-256, formatos y dimensiones, incorporó 14 medios, actualizó HTML/CSS, manifiesto y registros, y publicó commit.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 assets/images/m2_*, Manifest_medios_MAN-CORR-C05.tsv, auditoría, plan, tarea, changelog y checkpoint.
- **Verificación estática:** 14 filas de manifiesto, 14 figuras, 6 galerías; cada recurso se referencia exactamente una vez. Los DOCX/PDF fuente permanecen intactos.
- **Tarea realizada:** restituir figuras de antena, micrófono, parlante, buzzer y sensores; mantener orden del botón de pánico.
- **Siguiente paso:** ejecutar QA visual integrado a 390/768/1366 px y corregir desajustes de galería/scroll/teclado antes de cerrar C05.
- **HEAD anterior:** 42c8df0f606bd3361d59c279a7de3c5b55d7352b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-TRIGGER-145 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — habilitar QA responsive/HTML5 para cambios de recursos gráficos.
- **Cambios:** qa-visual-manual.yml y qa-html5-manual.yml ahora incluyen assets/images/** entre sus rutas de disparo.
- **Motivo:** la incorporación/cambio de figuras debe ejecutar QA visual junto con HTML/CSS, incluso si el HTML no se modifica en el mismo commit.
- **Tarea realizada:** ampliar triggers; no se cambia código productivo ni contenido del manual.
- **Siguiente paso:** revisar resultados de QA sobre las 14 figuras M2 y corregir los fallos atribuibles a esta tarea.
- **HEAD anterior:** 8b6eae42c3929e5f226905c5e04ded61b1d8f586. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-LINT-146 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — eliminar falso positivo del control HTML5/ESLint.
- **Hallazgo:** ESLint marcaba ResizeObserver como no definido en assets/js/main.js:22, aunque es una API nativa del navegador.
- **Corrección:** scripts/qa/eslint-manual.config.cjs declara ResizeObserver como global readonly. No se modifica JavaScript de producción.
- **Siguiente paso:** revisar el nuevo run HTML5 y completar QA responsive/accesibilidad M2.
- **HEAD anterior:** 5e07f1c850b7540c93bba0533ae7de8e1c3d8313. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).





## MAN-CP-MAN-CORR-C05-QA-147 (2026-12-08)
- **Tarea:** MAN-CORR-C05 — ajustar aserción de QA para la escala real de los triángulos M2.
- **QA visual 315:** M2 en 320/360/390/430/768/850/1024/1440 px: HTTP 200, sin overflow, 0 imágenes rotas y 0 alt ausentes. Las galerías M2 no registraron incidencias.
- **Falso positivo:** la prueba exigía 34×34 px; los iconos fuente son 34×37 y el modifier M2 conserva proporción al escalar ancho con clamp(34px,8vw,80px).
- **Corrección:** scripts/qa/visual-manual.cjs ahora valida ancho responsive y proporción 34:37. Las incidencias restantes son de M4/M7/M11, ajenas a C05.
- **Siguiente paso:** repetir QA visual para confirmar M2 sin incidencias y luego cerrar C05.
- **HEAD anterior:** e1f25130bf4e024de5a2095ddd6e48d2623971c1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




## MAN-CP-MAN-CORR-C05-CIERRE-148 (2026-12-08)
- Tarea realizada: MAN-CORR-C05 — 14 figuras fuente originales en seis galerías M2 y orden del botón de pánico.
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. Producción M2: 320/360/390/430/768/850/1024/1440 px; HTTP 200, cero overflow, cero imágenes rotas, cero alt ausentes.
- Cobertura: seis galerías, 14 figuras fuente, 36 imágenes cargadas en el módulo, cinco secuencias dinámicas con 16 imágenes. Orden botón de pánico redondo→rectangular→empalme→instalado.
- Accesibilidad/navegación: run 47973710823, 230/230 controles PASS, sin fallos.
- Alcance: M2 PASS. El workflow visual global sigue FAIL por incidencias en otros módulos (M1/M3–M7/M8–M11); no se declara QA global PASS. C05 queda cerrada porque no hay incidencias específicas de M2.
- main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- Siguiente tarea: MAN-CORR-C06 — fidelidad de contenido de periféricos M2 y revisión CAN/BCM.



## MAN-CP-MAN-CORR-C06-INICIO-149 (2026-12-08)
- Tarea: MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fuentes cotejadas: Parte VI DOCX ¶236–286; Parte VII DOCX ¶4–133; Parte I DOCX ¶222–320/474–475; Parte V DOCX ¶164–169. Artefacto fuentes-texto-trazabilidad del workflow 47971849430.
- Auditoría: antena omite conector tipo F, redes 2G y cuidado de doblez; micrófono omite pinout textual MICP/AGND y aislamiento individual, e incluye lenguaje de representante autorizado/normativa no respaldado; parlante omite alimentación roja/negra y soldadura recomendada; temperatura rebaja módulo adicional requerido a opcional.
- CAN/BCM: fuente solo respalda riesgos generales de BCM/ECU y redes multiplexadas/CAN, además de un ejemplo BCM en Parte V; no respalda descripción de gestión de seguros ni explicación CAN/LIN completa. Se deja pendiente de aprobación, sin editar.
- Tarea realizada: auditoría y plan completados; no se modificó código productivo.
- Siguiente paso: respaldo exacto y correcciones textuales acotadas en 2.3.2–2.3.4/2.3.6; buzzer, sensor nivel y 2.4 sin cambios.
- HEAD anterior: 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-IMPLEMENTACION-150 (2026-12-08)
- Tarea realizada: MAN-CORR-C06 — actualización textual de antena, micrófono, parlante y sensor de temperatura M2.
- Archivo: modulos/modulo2.html.
- Respaldo exacto: SHA 52cec5da21dc9757650ee648d23d7509460f5d6d.
- Cambios: antena GV310LAU/GV300W y conector tipo F; micrófono MICP/AGND, aislamiento individual y confidencialidad sin requisitos legales añadidos; alimentación y señal de parlante según fuente; módulo adicional obligatorio para temperatura.
- Conservación: buzzer, sensor de nivel, bloque CAN/LIN/BCM, seis galerías y 14 figuras sin cambios.
- Verificación estática: PASS para las frases/pines previstos y conteo de galerías/figuras. QA HTML5, visual y accesibilidad pendientes.
- Siguiente paso: ejecutar workflows de QA sobre la rama y revisar resultados específicos de M2.
- HEAD anterior: 928f6f9af2577d765423d1c2fbc3e9bc4d1baeb6. main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151 (2026-12-08)
- **HEAD verificado antes del checkpoint:** 82f6fe7d24bf607cc37582cdb1b55a5345db620e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).
- **C06 — QA de implementación:** commit probado 82f6fe7d24bf607cc37582cdb1b55a5345db620e. HTML5/conformidad run 47977158902 SUCCESS; tinycss2 0 errores, Stylelint 0 warnings/parse errors, ESLint 0 errores/warnings. Los dos errores HTML5 son encabezados M6:90 y M12:28, ajenos a M2.
- **Navegación/teclado:** run 47977158890, job 147177270465 PASS 230/230. **axe-core:** job 147177270663; 28 escaneos, 4 violaciones globales, 0 críticas/serias; color-contrast quedó INCOMPLETE en M2 y otras páginas. No se declara aprobación completa de accesibilidad.
- **QA visual:** run 47977158890, job 147177270093 FAIL global (149 ejecuciones, 99 incidencias). El log resumido no separa incidencias M2; el artefacto visual asociado pesa 390581534 bytes y no se descargó para evitar transferencia masiva. QA M2 de C05 run 47973710823 había pasado en ocho viewports antes de los cambios textuales C06, por lo que no sustituye la comprobación posterior.
- **Hallazgo C06 adicional:** el pie de la figura de temperatura en modulos/modulo2.html aún dice «la integración puede requerir el módulo adicional», contradiciendo el texto actualizado que indica que lo requiere. Corregir el pie antes del cierre. C06 permanece ABIERTA hasta aislar QA visual M2 y resolver esta inconsistencia.
- **C07 — investigación de fuentes:** artifact fuentes-texto-trazabilidad del run 47971849430 (artifact 16127633465; ZIP inspeccionado localmente). Parte IV ¶155 solo respalda elegir cuidadosamente la ubicación del botón de pánico antes de cortar/ajustar su cable; no respalda medir la ubicación oculta del GPS. Parte I ¶318 ordena identificar funciones y aislar conductores no utilizados; no respalda cortarlos diagonalmente. Parte III ¶213 y ¶220 respaldan calcular longitud suficiente/adicional según recorrido y puntos actuales, no reservar cable para futuras expansiones.
- **Decisión provisional C07:** no eliminar ni reescribir «Configuración de instalación estándar» por inferencia. Mantener el bloque y solicitar aprobación/fuente técnica para cada instrucción; registrar como parcialmente coincidente/no trazado. No se modificó HTML en esta auditoría.
- **Siguiente paso inmediato:** completar registro formal de MAN-CORR-C07 (auditoría, plan y tarea) y mantener C06 abierta para QA visual focalizado M2. README.md no existe en la raíz de la rama; el registro vigente es documentos/gestion/Tareas_activas.md → Tareas_activas_66.md.
- **Tarea realizada en este commit:** checkpoint de QA C06 y resultado de búsqueda de fuentes C07; sin cambios productivos.


## MAN-CP-MAN-CORR-C07-REGISTRO-152 (2026-12-08)
- **HEAD anterior:** 3f99a3e91aae2f0f995206a78207fa01663435e2. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06:** se corrigió el pie de `m2_sensor_temperatura.jpeg` para que indique «requiere el módulo adicional», en línea con Parte VII ¶118–120. Respaldo previo del HTML: blob `bd44aa3b6b157d362ed56039f0df0114736b3015`.
- **QA M2 focalizado:** nuevo script `scripts/qa/m2-peripherals.cjs` y job `m2-peripherals-focused`; ocho anchos 320/360/390/430/768/850/1024/1440, cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, leyenda y errores JS/consola. `node --check` PASS; Playwright no está instalado localmente; resultado CI pendiente.
- **C07:** auditoría y plan creados. Parte IV ¶155 se limita al botón de pánico; Parte I ¶318 respalda aislar conductores no utilizados, no cortarlos diagonalmente; Parte III ¶213/220 respalda dimensionar longitud suficiente/adicional según el recorrido, no reserva para futuras expansiones. El bloque estándar permanece intacto hasta aprobación.
- **Registros actualizados:** Tareas_activas.md, Tareas_activas_66.md, Auditoria/Plan C06, Auditoria/Plan C07, Pruebas_Beta_Manual.md, CHANGESLOGS.md y backlog QA-VIS.
- **Siguiente paso:** revisar job Chromium focalizado de M2; si PASS, cerrar C06. C07 queda bloqueada por aprobación. Continuar con siguiente tarea independiente de fase 3.
- **README:** la raíz contiene `README.txt`, no `README.md`; se leyó el documento disponible. Normas vigentes consultadas completas. No se modificó `main`.


## MAN-CP-MAN-CORR-C08-INICIO-153 (2026-12-08)
- **HEAD anterior:** 38f036d7bcf374f197db3e99a4d48d8825d361cf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C06 cerrada:** QA focalizado run 47980716636/job 147189082274 PASS 8/8; seis galerías, 14 figuras, 14 imágenes cargadas/alt, cero overflow y errores JS/consola. Artifact 16132575942. HTML5 run 47980716720 SUCCESS; navegación 230/230 PASS; axe M2 0 violaciones; contraste incomplete revisado manualmente (5.47:1/14.82:1).
- **C07:** auditoría de fuentes completa; implementación bloqueada por aprobación técnica. Bloque estándar intacto.
- **C08 inicio:** QA-VIS-070 documenta solapamiento del botón sticky «Contenido» con el encabezado M2 2.3.6. Causa: h3 sin ID, fuera del selector móvil scroll-margin-top. Respaldos: HTML blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98; CSS blob 377129f57d2c64446cc270e485e0dae5cb69dfd4; script QA blob 0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818.
- **Implementación:** ID único al h3, offset específico 4.5rem en ≤850 px y aserción geométrica con gap mínimo 8 px en seis anchos.
- **BLK-005:** workflow extracción run 47980717077 falló por falta de `Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md` al ejecutar integración ST-907 no relacionada. Los siguientes commits usan marcador `[parity-only]` para evitar integradores ajenos; no se creó evidencia ficticia.
- **Siguiente paso:** ejecutar QA Chromium actualizado y revisar capturas; después continuar la siguiente tarea independiente no bloqueada. README raíz disponible es README.txt; main intacta.


## MAN-CP-MAN-CORR-C09-AUDITORIA-154 (2026-12-08)
- **HEAD anterior:** 67c77a6a9f2d1f4330fabd4904dc5b5b992c68d1. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C08 completada:** run 47981590596/job 147191932137 PASS 8/8, artifact 16132737052. Gap real 32/32/32/32/31/31 px en 320/360/390/430/768/850. Botón oculto en 1024/1440. HTML5 PASS, CSS PASS, navegación 230/230 PASS, axe M2 0 violaciones.
- **C09 auditoría:** hallazgos sticky registrados en M3/M4/M7/M8/M9/M11 (QA-VIS-071/073/076/077/078/080). Causa común: scroll-margin-top móvil solo cubre IDs y acordeones, no h2/h3/h4 sin ID. Auditoría y plan creados; implementación pendiente.
- **C07:** permanece bloqueada por aprobación técnica; no se modificó el bloque estándar.
- **BLK-005:** extracción con [parity-only] run 47981590648 SUCCESS; los integradores ajenos se omitieron. El archivo de auditoría ST-907 ausente sigue siendo una dependencia de esa tarea.
- **Siguiente paso:** implementar selector responsive compartido y test geométrico para C09; no tocar contenido técnico.


## MAN-CP-MAN-CORR-C09-IMPLEMENTACION-155 (2026-12-08)
- **HEAD anterior:** e81af4978c106db37d4387679bc4fe0371dca00a. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** selector móvil compartido ampliado a h2/h3/h4 en main con scroll-margin-top 4.5rem; se retiró la regla específica M2 redundante y se conserva el ID estable.
- **QA:** creado scripts/qa/sticky-heading-offset.cjs y job Chromium sticky-heading-offset para M3/M4/M7/M8/M9/M11 a 390/768 px; recorre cada h2/h3/h4, mide gap mínimo 8 px y registra errores JS/consola. node --check PASS; resultado CI pendiente.
- **Respaldo CSS previo:** 18e130267b020ed6efdc3723b0b3714b22f022b7.
- **C08:** permanece COMPLETADA; gap 31–32 px en seis viewports móviles/tablet, QA artifact 16132737052.
- **C07:** bloqueada por aprobación técnica; bloque estándar sin cambios.
- **BLK-005:** commits [parity-only] omiten integradores de extracción no relacionados; run 47981590648 SUCCESS.
- **Siguiente paso:** revisar artifact QA sticky; si PASS, cerrar C09 y continuar siguiente hallazgo P3 no bloqueado.


## MAN-CP-MAN-CORR-C09-QA-REVISION-156 (2026-12-08)
- **HEAD anterior:** fb84bc0e0ed14fc807d74b21c27af5f68423afde. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 primer QA:** run 47982220142/job 147194005663, artifact 16132679258. 12 páginas y 284 encabezados; todos los gaps geométricos ≥31 px. El job falló solo por dos avisos de política compute-pressure de iframes YouTube en M7.
- **Ajuste de test:** registrar ese mensaje como aviso externo únicamente si hay iframe YouTube en la página; conservarlo en report.json. Cualquier otro error JS/consola sigue siendo fallo. Normalización de espacios corregida.
- **Siguiente paso:** repetir job sticky-heading-offset y revisar el informe; no cambiar CSS salvo que aparezca una superposición geométrica real.


## MAN-CP-MAN-CORR-C09-TEST-FIX-157 (2026-12-08)
- **HEAD anterior:** fe6c28be25a8193a7719c848de2c5b82d7b719d4. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Ajuste de calidad del test C09:** corregidos escapes duplicados en las expresiones regulares de normalización de espacios y detección de dominios YouTube. La clasificación externa ahora reconoce únicamente `youtube-nocookie.com`/`youtube.com` cuando el mensaje exacto compute-pressure ocurre con esos frames presentes.
- **Resultado geométrico previo:** 284/284 encabezados con gap ≥31 px; las únicas dos incidencias fueron los avisos de M7.
- **Siguiente paso:** repetir job Chromium con los patrones corregidos; cualquier otro error sigue bloqueante.


## MAN-CP-MAN-CORR-C09-TRIGGER-158 (2026-12-08)
- **HEAD anterior:** 2a7a8691f6a77cd584e6422e9ca682ff0bd9d78f. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Corrección de CI:** el filtro `on.push.paths` del workflow QA no incluía los nuevos scripts focalizados. Se añadieron `scripts/qa/m2-peripherals.cjs` y `scripts/qa/sticky-heading-offset.cjs` para que futuras modificaciones a las pruebas ejecuten el workflow.
- **C09:** primera ejecución geométrica 284/284 PASS (mínimo 31 px); dos avisos compute-pressure de YouTube documentados. Script regex corregido; se requiere reejecutar job.


## MAN-CP-MAN-CORR-C09-RETEST-159 (2026-12-08)
- **HEAD anterior:** f59cf05d954c132f823333e214fb622f27cf18ef. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Test harness:** regexes de sticky-heading-offset.cjs corregidas en 2a7a869; filtro de rutas actualizado en f59cf05 para incluir ambos scripts focalizados.
- **Disparo CI:** el commit de solo script/workflow no generó el run esperado; se añade comentario CSS documentando la regla C09 para activar QA responsive por el patrón assets/css/**.
- **Siguiente paso:** verificar nueva ejecución Chromium sticky-heading-offset; conservar como bloqueante cualquier error de página distinto del aviso YouTube clasificado.


## MAN-CP-MAN-CORR-C09-TRIGGER-160 (2026-12-08)
- **HEAD anterior:** 42e6acf8d6126cf28eb02ebfb69299e0e791b706. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- El QA workflow no se volvió a disparar tras los commits que solo tocaron script/checkpoint/CSS. Se añadió un comentario HTML no funcional junto al ancla M2 para activar el patrón de cambio `modulos/**` ya usado por los jobs anteriores.
- **C09:** geometría previa 284/284 PASS, mínimo 31 px; dos avisos externos YouTube clasificados. Script regex y path filters corregidos. Pendiente repetición CI.


## MAN-CP-MAN-CORR-C10-INICIO-161 (2026-12-08)
- **HEAD anterior:** 26712823dbce9cac42315c66fb96bf14f3fcb96b. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C10 M11 ST-907:** fuente PDF p.1 identifica pin 87a como cable azul; la imagen web no lo rotulaba. DOCX no aporta pinout adicional. Se complementa alt/figcaption y se elimina literal `\n` entre párrafo y figura.
- **BLK-006:** el uso/no uso de pin 87a no está confirmado por la fuente; tabla/advertencia se conservan hasta ficha OEM o aprobación técnica.
- **QA:** se añadió verificación M11 al script sticky-heading-offset; comprobar caption, fila 87a azul y ausencia de literal. QA/HTML5 posterior pendiente.
- **C09:** primer recorrido 284 encabezados con gap ≥31 px; dos avisos YouTube en M7, script clasifica aviso exacto solo con frame YouTube. Repetición pendiente por workflow run anterior.


## MAN-CP-MAN-CORR-C09-H1-162 (2026-12-08)
- **HEAD anterior:** 13ef3a3a716101570b00661636682ca2a5440c8e. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Evidencia M11:** run 47983357341, artifact 16134086355. Cero imágenes rotas/alt ausentes/overflow/errores JS; sin embargo focus.overlap=true en h1 a 360/390/768. El workflow no marcó el solapamiento como fallo.
- **Corrección:** selector CSS ahora cubre h1 del header/main y h2/h3/h4; test sticky recorre M1–M12 en 390/768; visual-m11.cjs falla si focus.overlap.
- **C10:** caption y alt pin87a azul y literal \n corregidos; QA sticky artifact 16132883584 confirmó caption, fila Azul y sin literal. BLK-006 mantiene pendiente uso/no uso del pin 87a.
- **C09 QA ampliado:** pendiente; no cerrar por los 284 encabezados anteriores porque no incluían h1.
- **Siguiente paso:** ejecutar Chromium M1–M12 y render M11; cerrar C09 solo si todos los h1–h4 quedan sin solapamiento.


## MAN-CP-MAN-CORR-C09-C10-QA-163 (2026-12-08)
- **HEAD anterior:** 64cd6d28bbbc76bd7eaafd655637cfb83f13d810. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09 COMPLETADA:** run 47983841176/job 147199318625 PASS, 24 páginas M1–M12 a 390/768, 448 encabezados h1–h4, 0 incidencias/avisos, gap mínimo 31 px. Artifact 16133677196.
- **M11 render PASS:** run 47983841371/job 147199319559, artifact 16134895107; focus.overlap=false en 360/390/768/1366; 3 imágenes cargadas, cero rotas/alt ausentes, overflow o errores JS/consola.
- **C10 descriptiva/HTML COMPLETADA:** pin 87a cable azul en alt/figcaption conforme PDF p.1; literal `\n` eliminado; QA sticky verifica fila Azul y ausencia del literal. BLK-006 sigue abierta para confirmar si pin87a no se utiliza.
- **HTML5:** run 47983841175 SUCCESS. **CSS:** run 47983841147 SUCCESS. **Navegación:** 230/230 PASS. **M2 focalizado:** PASS.
- **C07:** bloque estándar sigue intacto, pendiente aprobación técnica.
- **QA global:** job chromium-responsive del run 47983841176 aún en curso; no atribuir sus resultados globales a C09/C10 sin desglose.
- **Siguiente paso:** continuar tareas P2 no bloqueadas (auditoría M12 y diferencias visuales pendientes); no alterar pin87a hasta aprobación.


## MAN-CP-MAN-CORR-C11-INICIO-164 (2026-12-08)
- **HEAD anterior:** 01aabe0af98965b789c36965ada869e77bbefacf. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C09:** PASS M1–M12, 24 páginas, 448 encabezados, gap mínimo 31 px, artifact 16133677196.
- **C10:** PASS descriptivo/HTML M11; alt/caption pin87a azul, literal \n eliminado, QA M11 4/4, artifact 16134895107. BLK-006 sigue abierta sobre uso/no uso de pin87a.
- **C11 M12:** QA-VIS-081–086 implementadas según fuentes PDF pp.3/5/8/12 y Word pp.4/6/9/13. Reordenados 01–06, tabla parámetros bajo 03, LED cromático, pasos 1–3 sin numeración duplicada, pares de fotos, figura celular sin duplicado/OCR y 4.7 tras 4.6.
- **QA C11:** script `scripts/qa/m12-structure-visual.cjs` y job Chromium añadido; 390/768/1366 pendiente.
- **C07/QA-VIS-090:** permanecen bloqueadas por validación técnica; no se cambian sus instrucciones.
- **Siguiente paso:** revisar artefacto M12, corregir fallos de QA y continuar backlog P2 independiente.


## MAN-CP-MAN-CORR-C11-QA-REVISION-165 (2026-12-08)
- **HEAD anterior:** baa3a8f00a0b0b272b1f232b5c3f21b9cde5931d. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C11 primer QA:** run 47985431778/job 147204603772, artifact 16135135034. Estructura 01–06, tabla parámetros bajo 03, secuencia 4.6/4.7, duplicados, pares, figura celular, 340 px, imágenes/alt y overflow PASS en 390/768/1366.
- **Única falla:** el test buscaba aria-label en el elemento table, pero está en el div.table-scroll contenedor. La tabla contiene patrones de cuatro colores; selector de test corregido para consultar div[aria-label] table tbody th[rowgroup]. No se cambia el HTML de datos.
- **Siguiente paso:** repetir Chromium M12 y revisar reporte/capturas; no cerrar C11 hasta PASS.


## MAN-CP-MAN-CORR-C11-LED-WIDTH-166 (2026-12-08)
- **HEAD anterior:** e68c7f374fccdf383fa4819f940007475956a919. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **C11 QA:** run 47985648910/job 147205329752 PASS: orden 01–06, tabla bajo 03, secuencia 4.6/4.7, colores LED, marcadores, pares, figura celular, captura 340 px, imágenes/alt y overflow en 390/768/1366. Artifact 16134032747.
- **Hallazgo visual:** artifact render M12 16135220043 mostró tabla LED comprimida en móvil; se añade min-width 760 px dentro del wrapper horizontal y aserción de scroll interno en 390/768. Repetición pendiente.


## MAN-CP-MAN-CORR-C11-A11Y-167 (2026-12-08)
- **HEAD anterior:** 5a91c5457dbae76225276d788d3cb6f3469732df. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (NO MODIFICAR).
- **Axe M12 run 47985648910:** heading-order moderada por h3 después de h1; color-contrast seria en figcaption del marco telefónico; aria-prohibited-attr incompleto en 13 spans LED con aria-label. Corregidos: secciones 01–06 pasan a h2, caption claro, patrones aria-hidden y verde más oscuro.
- **Tabla LED:** min-width 760 px y scroll interno a 390/768; test actualizado para comprobarlo.
- **QA estructura previo:** run 47985648910/job 147205329752 PASS excepto primer selector de grupos LED, luego corregido. **QA final y axe repetido pendientes.**
