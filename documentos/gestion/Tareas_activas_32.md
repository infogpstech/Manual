# Tareas activas — continuación 32

Repositorio: infogpstech/Manual  
Rama de trabajo: redesign/manual-ux-2026-11-30  
Rama base protegida: main (NO MODIFICAR).  
Fecha: 2026-12-04.

## MAN-UX-M6-VISUAL-003B — inspección individual Parte III para M6
- **Estado:** inspección visual y trazabilidad completadas; no se aprueba ninguna inserción.
- **Auditoría:** `Auditoria_MAN-UX-M6-VISUAL-003B.md`.
- **Plan:** `Plan_MAN-UX-M6-VISUAL-003B.md`.
- Artefactos: 15802034200 (medios) y 15801679217 (trazabilidad).
- M6: línea 41 ya tiene imagen de herramientas plásticas; image27/image31 es redundante.
- image29/image33.jpeg y image30 son candidatos de clips/paneles, pero no tienen modelo/procedencia/licencia confirmados. Se retienen.
- image32/image36, image35–42 se excluyen por corresponder a cableado/instalación y no al proceso de desinstalación. image33.png tiene alt de extracción de posible IA; image34/image38 son advertencias redundantes.
- Duplicados exactos: image25/28, image27/31, image29/33.jpeg e image32/36.jpeg.
- **Decisión:** M6 no requiere más imágenes de Parte III con la evidencia disponible. No se modificó HTML ni assets.
- Investigación externa de licencias/OEM no confirmada en esta sesión; no inventar autorizaciones.
- **Siguiente:** continuar MAN-UX-INTRO-IMG-001, buscar la siguiente brecha documentada en módulos/fuentes sin repetir tareas completadas.


## MAN-UX-IMG-MATRIX-004B-CORRECTION — infografía Parte II image16
- **Estado:** resuelta por integración previa, confirmada en HEAD de esta sesión.
- M3 línea 172 referencia `assets/images/m3_aseguramiento_area_trabajo.webp`; integración commit `b92122d4f21f9e8a18b24aae8fb183c7765a3a4e` (004C).
- QA global run 47332026121 SUCCESS; responsive, navegación/teclado y axe-core jobs SUCCESS.
- Se corrige el estado obsoleto de auditoría 004B. No se modifica HTML/assets ni se duplica el medio.


## MAN-UX-NAV-092B — QA runtime de sub-TOC M3
- **Estado:** auditoría y plan completados; prueba pendiente.
- El script actual `scripts/qa/navigation-manual.cjs` no comprueba los enlaces internos de M3. El HTML tiene 12 headings con ID/data-toc-label, no diez como se registró antes.
- Se añadirá QA Chromium de conteo, unicidad, etiquetas, destinos, hash y apertura del panel en móvil/tablet. No se modifica producción.
- Respaldo exacto script: blob `8ff8c3f3eafd662d2162b3fcf21dd7aea974f242`.
- Auditoría: `Auditoria_MAN-UX-NAV-092B.md`; plan: `Plan_MAN-UX-NAV-092B.md`.


### MAN-UX-NAV-092B — resultado parcial de QA (2026-12-04)
- Commit de test: `ceea1df5bc01ba70e0c716aad81701f73d2db155`.
- Chromium navegación/teclado PASS 156/156 (run 47338830681).
- 12/12 enlaces de sub-TOC M3 generados y cotejados con headings fuente; IDs únicos y etiquetas/orden correctos. Primer enlace probado en móvil y último en tablet: hash, heading visible y panel abierto PASS.
- axe-core job SUCCESS. Responsive del mismo run todavía en ejecución; tarea permanece abierta hasta revisar su resultado.


### MAN-UX-NAV-092B — cierre QA runtime
- **Estado:** COMPLETADA para subnavegación M3.
- Run `47338830681` SUCCESS: navegación 156/156, responsive 83/83, axe 0 violaciones.
- 12/12 sublinks M3 con IDs únicos, orden/labels fuente; primer enlace móvil y último tablet abren panel y muestran heading con hash.
- Pages para commit de test `ceea1df5`: run `47338830193` SUCCESS.
- Accesibilidad global no se cierra: quedan nodos incomplete en otros módulos y prueba de lector de pantalla en Beta.


