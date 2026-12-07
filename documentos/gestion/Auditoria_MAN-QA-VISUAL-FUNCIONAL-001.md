# MAN-QA-VISUAL-FUNCIONAL-001 — auditoría integral de fidelidad visual y funcional

- **Inicio:** 2026-12-07.
- **Estado:** ABIERTA — primera pasada; comparación completa de las siete partes continúa.
- **Modo:** auditoría sin modificaciones de HTML, CSS, JavaScript ni recursos productivos.
- **Repositorio/rama:** `infogpstech/Manual` / `redesign/manual-ux-2026-11-30`.
- **HEAD examinado:** `cb9b5c72c7b49560c8ba0ab49879c32238bfa085`.
- **Base protegida:** `main`, no modificada.
- **Archivo único de hallazgos y correcciones:** este documento. No se abrirán auditorías separadas por módulo.

## 1. Referencia editorial

El manual web debe ser la versión web de `documentos/fuentes/Manual Borrador.pdf` y de los siete DOCX `Manual Borrador_parte I.docx` a `Manual Borrador_parte VII.docx`. Las siete partes son un único manual, no siete manuales diferentes.

Los documentos `GPS Tracker ST.docx/.pdf` y `Dashcam_JC371_Manual_v2.docx/.pdf` son material complementario de equipos y no deben confundirse con las siete partes del manual principal.

