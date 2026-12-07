# Checkpoint de continuidad — Manual

> Registros antiguos 041–050 archivados en checkpoint_historico_2026-12-07.md. Se conservan aquí los 30 registros más recientes.

> Registro anterior archivado en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

> Registro anterior archivado en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

> Registro anterior archivado en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

> Registros antiguos archivados en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

> Registros antiguos archivados en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

> Registros antiguos archivados en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

> Registros antiguos archivados en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

> Registros antiguos archivados en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

> Registros antiguos archivados en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

> Registro anterior archivado en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

> Registro anterior archivado en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

> Registro anterior archivado en checkpoint_historico_2026-12-07.md para conservar 30 checkpoints recientes.

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-INICIO-077 (2026-12-07)
- Inicio de continuidad verificado sobre HEAD `e5f68fe34f5749453e3af6e0ae0d5b0dbabfa245` en `redesign/manual-ux-2026-11-30`; `main` verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9` y no se modificará.
- Normas vigentes leídas: `NORMAS_DESARROLLO.md` y `Normas_repositorio.md`; README real del repositorio: `README.txt` (no existe README.md).
- Estado recuperado: M1 cerrado visualmente (QA-VIS-055); M2 en curso (QA-VIS-056–069), con cotejo fuente y DOCX avanzado, pero falta evidencia Chromium renderizada móvil/escritorio para completar la inspección de posición, escala, recortes, flujo y responsive.
- Se verificó que `documentos/fuentes/manual/manual.html` está disponible (915,074 caracteres en lectura UTF-8) y contiene páginas fuente con IDs `page9-div`–`page13-div` y `page84-div`–`page90-div`; se usará como fuente visual comparativa complementaria, no como plantilla ni sustituto del manual web.
- Método disponible identificado: workflow `.github/workflows/qa-visual-manual.yml` con Playwright/Chromium y script `scripts/qa/visual-manual.cjs`; se preparará una ejecución focalizada para M2 y renderizar páginas fuente convertidas con texto posicionado y sus imágenes de fondo.
- Fase actual observacional: no modificar HTML/CSS/JS, contenido ni recursos productivos. Los hallazgos existentes QA-VIS-056–069 se conservan sin corrección durante esta auditoría.
- Próximo paso inmediato: obtener capturas Chromium del M2 web en móvil/escritorio y renders de páginas fuente pertinentes; inspeccionar visualmente los artefactos y registrar diferencias verificadas. Mantener M2 abierto hasta completar evidencia.















## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-HERRAMIENTA-078 (2026-12-07)
- Commit de inicio: e55613013e825c4b214e6ad7141c4ad5d2e29f76.
- Se preparó un flujo auxiliar aislado para obtener evidencia Chromium de M2 sin alterar HTML/CSS/JS ni recursos productivos: captura fuente HTML convertida pp.9–13 y 84–90, más M2 web en viewports 390, 768 y 1366 px con acordeones expandidos.
- El flujo publica capturas y métricas JSON como artefacto temporal de QA; no cambia contenido publicado. La inspección y clasificación de hallazgos se realizará después de revisar el artefacto.
- Próximo: verificar ejecución del workflow, descargar/inspeccionar capturas reales y completar QA-VIS-070 con resultados concretos. Si falla el render, registrar causa y probar alternativa técnica antes de declarar bloqueo.















## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-INSPECCION-079 (2026-12-07)
- Workflow QA visual M2 ejecutado: run 47934538966; job de render completado y artefacto 16112170139 publicado (SHA-256 af1777d9d6994202837bf599908306fd42cba8d3867a7549c2f14f305e4d35fc).
- Primera salida: 12 páginas fuente (IDs 9–13 y 84–90), cada una 918×1188 px; tres capturas web (390, 768 y 1366 px). Métricas web: 4/4 acordeones expandidos, 21 imágenes cargadas, 0 imágenes rotas, 0 overflow horizontal, 0 errores JS y 0 errores de consola en los tres viewports.
- Inspección visual directa detectó que la barra fija del visor fuente se superponía a la parte superior de las páginas capturadas. Por tanto, esa primera tanda no se utilizará como evidencia comparativa definitiva de la zona superior; se corrige el script auxiliar para ocultar la barra durante el render y repetir la captura.
- Observación preliminar de M2 móvil: el contenido se mantiene dentro del viewport; se observan cortes silábicos/guiones de línea por el texto justificado y secuencias de texto interrumpidas por imágenes insertadas en el flujo. Se verificará en la segunda tanda y se documentará con capturas puntuales.
- No se modificó manual web ni recursos productivos. Próximo: repetir render sin superposición, inspeccionar páginas fuente y M2 web lado a lado y registrar QA-VIS-070.















## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-COMPARACION-080 (2026-12-07)
- Segunda ejecución Chromium completada: run 47934861813; artefacto 16111052688, SHA-256 640d0cefe2466be7dce437fbe6ed9d11a84b4959a786523f8fa349c5b1c552ec.
- Se corrigió la superposición de la barra fija del visor fuente ocultando `.toolbar` únicamente en la página de captura. Las 12 páginas fuente (índices 9–13 y 84–90) se renderizaron completas a 918×1188 px y ya permiten leer simultáneamente la imagen de fondo y el texto HTML posicionado.
- M2 web se renderizó en 390×844, 768×1024 y 1366×900: 4 acordeones expandidos, 21 imágenes cargadas, sin imágenes rotas, sin overflow horizontal y sin errores JS/consola. La página mantiene el ancho del viewport en los tres tamaños.
- Cotejo visual directo: fuente páginas impresas 9–13 y 9–15 (índices HTML 9–13 y 84–90) contra M2 2.1–2.4. Se revalidan diferencias de secuencia CalAmp/GMT100 (QA-VIS-068), representación de tablas de pines como imágenes/listas (QA-VIS-059) y ausencia en M2 2.3.2–2.3.6 de las figuras de antena, micrófono, parlante, buzzer y sensores ya inventariadas en QA-VIS-057/060/066. No se duplican IDs ni se cambian hallazgos previos.
- La captura móvil muestra texto justificado con división silábica automática y separación irregular de palabras en líneas cortas; es un aspecto visual observable, sin modificación CSS en esta fase. Se añade comprobación puntual del botón sticky de navegación frente al encabezado 2.3.6 para evitar inferir solapamiento a partir de la captura full-page.
- Sin cambios en HTML/CSS/JS productivo, contenido ni recursos. Próximo: revisar evidencia focalizada del encabezado 2.3.6, consolidar QA-VIS-070, actualizar tareas/Beta/changelog y checkpoint; decidir si M2 queda cerrado según el criterio de cobertura visual.















## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-FOCO-081 (2026-12-07)
- Tercera ejecución Chromium: run 47935162914; artefacto 16112795168, SHA-256 462d0ee03b3f77c736a452f97a3373ef8f75aff7c49370b560ad41ae555d5bd4.
- La captura focalizada de M2 §2.3.6 confirmó solapamiento del control sticky «Contenido» con el encabezado en móvil 390 px y tablet 768 px: botón x=12–152/y=8–56; encabezado x=41–349/y=16–64 en móvil y x=49–719/y=16–40 en tablet. En escritorio 1366 px el control no se muestra y no hay solapamiento. Hallazgo visual nuevo para registrar en QA-VIS-070; no corregir durante auditoría.
- El render anterior cubría páginas fuente HTML 9–13 y 84–90, pero faltaba la fuente impresa pp.55–57 correspondiente al botón de pánico (QA-VIS-061). Se amplía el script auxiliar para renderizar también los índices HTML 55–57 antes de consolidar el cierre visual.
- Las capturas M2 siguen sin overflow horizontal, con 21 imágenes cargadas y 0 errores de render/JavaScript. M2 permanece abierto hasta completar las fuentes de botón de pánico y registrar la evidencia.















## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-WORD-082 (2026-12-07)
- La comparación visual renderizada PDF/HTML y M2 web ya está completa con 15 páginas fuente y tres viewports. Para respetar la secuencia mínima de la norma, se añade un render complementario del DOCX Parte I, párrafos 199–395, que el plan identifica como fuente textual de M2 2.2.
- Se utilizará LibreOffice headless para convertir el DOCX original a PDF y PyMuPDF para seleccionar las páginas que contienen esos párrafos; el mapa de párrafos y las capturas se publicarán como artefacto separado. No se altera el DOCX fuente ni el manual web.
- Próximo: inspeccionar las páginas Word renderizadas, contrastarlas con la fuente HTML y M2 web, y después consolidar el cierre de M2. Mantener la fase observacional.















## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-RENDER-WORD-CODE-REVIEW-083 (2026-12-07)
- Revisión del nuevo job de render DOCX detectó un escape doble en la expresión regular de normalización antes de aceptar el resultado; se corrige el patrón para reconocer espacios, tabulaciones y saltos de línea en el texto extraído.
- La ejecución que contiene el patrón previo no se utilizará como evidencia si no localiza los párrafos objetivo; se repetirá con el flujo corregido. El código del manual y los documentos fuente no se modifican.














## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M2-CIERRE-084 (2026-12-07)
- M2 queda CERRADO en la fase de auditoría visual tras completar QA-VIS-070. Se renderizaron fuente HTML/PDF (15 páginas: índices 9–13, 55–57 y 84–90), Word Parte I (páginas 10–15) y manual web M2 a 390, 768 y 1366 px.
- Resultados web: cuatro acordeones expandidos, 21 imágenes cargadas, cero imágenes rotas/sin alt, cero overflow horizontal y cero errores JS/consola.
- Hallazgo nuevo: el control sticky «Contenido» se solapa con el encabezado 2.3.6 en móvil/tablet. Las demás diferencias permanecen en QA-VIS-057/059/061/063/065/066/068/070. No se corrigió código productivo.
- Evidencia web: run 47936007594, artefacto 16112901093, SHA-256 b6ea22f2a0f6e6485bb699a22c8eb6e645f7756ed009159613704b49e46ccfed. Evidencia Word: artefacto 16111492718, SHA-256 7d69d53b6188fc4ce9fb08e245c7d6a4945586aec7daef0e778e5f03510f6a84.
- Los auxiliares scripts/qa/visual-m2.cjs y .github/workflows/qa-visual-m2.yml se retiran después de completar la evidencia. main permanece intacta.













## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M3-INICIO-085 (2026-12-07)
- Siguiente etapa iniciada automáticamente: M3, continuación del mismo ciclo de auditoría visual comparativa.
- Tarea activa: Tareas_activas_41.md. Fuentes previstas: PDF pp.20–35 y DOCX Parte II; web modulos/modulo3.html; utilizar documentos/fuentes/manual/manual.html para localizar y renderizar páginas exactas.
- Antecedentes a revalidar: QA-VIS-010–013 y QA-VIS-042. No asumir que sus conclusiones siguen vigentes sin cotejo actual.
- Próximo paso: inspección de M3 HTML/CSS/recursos y localización de páginas fuente PDF/Word antes de generar evidencia. No modificar código ni contenido productivo.













## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M3-RENDER-INICIO-086 (2026-12-07)
- M3 inicia la inspección visual renderizada. Fuente HTML/PDF a renderizar: páginas 20–35; fuente Word: Manual Borrador_parte II.docx, párrafos 155–259; web: modulos/modulo3.html.
- Se preparó un flujo auxiliar que captura M3 en 360, 390, 768 y 1366 px, expande el acordeón principal, registra las 38 referencias de imagen, errores, overflow y posible solapamiento sticky con el encabezado 3.1.6.1.
- Próximo: ejecutar los dos jobs, inspeccionar visualmente los artefactos y registrar los hallazgos actuales. No modificar el manual web ni los documentos fuente.












## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M3-RENDER-SELECTOR-087 (2026-12-07)
- La revisión estática del M3 HTML confirmó que el encabezado 3.1.6.1 es h3, no h2. Se corrige el selector del render focalizado antes de aceptar evidencia; el primer run iniciado con h2 no se considerará válido si falla en esa comprobación.
- El cambio es exclusivamente en el script auxiliar de QA. No modifica el manual web ni los recursos productivos.











## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M3-RENDER-RESULTADO-088 (2026-12-07)
- Workflow run 47937089125 completado con éxito en ambos jobs. Se renderizaron PDF/HTML pp.20–35 (16 páginas, 918×1188 px), Word Parte II párrafos 155–259 (páginas 6–15, 1102×1426 px) y M3 web a 360, 390, 768 y 1366 px.
- Web M3: un acordeón expandido, 38 imágenes cargadas, 0 rotas, 0 alt ausentes, 3 alt vacíos decorativos, 0 overflow horizontal y 0 errores JS/consola.
- Hallazgos: sticky «Contenido» cubre encabezado 3.1.6.1 en 360/390/768; tarjetas de procedimiento estrechas en móvil; el orden del procedimiento y del bloque baterías/voltaje difiere de fuente. Los grupos de imágenes horizontales muestran indicación de deslizamiento.
- QA-VIS-013 se revalida y cierra: m1_inspeccion_de_vehiculo_8.png contiene las dos fotografías reales de baterías; QA-VIS-042 permanece por orden de fotos/diagramas. QA-VIS-011/012 y asignación de herramientas/relé siguen pendientes.
- Evidencia web: artefacto 16111408977, SHA-256 bcd047a033bfba4dae30569e7733071d1d2855d9ef2528695ab0b99923b9f5c5. Evidencia Word: artefacto 16112502131, SHA-256 159541c9bc6ddbe3c2aa2724d7784dbbcfbd70e8dce6f6440e4162277642dda6.
- M3 permanece EN CURSO. No se modificó el manual web ni los documentos fuente.










## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M3-CIERRE-089 (2026-12-07)
- M3 queda CERRADO en auditoría visual mediante QA-VIS-072. Evidencia: PDF/HTML pp.20–35, Word Parte II párrs.155–259, web 360/390/768/1366 px.
- QA-VIS-013 se cierra: m1_inspeccion_de_vehiculo_8.png contiene las dos fotos reales de baterías. QA-VIS-042 permanece por el orden de fotos/diagramas.
- Verificación cruzada: herramientas de ratchet/llaves/palanca y cable coaxial/fibra óptica aparecen en M5; relé general 12/24 V no localizado en M3/M4/M5.
- Diferencias Smart Key, voltaje y secuencia quedan registradas, sin corrección durante auditoría. main permanece intacta.









## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M4-INICIO-090 (2026-12-07)
- Siguiente etapa iniciada: M4, arnés y conexiones. Tarea activa: Tareas_activas_42.md.
- Fuentes previstas para render: HTML/PDF índices 10–12, 35–50 y 84–90; Word Parte III párrs.194–236 y Parte IV párrs.21–138.
- Web: modulos/modulo4.html. Viewports 360, 390, 768 y 1366 px; revalidar QA-VIS-014–016 y revisar imágenes, periféricos, responsive y pruebas.
- No modificar código ni recursos productivos durante la fase observacional.









## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M4-CIERRE-091 (2026-12-07)
- M4 queda CERRADO mediante QA-VIS-073. Evidencia: HTML/PDF índices 10–12, 35–50 y 84–90 (26 páginas), Word Parte III párrs.194–236 y Parte IV párrs.21–138 (14 páginas), web 360/390/768/1366.
- Resultados: 5 acordeones, 24 imágenes cargadas, 0 rotas, 0 alt ausentes, 4 alt vacíos decorativos, 0 overflow y 0 errores JS/consola.
- Hallazgos: sticky cubre el encabezado de tendido en móvil/tablet; periféricos 4.5 sin imágenes/pinouts/ubicación; soldadura micrófono contradice fuente; Western Union se denomina norma sin referencia; relé general 12/24 V no localizado.
- Evidencia web: artefacto 16112996856, SHA-256 ac0c7ac883d41cb19ad25010f69c97d49ad98f0c96d476d544f50e2ef0054cab. Word: 16113161667, SHA-256 9464d7a3688fd0e7ff8704b1bbe52e2558fa81c157d9dca63588db0e4ee08e33.
- M4 queda cerrado en fase observacional; no se modificó código productivo.








## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M5-INICIO-092 (2026-12-07)
- Siguiente etapa iniciada: M5, seguridad y herramientas. Tarea activa: Tareas_activas_43.md.
- Fuentes: HTML/PDF pp.14–20, Word Parte II párrs.1–151; web modulos/modulo5.html.
- Revalidar QA-VIS-016/017/018 y revisar duplicación de cable coaxial/fibra óptica con M4 y desmontaje con M6.
- No modificar código ni recursos productivos durante la fase observacional.








## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M5-CIERRE-093 (2026-12-07)
- M5 queda CERRADO mediante QA-VIS-074. Evidencia: PDF/HTML pp.14–20, Word Parte II párrs.1–151 y web 360/390/768/1366.
- Resultados: 4 acordeones, 33 imágenes cargadas, 0 rotas, 0 alt ausentes, 5 alt vacíos decorativos, 0 overflow y 0 errores JS/consola.
- QA-VIS-016: medidas Torx/hex/sockets y ejemplo Ford Escape 2008–2012 sin respaldo fuente. QA-VIS-017: brillo del probador coincide con fuente p.15 y contradice M3. QA-VIS-018 se cierra como no duplicación sustantiva.
- Evidencia web: artefacto 16113247664, SHA-256 86f6828fcb92343dae1758138e9c8124dcb4ebabbe7c3cf85c29627f2166c0e0. Word: 16113971132, SHA-256 8a03b5a2237c58bbc5c9f639a5833fb97e0049b47d329e3298483b0814a5db91.
- M5 queda cerrado en fase observacional; no se modificó código productivo.







## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M6-INICIO-094 (2026-12-07)
- Siguiente etapa iniciada: M6, desmontaje/desinstalación, restauración, pruebas, documentación y reactivación. Tarea activa: Tareas_activas_44.md.
- Fuentes: HTML/PDF pp.100–108; Word Parte VII párrs.555–721; web modulos/modulo6.html.
- Revalidar QA-VIS-019/020/021, especialmente localización por botón de pánico, figura, umbral de un mes, uso de unidad REC y contenido adicional.
- No modificar código ni recursos productivos durante la fase observacional.







## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M6-CIERRE-095 (2026-12-07)
- M6 CERRADO por QA-VIS-075. Evidencia: PDF/HTML pp.100–108, Word Parte VII párrs.555–721 (páginas principales 22–28), web 360/390/768/1366.
- 7 acordeones, 2 imágenes, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow, 0 errores.
- QA-VIS-019: falta método/figura de localización por botón de pánico. QA-VIS-020: falta umbral de un mes o más y unidad REC. QA-VIS-021 se cierra por respaldo en PDF pp.25–28.
- Web artefacto 16113868693 SHA-256 1c91b97d7d0319498ac0da9054a42889acf63bcb50bdb38fbfb5983fa0b2445d. Word artefacto 16113781932 SHA-256 14f6f197fa53e3f4aded0d5f2c5d4f306de8472a64c9a9084d057a2f0fd86795.






## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M7-INICIO-096 (2026-12-07)
- M7 iniciado; tarea activa Tareas_activas_45.md. Web modulos/modulo7.html.
- Fuentes provisionales: HTML/PDF índices 35, 40–50, 60, 63–72, 80–83, 94–98 y 115; Word Part III/IV/V/VI.
- Auditar relés, señales, corte de ignición, bomba, BCM, apertura de seguros, motocicletas, imágenes y videos.
- No modificar código productivo durante la fase observacional.






## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M7-CIERRE-097 (2026-12-07)
- M7 CERRADO por QA-VIS-076. Evidencia: 33 páginas PDF/HTML, 39 páginas Word (Partes III/IV/V/VI), web 360/390/768/1366.
- Web: 5 acordeones, 53 imágenes, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow, 0 errores; 6 iframes, 4 IDs únicos. Los reproductores aparecen negros en capturas automatizadas, con enlaces alternativos de YouTube.
- Sticky se solapa en móvil/tablet y las galerías muestran espacios verticales excesivos. La trazabilidad de relés, L200, Escape, Territory, bomba, BCM, motocicletas y señales se confirma.
- QA-VIS-072 se cierra: M7 incluye m7_rele_carcasa_sellada.png y m7_reles_prolink_12v_24v.png, relé general 12/24 V.
- Web artefacto 16113249254 SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb. Word artefacto 16114323798 SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.





## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M8-INICIO-098 (2026-12-07)
- M8 iniciado; tarea activa Tareas_activas_46.md. Web modulos/modulo8.html.
- Alcance: diagnóstico inicial, fallas comunes, GPS sin ubicación, reportes retrasados, reclamos, batería, relé, bloqueo, botón de pánico y derivación técnica.
- Fuente Word específica no identificada; renderizar HTML/PDF índices109–115 como contexto y reutilizar evidencias M6/M7 para referencias cruzadas. No atribuir fuente inexistente.
- No modificar código productivo durante la fase observacional.





## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M8-CIERRE-099 (2026-12-07)
- M8 CERRADO por QA-VIS-077. Evidencia: PDF/HTML índices109–115 (7 páginas), web 360/390/768/1366.
- Web: 4 acordeones, 3 tablas, 3 iconos de advertencia, 0 rotas, 0 alt ausentes, 0 overflow y 0 errores JS/consola. Tabla principal con scroll horizontal y aviso visible en móvil.
- Sticky se solapa con 8.1.1 en 360/390/768. M8 corresponde al capítulo X «Revisión por falla»; no se identificó DOCX específico.
- Web artefacto 16115617635 SHA-256 514988e50e75fccfbf49d2ce07013c39cb550139dc26de1c45297c89593d5b5a.




## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M9-INICIO-100 (2026-12-07)
- M9 iniciado; tarea activa Tareas_activas_47.md. Web modulos/modulo9.html.
- Fuentes: Word Parte VI párrs.23–75 (casos especiales/modelos restringidos); Word Parte VII párrs.555–721 y PDF M6 pp.100–108 (desinstalación/reactivación).
- Revisar 9.2 «parabrisas térmicos» (aparenta título sin desarrollo) y duplicación M6/M9 §§6.6–6.7 / 9.4–9.5.
- Capturar 360/390/768/1366 px. No modificar código productivo durante fase observacional.




## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M9-CIERRE-M10-INICIO-101 (2026-12-07)
- M9 cerrado mediante QA-VIS-078; workflow 47943983075 completado. Evidencia Word Parte VI párrs.23–75 (págs.1–4), Parte VII párrs.555–721 (págs.14 y 22–28), PDF/HTML índices100–108 contextual y web M9 a 360/390/768/1366.
- M9: cinco acordeones, tres iconos decorativos cargados, cero imágenes rotas, cero overflow y cero errores JS/consola. Sticky se superpone a «Evaluación previa» en 360/390/768.
- Hallazgos: 9.2 contiene solo el enunciado de interferencia por parabrisas térmico, sin desarrollo; 9.3 coincide con la lista de modelos fuente; 9.4/9.5 amplían M6 sin duplicación completa; falta en web el paso explícito de seguir el cable del botón de pánico hasta el arnés GPS descrito en Word Parte VII pp.22–23.
- M9 cerrado en fase observacional; no se modificó contenido productivo. M10 abierto para fabricantes, glosario y control documental.



## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M10-CIERRE-M11-INICIO-102 (2026-12-07)
- M10 cerrado mediante QA-VIS-079; workflow 47945151004 completado. Evidencia PDF/HTML contextual índices66–73 y94–98 (13 páginas) y web a 360/390/768/1366.
- M10: cinco acordeones, cero imágenes, cero overflow y cero errores JS/consola. Sticky se solapa en móvil/tablet; glosario 10.4 es extenso y genera paneles de 4466/4044 px en 360/390.
- No se identificó fuente directa para 10.1–10.5; índices PDF renderizados pertenecen a contenido M7. M10 cerrado con limitación documental explícita.
- M11 abierto con fuentes GPS Tracker ST.docx y GPS Tracker ST.pdf; comparar unidad de respaldo ST-907, pines, cableado, independencia, imágenes y pruebas.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M11-CIERRE-M12-INICIO-103 (2026-12-07)
- M11 cerrado mediante QA-VIS-080; workflow 47945668846 completado. Artefacto 16116104021 (SHA-256 91026bdfda8f54b2bcf1bed03733af82ff76abb54b24368303391958a79edf63).
- PDF ST-907: 2 páginas; Word: 3 páginas renderizadas, página 2 en blanco. Web M11: 3 acordeones, 3 imágenes, 4 viewports, cero imágenes rotas, overflow o errores JS/consola.
- Coinciden alcance CrediQ, separación del GPS principal, pinout (86 rojo +12 V; 85 negro GND; 30 verde y 87a azul no utilizados), prefijo R2 y pruebas de monitoreo solo ubicación.
- Hallazgos: diagrama web no muestra etiqueta pin 87a azul que sí aparece en PDF; «\\n» literal en HTML antes de la primera figura; sticky se solapa en 360/390/768; texto justificado se fragmenta en móvil.
- No se modificó contenido productivo. M12 abierto para auditoría de Dashcam JC371 con PDF/Word fuente.

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-M12-CIERRE-104 (2026-12-07)
- M12 queda CERRADO mediante QA-VIS-088 tras comparar PDF (15 páginas), Word (16 páginas convertidas) y web en 360/390/768/1366 px.
- Se expandieron 19 acordeones; 29 referencias de imagen, 28 WebP únicos; 0 imágenes rotas, 0 alt ausentes/vacíos, 0 overflow, 0 errores JS/consola y 0 solicitudes fallidas.
- Hallazgos QA-VIS-081–087 registrados: tabla de operación ubicada bajo accesorios; todos los estados LED representados en rojo; numeración duplicada en pasos 1–3; pares de imágenes fuente apilados; figura celular duplicada/pixelada y texto alt repetido; encabezado 4.7 fuera de secuencia; sticky superpuesto en 360/390/768 px.
- Primer artefacto: run 47946450268, artifact 16116716375, SHA-256 8cf1462c565f5428f786b152caf6ab5869191cb1670870ce635a00a93c400f46. Sus capturas corresponden a M12 aunque sus nombres tienen prefijo m11; se corrigió el auxiliar para próximos renders.
- No se modificó el manual productivo ni los documentos fuente. Los hallazgos quedan reservados para una fase correctiva con autorización expresa; la aceptación Beta física sigue pendiente.
- HEAD verificado antes del commit: 62bf8c6986eec29d079fdc18a9d7493d88726894; main: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).

## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-002-MAESTRO-105 (2026-12-07)
- Se actualizó `Tareas_activas.md` para apuntar a `Tareas_activas_50.md`, que es el registro vigente tras el cierre M12. El maestro anterior apuntaba incorrectamente a Tareas_activas_39.md y conservaba M2 como tarea actual.
- Auditoría visual M1–M12 cerrada observacionalmente; QA-VIS-081–088 quedan en la auditoría única. Incidencias correctivas y aceptación Beta física siguen abiertas.
- Próxima actividad sin alterar producción: consolidar y priorizar el backlog correctivo. La implementación requiere autorización expresa del responsable.
- Commit anterior de cierre M12: cea02980951467808e233d77b80f34329c767a60. Rama main verificada en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9; no modificada.

## MAN-CP-MAN-QA-CORRECTIVO-001-INICIO-106 (2026-12-07)
- Cierre M12 revalidado: run 47948110709 SUCCESS; 4 capturas M12, 0 fallos; artifact 16116703377, SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1.
- El script auxiliar cambió solo dos literales m11→m12; respaldo temporal exacto y diff revisado, node --check PASS. Sin cambios productivos.
- QA-VIS-089 registra colisiones históricas de IDs 016, 023, 024 y 031; se definieron alias de desambiguación sin renumerar ni borrar historial.
- Siguiente tarea MAN-QA-CORRECTIVO-001: consolidar y priorizar backlog M1–M12, identificar dependencias y validaciones técnicas requeridas. Fase de análisis/planificación solamente; no implementar sin autorización expresa.
- main permanece en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9; no se modificó.