## MAN-UX-PARTVII-IMG-008 — cotejo visual de periféricos y diagnóstico
- **Estado:** auditoría visual individual completada; sin inserciones autorizadas.
- Artefactos de fuente: workflow `47254852055`; ZIP medios `15802034200`, trazabilidad `15801679217`.
- Se inspeccionaron las 23 imágenes únicas de Parte VII y sus contextos DOCX. M2 §2.3.3–2.3.6 ya contiene el detalle de periféricos; M4 §4.5 resume los cinco servicios; M8 mantiene triage sin procedimientos genéricos de fusibles.
- Se retienen diagramas de pines, etiqueta con identificador visible, material con aviso de posible generación IA, imágenes de fusibles y fotografías de productos por falta de OEM/procedencia/derechos o por incompatibilidad con el alcance seguro.
- **Resultado:** 23/23 inspeccionadas; 0 publicadas; sin cambios HTML/assets.
- Auditoría: `Auditoria_MAN-UX-PARTVII-IMG-008.md`; plan: `Plan_MAN-UX-PARTVII-IMG-008.md`.
- Próximo: continuar cotejo global con las fuentes y módulos restantes; no declarar completada la cobertura de las siete partes.


## MAN-UX-PARTV-QR-011 — validar embeds de videos en M7
- **Estado:** auditoría/plan completados; prueba automatizada pendiente.
- M7 contiene cuatro embeds `youtube-nocookie.com` en líneas 230, 419, 425 y 441: Sleep Mode, bomba tradicional, bomba tipo ignición y motocicletas.
- La suite visual actual no valida respuestas HTTP ni carga de frames externos; axe reporta iframe externo como `frame-tested` incomplete. No equivale a fallo del contenido.
- Se añadirá prueba Playwright para cantidad, IDs, host, títulos, HTTP y carga de frame. HTTP 200/frame cargado no se presentará como reproducción real.
- Respaldo exacto del script: blob `fe4bfd7cab6bc59c742cbb497139302d498be0c6`; SHA original `fe4bfd7cab6bc59c742cbb497139302d498be0c6`.
- Auditoría: `Auditoria_MAN-UX-PARTV-QR-011.md`; plan: `Plan_MAN-UX-PARTV-QR-011.md`.


### Cierre MAN-UX-PARTV-QR-011 — QA automatizado de embeds M7
- **Estado:** COMPLETADA en verificación automatizada; reproducción audiovisual manual pendiente.
- Run `47347303505` SUCCESS: 84 ejecuciones, 0 incidencias. Los cuatro embeds: HTTP 200, frame cargado, elemento video presente, playerReady true; IDs/títulos/host correctos.
- No se afirma reproducción real (`playbackVerified=false`). Pages `47347302631` SUCCESS; navegación y axe SUCCESS.
- Primera ejecución `47347186145` falló por sincronización del harness; corregido el orden de listeners antes de abrir acordeones.
- Siguiente: continuar MAN-UX-PARTV-IMG-006 con figuras de relés/fusileras/BCM/CDI retenidas por OEM y seguridad.


## MAN-UX-RECEPTION-008 — cierre de QA automatizado
- **Estado:** COMPLETADA para implementación y pruebas automatizadas.
- Run `47327144457` SUCCESS: responsive 71/71; navegación/teclado 129/129; axe 26 escaneos, 0 violaciones/0 críticos/serios.
- M3 390/1366: 0 incomplete; Pages `47327142626` SUCCESS.
- Beta física y lector de pantalla siguen pendientes; el informe global de accesibilidad conserva REVIEW por incomplete en M2/M7/M8/M10/M12.


## MAN-UX-EDT-140 — cierre QA de higiene y limpieza M6
- **Estado:** COMPLETADA para implementación y validación automatizada.
- Run `47332026121` SUCCESS: responsive 83/83, cero incidencias; M6 390/768/1366 sin overflow, imágenes rotas, alt ausentes o errores JS.
- axe-core M6 390/1366: cero violaciones y cero incomplete; navegación/teclado SUCCESS; Pages `47332023819` SUCCESS.
- Beta física/lector de pantalla continúan pendientes; accesibilidad global conserva REVIEW por incomplete en otros módulos.