### Fuentes primarias versionadas
- `documentos/fuentes/Manual Borrador.pdf` — blob `2fb4f9e24421a53108803d5e1a4c140c560a8def`.
- `documentos/fuentes/Manual Borrador_parte I.docx` — blob `49f85292df0ae2eabe6e7ec538f9025ef462ce84`.
- `documentos/fuentes/Manual Borrador_parte II.docx` — blob `ca4b40a7f713224b93b77fc8923445afa6a94cf0`.
- `documentos/fuentes/Manual Borrador_parte III.docx` — blob `3d1e74284d2afffedefe45fd91a540a8b7f69047`.
- `documentos/fuentes/Manual Borrador_parte IV.docx` — blob `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- `documentos/fuentes/Manual Borrador_parte V.docx` — blob `74d3f58116a5b4f46ab42037edec2c91a651e80c`.
- `documentos/fuentes/Manual Borrador_parte VI.docx` — blob `804fab4a4f43d580b198a750d0370ade2522cfed`.
- `documentos/fuentes/Manual Borrador_parte VII.docx` — blob `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`.
- Los SHA son identificadores blob de Git, no hashes SHA-256.

## 2. Evidencia examinada

1. HTML de M1–M12; foco en `modulos/modulo3.html`, `modulos/modulo4.html` y `modulos/modulo7.html`.
2. `assets/css/style.css`, `assets/js/navigation.js` y `assets/js/main.js`.
3. PDF páginas impresas 41, 42, 67, 68, 72 y 73, renderizadas en GitHub Actions run `47840500125`, artifact `16068793649`.
4. Medios/contexto DOCX de Parte III: run `47840500125`, artifact `16069422173`.
5. Medios/contexto DOCX de Parte VI: run `47840500125`, artifact `16068333613` (25 medios únicos, 30 referencias contextuales).
6. Matrices `Matriz_imagenes_Partes_II_III_IV_VI.md` y `Matriz_imagenes_Parte_V.md`.
7. QA más reciente: run `47846422017`, commit `cb9b5c72c7b49560c8ba0ab49879c32238bfa085`.

**Límite:** no se ha completado inspección visual página por página de los siete DOCX ni una sesión manual completa del sitio desplegado en todos los tamaños. Los puntos que requieren esa comprobación se mantienen pendientes.

## 3. Criterios de clasificación obligatorios

- **Check Engine y EPC:** iconos de testigo del tablero; conservar su forma, escala de icono y relación con el texto. No tratarlos como fotografías o infografías.
- **Lock y Unlock:** dos iconos independientes de botones del control remoto. No publicar una lámina compuesta si Word muestra iconos individuales recortados.
- **Triángulo amarillo:** nota/importante.
- **Triángulo rojo:** advertencia; no intercambiar significados.
- **Infografías:** conservar la escala editorial actual, equivalente a la de los formularios/órdenes.
- **Fotografías y referencias técnicas:** conservar recorte visible, composición, orientación, proporción, secuencia, posición y pie.
- **Formularios:** identificar por separado Orden de Instalación y Orden de Trabajo; conservarlos completos.
- **Diagramas/tablas:** conservar flechas, llamadas, rótulos, leyendas y orden.
- **Videos:** sustituir QR por reproductor integrado en el mismo contexto, con alternativa externa.

## 4. Hallazgos

### F-001 — Jerarquía de M3 no coincide entre panel lateral y contenido
- **Prioridad:** ALTA. **Estado:** CONFIRMADO.
- **Evidencia:** M3 tiene un único acordeón «3.1. Recepción y preparación para la instalación» (`modulo3.html`, línea 28), pero 12 encabezados con `data-toc-label` entre las líneas 34–435.
- **Impacto:** el panel lateral presenta subtemas que el contenido principal no separa; un único acordeón contiene toda la sección.
- **Corrección requerida:** dividir M3 en bloques/secciones coherentes con los subtemas del índice, conservando contenido, orden y anclajes.

### F-002 — El panel lateral no representa los subtemas de la mayoría de módulos
- **Prioridad:** ALTA. **Estado:** CONFIRMADO.
- **Evidencia:** `navigation.js` genera entradas principales desde `.accordion`; la generación de sublistas está limitada a `number === 3` (líneas 405–418). El inventario HTML de M1–M12 no encontró encabezados `data-toc-label` equivalentes en los demás módulos.
- **Impacto:** temas y subtemas relevantes quedan fuera del panel lateral.
- **Corrección requerida:** definir jerarquía común para todos los módulos, con enlaces a secciones reales y sin saturar el índice.

### F-003 — El tema activo del panel lateral no sigue el desplazamiento manual
- **Prioridad:** MEDIA. **Estado:** CONFIRMADO.
- **Evidencia:** `updateActiveLink()` depende de `location.hash`; se llama al navegar por hash/popstate y al cargar el índice. No existe observador de scroll que actualice el tema cuando el lector baja manualmente. El CSS mantiene la barra sticky en escritorio y fija como cajón en móvil.
- **Impacto:** el elemento resaltado puede no corresponder al tema visible.
- **Corrección requerida:** sincronizar el enlace activo con la sección visible y mantener el índice desplazado hasta ese enlace sin mover la lectura.

### F-004 — Los módulos entran con acordeones cerrados si no se usa enlace profundo
- **Prioridad:** ALTA. **Estado:** CONFIRMADO.
- **Evidencia:** en `main.js`, cuando no hay fragmento, `activateFromHash()` deja `activeAccordion = null`; no abre el primer panel. El avance automático solo opera cuando ya hay un acordeón abierto.
- **Impacto:** al entrar desde el enlace general del módulo el usuario debe pulsar para comenzar a leer.
- **Corrección requerida:** apertura inicial/contextual coherente con el origen de navegación, manteniendo enlaces profundos y avance automático sin saltos.

### F-005 — Nota importante de PDF p.41 pierde su indicador gráfico en M4
- **Prioridad:** ALTA. **Estado:** CONFIRMADO.
- **Evidencia:** PDF p.41 muestra triángulo amarillo junto a «Importante» sobre distribución discreta de GPS y conexiones. En M4 el contenido equivalente aparece como párrafo ordinario (`modulo4.html`, alrededor de línea 105), sin bloque ni icono.
- **Impacto:** se pierde la jerarquía visual de una indicación importante.
- **Corrección requerida:** restituir el bloque de nota con triángulo amarillo; no usar el símbolo rojo de advertencia.

### F-006 — Escala de triángulos menor que la referencia
- **Prioridad:** MEDIA. **Estado:** discrepancia identificada; medida final pendiente.
- **Evidencia:** `style.css` fija `.warning-icon` en 34×34 px. En el render PDF p.41 el triángulo ocupa una proporción mayor del ancho de página.
- **Impacto:** el símbolo puede perder presencia y jerarquía.
- **Corrección requerida:** calcular escala desde la proporción PDF/Word y conservar la forma natural del recurso.

### F-007 — Check Engine usa regla genérica de imagen
- **Prioridad:** ALTA. **Estado:** riesgo de escala confirmado en CSS; render final pendiente.
- **Evidencia:** `m7_testigo_motor.webp` es el icono de testigo de motor según la matriz de Parte V. M7 lo inserta en un `.img-container` genérico (`modulo7.html`, línea 601); la regla global asigna altura editorial de 260 px.
- **Impacto:** un icono de tablero puede ocupar el espacio de una fotografía o figura.
- **Corrección requerida:** tratar Check Engine como icono y dimensionarlo según la fuente, no con la regla general de imágenes.

### F-008 — EPC y Lock/Unlock tienen reglas explícitas; paridad visual pendiente
- **Prioridad:** MEDIA. **Estado:** PARCIALMENTE CONFORME.
- **Evidencia:** EPC usa `EPC_CHECK.png` con límite 72×30 px. Lock/Unlock se insertan inline con `.remote-control-icon`, 24×24 px. La matriz identifica la extracción compuesta de candados como incorrecta para el contexto Word recortado y confirma dos iconos individuales.
- **Impacto:** la clasificación HTML es correcta, pero falta confirmar escala y posición frente a Word/PDF. La matriz de Parte V contiene notas históricas contradictorias que deben reconciliarse.
- **Corrección requerida:** conservar iconos individuales; no convertirlos en fotografías ni láminas compuestas.

### F-009 — Infografías y órdenes comparten límite editorial CSS
- **Prioridad:** MEDIA. **Estado:** BASE CSS CONFORME; validación visual pendiente.
- **Evidencia:** cuatro infografías M3 y clases `.img-formulario-orden`/`.img-formato-orden-trabajo` usan ancho/alto automáticos, `object-fit:contain` y máximo 680 px; móvil permite 100% de ancho sin altura fija.
- **Impacto:** el límite común es adecuado, pero no prueba que el tamaño relativo renderizado coincida con la fuente.
- **Corrección requerida:** mantener el tamaño editorial actual; medir el tamaño final y compararlo con PDF/Word. No reducir infografías para igualarlas a fotografías pequeñas.

### F-010 — Figuras M4 coinciden con composición fuente en pp.41–42
- **Prioridad:** INFORMATIVA. **Estado:** recurso/orden confirmados; escala web pendiente.
- **Evidencia:** la foto anotada de cuatro ubicaciones de p.41 coincide con `m4_puntos_conexion_arnes.jpg`. La composición de tres vistas y flechas de ampliación de p.42 coincide con `m4_ruta_cableado_puerta_estribo.jpg`. Ambas aparecen tras el texto que las introduce.
- **Corrección requerida:** conservar p.42 como una sola composición; validar ancho, posición y legibilidad en escritorio/móvil.

### F-011 — El raster extraído no acredita el recorte visible de Word
- **Prioridad:** CRÍTICA para paridad gráfica. **Estado:** BLOQUEO DE VALIDACIÓN.
- **Evidencia:** el manifiesto de Parte VI no registra `a:srcRect` ni modo de relleno. El checkpoint previo confirma que el marco Word puede tener una relación de aspecto distinta del raster extraído. La matriz de Parte V documenta iconos de candado extraídos como composición pese a que Word muestra iconos recortados individuales.
- **Impacto:** publicar el raster completo puede mostrar partes que Word oculta y cambiar el contexto.
- **Corrección requerida:** registrar marco, recorte por lado, relleno, orientación y posición para cada figura; cotejar la imagen visible de Word/PDF antes de aprobarla.

### F-012 — QR sustituidos por reproductores integrados en M7
- **Prioridad:** ALTA para aceptación Beta. **Estado:** estático completado; playback pendiente.
- **Evidencia:** PDF p.72 muestra QR para video de motocicletas; M7 usa reproductor integrado. Commit `cb9b5c72c7b49560c8ba0ab49879c32238bfa085` registra seis reproductores, cuatro IDs únicos y cero referencias HTML a imágenes `video_qr`.
- **Corrección requerida:** probar Play y audio/video reales de cuatro videos únicos, enlaces alternativos y presentación móvil. No aprobar por HTTP 200/player ready.

### F-013 — Último QA responsive falla
- **Prioridad:** ALTA. **Estado:** FAILURE; causas individuales por clasificar.
- **Evidencia:** run `47846422017`, HEAD `cb9b5c72c7b49560c8ba0ab49879c32238bfa085`: 149 ejecuciones, 34 incidencias. Chromium axe-core WCAG y navegación/teclado SUCCESS; chromium-responsive FAILURE. El log registra además una violación de permisos `compute-pressure` procedente del reproductor externo YouTube.
- **Impacto:** no se puede declarar aprobado el responsive; las 34 incidencias no se atribuyen automáticamente a diseño hasta revisar su evidencia.
- **Corrección requerida:** clasificar por módulo, viewport, elemento, tipo y severidad; separar defectos propios de avisos externos.

## 5. Funciones que deben verificarse manualmente

| Área | Estado | Aceptación |
|---|---|---|
| Apertura contextual | Parcial; F-004 | Tema de destino abierto desde índice, búsqueda o enlace; entrada general no exige clic inicial |
| Avance automático | Implementado; prueba manual pendiente | Abrir siguiente bloque al llegar al final sin saltos ni aperturas inesperadas |
| Panel lateral | CSS sticky/fijo presente | No tapa contenido ni pierde posición de lectura |
| Tema activo | F-003 | El resaltado sigue al tema visible durante scroll manual |
| Jerarquía | F-001/F-002 | Temas y subtemas relevantes representados |
| Formularios/órdenes | Pendiente | Completos, legibles y con tamaño relativo a la fuente |
| Videos | F-012 | Cuatro videos reproducen audio/video y tienen alternativa externa |
| Animaciones | Pendiente | No interrumpen lectura; respetan `prefers-reduced-motion` |
| Responsive | F-013 | Sin recortes, desbordes, superposiciones ni deformaciones en 360/390/768/1024/1366 px |

## 6. Plan de continuación

1. Completar inventario de las siete partes DOCX y PDF: cada página, sección, tabla, formulario, orden, imagen, icono e infografía.
2. Recuperar tamaño de marco, recorte Word `a:srcRect`, relleno y orientación por figura.
3. Comparar recursos con M1–M10: destino, posición, tamaño relativo, proporción, secuencia, pie y contexto.
4. Revisar Check Engine, EPC, Lock, Unlock, triángulos, infografías, formularios, Orden de Instalación y Orden de Trabajo.
5. Revisar jerarquía de módulos, acordeones, enlaces profundos, búsqueda, avance automático, panel lateral y tema activo.
6. Revisar animaciones, transiciones, formularios y reproducción de videos.
7. Realizar inspección manual escritorio/móvil y clasificar cada incidencia con evidencia.
8. Mantener hallazgos, correcciones y cierres en este mismo archivo; no crear auditorías por módulo.
9. No iniciar cambios de código hasta cerrar y revisar el inventario de hallazgos.

Plan formal de fase: `Plan_MAN-QA-VISUAL-FUNCIONAL-001.md`.\n\n## 7. Limpieza de auditorías y registros

- El inventario actual contiene 173 archivos `Auditoria*.md` en gestión, además del registro acumulado `Auditoría.md`.
- Los informes existentes se conservan como evidencia histórica; no se eliminan ni mueven porque existen referencias cruzadas y las normas exigen preservar trazabilidad.
- Esta revisión visual/funcional tiene un solo archivo activo: este documento. Los nuevos hallazgos y correcciones se agregan aquí, no en informes separados por módulo.
- Los estados antiguos deben contrastarse con GitHub y evidencia actual; un checkbox histórico no demuestra que la corrección siga publicada.

## 8. Correcciones definidas y estado

| ID | Corrección | Estado |
|---|---|---|
| F-001 | Alinear acordeones/subtemas de M3 | Pendiente |
| F-002 | Completar jerarquía del panel lateral | Pendiente |
| F-003 | Sincronizar tema activo con scroll | Pendiente |
| F-004 | Apertura inicial/contextual y continuidad | Pendiente |
| F-005 | Restituir triángulo amarillo de nota en M4 | Pendiente |
| F-006 | Ajustar escala de triángulos | Pendiente de medición |
| F-007 | Tratar Check Engine como icono | Pendiente |
| F-008 | Confirmar EPC y Lock/Unlock | Pendiente de Beta |
| F-009 | Verificar escala de infografías y órdenes | Pendiente |
| F-010 | Preservar figuras compuestas M4 | Recursos/orden verificados; escala pendiente |
| F-011 | Capturar recortes/marcos Word | Pendiente |
| F-012 | Confirmar playback de cuatro videos | Pendiente |
| F-013 | Clasificar 34 incidencias responsive | Pendiente |

## 9. Declaración de cierre parcial

No se declara paridad total ni aprobación visual. Se confirmaron defectos de estructura/navegación, pérdida de indicador gráfico en M4 y riesgos de escala de iconos. Se verificaron coincidencias de dos figuras fuente M4 y la sustitución estática de QR por reproductores en M7.

El cotejo completo de las siete partes, recortes Word, reproducción audiovisual y validación manual siguen abiertos. No se modificó código productivo en esta etapa.


### F-014 — Orden de las referencias Ford Territory 2025 difiere entre PDF y Word/M7
- **Prioridad:** MEDIA. **Estado:** PENDIENTE DE CONFIRMACIÓN DIRECTA EN DOCX.
- **Evidencia PDF:** página 67 presenta primero la tabla/esquema F29; la página 68 continúa con la fotografía física de la fusilera y la referencia RY02.
- **Evidencia web:** `modulos/modulo7.html`, líneas 503–508, presenta primero la tabla RY02, luego la figura F29 y después la fotografía física de la fusilera.
- **Antecedente:** `Tareas_activas_36.md`, tarea `MAN-PDF-FORD-TERRITORY-CAPTION-001`, ya registra la diferencia PDF (F29→RY02) frente a Word/M7 (RY02→F29) y mantiene pendiente su revisión en auditoría visual.
- **Impacto:** el orden de consulta puede no coincidir con el PDF consolidado. No se debe reordenar sin verificar la secuencia exacta del DOCX primario y el contexto de cada imagen.
- **Corrección requerida:** abrir la parte Word correspondiente, confirmar el orden y decidir una secuencia canónica. Registrar la decisión en esta auditoría antes de cualquier cambio.


### F-015 — Infografía de identificación del vehículo de Parte II coincide con M3
- **Prioridad:** INFORMATIVA. **Estado:** CONTENIDO/COMPOSICIÓN CONFORMES; escala final pendiente.
- **Evidencia DOCX:** Parte II, recurso `image15.png`, 1047×1203 px, artifact selectivo `16068473300`.
- **Evidencia web:** `assets/images/m3_identificacion_vehiculo.webp`, referenciada en M3 como infografía de identificación con marca, modelo, color, año, placa y VIN.
- **Resultado:** composición visual, seis pasos, vehículo y bloque de regla de servicio coinciden con la fuente. No es una fotografía; debe conservarse como infografía.
- **Corrección requerida:** no cambiar el contenido ni sustituirlo por imágenes individuales. Confirmar que el tamaño renderizado se mantenga equivalente al de las órdenes y que el bloque inferior siga legible en móvil.

### F-016 — Figuras de ignición de Parte IV conservan composición y contexto
- **Prioridad:** INFORMATIVA. **Estado:** COINCIDENCIA VISUAL/CONTEXTUAL CONFIRMADA; escala final pendiente.
- **Evidencia DOCX:** Parte IV image34 (1280×573 px), ubicada junto a la explicación de la localización del corte; image36 (886×571 px), composición del Ford Escape 2013–2019 con tres acercamientos.
- **Evidencia web:** image34 coincide visualmente con `m7_corte_ignicion_ubicacion_arnes_parte_iv.png`; image36 coincide con `m7_ford_escape_2013_2019_ubicaciones_ignicion.png`. M7 las presenta después de los textos de contexto correspondientes.
- **Resultado:** se conserva la composición de tres vistas de image36 como una sola figura, no como tres imágenes independientes.
- **Corrección requerida:** no reemplazar ni dividir estas figuras. Confirmar ancho, alto relativo, orden y legibilidad frente al Word/PDF en escritorio y móvil.


### F-017 — El triángulo amarillo de advertencia se presenta como figura de ancho completo
- **Prioridad:** ALTA. **Estado:** DISCREPANCIA DE PRESENTACIÓN CONFIRMADA EN CSS/HTML.
- **Evidencia fuente:** Parte V `image24.png` es un icono triangular amarillo de advertencia, no una infografía ni una fotografía.
- **Evidencia web:** M7 inserta `m7_advertencia_circuito.png` como `figure.img-container.m7-source-figure` en dos ubicaciones (`modulo7.html`, líneas 650 y 653). La regla `.m7-source-figure img` establece `width:100%`; por tanto el icono puede ocupar el ancho completo del contenido.
- **Impacto:** el triángulo pierde su función de indicador compacto y altera la composición/flujo de lectura frente a Word/PDF.
- **Corrección requerida:** presentarlo como icono dentro del llamado de texto correspondiente, con tamaño proporcional a la fuente. No escalarlo como figura editorial ni convertirlo en una infografía.

### F-018 — Check Engine coincide con el icono fuente, pero conserva escala de imagen genérica
- **Prioridad:** ALTA. **Estado:** IDENTIDAD CONFIRMADA; ESCALA DESPROPORCIONADA POR REGLA GENÉRICA.
- **Evidencia fuente:** Parte V `image14.png` es el símbolo amarillo Check Engine.
- **Evidencia web:** `m7_testigo_motor.webp` conserva visualmente el mismo símbolo; M7 lo inserta en `.img-container` genérico (línea 601), que hereda la altura editorial global de 260 px.
- **Impacto:** el contenido es correcto, pero su tratamiento no corresponde a un icono de tablero.
- **Corrección requerida:** mantener el recurso y darle dimensiones/alineación de icono, calculadas con el tamaño relativo de Word/PDF.

### F-019 — La extracción compuesta Lock/Unlock se evita en la versión web
- **Prioridad:** INFORMATIVA. **Estado:** ESTRATEGIA DE REPRESENTACIÓN CONFORME; cotejo de recorte pendiente.
- **Evidencia fuente:** Parte V `image13.png` extraída en bruto contiene una cuadrícula de varios iconos de candado. La matriz documenta que Word mostraba iconos individuales mediante recorte del marco.
- **Evidencia web:** M7 usa `m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png` como iconos inline separados, clase `.remote-control-icon`, 24 px.
- **Resultado:** la web no publica la cuadrícula como una sola imagen; conserva dos controles independientes, que es la interpretación funcional correcta.
- **Corrección requerida:** mantener los dos iconos separados. Recuperar el recorte Word exacto para comprobar forma, posición y escala; no reintroducir la imagen compuesta extraída.


## 5A. Clasificación específica de medios de Partes V y VI

La inspección de las hojas de contacto de medios de Parte V (31 recursos) y Parte VI (25 medios únicos/30 referencias contextuales) permite fijar estas decisiones:

| Recurso fuente | Tipo correcto | Estado en web / decisión |
|---|---|---|
| Parte V image10, image11, image12 e image29 | QR que enlazan a videos | Sus contextos M7 se sustituyeron por reproductores integrados; aceptación de playback sigue pendiente (F-012) |
| Parte V image13 / Parte VI image9 | Hoja raster de iconos Lock/Unlock afectada por recorte Word | No publicar la hoja completa; M7 conserva iconos individuales (F-019) |
| Parte V image14 | Icono Check Engine | Se conserva el mismo símbolo en `m7_testigo_motor.webp`; corregir escala (F-018) |
| Parte V image24 / Parte VI image3 | Triángulo amarillo de advertencia | Es un icono, no una figura editorial; su presentación a ancho completo en M7 debe corregirse (F-017) |
| Parte V image15/image16/image17 | Tablas/diagramas y fotografía de fusilera Ford Territory 2025 | Figuras presentes en M7; confirmar secuencia PDF vs DOCX antes de reordenar (F-014) |
| Parte V image5/image6 | Referencias de fusibles con marcas de agua de terceros | No están referenciadas en el HTML actual; exclusión intencional pendiente de documentar con alternativa autorizada, no reinsertar tal cual |
| Parte VI image1–3 y image14 | CDI, bobina, diagramas/fotografías de circuito y secuencia de ignición | Retenidos por validación OEM/seguridad; no importar automáticamente como procedimiento genérico |
| Parte VI image20–22 | Antena GPS externa, cable y micrófono | Candidatos para M2; verificar derechos, marca/modelo y compatibilidad antes de publicar |
| Parte VI image23–25 | Conductores, conectores y tablas de pines de micrófono | Bloqueados hasta disponer de ficha OEM del modelo/hardware exacto; no copiar pines/colores del borrador |

**Regla de auditoría:** una imagen fuente que no aparece en web no se marca automáticamente como omisión. Primero se determina si fue excluida por marca de agua, recorte, derechos, seguridad, falta de validación OEM o porque el contenido ya está cubierto por otro recurso equivalente. Toda exclusión debe quedar justificada en esta auditoría.



### F-020 — Los doce módulos cargan con todos sus acordeones cerrados
- **Prioridad:** ALTA. **Estado:** CONFIRMADO EN HTML/JS.
- **Evidencia:** inspección de M1–M12: 66 botones `.accordion`, cero con clase `active` en el HTML inicial. Conteo actual: M1 4, M2 4, M3 1, M4 5, M5 4, M6 7, M7 5, M8 4, M9 5, M10 5, M11 3 y M12 19.
- **Impacto:** al entrar a cualquier módulo sin hash, el lector ve todos los acordeones cerrados y debe abrir uno manualmente. El autoavance previamente validado (run `47485788240`) solo opera después de abrir un acordeón; la prueba anterior no cubre apertura inicial.
- **Corrección requerida:** definir una regla de apertura inicial por contexto/origen, al menos para el primer tema cuando se entra al módulo sin fragmento, y mantener los enlaces profundos y el avance automático. Probar los doce módulos.

### F-021 — README.txt mantiene un checklist histórico marcado completamente como terminado
- **Prioridad:** MEDIA. **Estado:** CONFIRMADO.
- **Evidencia:** `README.txt` presenta 18 secciones de objetivos con todas las casillas marcadas `[x]`, mientras que los registros vigentes mantienen migración de fuentes, medios de Parte VI, recortes Word y QA responsive pendientes.
- **Impacto:** el README puede dar una impresión incorrecta de cierre y contradice el registro de tareas vigente.
- **Corrección requerida:** después de cerrar la auditoría, actualizar el README para describir el estado real o convertir el checklist en un resumen de alcance sin marcar como terminadas actividades que aún están abiertas. `Tareas_activas_38.md` queda como registro maestro de estado.



## 5B. Estado heredado de paridad textual por parte — reconciliado con auditorías previas

La siguiente tabla resume el estado de los triages ya documentados. Estos cierres son de candidatos textuales, no equivalen a paridad visual ni a aceptación Beta:

| Parte | Estado textual documentado | Pendiente relevante para esta auditoría |
|---|---|---|
| I | Triage completado; 52 candidatos automáticos revisados; 1 omisión migrada a M10 | 2 validaciones técnicas (GV50Lau/GV58LAU y referencia de probadores); cotejo visual de recursos |
| II | 8 candidatos revisados; omisiones puntuales de recepción/interacción migradas | Verificar formularios, órdenes e imágenes en su tamaño/posición de fuente |
| III | 91 candidatos revisados; 4 ampliaciones migradas y 2 retenidas por conflicto técnico | 13 medios sin coincidencia perceptual cercana; cotejo individual de recursos y Beta |
| IV | 20 candidatos POSIBLE_OMISION y 62 candidatos adicionales revisados; algunos bloqueados por falta de modelo/diagrama | Cotejo visual de secuencias y figuras; no generalizar recursos bloqueados |
| V | 24 candidatos POSIBLE_OMISION y 35 de paráfrasis revisados; 31 medios clasificados como integrados/equivalentes/repetidos o excluidos justificadamente | Playback de QR reemplazados, tamaño de iconos y verificación final de las exclusiones por marca de agua |
| VI | Triage textual completado; 25 medios únicos y 30 referencias contextuales en extracción selectiva | 21 medios restantes por cotejar; recortes Word, marcos y validación OEM/licencias |
| VII | 231/231 candidatos textuales triados; 230 cubiertos/migrados o clasificados y 1 retenido por privacidad | Cotejo gráfico y resolución documentada del único bloque retenido |

Fuentes de este resumen: `Auditoria_MAN-PARIDAD-PARTE-I-001.md` a `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`, `Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md` y matrices de imágenes. Los estados deben contrastarse con la rama actual antes de cerrar una tarea.

**Regla:** la cobertura textual no prueba que la imagen correspondiente esté presente, en su recorte correcto, con tamaño/posición fieles. Del mismo modo, un medio presente no prueba que el procedimiento textual esté completo.