## MAN-UX-IGN-SAFE-012 — retirar prueba invasiva de identificación de ignición
- **Estado:** auditoría y plan completados; corrección puntual pendiente.
- M7 §7.2.3, líneas 348–353, recomienda cortar un conductor sospechoso para identificar la ignición. El DOCX Parte IV §6.2, párrafos 217–219, contiene una instrucción de corte aún más invasiva; el HTML la reformula, pero no elimina el riesgo.
- La recomendación contradice el criterio de M7 §7.5 que exige diagrama y validación específica y no admite procedimientos universales.
- Se sustituirá solo ese párrafo por una verificación documental/no invasiva autorizada para modelo y configuración exactos, con detención y escalamiento si no se confirma. Sin colores, pines ni pasos de cableado.
- Respaldo exacto de M7: blob `4a3abcb81295cce9766b35cacae744a30a800c8d`; SHA original `4a3abcb81295cce9766b35cacae744a30a800c8d`.
- Auditoría: `Auditoria_MAN-UX-IGN-SAFE-012.md`; plan: `Plan_MAN-UX-IGN-SAFE-012.md`.


### Cierre MAN-UX-IGN-SAFE-012 — prueba de corte de ignición
- **Estado:** COMPLETADA.
- Se retiró de M7 §7.2.3 la prueba invasiva de cortar un conductor como método de identificación; se exige documentación OEM exacta, métodos no invasivos autorizados y escalamiento.
- QA `47349228619` SUCCESS: responsive 84/84, navegación SUCCESS, axe 0 violaciones/0 críticos-serios; M7 tiene 1 incomplete por iframe externo. Pages `47349227199` SUCCESS.
- MAN-UX-CUT-METHODS-005 permanece parcialmente abierta por procedimientos detallados no validados.


## MAN-UX-IMG-073 — cierre QA automatizado de alt
- **Estado:** COMPLETADA para verificación de navegador; lector de pantalla manual pendiente.
- Run `47332026121` SUCCESS: responsive 83/83, 0 incidencias; M3/M4/M7 a 390/768/1366 sin imágenes rotas ni alt ausentes.
- axe-core M3/M4 sin incomplete; M7 1 incomplete por iframe externo, 0 violaciones. Navegación y Pages `47332023819` SUCCESS.


### MAN-SRC-074 — resultado de cotejo visual y editorial (2026-12-04)
- **Estado:** correspondencia editorial completada; confirmación OEM Smart Key pendiente.
- Se renderizaron/inspeccionaron las diapositivas 5–8 y se cotejaron diapositivas 5–13 con el HTML.
- Corrección de destino: el flujo de recepción está en M3 (modulos/modulo3.html), no en M2 (Sistemas GPS). No duplicar contenido en M2.
- M3 ya contiene los cinco criterios de área (líneas 161–170), ocho componentes de inspección interior (193–206), pertenencias y evidencia fotográfica (207–214), freno de parking/P/neutral y secuencia de encendido (232–267), testigos, funciones, inspección exterior y comunicación al cliente.
- No se modifica HTML: no hay omisión editorial que justifique duplicar contenido.
- Smart Key: el PPTX diap. 8 indica una pulsación con freno/embrague para arrancar; el PDF describe dos pulsaciones sin pedales para activar modo ignición y luego arranque. M3 distingue los dos estados; confirmar procedimiento por OEM/modelo antes de generalizar.
- Auditoría: Auditoria_MAN-SRC-074.md; plan: Plan_MAN-SRC-074.md.



### MAN-UX-PARTV-IMG-006E — cierre de cotejo visual y estado de publicación (2026-12-04)
- **Estado:** inventario y cotejo contextual de los 31 medios completados; integración selectiva ya realizada para image13 (iconos individuales) e image14 (testigo). La subfase de auditoría queda cerrada; la publicación de las figuras retenidas continúa bloqueada por requisitos OEM/derechos/pertinencia.
- QA de QR: run `47347303505` SUCCESS (84 ejecuciones, 0 incidencias); los cuatro embeds con IDs únicos, títulos/host correctos, HTTP 200, frame cargado y reproductor listo. No se certifica reproducción audiovisual (`playbackVerified=false`). Pages `47347302631` SUCCESS.
- M7 revisado en HEAD `f6cb59368b3bf4b1bfd8de382350e7e994df2642`: las figuras existentes de relé/cableado no se sustituyen por figuras de Parte V. image24 reutiliza el warning existente; no se crea duplicado.
- Las imágenes de fusileras, relés, BCM, CDI, señales de ignición y ejemplos de vehículos quedan excluidas de publicación general hasta validar marca/modelo/año/configuración, diagrama OEM y aprobación técnica. Los medios sin procedencia/licencia confirmadas también permanecen retenidos.
- Auditoría de 31 medios y decisiones actualizada en `Matriz_imagenes_Parte_V.md` y `Auditoría.md`. No se modifica HTML/CSS/JS/assets.
- **Pendiente externo:** comprobación manual de reproducción audiovisual y entrega/validación OEM de cada caso técnico si se pretende publicarlo. No bloquear la siguiente tarea editorial por estos recursos retenidos.



## MAN-UX-GLOBAL-IMG-009 — cotejo visual de M9–M12 con fuentes ST y Dashcam
- **Fase:** extensión de matriz global de medios.
- **Estado:** auditoría estática inicial completada; cotejo individual DOCX/PDF y assets pendiente.
- M9: un icono warning decorativo; M10: sin imágenes; M11: dos referencias (arnés ST-907 y orden de trabajo); M12: 26 referencias de imágenes JC371, con al menos una referencia repetida al mismo asset.
- Fuentes: `GPS Tracker ST.docx/.pdf` y `Dashcam_JC371_Manual_v2.docx/.pdf`.
- Se requiere recuperar mapa de relaciones, inspeccionar cada archivo único, comparar SHA/dimensiones, contexto y leyendas; revisar alt genéricos/largos, procedencia/derechos y datos personales.
- No reordenar ni reemplazar por similitud. No se modifica producción.
- Auditoría: `Auditoria_MAN-UX-GLOBAL-IMG-009.md`; plan: `Plan_MAN-UX-GLOBAL-IMG-009.md`.



## MAN-UX-DASHCAM-AI-010 — verificar imágenes M12 con advertencia de contenido generado por IA
- **Fase:** auditoría de integridad visual y seguridad de Dashcam JC371.
- **Estado:** hallazgos iniciales identificados; cotejo ampliado con PDF y manual oficial pendiente.
- En el DOCX, los alt de image9 (OBD2), image13 (masa), image14/image15 (fusibles ACC/B+), image23 (diagrama de cámara adicional) e image27/image29/image30 (comunicación celular) incluyen la advertencia «El contenido generado por IA puede ser incorrecto».
- En M12 se encuentran publicados: image9 línea 49; image13 línea 55; image14 línea 58; image15 línea 59; image23 línea 77; image27/image29 repetidos en líneas 88–89; image30 línea 90.
- Duplicados exactos: image26/image28 SHA `4833a141...`; image27/image29 SHA `3e069ce2...`. Confirmar si la repetición es intencional antes de retirar referencias.
- No se eliminan ni sustituyen imágenes en esta fase. Verificar cada medio contra PDF y manual oficial JC371; no usar imágenes con advertencia como autoridad técnica para OBD2, masa, fusibles o cableado.
- Auditoría: `Auditoria_MAN-UX-DASHCAM-AI-010.md`; plan: `Plan_MAN-UX-DASHCAM-AI-010.md`.



## MAN-UX-DASHCAM-ALT-011 — corregir duplicación y alt en verificación de M12
- **Fase:** corrección editorial/visual puntual.
- **Estado:** auditoría, plan y respaldo completados; implementación pendiente.
- Hallazgo: M12 tiene dos figuras consecutivas con el mismo asset `dashcam_3e069ce2677dd5c8.webp`; image27/image29 son duplicados exactos por SHA. El párrafo contiene cadena OCR «XC4000-07405Live VideoG4 Jing Gang Ao Gao Su» que no aparece en el párrafo DOCX. El alt de image30 repite texto OCR, aunque el medio muestra la unidad JC371 y LEDs Red/Green/Blue.
- Alcance: eliminar una referencia duplicada; corregir alt de carretera y diagrama LED; retirar solo la cadena OCR ajena al texto fuente. Sin cambios de imágenes ni instrucciones técnicas.
- Respaldo exacto M12: blob `ee311e8ac661061c3700653f7f47529b6123284d`; blob original `ee311e8ac661061c3700653f7f47529b6123284d`.
- Auditoría/plan: `Auditoria_MAN-UX-DASHCAM-ALT-011.md`, `Plan_MAN-UX-DASHCAM-ALT-011.md`.



### MAN-UX-GLOBAL-IMG-009 — avance M11 (ST-907)
- El PDF fuente muestra cinco recursos; M11 publica dos: referencia de unidad/arnés y formulario de orden de trabajo.
- La imagen de arnés está asociada a una tabla de pines/colores específica ST-907; no generalizar a otros trackers.
- El formulario contiene datos de muestra legibles (orden, vehículo, motor/chasis y números de serie); aunque nombre/identidad/teléfonos están vacíos o genéricos, no se confirma que todos los identificadores sean ficticios. Pendiente confirmación o anonimización antes de redistribuir el original.
- No se modifica M11. Auditoría: `Auditoria_MAN-UX-GLOBAL-IMG-009.md`.



### Cierre MAN-UX-DASHCAM-ALT-011 — M12 (2026-12-04)
- **Estado:** COMPLETADA para la corrección puntual y QA automatizado.
- Se eliminó una referencia duplicada consecutiva a image27/image29 (SHA idéntico), se corrigieron alt de la carretera y del diagrama de LEDs, y se retiró la cadena OCR «XC4000-07405Live VideoG4 Jing Gang Ao Gao Su» que no está en el párrafo DOCX.
- Solo cambió `modulos/modulo12.html` (+4/-4); respaldo exacto blob `ee311e8ac661061c3700653f7f47529b6123284d`; diff revisado, IDs únicos y HTML balanceado.
- QA `47355223257` SUCCESS: responsive 84 ejecuciones/0 incidencias; M12 390/768/1366 sin overflow, imágenes rotas, alt ausentes o errores JS; navegación SUCCESS; axe 0 violaciones/0 críticos-serios. Un incomplete móvil de contraste en celdas parcialmente cubiertas, sin violación confirmada. Pages `47355222269` SUCCESS.
- Auditoría: `Auditoria_MAN-UX-DASHCAM-ALT-011.md`; plan: `Plan_MAN-UX-DASHCAM-ALT-011.md`.
- La auditoría más amplia de los medios Dashcam sigue abierta por validación OEM/procedencia, otras imágenes y alt genéricos.



## MAN-UX-DASHCAM-PII-012 — proteger datos de muestra en formulario M12
- **Fase:** privacidad y publicación de medios.
- **Estado:** bloqueada por confirmación de procedencia de datos o autorización de anonimización.
- M12 línea 115 publica `dashcam_82ecc4246868fd65.webp`, derivado de Parte Dashcam image31.png. La imagen muestra datos legibles de identidad/contacto, orden, vehículo, motor/chasis y números de serie/IMEI. No se reproducen los valores en el registro.
- Aunque parece un ejemplo, no se ha confirmado que todos los datos sean ficticios. Antes de mantener o redistribuir el original se requiere confirmación del responsable o autorización para anonimizarlo.
- No se edita el asset ni se elimina la referencia sin esa decisión. El texto de registro puede permanecer; la figura no debe considerarse aprobada por el solo hecho de estar en el DOCX.
- Además, M12 línea 117 usa un logotipo Tracklink con alt incorrecto (copiado del párrafo final); image33 es una variante no referenciada. Revisar versión oficial y corregir alt sin duplicar.
- Auditoría: `Auditoria_MAN-UX-GLOBAL-IMG-009.md`.
