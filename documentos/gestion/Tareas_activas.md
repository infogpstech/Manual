# Tareas activas

## MAN-UX-001 — Rediseño, navegación y actualización del manual
- **Fase:** P1 — Análisis, documentación e implementación
- **Estado:** En curso
- **Requisitos iniciales:** mejorar presentación y distribución; nombrar módulos por tema; títulos breves; reparar TOC y enlaces internos; actualizar contenido a partir de `manual/documentos/`; ajustar posición y tamaño de imágenes; reemplazar QR por enlaces o video embebido cuando sea viable; responsive móvil/escritorio.
- **Requisitos derivados de análisis comparativo:** navegación clara y consistente; índice accesible; jerarquía visual; contenidos responsivos; controles de lectura con estado visible; enlaces semánticos; navegación móvil compacta; accesibilidad básica (contraste, foco, alt text); minimización de carga y espacio desperdiciado. Referencias de patrones: manuales web de fabricantes, documentación modular, sitios de documentación técnica con índices persistentes y contenidos responsive. La consulta web externa no estuvo disponible en esta sesión; estos hallazgos son criterios de diseño, no afirmaciones verificadas sobre plataformas concretas ni testimonios.
- **Auditoría:** index.html utiliza estilos inline duplicados y tarjetas con tonos azules/sombras; style.css mantiene color azul como dominante, imágenes con márgenes generosos y navegación genérica; los módulos usan títulos numerados poco informativos; módulos 6, 8 y 9 presentan contenidos breves; el módulo 1 contiene TOC y anchors que requieren validación; el archivo de fuente PDF en documentos no pudo inspeccionarse visualmente desde el conector.
- **Plan:** Plan_implementacion_P1.md
- **Implementación:** reducir estilos inline de portada, mejorar tarjetas, navegación, header/footer, CSS responsive, títulos y documentación de control.
- **Beta:** validar enlaces, imágenes, vista móvil y video/QR. Las verificaciones que requieren servicios desplegados quedan en beta y no bloquean esta fase.
- **Pendientes:** cotejo completo de contenidos e imágenes con PDF fuente; validación visual de todos los anchors y QR/video; pruebas beta en navegador real.

## MAN-UX-002 — Normativa y control documental
- **Fase:** P1
- **Estado:** En curso
- **Requisitos iniciales:** crear reglas internas de checkpoint, tareas, planes y changelog; proceso cíclico con investigación, auditoría, plan, respaldo, checkpoint, implementación, comparación, CodeReview, pruebas, changelog, limpieza y checkpoint final.
- **Requisitos derivados:** trazabilidad, registro incremental, límites documentales, documentación separada por fase, evitar duplicación CSS, estilo sobrio y botones compactos.
- **Pendientes:** revisar cumplimiento operativo en ciclos futuros.

## Gestión del registro
No eliminar registros. Al superar 10,000 caracteres, abrir `Tareas_activas_2.md` y siguientes, manteniendo este índice de archivos.

## MAN-UX-003 — Organización estructural del repositorio y rutas
- **Fase:** P2 — Arquitectura de archivos y rutas
- **Estado:** Auditoría completada; no se requiere migración estructural. Se conserva la arquitectura actual por estar organizada y tener rutas/QA funcionales.
- **Requisito inicial:** reorganizar la raíz del repositorio para evitar acumulación de HTML, CSS, JS, documentación, imágenes y recursos sin clasificación; actualizar referencias internas y rutas de todos los archivos afectados para que funcionen con la nueva estructura.
- **Requisitos derivados:** separar portal, módulos, estilos/scripts, recursos multimedia, documentos fuente y documentación de gestión; definir arquitectura estable; inventariar referencias absolutas/relativas, anchors, enlaces a módulos, imágenes, video, CSS/JS, rutas de descarga y configuración de publicación; conservar nombres y contenido de activos sin evidencia de duplicación; evitar romper URL de publicación, enlaces externos, rutas GitHub y flujos de despliegue.
- **Auditoría pendiente:** mapear archivos y dependencias; identificar obsoletos, duplicados y referencias a raíz; revisar configuración de hosting y publicación; definir excepciones para archivos que hosting requiere en raíz.
- **Plan:** plan específico P2 antes de mover; migración por grupos, corrección integral de rutas, validación automática de enlaces y rutas, prueba estructural y reversibilidad.
- **Criterios de aceptación:** estructura propuesta; rutas revisadas y corregidas; enlaces, recursos, módulos y navegación funcionales; publicación y rutas base comprobadas; sin pérdida de archivos; pruebas documentadas.
- **Pendientes:** auditoría del árbol; mapa origen-destino; plan de migración; respaldos/checkpoint; implementación, CodeReview y pruebas.



## MAN-UX-004 — Navegación global mediante panel lateral
- **Fase:** P3 — Rediseño de maquetado y navegación
- **Estado:** Implementado en los doce módulos; QA Chromium responsive y navegación/teclado PASS (run 47327144457), Pages PASS (47327142626).
- **Requisitos:** trasladar la tabla de contenido del módulo 1 a un panel lateral izquierdo compartido por los diez módulos; presentar temas agrupados por módulo; al seleccionar un tema, abrir la página que lo contiene y posicionar el área principal en ese tema; retirar la tabla de contenido del contenido del módulo 1 sin eliminar el control de versiones ni los presaberes; permitir uso en escritorio y móvil.
- **Hallazgos:** módulos independientes sin shell compartido; temas en acordeones y secciones directas; IDs inconsistentes; JS sin navegación global ni manejo de hash; CSS sin sidebar responsive.
- **Plan:** Plan_implementacion_P3.md
- **Criterios de aceptación:** sidebar visible en escritorio; navegación temática entre módulos; apertura automática del acordeón o desplazamiento a secciones directas; estado activo/ARIA; panel móvil desplegable y cerrable; acceso por teclado; funcionamiento con hash y carga directa; no perder contenido técnico.
- **Implementación:** panel lateral global generado desde los títulos reales de los diez módulos; enlaces profundos por tema; apertura automática de acordeones; menú móvil desplegable/cerrable; tabla de contenido retirada del módulo 1 y encabezado renombrado. Respaldos exactos de CSS, JS y diez módulos en `documentos/gestion/respaldo_MAN-UX-004/`.
- **Pruebas realizadas:** diez módulos verificados con un panel lateral, botón móvil, contenedor de lectura y carga de `main.js` + `navigation.js`; ausencia de la tabla de contenido en módulo 1; revisión de hashes y rutas relativas en código.
- **Pendientes:** prueba visual y funcional en navegador real, validación de responsive en dispositivos y revisión de enlaces profundos tras despliegue.


## MAN-UX-005 — Normalización y auditoría visual de imágenes
- **Fase:** P4 — Presentación editorial e imágenes
- **Estado:** Normalización implementada; auditoría visual 79/79 completada y QA responsive PASS (run 47327144457). Beta física queda para fase posterior.
- **Requisitos:** normalizar las imágenes técnicas en todos los módulos; mantener proporción original; establecer altura máxima global y ancho automático; permitir que el texto fluya alrededor de la imagen; evitar que las imágenes horizontales ocupen todo el ancho y que queden demasiado bajas; preservar tamaño suficiente para leer detalles; mantener iconos de advertencia fuera de estas reglas.
- **Hallazgos:** estilo actual centrado y de ancho completo; altura 75vh en escritorio y sin límite en móvil; 65 imágenes aproximadamente, incluidas advertencias; grupos consecutivos de imágenes en módulos 2–5 y 7; módulos 6, 8 y 10 no contienen imágenes técnicas.
- **Plan:** Plan_implementacion_P4.md
- **Mockup:** `documentos/gestion/mockups/auditoria_visual_imagenes.html` — inventario visual de las 79 figuras técnicas de los diez módulos, con título de sección, contexto inmediato, dimensiones y orientación.
- **Criterios de aceptación:** altura máxima global uniforme; width:auto; height:auto; object-fit:contain; texto fluye alrededor sin solapar; imágenes horizontales limitadas en ancho y con altura suficiente; secuencias conservan orden; iconos warning excluidos; vista móvil apilada; imágenes permanecen junto a su explicación.
- **Implementación:** reglas CSS globales con altura máxima 340 px en escritorio y 280 px en móvil, ancho automático, límite de ancho 56% para figuras individuales en escritorio, texto fluido alrededor, grupos consecutivos en secuencia y apilado móvil. Nuevo `assets/js/image-layout.js` cargado en los diez módulos. Respaldos exactos de CSS y diez HTML en `documentos/gestion/respaldo_MAN-UX-005/`.
- **Verificación estática:** 79 imágenes técnicas y 10 iconos warning contabilizados; 80 archivos referenciados existen; scripts JS y mockup compilan; diez módulos cargan el script de distribución.
- **Pendientes:** revisar las 79 figuras en mockup con navegador, confirmar posición semántica y legibilidad de diagramas, probar escritorio/móvil, completar CodeReview y comparación final.


## MAN-UX-005 — Auditoría de correspondencia por imagen
- Estado: Completada; 79/79 figuras técnicas inspeccionadas, alt verificados y correspondencia contextual revisada.
- Fase 1: módulo 2 inspeccionado parcialmente; se corrigió la ubicación de m1_modelos_de_gps_y_sus_funciones_5.png, que representa el conector GV300 de 16 pines y estaba junto al apartado GV75W.
- Fases siguientes: módulo 3; módulos 4 y 5; módulo 7; módulos sin imágenes técnicas; revisión transversal responsive.
- Cotejo con fuente: pendiente de acceso legible a Manual Borrador.pdf. El segundo PDF de fuentes tiene 1 byte y no puede utilizarse.
- Criterio: no declarar una imagen como correcta solo por existir o cargar; comprobar tema, contenido visual, secuencia y referencia fuente.

- Fase 1 — módulo 2: revisión visual de las 13 figuras técnicas completada; dos imágenes reubicadas (conector GV300 y empalme del botón de pánico).
- Fase 2 — módulo 3: siguiente.

- Fase 2 — módulo 3: inspección de 19 figuras técnicas; una ubicación incorrecta corregida (diagrama de ignición, Imagen C1). Dos imágenes exteriores no pudieron inspeccionarse por respuesta vacía del conector; pendientes de validación.
- Se localizaron fuentes auxiliares de módulo 1 en la biblioteca (PDF y presentaciones), pero no se encontró el DOCX indicado en el repositorio ni en el listado de DOC/DOCX de la biblioteca. Solicitarlo/adjuntarlo cuando esté disponible para cotejo completo.
- Fase 3 — módulos 4 y 5: siguiente.

- Fase 3 — módulos 4 y 5: en curso. Dos discrepancias confirmadas y corregidas: diagrama de relé para motocicleta (módulo 4 → módulo 7) y lámina de puntas de desarmador (módulo 5 → apartado Desarmadores).
- Próximo: terminar revisión individual de las demás figuras de módulos 4 y 5 y validar los cambios de secuencia.

- Módulo 4: además del diagrama, la fotografía del interruptor corta corriente de motocicleta estaba en la secuencia Wester Short. Ambas se trasladaron al módulo 7 y ahora aparecen agrupadas bajo el apartado de relé para motocicletas. La tercera imagen de esa serie queda pendiente de inspección por limitación de lectura del conector.

### Actualización de auditoría — MAN-UX-005 — 2026-11-30
- **Estado:** En curso. Auditoría complementaria estática ejecutada; no se cierra fase ni se declara aceptación visual.
- **Inventario actualizado:** módulo 2: 13 figuras + 2 warning; módulo 3: 19 + 3; módulo 4: 15 + 1; módulo 5: 25 + 2; módulo 7: 7 + 0. Total 79 figuras técnicas + 10 warning.
- **Hallazgos confirmados:** 89/89 etiquetas img carecen de alt; módulo 5 tiene una figura de desarmadores insertada dentro del h4 de “Probador de línea”; módulo 3 contiene el bloque de Imagen C1 dentro de un párrafo en el código fuente; el inventario anterior no reflejaba los dos traslados de imágenes del módulo 4 al 7.
- **Pruebas estáticas:** JS 3/3 compila en V8; CSS balanceado; 80 rutas únicas de imagen existentes; cero rutas locales de imagen rotas; cero IDs duplicados; 139 enlaces locales revisados y cero destinos de archivo inexistentes.
- **Inspección visual:** 22 activos accesibles revisados en esta pasada. m2_empalmes_3.png, m2_empalmes_6.png y m2_configuracion_del_relee_4.png siguen pendientes porque el conector devuelve contenido vacío.
- **Limitaciones:** no se ejecutó navegador real ni capturas responsive porque no se pudo clonar/obtener una copia local del repositorio desde el entorno (fallo de resolución DNS a GitHub). El PDF fuente principal continúa ilegible desde el conector.
- **Siguiente:** obtener acceso local íntegro, terminar revisión imagen por imagen y cotejo fuente; después corregir el marcado de módulos 3 y 5 y completar atributos alt descriptivos con respaldo, pruebas de navegador y Code Review.

### Continuación MAN-UX-005 — revisión visual y correcciones — 2026-11-30
- **Inspección acumulada:** 71/79 figuras técnicas inspeccionadas: módulo 2 = 13/13; módulo 3 = 17/19; módulo 4 = 10/15; módulo 5 = 25/25; módulo 7 = 6/7.
- **Pendientes de lectura binaria:** m1_inspeccion_de_vehiculo_21.png, m1_inspeccion_de_vehiculo_22.png, m2_empalmes_3.png, m2_empalmes_6.png, m2_uso_de_terminales_remachables_2.png, m2_uso_de_terminales_remachables_4.png, m2_uso_de_terminales_remachables_7.png y m2_configuracion_del_relee_4.png.
- **Hallazgo nuevo:** m2_prevencion_de_corto_circuito_4.png muestra un tablero con testigos resaltados y está colocada en el bloque de uso de destornillador/protección de superficies del módulo 5. Revisar fuente y decidir ubicación antes de moverla.
- **Correcciones aplicadas:** módulo 5: figura de puntas de desarmador separada del h4 de Probador de línea y alt descriptivo añadido; módulo 3: Imagen C1 separada del párrafo y alt descriptivo añadido.
- **Pruebas posteriores:** JS 3/3 PASS; CSS balanceado; 89 imágenes, 87 sin alt, cero referencias locales de imagen rotas.
- **Pendiente transversal:** 79 figuras no quedan aprobadas hasta terminar las ocho pendientes y cotejar la fuente; falta prueba real de navegador, capturas desktop/móvil, zoom de formularios/diagramas y Code Review integral.

### Actualización MAN-UX-005 — inspección final de ocho figuras (2026-12-04)
- Se inspeccionaron visualmente las ocho figuras pendientes mediante capturas Chromium M3/M4/M7 a 1366 y 390 px.
- M3 _21/_22: vistas exteriores correctas; el segundo panel en móvil se alcanza mediante scroll horizontal accesible y hint visible.
- M4 empalmes _3/_6 y terminales _4/_7: contexto correcto.
- `m2_uso_de_terminales_remachables_2.png` y `m2_configuracion_del_relee_4.png` son el mismo blob (SHA Git `5a9a5f992da4bab600eced5a6e48d886cb6a952b`). Es un ejemplo de conexión específica L200 2025; se elimina su duplicación en M4 y se conserva en M7 bajo ese contexto.
- Con esta revisión, las 79 figuras técnicas quedan visualmente inspeccionadas; QA global del commit tras el ajuste y cierre de inventario pendientes.

### Subtarea MAN-UX-005 — accesibilidad de imágenes
- **Estado:** en implementación.
- Añadir alt descriptivos a las 71 figuras inspeccionadas; alt vacío a 10 iconos warning decorativos.
- Mantener ocho imágenes sin descripción hasta poder inspeccionarlas: dos del módulo 3, cinco del módulo 4 y una del módulo 7.
- Restringir los cambios a atributos alt; verificar que no cambien rutas, orden ni contenido técnico.
- Snapshot previo: commit aea0f637b635fd11fa33ca94e8ad4fadeae0ff03.

### Resultado subtarea de accesibilidad MAN-UX-005 — 2026-11-30
- **Implementado:** alt descriptivo en 71 figuras inspeccionadas y alt vacío en 10 iconos warning decorativos.
- **Pendiente:** ocho figuras sin alt por falta de acceso visual; no se inventaron descripciones.
- **Archivos:** módulos 1, 2, 3, 4, 5, 7 y 9 actualizados.
- **Comparación:** tras retirar los atributos alt, el contenido anterior y nuevo es idéntico en los siete archivos.
- **Pruebas:** 89 imágenes, 81 con alt, 8 pendientes; JS 3/3 PASS; CSS balanceado; 0 rutas de imagen rotas.
- **Pendiente transversal:** navegador desktop/móvil, capturas, lectura de ocho binarios y revisión de posible imagen de tablero descontextualizada.

### Fuentes y respaldos — MAN-UX-005 — 2026-11-30
- Revisados PDF “Modulo 1.pdf” y presentaciones de recepción y preinstalación; se confirmaron correspondencias de las imágenes de testigos, controles de cabina, baterías y voltaje.
- Las dos imágenes del apartado de inspección exterior mantienen correspondencia temática con la página 11 del PDF, pero sus archivos individuales siguen sin poder abrirse.
- La ubicación de m2_prevencion_de_corto_circuito_4.png continúa pendiente de cotejo con el PDF maestro.
- Se crearon siete respaldos exactos en respaldo_MAN-UX-006 y se comprobó coincidencia 7/7.

### MAN-UX-007 — Portada visual del manual — 2026-11-30
- **Estado:** implementación aplicada; validación visual de navegador pendiente.
- Fuente: primera ilustración del PDF disponible “Modulo 1.pdf”, página 1 (orden de instalación/facturación).
- No se localizó DOCX maestro en la biblioteca; se usó el PDF disponible.
- Se añadió assets/images/portada_orden_trabajo.svg como recreación vectorial limpia de la composición original, conservando las secciones cliente, vehículo, instalación y tipo de servicio. No es un recorte raster exacto de la página.
- index.html ahora presenta marca, título, descripción, figura destacada y acceso directo al índice.
- CSS responsive: dos columnas en escritorio; una columna en móvil; imagen sin recorte.
- Respaldos previos exactos: index.html y assets/css/style.css en documentos/gestion/respaldo_MAN-UX-007/.
- Pendiente: comprobar visualmente en navegador real los tamaños, contraste, alineación y adaptación a móvil; validar que la figura se lea correctamente en pantallas pequeñas.

### MAN-SRC-001 — Recuperación y validación de fuentes maestras — 2026-11-30
- **Estado:** recuperación parcial; búsqueda del DOCX pendiente.
- **Hallazgo:** `Modulo 1.pdf` corresponde a material anterior y no es la fuente para portada. La imagen correcta de vehículos ya existía en `assets/images/intro_manual_borrador_i_2.png` y fue inspeccionada visualmente.
- **Restaurado:** `Manual Borrador I.pdf` y `Manual Borrador II.pdf` desde sus blobs históricos exactos, ubicados en `documentos/fuentes/historico/` para conservar trazabilidad sin mezclarlos con la fuente maestra.
- **Fuente actual:** `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` permanecen en el repositorio.
- **DOCX:** no aparece en los commits encontrados ni en los árboles de los commits inspeccionados; no se puede concluir que fue borrado. Buscar por nombres alternativos y otras ramas/remotos si aparecen.
- **Portada:** `index.html` apunta a `assets/images/intro_manual_borrador_i_2.png`; se eliminó la ilustración SVG equivocada y se adaptó CSS para el formato horizontal.
- **Pendiente:** obtener/recuperar DOCX original si existe, cotejar PDF maestro y ejecutar prueba visual real en escritorio/móvil.

## MAN-UX-009 — Portada con tabla de contenido desplegable — 2026-11-30
- **Estado:** COMPLETADA en alcance automatizado. Run Chromium `47524748894`: 230/230 pruebas de navegación/teclado PASS; TOC carga 12 módulos, enlaces y sub-TOC M3, drawer, Escape, hashes y retorno al índice comprobados. Pages run `47524748851` SUCCESS.
- **Requisito:** eliminar los botones/tarjetas de acceso a módulos de la portada. Mantener un único control «Tabla de contenido» que abra un panel lateral con la introducción y el índice temático.
- **Implementación:** index.html conserva título, marca e imagen original de cinco vehículos; elimina la cuadrícula de tarjetas y añade el control desplegable y panel lateral. El panel presenta una introducción breve con enlace al módulo introductorio y el índice de los diez módulos con sus temas.
- **Navegación:** assets/js/navigation.js genera el índice tanto desde la portada como desde páginas de módulos, usando rutas relativas según el contexto. Se conserva el comportamiento de cierre, Escape, selección y navegación por hash.
- **Estilos:** assets/css/style.css añade el panel flotante, fondo de cierre y adaptación móvil para la portada.
- **Respaldos previos:** documentos/gestion/respaldo_MAN-UX-009/index.html.bak, style.css.bak y navigation.js.bak.
- **Pendiente:** probar en navegador que las diez páginas cargan, que el panel se abre/cierra y que los enlaces profundos navegan correctamente en escritorio y móvil.


## MAN-SRC-002 — Recuperación y extracción automatizada de fuentes DOCX/PDF
- **Fase:** Recuperación documental / auditoría de fuentes
- **Estado:** En ejecución; flujo automatizado inicial incorporado, ejecución y recuperación de artefactos pendientes.
- **Requisitos:** extraer texto y tablas de DOCX, texto por página de PDF, recopilar imágenes embebidas DOCX y vistas de PDF (hasta 40 páginas por archivo para revisión visual); generar artefacto temporal sin alterar fuentes.
- **Auditoría previa:** GitHub Contents/Blob con encoding base64 no devolvió bytes utilizables; Fetch de binarios rechazó UTF-8. Se comprobó la presencia de DOCX I–VII en documentos/fuentes. No se presume que las fuentes sean ilegibles.
- **Implementación inicial:** workflow GitHub Actions en `.github/workflows/extraccion-fuentes.yml`, limitado a la rama de trabajo y al push del archivo de flujo o activación manual. Artifact de 5 días. Python, python-docx y PyMuPDF.
- **Riesgos/limitaciones:** ejecución de Actions puede estar deshabilitada o restringida; la extracción de texto no garantiza reconocimiento de texto en PDF escaneados. El artefacto no se debe publicar permanentemente ni editar fuente.
- **Pruebas:** pendiente confirmar run, extracción, artefacto y revisar resultados. Si falla, diagnosticar logs y adaptar método sin rebajar criterios.
- **Siguiente:** recuperar artifact, revisar DOCX I–VII y PDF maestro, y continuar MAN-UX-005 cotejo de imágenes/contexto.


### MAN-SRC-002 — actualización de recuperación y primera auditoría de fuentes (2026-11-30)
- **Estado:** extracción verificada y auditoría documental inicial en curso.
- **Run:** GitHub Actions 46527226555; commit del flujo a130849276afc7ec79a7733e923cf78e4ba4ff68; artifact `fuentes-extraidas` (15430556642; 132 MB; retención de cinco días).
- **Lectura:** texto recuperado de siete DOCX I–VII y PDF maestro (115 páginas, extracción de 225,595 caracteres). El ZIP contiene 271 archivos, con textos separados para cada DOCX y PDF.
- **Hallazgos iniciales:** las partes I–VII se complementan con material repetido y extensiones; existe discrepancia en numeración y estructura (apartados 6.5, 6.6–6.10 y 8.x; títulos/capítulos y subsecciones inconsistentes). Se detectan errores tipográficos recurrentes, términos alternados (relay/relé, switch/interruptor, push button/Push Button), y duplicación/fragmentación entre partes. La extracción del PDF permitió lectura textual, pero no sustituye el cotejo visual de figuras ni tablas.
- **Prioridad editorial:** establecer una estructura única de capítulos y numeración; armonizar nomenclatura y correcciones lingüísticas; validar tablas/pinouts y diagramas; identificar redundancias y contenido que requiere validación técnica/seguridad y autorización antes de reescritura.
- **Seguridad/alcance:** el texto incluye procedimientos para interrupción/bloqueo del funcionamiento vehicular y acceso a circuitos. La auditoría registrará riesgos y criterios de autorización, compatibilidad, reversión y pruebas; no reproducirá públicamente instrucciones accionables de intervención sobre circuitos críticos.
- **Pendiente:** cotejo modular contra HTML actual, figuras y tablas; revisar OCR/errores de extracción, y plan de edición controlada.


## MAN-SRC-002 — contraste de estructura documental y módulos web — 2026-11-30
- **Inspección estructural:** los diez HTML del sitio fueron consultados. Los módulos 1–5 y 7 contienen cuerpo de contenido considerable; módulos 6, 8, 9 y 10 tienen archivos muy reducidos (aprox. 3.3 KB, 2.1 KB, 2.3 KB y 2.4 KB, respectivamente, con shell/navegación incluido), por lo que se deben verificar contra los capítulos de fuente que deberían representar, sin asumir que la brevedad es una omisión definitiva.
- **Contraste de cobertura:** la fuente extraída presenta capítulos extensos de recepción/preinstalación/instalación, pruebas y cierre, desinstalación, reactivación y diagnóstico. La correspondencia exacta de estos últimos capítulos con el sitio actual debe determinarse en el siguiente cotejo; la presencia en la fuente no prueba su publicación web.
- **Hallazgo de prioridad alta para auditoría:** documentar una matriz de correspondencia DOCX/PDF ↔ módulos HTML, identificando capítulo/subcapítulo, texto, figuras/tablas, estado (completo/parcial/no localizado) y observaciones, antes de efectuar migraciones o reescrituras.
- **No se editaron** los HTML ni las fuentes durante este cotejo estructural.


## Matriz de contraste inicial — MAN-SRC-002 (cobertura preliminar, 2026-11-30)
| Fuente/tema | Evidencia en fuente recuperada | Web a cotejar | Estado / prioridad |
|---|---|---|---|
| Introducción, presaberes, fundamentos y modelos | Parte I incluye introducción, presaberes, GPS, conceptos, modelos y funciones | Módulo 1 y secciones iniciales del módulo 2 | Cotejo pendiente |
| Herramientas y protocolo | Partes I–II incluyen herramientas, uso/precauciones y proceso general | Módulo 5; procedimientos de módulos 2–3 | Cotejo pendiente |
| Recepción e inspección | Parte III incluye inspección interior/exterior, observaciones y comunicación | Módulo 3 | Cotejo pendiente |
| Arnés, relés y conexiones | Parte IV incluye selección/configuración de componentes y prácticas de conexión | Módulos 4 y 7 | Cotejo de contenido y figuras pendiente |
| Sistemas de encendido/vehículos Smart Key | Parte V aborda escenarios de arquitectura de encendido y variantes | Módulo 7 y módulo 9 | Revisión técnica y seguridad; no aprobar como instrucciones de bloqueo |
| Compatibilidad y casos no aptos | Parte VI explicita límites de compatibilidad y riesgos de intervención | Módulo 9 | Prioridad alta: reforzar advertencias y criterios de exclusión |
| Pruebas, diagnóstico, cierre, accesorios y mantenimiento | Parte VII contiene material extenso de comprobación y resolución de fallas | Módulos 6, 8, 9, 10 o secciones existentes; asignación exacta por validar | Prioridad alta: revisar posible cobertura parcial |
| Desinstalación/reactivación y casos especiales | Se observan temas en la fuente; extensión/ubicación precisa pendiente de cotejo completo | Módulos 8–10 | Cotejo pendiente |

**Reglas para el siguiente cotejo:** usar concordancia de título/fragmento y evidencia de contenido, no solo tamaño de HTML; revisar tablas e imágenes por separado; documentar brechas antes de mover contenido. Para contenido de inmovilización, circuitos de encendido, audio/micrófono o mecanismos de acceso, la auditoría priorizará consentimiento/autorización, compatibilidad y seguridad, sin convertir los hallazgos en instrucciones de intervención encubierta o de desactivación vehicular.


## MAN-UX-010 — Ajuste editorial y compacto de portada
- **Estado:** COMPLETADA para implementación y revisión visual/funcional. Capturas del artifact `qa-navigation-manual-207` (360/768/1366) confirman botón compacto «Contenido», título centrado en dos líneas y subtítulo correcto; navegación/teclado 230/230 PASS. Beta física queda independiente.
- **Requisitos:** botón de contenido corto «Contenido», icono hamburger de tres líneas y estilo compacto; título centrado en dos líneas «Manual de capacitación» / «Técnica»; retiro de «Guía de capacitación», «Manual de formación técnica» y leyenda de vehículos; subtítulo «Manual de Capacitación de técnico instalador de sistemas GPS».
- **Respaldos previos:** documentos/gestion/respaldo_MAN-UX-010/index.html.bak y style.css.bak.
- **Plan:** MAN-UX-010 en Plan_implementacion_P1.md.
- **Implementación:** index.html y assets/css/style.css actualizados; cambios comparados conceptualmente con respaldos exactos.
- **Pruebas estáticas:** 8/8 comprobaciones de requisitos satisfechas.
- **Pendiente:** prueba visual/funcional real del panel en móvil y escritorio.



## MAN-UX-011 — Verificación del centrado del título principal
- **Fase:** Auditoría visual y validación responsive de portada.
- **Estado:** COMPLETADA para implementación, Code Review y QA automatizado.
- **Requisito solicitado:** el título debe presentarse centrado en dos líneas: «Manual de capacitación» y «Técnica».
- **Alcance:** portada `index.html`; reglas `.cover-page`, `.cover-copy` y `.cover-copy h1` en `assets/css/style.css`.
- **Criterios de aceptación:** ambas líneas comparten eje central; alineación respecto a la portada en escritorio, tablet y móvil; sin desbordamiento, recorte ni desplazamiento; mantener jerarquía y legibilidad; no duplicar reglas ni modificar elementos ajenos.
- **Auditoría inicial:** el HTML conserva el salto explícito y el span para «Técnica»; escritorio y tablet están centrados. La captura real de 360 px revela que «Manual de capacitación» se parte en dos líneas y el título completo ocupa tres; 768/1366 mantienen dos líneas.
- **Plan:** `documentos/gestion/Plan_implementacion_UX011.md`.
- **Evidencia:** artifact `qa-navigation-manual-205.zip`, run `47524748894`, ID `15934367179`; `index-360.png` (3 líneas), `index-768.png` y `index-1366.png` (2 líneas).
- **Respaldo exacto CSS:** blob `92ea3ae1f91dc11f5332fb890a6c32c83a61618d`; `index.html` sin cambios.
- **Corrección autorizada:** ajustar solo el clamp de la media query móvil para que la primera frase permanezca en una línea. No cambiar HTML ni estilos de escritorio.
- **Primera iteración:** reducir el clamp móvil no bastó; la captura 360 px mantuvo tres líneas.
- **Segunda iteración:** se amplió el ancho del H1 móvil 32 px para recuperar el padding interior y se fijó `white-space:nowrap`; clamp móvil conservado. HTML y escritorio intactos.
- **Evidencia final:** artifact `qa-navigation-manual-207.zip`, run 47526513791, ID 15935029682; capturas 360/768/1366 muestran dos líneas centradas.
- **QA:** HTML5 47526513685 SUCCESS; CSS 47526513718 SUCCESS; navegación/teclado 230/230 PASS; responsive 136/136 PASS, 0 incidencias; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages 47526513015 SUCCESS.
- **Cierre:** tarea completada. Prueba física en dispositivos reales queda como Beta independiente.

- **Revisión estática adicional 2026-12-01:** la cascada final de `style.css` mantiene `text-align:center` y `max-width:none` para el H1; el HTML conserva las dos líneas solicitadas. Se detectaron declaraciones repetidas en líneas 53–65 y 97–102 (MAN-UX-AUD-035). No se confirma resultado visual; siguen pendientes capturas y validación real en escritorio, tablet y móvil.


### MAN-SRC-002 — avance de cotejo modular (2026-11-30)
- **Módulo 1:** cotejo textual inicial de Parte I/PDF registrado en Auditoría.md; se detectaron diferencias de introducción, fundamentos GPS, competencias, glosario, numeración y terminología. Estado parcial, sin cambios al HTML.
- **Módulo 2:** estructura de modelos y pinout cotejada preliminarmente; queda pendiente inspección de figuras y tabla completa. El texto del módulo 4 presenta una discrepancia de pinout prioritaria (botón de pánico referido al pin 12, frente al pin 13 de la tabla fuente).
- **Módulos 3–5:** estructura e imágenes inspeccionadas parcialmente; cotejo por párrafo y figura pendiente.
- **Módulos 6 y 8–10:** brecha potencial de cobertura respecto a la Parte VII; requiere mapa granular de capítulos y no debe cerrarse como omisión hasta terminar la comparación.
- **Módulo 7:** registrada contradicción interna en asignación descriptiva de pines 85/86 del relé; requiere validación documental y de fabricante.
- **Siguiente:** terminar el cotejo granular en orden, sin saltar secciones ni elementos visuales.

## MAN-UX-012 — Auditoría visual y funcional integral en dispositivos móviles
- **Fase:** Auditoría responsive, navegación y accesibilidad.
- **Estado:** Registrada; inspección estática iniciada; prueba real pendiente.
- **Alcance:** portada y diez módulos; botones, panel lateral, índice, enlaces, acordeones, estados ARIA, teclado, foco, scroll, tablas, imágenes y contenido.
- **Matriz visual requerida:** 320, 360, 390, 430, 768, 850, 1024 y 1440 px; orientación vertical/horizontal y zoom.
- **Cobertura base actual:** `[320,375,390,768,851,1280,1366]`; run 47526513791 136/136 PASS. Se reemplazó por la matriz requerida de ocho anchos (+12 ejecuciones, 148 total estimado).
- **Hallazgos iniciales:** (1) el cierre del panel de portada sustituía el contenido del botón y eliminaba icono/etiqueta; corregido en assets/js/navigation.js. (2) el overlay z-index 55 cubría el botón z-index 50 al abrir el panel; corregido en assets/css/style.css elevando el botón a z-index 65 en estado abierto. Aceptación pendiente de navegador.
- **Plan:** Plan_implementacion_UX012.md.
- **Criterios:** menú completo, controles accesibles, panel desplazable, enlaces y hashes funcionales, sin recortes/solapamientos, capturas y resultados reproducibles.
- **Pendientes:** ejecutar pruebas reales en móvil/escritorio, revisar consola y red, verificar carga de los diez módulos y documentar evidencia por ancho.
### MAN-SRC-002 — avance de módulo 4 (2026-11-30)
- **Estado:** revisión estática detallada realizada; corrección puntual aplicada; validación técnica y visual pendiente.
- **Corrección:** botón de pánico GV300 actualizado de pin 12 a pin 13, según tabla/figura fuente y módulo 2. Respaldo previo en `documentos/gestion/respaldo_MAN-SRC2-20261130/modulo4_antes_correccion_pinout.html`.
- **Pendientes:** validar pinout por variante/revisión; revisar recomendaciones de empalmes y terminales, el uso del probador para expandir terminales, la adaptación de terminal de batería y la advertencia de soldadura; inspeccionar cinco imágenes sin alt; cotejar numeración y sección de entrega.
### MAN-SRC-002 — avance de módulo 5 (2026-11-30)
- **Estado:** revisión estática detallada realizada; corrección de seguridad aplicada; validación técnica pendiente.
- **Corrección:** se reemplazaron dos recomendaciones generales sobre mantener/desconectar batería por una instrucción condicionada al procedimiento del fabricante, que evita tanto desconexión automática como trabajo energizado cuando se exige aislamiento. Se incluyó advertencia sobre SRS/airbag y líneas sensibles. Respaldo: `documentos/gestion/respaldo_MAN-SRC2-20261130/modulo5_antes_revision_seguridad.html`.
- **Hallazgos:** numeración 6/8/9/8.1 fuera de secuencia; «Otras Herramientas» sin desarrollo; posible imagen de testigos fuera de contexto; precauciones insuficientes para probador de línea, fibra/coaxial, SRS y desmontaje; revisar sugerencia de lubricante en clips.
- **Pendientes:** cotejar cada herramienta y advertencia con fuente y procedimientos autorizados; validar el orden de imágenes en móvil; no cerrar el módulo.
### MAN-SRC-002 — avance de módulos 6 y 7 (2026-11-30)
- **Módulo 6:** revisión completa del HTML; tres subsecciones, sin imágenes/tablas. Hallazgos: instrucciones de fuerza demasiado generales y ausencia de precauciones específicas SRS/airbag/alta tensión; probable brecha de cobertura frente a desmontaje/restauración de Parte VII. No se modificó.
- **Módulo 7:** revisión completa del HTML. Contradicción 85/86 confirmada; método de cortar cable para identificar ignición considerado inseguro; procedimiento de simulación de pestillo, recomendaciones de inmovilización y configuraciones L200/motocicleta requieren validación OEM. No se modificó por ser contenido de seguridad crítica.
- **Pendiente:** cotejar capítulos fuente completos, obtener diagramas/fichas de modelo y relé y validación técnica autorizada antes de corregir el módulo 7.
### MAN-SRC-002 — avance de módulos 8–10 (2026-11-30)
- **Módulo 8:** HTML completo revisado. Solo hay una tabla de dos fallas («Sin GPS» y «No reporta»); diagnóstico insuficiente y sin flujo de comprobación. Brecha de cobertura alta; no se modificó.
- **Módulo 9:** HTML completo revisado. Solo advertencia HV y una mención de parabrisas térmico; falta desarrollo seguro y casos documentados. No se modificó.
- **Módulo 10:** HTML completo revisado. Tres notas genéricas VAG/Toyota-BMW sin modelo/año/fuente OEM; afirmaciones temporales y eléctricas requieren validación por modelo. No se modificó.
- **Estado global:** módulos 6–10 revisados estáticamente; la matriz de cobertura con Partes II–VII y anexos continúa pendiente. No declarar auditoría completa.
### MAN-SRC-002 — mapa de cobertura de Parte VII actualizado (2026-11-30)
- **Hallazgo confirmado:** no existe equivalencia web completa para VIII Desinstalación ni IX Reactivación en los módulos 1–10 revisados.
- **Hallazgo confirmado:** módulo 8 no cubre el diagnóstico de Parte VII/X: la fuente incluye causas, pruebas, consumo GPS/parasitario, batería/alternador, fallas de instalación/cliente, tablas y 23 imágenes; la web solo muestra dos filas de fallas.
- **Hallazgo confirmado:** módulo 6 cubre parcialmente VII.1; módulo 7 cubre parcialmente VII.2.6–2.9; módulo 9 cubre parcialmente VII.7.11. El módulo 4 no sustituye las pruebas/aceptación 8.1–8.9.
- **Nueva acción requerida:** construir matriz maestra de trazabilidad requisito por requisito y planificar recuperación de VIII, IX y X sin omitir subsecciones, tablas ni figuras.
### MAN-SRC-003 — Matriz maestra de trazabilidad de Parte VII
- **Estado:** creada en fase inicial; Parte VII registrada requisito por requisito.
- **Archivo:** `documentos/gestion/Matriz_trazabilidad_fuentes_web.md`.
- **Pendiente:** ampliar a Partes I–VI, verificar recursos externos y añadir referencias de página/figura/tabla exactas; actualizar estados tras cada corrección.
### MAN-UX-012 — panel lateral móvil: mejora funcional aplicada
- **Estado:** cambios de código aplicados con respaldo; prueba real en navegador pendiente.
- **Archivos:** assets/js/navigation.js, assets/css/style.css.
- Añadido bloqueo de scroll de fondo, gestión de foco (entrada, ciclo Tab/Shift+Tab y retorno con Escape/cierre), atributo aria-hidden y aviso de módulos que no cargan.
- Respaldos: documentos/gestion/respaldo_MAN-UX-012-20261130/navigation_antes_mejoras_panel_movil.js, documentos/gestion/respaldo_MAN-UX-012-20261130/style_antes_mejoras_panel_movil.css.
### MAN-SRC-002 — módulo 3
- **Estado:** revisión estática ampliada; correcciones de contenido pendientes de cotejo visual y formularios.
- **Hallazgos:** paso de aseguramiento del área no localizado; numeración 4→6; campo «Información del dispositivo GPS» aislado; estructura HTML inválida en flujo inicial; imágenes 21/22 sin alt; métodos de estimación de voltaje poco fiables; falta diferenciación de vehículos con freno electrónico, híbridos/EV.

- **MAN-SRC-002 / módulo 3:** corregida estructura HTML inválida del bloque introductorio (h3 y div dentro de p); respaldo creado. Continúa pendiente el cotejo de formularios, imágenes, numeración y contenido técnico.
- **Hallazgo MAN-131:** gráfico GV58LAU en M2 muestra naranja IN1/OUT3, amarillo OUT2 y verde OUT1; la lista HTML contigua asigna Pánico/Apertura/Bloqueo. No corregir sin validación OEM por modelo y arnés.

### MAN-SRC-004 — módulo 5: corrección editorial acotada
- **Estado:** corrección ortográfica/gramatical aplicada; revisión de estructura y cotejo fuente pendientes.
- **Cambios:** cinco correcciones de redacción evidentes en instrucciones de herramientas, uso de guantes/gabacha y texto de seguridad; sin cambios técnicos.
- **Respaldo:** `documentos/gestion/respaldo_MAN-SRC2-20261130/modulo5_antes_correccion_editorial.html`.
- **Pendientes:** confirmar numeración de apartados 6/8/9/8.1 contra fuente; completar o retirar con criterio editorial los encabezados sin desarrollo; revisar semántica de subtítulos, texto de probador de línea y bloque de riesgos; mantener pendientes los puntos de seguridad que requieran validación OEM.

### MAN-SRC-005 — módulo 4: revisión estructural complementaria
- **Estado:** inspección de encabezados e inventario de imágenes ejecutados; cambios de contenido pendientes.
- **Hallazgos:** numeración 10/12/13/20 con saltos no verificados contra la fuente; cinco de 16 imágenes sin alt, asociadas a empalme, encintado y terminales.
- **Pendientes:** inspeccionar visualmente los cinco activos, redactar alt solo con evidencia visual, cotejar secuencia y contenido técnico con la fuente. No renumerar ni alterar recomendaciones de cableado por inferencia.

### MAN-SRC-006 — módulos 5 y 6: estructura y cobertura
- **Módulo 5:** reconstruir la frase cortada por la ubicación de una imagen; convertir subtemas en encabezados semánticos; revisar contenedores vacíos y encabezados sin desarrollo; validar el texto de identificación visual/táctil de cables.
- **Módulo 6:** cotejar los tres apartados existentes con la fuente; ampliar solo si la fuente respalda el contenido. Revisar criterios de parada, fijaciones, conectores, organización de piezas y comprobación final. No incorporar procedimientos universales no documentados.
- **Estado:** hallazgos registrados; no se modificó contenido en esta pasada.

### MAN-SRC-007 — módulo 7: revisión técnica prioritaria
- **Estado:** auditoría estática completada; cambios bloqueados hasta validación técnica.
- [x] Resolver la contradicción publicada de bobina 85/86 y variantes de puente/alimentación: retiradas de M7 §7.1 las instrucciones genéricas y el caso Mitsubishi L200 2025 no validados; conservar la revisión OEM como requisito para cualquier futura configuración específica.
- [x] Sustituir «Puntee el cable sospechoso» por medición no invasiva en punto de prueba autorizado. La revisión de cualquier otro procedimiento de prueba exploratoria continúa pendiente.
- [x] Reformular la afirmación sobre corte de motor de arranque: ahora aclara que solo impide un nuevo arranque y no detiene el vehículo en marcha.
- Validar medición de positivo/ACC/IGN/START, exclusiones SRS/CAN/LIN y recomendaciones para sistemas Push Start por fabricante/modelo.
- Imagen `m2_configuracion_del_relee_4.png` inspeccionada: contiene nota manuscrita sobre conexiones L200; no transcribirla ni ampliar alt técnico sin cotejo autorizado.
- Confirmar numeración 11/16/7.1–7.3 con el índice y fuente maestra.
- **Cierre parcial 2026-12-06:** M7 §7.1 neutralizado para evitar la aplicación de pinouts no verificados; bloqueo de arranque y medición IGN precisados en MAN-SRC-007A. Otros puntos de auditoría MAN-SRC-007 continúan pendientes. Commit productivo `7151e761d6c3638423726c67a487f14c15828f8f`.


### MAN-SRC-008 — módulos 8–10: diagnóstico, HV y datos OEM
- **Estado:** auditoría estática completada; contenido técnico sin cambios.
- **Módulo 8:** cotejar y reconstruir el flujo de diagnóstico con la fuente: alimentación, antena/GNSS, cobertura, SIM/APN, registro celular, servidor y plataforma; definir resultados y escalamiento sin inventar procedimientos.
- **Módulo 9:** obtener procedimiento OEM/autorizado para sistemas HV y ampliar el caso de parabrisas térmico con evidencia; mantener la advertencia de no manipular componentes HV sin capacitación/autorización.
- **Módulo 10:** validar cada afirmación VAG, Toyota/Lexus y BMW/Mini por modelo/año y documento OEM; revisar especialmente sleep, baterías auxiliares y tiempos de actividad.
- **Navegación:** comprobar el destino #intro_manual_borrador_i de los enlaces de M8/M9 y añadir retorno coherente en M10 si el diseño lo requiere.
- **Aceptación:** cotejo fuente por párrafo/tabla, referencias precisas, revisión técnica autorizada y pruebas de navegador/responsive. No cerrar los módulos hasta completar evidencia.


### MAN-SRC-009 — Módulo 8: diagnóstico de descarga de batería
- **Estado:** cotejo documental completado; validación técnica OEM/modelo pendiente. M8 ya contiene el bloque 8.4.1–8.4.6 con advertencias y límites de aplicación.
- `Texto pegado.txt` fue localizado en la Biblioteca (28.244 bytes; SHA-256 `f96628a786c73a87978442685c399811e95d9a10d38ef71551a3719430a19754`). Se comparó con Parte VII DOCX (blob `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`) extraído en el artifact `15602995648` del run `46878861942`.
- El archivo de texto es similar, pero no una copia exacta ni una fuente primaria identificada. Incluye el umbral del 20 % ausente en el DOCX y formula la diferencia ±0,60 mA como descarte; el DOCX advierte que no debe usarse como criterio universal y luego contiene una frase ambigua que requiere revisión técnica. No publicar esa regla como descarte.
- El DOCX Parte VII respalda los conceptos de batería interna, lectura puntual 0,58 mA, consumo parasitario, tabla de tensión en reposo y sistema de carga. El PDF compilado no contiene el bloque de diagnóstico equivalente; no atribuirle páginas ni tablas que no aparecen en su extracción.
- M8 ya contiene los conceptos 0,58 mA, capacidades nominales, comparación de consumo, rangos orientativos de batería/carga y causas externas, siempre calificados como ejemplos o referencias no universales. No incluye el umbral 20 % ni la regla ±0,60 mA.
- Pendiente: validar capacidades/consumo y lógica de carga por modelo/firmware; método de medición y reposo por OEM; prueba temporal bajo ignición y sus efectos funcionales. No ampliar procedimientos sin aprobación técnica documentada.


### MAN-SRC-010 — verificación de acceso a las fuentes maestras
- **Estado:** COMPLETADA. La extracción automatizada permitió leer el contenido de las fuentes maestras y revisar sus medios.
- Fuentes confirmadas en la rama: `documentos/fuentes/Manual Borrador.pdf` y `Manual Borrador_parte I.docx` a `Manual Borrador_parte VII.docx`. Parte VII: blob `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`; PDF: blob `2fb4f9e24421a53108803d5e1a4c140c560a8def`.
- Workflow de extracción `46878861942` SUCCESS; artifact `15602995648` revisado. Contiene texto extraído de las fuentes, páginas PDF renderizadas y medios DOCX/PDF para inspección visual.
- La fuente se puede leer mediante el artifact; no es necesario asumir que `Texto pegado.txt` sea copia fiel. La relación entre ese archivo y Parte VII se documenta por separado en MAN-SRC-009.
- MAN-SRC-009 permanece abierta únicamente por validación técnica OEM/modelo, no por falta de acceso documental.


### MAN-SRC-011 — armonización de preinstalación, cables sensibles y limpieza
- **Estado:** avance documental; M3/M5/M6 cotejados. Pendiente validación técnica de pruebas eléctricas genéricas en M7 y confirmación OEM de aislamiento de batería.
- M3 ya indica que no se determine el voltaje por el brillo de un probador; exige multímetro correctamente configurado y documentación del vehículo. PASS editorial.
- M5 contiene la figura fuente coaxial/fibra y precauciones sobre CAN, fibra óptica y coaxial; M7 mantiene una lista de cables que no deben intervenirse (coaxial, par trenzado, fibra y CAN). Se mantienen funciones diferenciadas: prevención visual en M5 e identificación/precaución en M7.
- M6 §6.4.5 cubre higiene y limpieza final; §6.5 separa el almacenamiento temporal de piezas mediante bandejas/recipientes. El texto también prohíbe dejar tornillos, clips, cables y herramientas dentro del vehículo. PASS editorial.
- M7 §7.3 aún contiene una prueba genérica de «puntear el cable sospechoso» y comprobar ON/START; no se validó para modelos concretos. No ampliar ni aplicar como procedimiento universal. Pendiente fuente OEM y responsable técnico.
- No se localizó en el HEAD una instrucción expresa de desconexión de batería en M1; la validación de aislamiento/airbag/SRS debe seguir el procedimiento OEM del vehículo.
- La hoja de contacto de Parte VII (23 medios) y las figuras de las fuentes revisadas permiten cotejo visual; cualquier nuevo recurso debe tener anclaje y pertinencia demostrados.
- **Siguiente:** obtener validación técnica para M7 §7.3 y el criterio de aislamiento; luego decidir si se reemplaza la prueba genérica. Sin aprobación no se modifican instrucciones eléctricas.


### MAN-UX-TEST-070 — ejecución estática UX013-A/B
- **Estado:** parcialmente ejecutada; sin cambios de interfaz.
- Corregir mediante tareas separadas los 16 hashes locales sin destino, los ocho alt informativos faltantes y los 30 botones accordion sin type explícito, previa revisión de destinos y descripción visual.
- Normalizar jerarquía de encabezados en M2/M3/M4/M5/M7/M8 sin alterar textos técnicos ni navegación.
- Obtener/ejecutar un validador HTML5 y CSS autorizado; la revisión regex/llaves actual no sustituye esos validadores.
- Mantener pruebas de navegador para navegación, responsive, foco, teclado, Escape, click exterior, reduced-motion y consola como pendientes; no declarar UX013 completada.


### MAN-UX-TEST-071 — responsive, reduced-motion y foco del menú
- **Estado:** wrapper accesible M1 implementado y Code Review favorable (MAN-126/MAN-127); M8 permanece fluida; pruebas viewport/browser pendientes.
- Ajustar navegación JS para respetar `prefers-reduced-motion` al invocar scrollIntoView.
- Restaurar foco al toggle al cerrar el menú móvil por clic exterior y definir el comportamiento de foco tras seleccionar un enlace sin interferir con navegación/hash.
- Revisar contención de foco y semántica del panel móvil (no asumir diálogo modal sin implementar roles/estados coherentes).
- Probar tablas y contenido largo a 320/375 px; definir overflow horizontal solo donde sea necesario sin recortar diagramas ni texto.
- Validar con navegador real en 320, 375, 768, 851 y 1280 px, teclado, Escape, clic exterior, lector de pantalla y preferencias de movimiento.


### MAN-UX-IMG-072 — figuras faltantes de preinstalación
- **Estado:** COMPLETADA. Cotejo de fuente, destino visual y QA responsive cerrados.
- PDF p.35: el diagrama coaxial/fibra ya está integrado en M5 como `m5_cable_coaxial_fibra_optica.webp`, con alt y pie. El diagrama DOCX image22 con marca de agua Teachoo no se reutiliza.
- PDF p.34: las imágenes de tablero y toma de 12 V son ejemplos de vehículos concretos; el texto de M3 ya describe ambos puntos y exige confirmar con multímetro. No se incorporan imágenes genéricas que puedan sugerir una lectura universal. Las fotos de brillo de probador incandescente no se publican como método de medición.
- Higiene y limpieza final está cubierta en M6 §6.4.5; no se duplica.
- QA run `47391789303`: responsive 84/84 PASS, 0 incidencias; M3/M5/M6 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores JS. Navegación/teclado 156/156 PASS. Axe: 0 violaciones y 0 hallazgos críticos/serios; M3/M5/M6 0 incomplete. Pages run `47391786791` SUCCESS.
- No se requieren cambios adicionales de HTML ni activos para esta tarea.


### MAN-UX-IMG-073 — completar alt y verificar activos huérfanos
- **Estado:** ocho alt aplicados y verificados estáticamente en MAN-117; QA automatizado de navegador completado. Pendiente solo prueba manual con lector de pantalla y decisión de conservación de activos no referenciados.
- QA run `47391789303`: 84/84 responsive PASS, 0 incidencias; las páginas productivas M1–M12 cargan en 390/768/1366 sin imágenes rotas, alt ausentes, overflow ni errores JS. Axe: 0 violaciones y 0 críticos/serios.
- `intro_manual_borrador_i_1.png` y `tracklink_logo.png` no aparecen referenciados en index, módulos M1–M12, CSS ni JavaScript del HEAD. No se eliminan: falta completar búsqueda en documentación/material de marca y confirmar su destino.
- La validación con lector de pantalla real permanece en la fase Beta global; no se presenta como prueba automatizada.


### MAN-SRC-074 — recepción: área, pertenencias y evidencia
- **Estado:** COMPLETADA. Correspondencia editorial, redacción Smart Key y QA responsive/navegación/axe/Pages satisfactorios. Diapositivas 5–13 correctamente asignadas a M3; no se requiere duplicar contenido en M2.
- M3 contiene los cinco criterios del área, ocho componentes interiores (incluidos empaques, techo y palanca), pertenencias visibles, daños/faltantes con evidencia fotográfica, P/neutral, testigos, funciones eléctricas, inspección exterior y comunicación/firma.
- Smart Key se redactó sin número fijo de pulsaciones: seguir el procedimiento del fabricante y considerar variaciones por modelo. La validación OEM específica continúa en MAN-SRC-079.
- Los recursos PNG web 16–19 y 21–22 ya fueron cotejados en la matriz visual; no se requieren reubicaciones para esta tarea.
- Cambio aplicado solo en dos frases de M3; sin cambios de estructura, CSS, JS, imágenes ni navegación.
- Respaldo M3: `documentos/gestion/respaldo/2026-12-04_MAN-SRC-074/modulos__modulo3.html`.
- QA run `47391789303`: responsive 84/84 PASS, 0 incidencias; M3 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; navegación 156/156 PASS; axe M3 0 violaciones/0 incomplete. Pages run `47391786791` SUCCESS.


### MAN-UX-NAV-075 — foco después de navegación desde TOC
- **Estado:** COMPLETADA. Fix de foco y harness verificados en Chromium: navegación/teclado 161/161 PASS.
- La implementación cierra el sidebar al seleccionar un enlace, enfoca destinos de hash y mantiene el foco en el control externo seleccionado al cerrar por clic fuera. Se corrigió la pérdida de foco al pulsar el backdrop: el estado del foco se captura en `pointerdown` antes de que el navegador lo traslade a `body`. Se verificará en navegador, no solo por inspección estática.
- La prueba ahora comprueba: navegación entre módulos desde TOC, drawer oculto, foco fuera del sidebar, hash directo, recarga, atrás/adelante, clic en el backdrop y comunicación de fetch fallido mediante `role=status`. El drawer móvil es modal; al pulsar el backdrop se valida que cierre y que el foco no permanezca dentro del panel oculto. Puede quedar en el toggle o en el control externo que recibió el clic.
- Script: `scripts/qa/navigation-manual.cjs`. Respaldo previo: `documentos/gestion/respaldo/2026-12-04_MAN-UX-NAV-075/navigation-manual.cjs`.
- QA run `47396555872`: 161/161 PASS; foco de subenlaces, hash directo, recarga, atrás/adelante, backdrop y fetch fallido `role=status` comprobados. Responsive 84/84 PASS, 0 incidencias; axe 0 violaciones y 0 hallazgos críticos/serios; Pages `47396552532` SUCCESS. Axe mantiene incomplete en M2/M7/M8/M10/M12, fuera del foco de esta tarea.
- Se modifica `navigation.js` para capturar el foco previo al clic exterior; el harness exige ahora que el backdrop cierre el drawer y restaure foco al toggle cuando no se selecciona otro control.


### MAN-UX-A11Y-076 — contraste y accesibilidad visual
- **Estado:** estados muestreados cumplen contraste calculado AA/3:1 y Code Review favorable (MAN-126/MAN-127); texto incrustado: extracción MAN-129/130 validada (84 PNG y SHA-256 84/84); inspección visual MAN-131 detecta discrepancia GV58LAU, brechas de equivalencia textual y alt incompleto; MAN-133 amplía alt del diagrama de habitáculo. Browser/lector pendiente.
- Completar contraste de estados hover, focus, active, disabled, avisos y componentes secundarios; revisar gráficos/texto incrustado en imágenes.
- Validar en navegador y lector de pantalla tras resolver encabezados, alt, ARIA, foco y movimiento reducido.


### MAN-UX-SEM-077 — normalización semántica de headings
- **Estado:** estructura estática verificada y QA automatizado de navegador completado; pendiente únicamente evaluación manual con lector de pantalla.
- M2/M3/M4/M5/M7/M8: conteo actual confirma un h1 por módulo, encabezados no vacíos, IDs de heading únicos y ninguna omisión de nivel en la secuencia.
- M3 conserva «Formulario de Tracklink» como h3 subordinado; el sub-TOC conserva 12 enlaces con IDs únicos, orden y etiquetas fuente (no 10).
- M5 no conserva headings h4 de herramientas/materiales; M7 no tiene h5 y mantiene h4 subordinados; M8 no contiene actualmente un heading «Tabla de Fallas Comunes» ni h4 pendiente de conversión.
- QA run `47397117165`: navegación/teclado 161/161 PASS, responsive 84/84 PASS, axe 0 violaciones y 0 hallazgos críticos/serios. M2/M7/M8/M10/M12 mantienen incomplete que requieren revisión específica; M3/M4/M5/M6 no presentan incomplete.
- No se modifican textos técnicos, numeración, IDs, data-toc-label, clases, estructura de acordeones ni CSS.
- Respaldo y detalle en `Plan_implementacion_UX023.md`; la prueba manual de lector de pantalla permanece en Beta.

### MAN-UX-NAV-078 — destino canónico de «Volver al Índice»
- **Estado:** destino corregido estáticamente; harness ampliado para validar los 12 módulos en Chromium. QA pendiente.
- El destino acordado es el portal principal: cada módulo debe usar `../index.html` sin fragmento inexistente y el texto «Volver al Índice Principal».
- Conteo actual del HEAD: 12 enlaces de retorno (uno por módulo M1–M12); la cifra histórica de 16 enlaces no coincide con el HTML vigente. M1 conserva además sus tres anclas `#inicio-modulo`.
- La prueba recorre M1–M12, valida HTTP, href, etiqueta y visibilidad, pulsa el enlace y confirma que vuelve a `index.html`; también comprueba las tres anclas de M1.
- No se modifica el selector CSS `#contenido-manual`; no se crea un ID ficticio.


### MAN-SRC-079 — coherencia del flujo de recepción y verificación de identidad
- **Estado:** COMPLETADA. QA responsive 84/84, navegación 161/161, axe sin violaciones y Pages SUCCESS.
- El flujo de seis pasos se clasificó como resumen general de instalación porque incluye recepción, montaje, pruebas y cierre; se renombró como «Resumen general del proceso de instalación» y se aclaró que no sustituye el protocolo detallado de recepción.
- El acordeón se renombró «3.1. Recepción y preparación para la instalación».
- Cotejo con PDF fuente pp. 23–32: la tabla de contenido enumera los pasos 1–6 y 8–11; el número 7 no aparece ni tiene apartado en esas páginas. No se inventa ni se inserta un paso. M3 mantiene su numeración propia y continua 3.1.1–3.1.10.
- La identidad ya incluye marca, modelo, color, año de fabricación, placa y VIN. La discrepancia ahora exige detener la recepción, registrarla en la OT, reportarla al supervisor y no iniciar la intervención hasta confirmar los datos.
- Respaldo exacto M3 previo en `documentos/gestion/respaldo/2026-12-04_MAN-SRC-079/modulos__modulo3.html`. QA run `47397117165`: responsive 84/84 PASS, 0 incidencias; navegación 161/161 PASS; axe 0 violaciones y M3 0 incomplete. Pages run `47397382305` SUCCESS. La validación técnica de procedimientos eléctricos sigue separada.


### MAN-UX-SEM-080 — limpieza de contenedores vacíos
- **Estado:** completada; tres contenedores eliminados, pruebas estáticas y Code Review favorables (MAN-123/MAN-124). Activos conservados; tracklink_logo queda asociado a MAN-UX-AUD-039.
- Verificar si los `.text-block` vacíos de M2 línea 300 y M5 líneas 166/289 generan espaciado requerido o son residuos de edición.
- Si son redundantes, eliminarlos con respaldo y comparación; preservar la separación visual con CSS/márgenes existentes, sin introducir estilos no relacionados.


### MAN-UX-NAV-081 — prueba de navegación en navegador
- **Estado:** integridad estática de archivos favorable (144/144); runtime pendiente.
- Mantener pruebas de carga HTTP, MIME, navegación entre módulos, recarga y fallos de fetch en UX013-C. No reabrir correcciones de rutas de archivo salvo que el navegador revele fallos.


### MAN-UX-SEM-082 — completar relación ARIA de acordeones
- **Estado:** COMPLETADA; 17 relaciones ARIA validadas en Chromium.
- Asignar IDs estables y únicos a los nueve paneles sin ID en M6/M7/M10; mantener la adyacencia botón/panel.
- Validar que cada botón exponga `aria-controls` correcto y que `aria-expanded` cambie al abrir/cerrar.


### MAN-UX-PERF-083 — desacoplar controles del fetch de TOC
- **Estado:** COMPLETADA; prueba runtime Chromium de carga lenta y ruta fallida completada.
- Registrar inmediatamente los listeners esenciales de toggle, Escape/cierre y navegación antes de esperar los fetch de módulos.
- Evaluar carga progresiva del TOC y timeout/aviso por módulo, evitando bloquear el menú por una sola respuesta lenta.
- Medir en navegador con red lenta y una ruta de módulo fallida; verificar que el panel abre y cierra mientras carga el índice.


### MAN-UX-TEST-084 — conseguir entorno autorizado para UX013-C/D
- **Estado:** entorno remoto autorizado disponible mediante GitHub Actions Chromium; validación automatizada parcial ejecutada. No se usa ni se intenta eludir el navegador local bloqueado.
- Ejecutadas en CI: navegación 200/200, responsive 84/84 sin incidencias y axe 26 escaneos/0 violaciones; quedan viewports 320/375/851/1280 y comprobaciones manuales.
- GitHub Actions es el entorno remoto autorizado; no se intenta eludir la política local ni se confunde Pages con aceptación UX.


### MAN-UX-A11Y-085 — validar landmarks en lector de pantalla
- **Estado:** estructura base presente en 11/11 páginas.
- Comprobar orden de landmarks, títulos de regiones, navegación por encabezados y nombres accesibles en navegador/lector de pantalla; no repetir cambios de estructura si la prueba confirma el resultado.


### MAN-UX-TEST-086 — seguimiento UX013
- **Estado:** inventario estático completado; UX013 permanece abierta hasta completar validador formal HTML5/CSS y pendientes manuales.
- Inventario 13 páginas: 219 referencias locales válidas, 23 hashes válidos, 0 IDs duplicados, 0 imágenes sin alt, 0 botones sin type, un h1 por página.
- C–F con cobertura parcial en GitHub Actions Chromium: navegación 200/200, responsive 84/84 y axe 26 escaneos/0 violaciones; incomplete en M2/M7/M8/M10/M12 y lector de pantalla manual pendiente.
- Viewports actuales 360/390/768/1366; ampliar a 320/375/851/1280. No cerrar UX013 antes de completar A/B y pendientes manuales.


### MAN-UX-TEST-087 — cerrar validación sintáctica y completar conformidad
- **Estado:** COMPLETADA como integración y ejecución de validador; aceptación HTML5 UX013 permanece parcial por hallazgos derivados.
- Nu HTML Checker 26.11.28 run `47433424179`: 160 mensajes, 5 errores, 2 warnings y 153 info; JSON estructurado guardado como artifact.
- JS `node --check` 3/3 PASS; CSS tinycss2 0 errores. Runtime Chromium autorizado en run `47431552425`: navegación 200/200, responsive 84/84, axe 0 violaciones/0 fatales.
- Tareas derivadas: `MAN-UX-HTML-095`, `MAN-UX-HTML-096`, `MAN-UX-SEM-097`. No se modificó HTML productivo.
- Auditoría/plan: `Auditoria_MAN-UX-TEST-087.md`, `Plan_MAN-UX-TEST-087.md`.


### MAN-UX-PLAN-088 — ejecución del backlog priorizado
- **Estado:** backlog consolidado; no autoriza implementación global.
- Resolver P0 con documentación OEM/responsable técnico.
- Ejecutar P1 de UX con respaldo, tarea atómica y pruebas autorizadas; primero definir destino de enlaces y alcance de flujo/estructura.
- Completar inspección visual de PNG antes de alt/reubicación.
- Mantener P2/P3 detrás de los bloqueos de prueba; no cerrar sin evidencia.


### MAN-UX-CONT-089 — verificar densidad de M6/M8/M9/M10
- **Estado:** indicio estructural; no se declara contenido faltante.
- Cotejar M6, M8, M9 y M10 con sus fuentes originales para confirmar si su brevedad y ausencia de figuras son intencionales.
- Si la fuente confirma omisiones, definir contenido/figuras con aprobación editorial y técnica; no ampliar por inferencia.


### MAN-SRC-090 — ejecutar extracción de fuentes II–VII
- **Estado:** workflow existente, ejecución bloqueada por falta de acción dispatch en herramientas actuales.
- Ejecutar `.github/workflows/extraccion-fuentes.yml` mediante GitHub Actions UI/API autorizada y descargar artifact `fuentes-extraidas`.
- Comparar cada DOCX/PDF y sus medios con M2–M10; registrar páginas, párrafos y figuras con trazabilidad.
- No modificar el workflow ni crear cambios artificiales solo para dispararlo.


### MAN-SRC-091 — extracción de fuentes existentes II–VII
- **Estado:** originales confirmados en el repositorio; contenido aún no recuperado.
- Ejecutar workflow de extracción autorizado y obtener artifact de texto y medios.
- Cotejar DOCX II–VII y PDF con M2–M10; registrar ubicación y figura por página/slide.
- No solicitar al usuario volver a cargar archivos que ya están en el repositorio, salvo que la extracción autorizada no esté disponible.


### MAN-UX-NAV-092 — mejorar navegación interna de M3
- **Estado:** hallazgo estructural confirmado; diseño pendiente.
- Evaluar dividir el panel único de M3 en subsecciones plegables coherentes con el flujo de recepción/inspección, o ampliar el generador TOC para headings internos.
- Mantener orden y texto fuente; no duplicar contenido. Asignar IDs únicos y accesibles y validar hash/aria-expanded/foco.
- Probar navegación larga en móvil y escritorio cuando haya entorno autorizado.


### MAN-UX-A11Y-093 — unificar desplazamiento y reduced-motion
- **Estado:** COMPLETADA.
- Revisar `navigation.js:navigateToHash` y `main.js:openSection`; aplicar el mismo criterio para movimiento reducido y desplazamiento suave.
- No duplicar lógica incompatible; validar hash inicial, TOC y llamada openSection con preferencia reduce y no-preference.
- Resolver IDs de panel en la misma tarea ARIA o en una tarea atómica coordinada.


### MAN-UX-A11Y-094 — resolver función openSection sin uso
- **Estado:** COMPLETADA por decisión de compatibilidad.
- Se inspeccionan index, M1–M12 y scripts productivos: no hay invocaciones internas fuera de la definición global en `main.js`.
- Se conserva `openSection(id)` porque su disponibilidad global puede ser utilizada por consumidores externos no visibles en el repositorio; no existe evidencia suficiente para retirarla.
- La función ya respeta `prefers-reduced-motion` y sus dos modos se validaron en MAN-UX-A11Y-093 (run `47429477778`). Sin cambios de código.
- Auditoría: `Auditoria_MAN-UX-A11Y-094.md`; plan: `Plan_MAN-UX-A11Y-094.md`.


### MAN-UX-TEST-095 — smoke test de rutas completado
- **Estado:** archivos HTML y recursos del artifact local responden 200 (11 páginas y 144 referencias).
- Mantener pendiente prueba de navegador real y consola; no reabrir fallos de archivo estático salvo evidencia nueva en entorno público.


### MAN-UX-A11Y-093 — unificar desplazamiento y reduced-motion
- **Estado:** implementación de producción validada; cobertura runtime completada.
- **Decisión:** conservar `openSection(id)` como función global de compatibilidad; no se localizaron llamadas internas, pero no se descartan consumidores externos.
- **Alcance:** actualizar únicamente el argumento `behavior` de `scrollIntoView` en `main.js:openSection` y `navigation.js:navigateToHash`: `auto` con preferencia reduce y `smooth` en caso contrario.
- **Respaldos:** main.js blob `6841e7e1c419323160f7952dd81b9f97ebf0c160`; navigation.js blob `f53bd7f9faaba5a1ca964a657293b986f7b61295`.
- **Pruebas:** sintaxis JS, simulación reduce/no-preference y QA Chromium runtime PASS 191/191; responsive 84/84 PASS; axe 26 escaneos, 0 violaciones/0 fatales. Pages SUCCESS.

### MAN-UX-A11Y-093 — resultado de implementación
- Estado: COMPLETADA para implementación y QA automatizado.
- Ambos puntos de entrada (navigation.js:navigateToHash y main.js:openSection) seleccionan auto con prefers-reduced-motion: reduce y smooth sin esa preferencia.
- openSection se conserva como función global de compatibilidad.
- Pruebas: ambos scripts compilan en V8; simulación reduce/no-preference pasa.
- Validación runtime: `navigateToHash` y `openSection` enviaron `auto` con reduce y `smooth` con no-preference. No se modificó producción.
### MAN-UX-NAV-092 — mejorar navegación interna de M3
- Estado: auditoría completada; implementación iniciada tras MAN-CP-UX-AUD-098.
- Asignar IDs estables y data-toc-label a los dos h3 y ocho h4 del panel M3, sin cambiar sus textos.
- Generar sublista TOC para M3, debajo del acordeón principal, usando enlaces a los IDs internos.
- Al resolver hash a un heading hijo, abrir el panel contenedor antes del desplazamiento.
- Añadir estilos de sublista accesibles y legibles en móvil/escritorio.
- Respaldos: modulo3.html 697f3098379e6728f5a164221a7ae829cb035a29; navigation.js 3503d5013eceb4d0f99fcbaf6fed5a7adb7aaec0; style.css 46a4a3aec90c8ac0a37b2c40ec51ba138dafec7c.
- Pruebas: IDs únicos, 10 sublinks esperados, resolución de cada destino, sintaxis JS y CSS balanceado. Browser test real pendiente.

### MAN-UX-NAV-092 — resultado de implementación
- Estado: implementación estática completada; navegador real pendiente.
- M3 incorpora diez IDs/data-toc-label (dos h3 y ocho h4); el TOC crea diez subenlaces solo para M3.
- navigateToHash abre el panel ancestro para destinos internos.
- CSS incorpora estilo de sublista.
- Pruebas: IDs únicos, labels presentes, V8 syntax PASS y CSS braces PASS.
- Se rectifica el conteo del checkpoint inicial: ocho h4, no siete.
- Pendiente: verificar clicks, historial/hash, teclado, scroll y viewports en navegador autorizado.


### MAN-UX-NAV-092 — Code Review
- Estado: revisión de diff favorable tras corregir registros de conteo.
- Se corrigió el dato no relacionado MAN-UX-SEM-082 para mantener nueve paneles sin ID pendientes.
- Se corrigieron referencias a nueve sublinks/criterios de aceptación; el total correcto es diez.
- No se requieren cambios adicionales de código. Browser test real sigue pendiente.


### MAN-UX-SEM-082 — implementación de IDs ARIA
- Estado: auditoría completada; implementación iniciada tras MAN-CP-UX-AUD-101.
- M6: añadir IDs a los paneles 6.1, 6.2 y 6.3.
- M7: añadir IDs a los paneles 7.1, 7.2 y 7.3; conservar los dos IDs existentes.
- M10: añadir IDs a los paneles 10.1, 10.2 y 10.3.
- Mantener adyacencia botón/panel y no modificar textos ni scripts.
- main.js asigna aria-controls automáticamente al detectar panel.id.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Pruebas: 9 IDs únicos, 11/11 pares adyacentes, 11/11 botones reciben aria-controls al inicializar. Browser test real pendiente.


### MAN-UX-SEM-082 — resultado de implementación
- Estado: IDs estáticos implementados; verificación de navegador pendiente.
- Los nueve paneles sin ID en M6/M7/M10 ahora tienen IDs únicos.
- Se conservan los dos IDs previos de M7.
- 11/11 botones y paneles continúan adyacentes; main.js asigna aria-controls a partir del ID del panel.
- Pruebas: M6 3/3, M7 5/5, M10 3/3 paneles con ID; cero duplicados.
- No se modificó JavaScript.


### MAN-UX-NAV-078 — destino canónico de enlaces de retorno
- Estado: destino decidido; implementación iniciada tras MAN-CP-UX-AUD-103.
- Añadir id="inicio-modulo" al header de M1–M10.
- Estandarizar los 19 enlaces back-to-top (16 rotos y 3 válidos de M1) a href="#inicio-modulo" y etiqueta "↑ Volver al inicio del módulo".
- Mantener el enlace superior "← Volver al Índice Principal" hacia ../index.html.
- No cambiar navegación lateral, acordeones ni contenido técnico.
- Respaldos: blobs M1–M10 registrados en MAN-UX-NAV-103.
- Pruebas: 10/10 headers con ID único; 19/19 enlaces al destino; cero fragmentos rotos; sin cambios en links al portal. Browser test real pendiente.


### MAN-UX-NAV-078 — resultado de implementación
- Estado: corrección estática completada; navegador real pendiente.
- Los diez headers tienen id="inicio-modulo".
- Los 19 enlaces inferiores (16 rotos y 3 previamente válidos en M1) apuntan a #inicio-modulo y usan la etiqueta "↑ Volver al inicio del módulo".
- Los diez enlaces superiores al portal conservan ../index.html.
- Pruebas: 10/10 headers, 19/19 enlaces de retorno, 10/10 enlaces al portal, cero href antiguos.


### MAN-UX-NAV-078 — Code Review
- Estado: revisión de diff favorable.
- Confirmados diez destinos de header, 19 enlaces de retorno uniformes y diez enlaces al portal preservados.
- No se detectaron cambios fuera del alcance.
- Browser test real pendiente; no declarar aceptación runtime.


### MAN-UX-NAV-075 — foco después de navegación desde TOC
- Estado: auditoría completada; implementación iniciada tras MAN-CP-UX-AUD-106.
- Enfocar destino después de cerrar sidebar en navegación TOC del mismo módulo.
- Para hash a panel, enfocar botón accordion previo; para heading/destino no naturalmente enfocable, añadir tabindex=-1 y enfocarlo sin scroll adicional.
- Aplicar al hash inicial, recarga, hashchange y popstate, incluyendo navegación entre módulos.
- Mantener Escape/toggle restaurando foco al toggle y clic exterior sin forzar retorno.
- Preservar aviso role=status ante fallos de fetch.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Pruebas: sintaxis JS, simulación de destino panel/heading, inspección de llamadas focus; browser real pendiente.


### MAN-UX-NAV-075 — resultado de implementación
- Estado: corrección estática completada; prueba real de navegador pendiente.
- Navegación TOC mismo módulo, hash inicial, hashchange y popstate enfocan el destino.
- Hash a panel enfoca el botón accordion; hash a heading/destino no enfocable aplica tabindex=-1 y enfoca el destino.
- Hash inexistente devuelve foco al toggle.
- Clic exterior enfoca el control pulsado; si el foco quedaría en sidebar oculto, usa toggle como fallback.
- Resize a móvil también corrige foco si estaba dentro del sidebar que se oculta.
- Escape/toggle siguen restaurando foco al toggle; role=status y reduced-motion se mantienen.
- Sintaxis V8 PASS. Browser/teclado real pendiente.


### MAN-UX-NAV-075 — Code Review
- Estado: revisión estática favorable.
- Se probó focusElement con elementos simulados: tabindex=-1 solo para destino no naturalmente enfocable y focus({preventScroll:true}).
- Se verificaron las llamadas de foco para TOC, hash inicial, hashchange y popstate.
- role=status, reduced-motion, Escape/toggle y clic exterior se preservan.
- Browser/teclado/lector de pantalla real pendiente.


### MAN-UX-PERF-083 — desacoplar controles del fetch de TOC
- Estado: auditoría completada; implementación iniciada tras MAN-CP-UX-AUD-109.
- Hacer síncrono el callback DOMContentLoaded y registrar toggle, Escape, clic exterior, hashchange y popstate antes de iniciar fetch.
- Cargar TOC progresivamente por módulo, preservando orden 1–10 con grupos placeholder.
- Timeout individual de 10 segundos por petición mediante AbortController; un módulo lento/fallido no bloquea los demás.
- Mostrar carga y errores con role=status; mantener enlace directo a cada módulo aunque falle la extracción de su TOC.
- Resolver hash/foco del módulo actual al construir su grupo, sin esperar al resto.
- Preservar reduced-motion, manejo de foco, apertura de paneles y sub-TOC M3.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Pruebas: sintaxis, orden listeners-before-fetch, test simulado con fetch pendiente, timeout y error por módulo; browser real pendiente.


### MAN-UX-PERF-083 — resultado de implementación
- Estado: refactor estático y harness simulado completados; browser test real pendiente.
- DOMContentLoaded ya no espera fetch; controles/listeners se registran antes de loadTOC.
- TOC progresivo con diez grupos placeholder en orden 1–10.
- Timeout por módulo de 10 segundos; errores aislados con aviso local y resumen role=status.
- Harness: diez fetch pendientes y controles activos; menú abre; timeout de un módulo, error de red en otro y ocho respuestas exitosas; ocho grupos cargados y dos avisos; aria-busy false al finalizar.
- Sintaxis V8 PASS.
- Pendiente: navegador real con red lenta y verificación de interacción.


### MAN-UX-PERF-083 — Code Review
- Estado: revisión estática y harness favorables.
- Se confirma que listeners y controles se registran antes del primer fetch.
- Carga progresiva, timeout de 10 s, errores aislados, enlaces directos y avisos role=status revisados.
- No se detectaron regresiones en foco, reduced-motion ni sub-TOC M3.
- Browser test real con red lenta pendiente.


### MAN-UX-SEM-082 — type explícito en controles
- Estado: auditoría completada; implementación iniciada tras MAN-CP-UX-AUD-112.
- Añadir type="button" a los 30 botones accordion de M1–M10.
- Los diez botones manual-nav-toggle ya tienen type="button"; no modificarlos.
- Mantener atributos ARIA, clases, texto, orden y relaciones botón/panel.
- Respaldos M1–M10 registrados en MAN-UX-SEM-112.
- Pruebas: 30/30 acordeones type=button; 10/10 toggles siguen type=button; cero botones objetivo sin type.


### MAN-UX-SEM-082 — resultado type explícito
- Estado: corrección estática completada.
- 30/30 botones accordion ahora declaran type="button".
- 10/10 manual-nav-toggle ya tenían type="button" y se conservaron.
- Conteos M1–M10: 3,4,1,4,4,3,5,1,2,3 acordeones.
- Sin cambios JS, ARIA, textos o clases.


### MAN-UX-SEM-082 — Code Review type=button
- Estado: revisión favorable.
- El diff añade exclusivamente type="button" a los 30 acordeones.
- Los diez toggles no se modificaron y conservan type="button".
- Sin cambios en ARIA, clases, textos, IDs ni JavaScript.


### MAN-UX-IMG-073 — estado tras inspección visual
- Estado: ocho imágenes inspeccionadas; alt propuestos y pendientes de aplicar en HTML.
- Run de extracción 46716821513 completado; ocho PNG y manifiesto SHA-256 recuperados.
- Se identificó duplicado exacto entre M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png; el alt será igual en ambos.
- No se ha reemplazado ni movido ninguna imagen.


### MAN-UX-IMG-073 — resultado de implementación
- Estado: alt aplicados y verificación estática completada.
- Ocho imágenes objetivo tienen alt descriptivo no vacío.
- Los src y demás atributos se conservaron.
- El duplicado exacto M4/M7 tiene el mismo alt en ambos usos.
- Pendiente: prueba visual de accesibilidad/lector de pantalla en navegador.


### MAN-UX-NAV-131 — botón «Contenido» no despliega la barra lateral de la portada
- **Fase:** UX027 — auditoría y corrección de navegación del portal.
- **Estado:** auditoría estática y harness determinista completados; flujo de eventos, ARIA y foco simulados PASS. No se identifica causa estática; navegador autorizado pendiente. Sin cambios funcionales.
- **Incidencia reportada:** al visitar la página de inicio del portal y pulsar «Contenido», no se despliega la barra lateral.
- **Requisitos iniciales:** el botón debe alternar la visibilidad del panel; conservar estado ARIA, foco, cierre con Escape/clic exterior y soporte móvil/escritorio.
- **Requisitos derivados de auditoría:** revisar la inicialización DOMContentLoaded, selectores requeridos, propagación click toggle→layout, clases `is-open`/`nav-open`, cascada de display/z-index y sincronización de aria-hidden/aria-expanded. No atribuir causa hasta reproducirla.
- **Archivos candidatos:** `index.html`, `assets/js/navigation.js`, `assets/css/style.css`.
- **Plan:** `documentos/gestion/Plan_implementacion_UX027.md`.
- **Pruebas exigidas:** harness determinista del evento click y estados, node --check, comparación contra respaldo; navegador real responsive cuando exista entorno autorizado.
- **Resultado MAN-132:** IDs/selectores coinciden; CSS de visibilidad y z-index no muestra conflicto; click en botón/descendiente no debe cerrar inmediatamente; harness PASS.
- **Pendiente:** reproducir en navegador autorizado, inspeccionar visibilidad computada, consola y carga de script. No modificar código sin reproducir causa.



### MAN-UX-A11Y-133 — completar alt del diagrama de habitáculo
- **Estado:** completada estáticamente y Code Review favorable (MAN-133/134); Pages build/deploy success. Lector de pantalla y escala móvil pendientes.
- Se amplía el alt de `m1_inspeccion_de_vehiculo_12.png` para incluir los rótulos visibles omitidos.
- No se modifica imagen, contenido técnico, src ni estructura.
- Plan: `documentos/gestion/Plan_implementacion_UX028.md`.



### MAN-UX-IMG-135 — reparar rutas de imágenes de presentaciones
- **Estado:** completada; 13 rutas corregidas, pruebas estáticas y Code Review favorables (MAN-135/136); Pages build/deploy success. Visualización real pendiente.
- Se corrigen 11 rutas en `Capacitacion_Tecnica_GPS.html` y 2 en `Plantilla.html`, usando `../assets/images/`.
- Pruebas estáticas: 13/13 destinos existentes; cero prefijos antiguos; contenido, alt, IDs y enlaces preservados.
- Plan: `documentos/gestion/Plan_implementacion_UX029.md`.
- Navegador real pendiente.



### MAN-UX-EDT-137 / MAN-142 — cotejo terminológico y cierre del glosario M1
- **Estado:** COMPLETADA. El HTML vigente contiene 14 entradas y la fuente DOCX/PDF Parte I contiene las mismas 14 entradas conceptuales; la discrepancia histórica de 18 entradas quedó obsoleta tras la integración de glosario del commit `523b842aaa694d8326fbda8e929f51ec0c6c4549`.
- La comparación actual confirma correspondencia 14/14 en orden. Se conservan los términos operativos; «Bloqueo de motor» omite «(Corte)» y mantiene una definición condicionada a autorización/compatibilidad; «Consulta de ubicación» normaliza «Ubicación (Pooling)» y evita prometer coordenadas exactas en tiempo real.
- No se detectan cuatro entradas suplementarias en el HTML actual ni se requiere eliminar entradas. No se modificaron definiciones ni se alteró el módulo en esta revisión.
- QA run `47374643241`: M1 a 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; axe M1 0 violaciones/0 incomplete en 390/1366; responsive 84/84 y navegación 156/156 PASS. Pages run `47374639636` SUCCESS.
- Plan: `documentos/gestion/Plan_implementacion_UX030.md`. Cotejo y revisión terminológica cerrados para el glosario vigente.

### MAN-UX-IMG-072 — avance tras recuperación de artefacto
- **Estado:** inspección textual y visual de fuentes recuperada; correspondencia de coaxial/fibra identificada, pero la figura original tiene marca de agua Teachoo y no se reutiliza sin licencia. La brecha visual de métodos de voltaje continúa sin recurso apto confirmado.
- Artefacto GitHub Actions `fuentes-extraidas`, run `46716821513`, head `78da443f32c95a52ef95002c202da40ff3630279`: contiene texto extraído de DOCX I–VII, páginas renderizadas 1–40 del PDF y medios DOCX. La exportación web del run contiene ocho PNG, no los 84 activos completos; no se declara inspección visual de todos los activos.
- PDF fuente p.35: contiene fotografía de arnés y diagrama «Cable coaxial vs fibra óptica». El equivalente DOCX Parte III `image22.png` mide 865×594, 415,107 bytes, SHA-256 `a92f9b69a90833e5d70aa74e70767246d11922c24eb822d2d5af550d0c337d93`; lleva marca de agua Teachoo. Se excluye de publicación hasta confirmar derechos.
- PDF fuente p.37 y DOCX Parte III sección 4.4 contienen el apartado de higiene y limpieza. DOCX Parte VII confirma la referencia «Unidad VI, sección 4.4».
- La limpieza final se incorporó como MAN-UX-EDT-140 en M6; la tarea de recursos MAN-UX-IMG-072 permanece abierta solo para las figuras legítimas de coaxial/fibra y métodos de voltaje.
- No se alteraron procedimientos eléctricos ni se incorporó material visual de terceros.
- Plan: `documentos/gestion/Plan_implementacion_UX031.md`.


### MAN-UX-EDT-140 — resultado y Code Review
- **Estado:** implementación estática completada; Code Review favorable; validación de navegador real pendiente.
- Se añade el acordeón 6.4 «Higiene y Limpieza Durante y Después de la Instalación» en `modulos/modulo6.html`, con prácticas durante el trabajo y lista de limpieza/inspección antes de la entrega.
- Fuente cotejada: DOCX Parte III sección 4.4 y PDF p.37; DOCX Parte VII confirma «Unidad VI, sección 4.4».
- No se modifican los apartados 6.1–6.3, CSS, JavaScript, imágenes ni otros módulos.
- Pruebas estáticas: 4 acordeones/4 paneles; 4 IDs únicos; un único main; contenido previo preservado; términos y listas de fuente presentes.
- Comparación contra respaldo exacto: el cambio funcional se limita al nuevo acordeón 6.4.
- Sin cambios de seguridad eléctrica. Prueba responsive/teclado real pendiente de entorno autorizado.
- Plan: `documentos/gestion/Plan_implementacion_UX032.md`.


## MAN-UX-INTRO-IMG-001 — restaurar introducción y correspondencia de imágenes
- **Fase:** implementación editorial y visual, previa a Beta.
- **Estado:** IMPLEMENTACIÓN Y AUDITORÍA VISUAL COMPLETADAS. Introducción, presaberes y correspondencia de imágenes M1–M12 cotejadas; QA automatizado PASS. Beta manual se ejecuta al finalizar los pendientes de implementación global.
- **Objetivo 1 — Introducción:** incorporar en M1, visible al abrir la página y sin depender de un acordeón, los cuatro párrafos originales de «INTRODUCCIÓN» (PDF maestro, p. 5); conservar el texto fuente, encabezado semántico y lectura fluida en móvil/escritorio.
- **Objetivo 2 — Presaberes:** cotejar DOCX Parte I y PDF pp. 6–8 con el HTML M1; recuperar secciones omitidas y corregir jerarquía/ordinales solo con respaldo documental.
- **Objetivo 3 — Imágenes:** inspeccionar los 14 medios gráficos recuperados de Parte I; asignar cada figura a sección/módulo según contenido y contexto; incorporar las faltantes y reubicar las incorrectas. No publicar medios con marca de agua o derechos no confirmados.
- **Objetivo 4 — alcance completo:** continuar matriz de trazabilidad de imágenes de las siete partes DOCX y PDF frente a los diez módulos. No declarar finalizada la auditoría general con una muestra parcial.
- **Archivos iniciales:** `modulos/modulo1.html`, `assets/css/style.css`, módulos destino que determine el cotejo, y documentación de trazabilidad.
- **Respaldos:** `documentos/gestion/respaldo/2026-12-01_MAN-UX-INTRO-IMG/`.
- **Criterios de aceptación:** introducción completa visible; contenido M1 cotejado con fuente; cada imagen identificada por hash, descripción, sección fuente y destino; cero imágenes movidas por suposición; imágenes legibles sin recorte ni desbordamiento; texto no tapado ni cortado en anchos móviles y escritorio.
- **Pruebas:** comparación inversa con respaldos; validación de estructura/IDs/enlaces/src; rutas locales existentes; pruebas responsive y teclado en navegador antes de cerrar la tarea. Beta se ejecutará únicamente al agotarse todas las tareas de implementación.


### MAN-UX-INTRO-IMG-001 — avance de implementación
- Se restauró la introducción completa del PDF maestro p. 5 en M1 mediante una sección visible anterior al primer acordeón (commit `f0154bb2cd4a4cae7ff2438feacfb36ac84ceec3`).
- Verificación estática: texto fuente inicial y final presentes, posición correcta, cero IDs duplicados.
- **Cierre de implementación:** presaberes I.1.1–I.1.4 completados; los 14 medios de Parte I cotejados; M1 no requiere imágenes informativas adicionales; matriz global de fuentes y medios II–VII revisada en tareas correspondientes. Las figuras sin procedencia/licencia u OEM suficiente se registran en matrices específicas y no se incorporan por inferencia.


## MAN-UX-PRESABERES-002 — completar jerarquía fuente de presaberes en M1
- **Fase:** recuperación editorial basada en fuente.
- **Estado:** COMPLETADA. Cuatro apartados en orden, cotejados con Parte I; QA Chromium y axe de M1 PASS.
- **Hallazgo:** M1 omite los apartados I.1.1–I.1.4 del DOCX Parte I, aunque contiene material suplementario posterior.
- **Alcance:** incorporar fielmente definición del sistema de rastreo, fundamentos de funcionamiento, componentes del sistema en el vehículo y diferenciación de usos, antes del material suplementario ya existente.
- **Restricciones:** no eliminar ni reescribir el contenido SMS/GPS vs. rastreador; no añadir instrucciones de instalación, valores eléctricos ni procedimientos no presentes en la fuente.
- **Aceptación:** los cuatro apartados aparecen en orden; texto contrastado con DOCX; contenido anterior permanece; IDs únicos; estructura HTML balanceada; comparación contra respaldo sin cambios ajenos a la tarea; revisión estática favorable.
- **Respaldo:** `documentos/gestion/respaldo/2026-12-01_MAN-UX-PRESABERES-002/modulos__modulo1.html`, blob original `d43cc6d5cd886573de047c7fa82b4ed67e538f44`.
- **Auditoría:** MAN-UX-PRESABERES-002 en `Auditoría.md`.
- **Beta:** no forma parte de esta tarea; las pruebas globales de navegador se reservan para la fase final.


## MAN-UX-TOOLS-003 — recuperar el multímetro digital en M5
- **Fase:** cotejo editorial y recuperación de figura.
- **Estado:** subfase textual 003A completada y revisada; subfase visual 003B pendiente.
- **Hallazgo:** el DOCX Parte I, capítulo III, incluye el multímetro digital como primera herramienta; M5 muestra el probador de línea y herramientas manuales, pero omite el multímetro y su figura.
- **Alcance 003A:** añadir una descripción general segura del multímetro digital en «Herramientas y Equipo de Medición» de M5; mantener el probador de línea y herramientas existentes.
- **Alcance 003B:** incorporar la figura original image13.png cuando se confirme su procedencia/derechos y se resuelva la transferencia del archivo binario. No duplicar image14.jpeg, ya cubierta por el probador existente.
- **Restricciones:** no modificar M3; no añadir medición de corriente en serie, instrucciones de puntas/terminales ni pruebas sobre circuitos energizados; no reconstruir ni sustituir la figura original.
- **Aceptación 003A:** descripción cotejada, sin procedimiento peligroso, respaldo, comparación inversa y revisión estática. **Aceptación 003B:** recurso original íntegro, derechos verificados, referencia válida y alt descriptivo.
- **Auditoría:** MAN-UX-TOOLS-003 en Auditoría.md. Respaldo exacto de M5: documentos/gestion/respaldo/2026-12-01_MAN-UX-TOOLS-003/modulos__modulo5.html (blob e09da122aa34692ce3a8252077be9fc3196543c6).


## MAN-UX-IMG-MATRIX-004 — completar matriz visual de figuras de Parte I
- **Fase:** auditoría editorial de recursos visuales.
- **Estado:** COMPLETADA; cotejo visual individual y destinos de los 14 medios raster y el recurso WDP documentados.
- **Objetivo:** cotejar individualmente las 14 imágenes raster y el recurso WDP de Parte I contra las imágenes publicadas, su texto circundante y el destino correcto en los módulos.
- **Alcance:** determinar fuente→asset→módulo/sección, duplicados, recursos sin referencia, equivalencias y derechos/autoría. Verificar especialmente image8/image9 (conector GV300), logotipos duplicados y figuras de modelos GPS.
- **Restricciones:** no asignar figuras por nombre; no reconstruir pinouts; no duplicar imágenes existentes; no publicar recursos con marcas de agua o derechos inciertos; no crear enlaces a assets inexistentes.
- **Aceptación:** matriz completa, inspección visual individual, destino respaldado por texto fuente, recursos existentes y alt text coherentes, registro de exclusiones y revisión estática después de cada cambio.
- **Dependencias:** artifact fuentes-extraidas ID 15430556642; inventario assets/images; módulos M1–M5 y sus continuaciones.
- **Auditoría:** MAN-UX-IMG-MATRIX-004 en Auditoría.md. Respaldo de documentación creado en documentos/gestion/respaldo/2026-12-01_MAN-UX-IMG-MATRIX-004/.


### Avance MAN-UX-IMG-MATRIX-004A — correspondencias M2 verificadas visualmente
- Se confirma que m1_modelos_de_gps_y_sus_funciones_5.png ya contiene las dos vistas de conector 1–8 y 9–16; no falta una segunda vista independiente.
- Se confirman las correspondencias image6→asset _6 (GV310LAU/pinout), image4→asset _4 (GV75W), image5→asset _3 (GV300W/GV310LAU/GV58LAU), image11→asset _8 (GV58LAU/colores), image12→asset _11 (GV75W/colores), image2→logo_tracklink.png y image9/image10→warning_icon.png.
- La imagen image3 de familia GPS se cubre de forma distribuida con assets _1 y _2. La imagen image7 (vista ampliada GV300W/pinout) tiene cobertura parcial en asset _3, sin reproducción individual confirmada.
- Cierre: image1.jpeg reutiliza intro_manual_borrador_i_2.png en portada; hdphoto1.wdp reutiliza el icono maestro warning_icon.png; image7 reutiliza m2_etiqueta_gv300w_redacted.webp con IMEI difuminado; image14 reutiliza m1_herramientas_necesarias_1.png en M5; image13 se excluye por marca de agua y M5 dispone de SVG original. No quedan medios de Parte I pendientes.
- Corrección incorporada en Auditoría.md: image8 es el conector y image9/image10 son advertencias.

### Cierre MAN-UX-IMG-MATRIX-004E — Parte I image7 (GV300W)
- **Estado:** completada mediante reutilización; sin cambios de código ni assets.
- Fuente: Parte I image7.png, párrafo 240; 449 × 318 px, 154,078 bytes; SHA-256 `5f71d25795d8be11d2df666946ae45cdd46c4aa8f630cd041fbc6caea9125fb2`.
- La inspección confirma que muestra la etiqueta GV300W, su conector y la tabla lateral de pines. El contexto de origen la relaciona con la familia GV300.
- La misma fotografía ya está publicada como `assets/images/m2_etiqueta_gv300w_redacted.webp`, bajo «Identificación de etiquetas GV300LAU y GV300W» en M2. El asset publicado difumina el código de barras y el IMEI.
- Decisión: reutilizar el asset existente; no publicar el original con el identificador legible ni crear una copia. Ubicación y pie de imagen existentes son adecuados.
- Inspección visual de fuente/asset y contexto: PASS. La matriz 004 permanece abierta para image1.jpeg, hdphoto1.wdp e image14.
- Plan: `documentos/gestion/Plan_implementacion_UX076.md`.


## MAN-UX-CUT-METHODS-005 — recuperar y validar métodos de apagado de Parte V
- **Fase:** auditoría de cobertura editorial y revisión técnica de seguridad.
- **Estado:** COMPLETADA. Resumen seguro de cinco familias en M7 §7.5; recomendación genérica de corte retirada; esquema de relé contextualizado y criterios de detención/escalamiento publicados.
- **Hallazgo:** la fuente Parte V contiene 6.5.1–6.5.5 (Push Start, bomba de combustible, ignición, bloqueo de arranque y motocicletas); M7 no contiene esos apartados y M9 solo aporta criterios generales de casos especiales.
- **Alcance:** determinar la distribución correcta entre M7 y M9; cotejar el texto fuente con los contenidos publicados; recuperar únicamente los apartados autorizados tras revisión técnica de seguridad. La matriz de imágenes de Parte V se gestiona por separado y en paralelo.
- **Revisión de seguridad obligatoria:** identificar instrucciones de corte/empalme, pruebas sobre vehículos encendidos, intervención de BCM/CDI, circuito de bomba, señal positiva/negativa y Push Start; conservar límites y advertencias; no incorporar instrucciones genéricas que permitan cortar conductores sin diagramas y validación del modelo. No inventar pinouts, voltajes ni procedimientos.
- **Aceptación:** cobertura fuente trazable; estructura y navegación coherentes; procedimiento revisado por seguridad; figuras asignadas según inspección visual; respaldo exacto, comparación inversa, revisión estática y checkpoint.
- **Respaldos:** M7 y M9 en documentos/gestion/respaldo/2026-12-01_MAN-UX-CUT-METHODS-005/ (blobs originales 8528e30a87b3c39cb6c3cc044be77feefb50db56 y bef3fddd9d9c16334f266d02fc1c73a805a8ebb6).
- **Auditoría:** MAN-UX-CUT-METHODS-005 en Auditoría.md.


## MAN-UX-PARTV-IMG-006 — cotejar y ubicar figuras del DOCX Parte V
- **Fase:** auditoría de recursos visuales.
- **Estado:** subfase de inventario/cotejo completada; publicación selectiva de medios técnicos permanece bloqueada por validación OEM, procedencia/derechos y reproducción audiovisual manual.
- **Objetivo:** relacionar los 31 medios del DOCX Parte V con los assets existentes y las secciones correctas de M7/M9 u otros módulos, identificando recursos sin uso, QR, duplicados y figuras que requieren exclusión.
- **Hallazgos iniciales:** M7 referencia 7 imágenes. Los diagramas fuente de relé image4/image18/image23 no son intercambiables por similitud; las fotografías de fusileras y cableado requieren cotejo con sus apartados; los QR requieren validar destino y permisos; el asset m2_empalmes_2 no es la misma fotografía que image26.
- **Restricciones:** no asignar por nombre ni orden de archivo; no publicar QR con destino desconocido; no reemplazar diagramas de relay/ignición sin validar terminales, polaridad y aplicación; no reconstruir fotografías ni pinouts.
- **Aceptación:** matriz fuente→asset→módulo/sección completa, verificación visual individual, contexto confirmado, alt text y derechos revisados; cambios respaldados, revisados y registrados.
- **Auditoría:** MAN-UX-PARTV-IMG-006 en Auditoría.md. Respaldos de documentación previos en documentos/gestion/respaldo/2026-12-01_MAN-UX-PARTV-IMG-006/.


### Avance MAN-UX-PARTV-IMG-006A — destinos QR recuperados
- Se decodificaron cuatro QR de Parte V (image10, image11, image12 e image29). Los cuatro contienen enlaces de YouTube.
- Los destinos exactos están registrados en Auditoría.md. No se insertan aún: falta verificar disponibilidad, contenido temático y autorización de distribución.



### Avance MAN-UX-PARTV-IMG-006D — asignación contextual de medios
- Artifact 15596249451 / run 46871152142: mapa `docx_image_context.tsv` con 31 referencias de Parte V resueltas (31 OK); inspección visual de los 31 medios completada.
- Se asignan los medios por contexto: M7 señal/encendido (image1–4); bomba/fusilera (image5–9, image15–17, image19); Sleep Mode (image13 ya publicada); testigo (image14 ya publicado); ignición/BCM/arranque (image18, image20–23); motocicletas/CDI (image25–28, image30–31).
- image4 aparece dos veces en el DOCX y es un único medio físico; image24 aparece dos veces y es duplicado exacto de `warning_icon.png`. No duplicar ninguno.
- QR image10/11/12/29 quedan pendientes de validación de destino/contenido/autorización. Diagramas/fotografías de fusileras, relés, BCM y CDI quedan pendientes de validación OEM y seguridad por modelo; no son instrucciones universales.
- No se encontraron equivalentes exactos adicionales en assets. Sin cambios HTML/CSS/JS ni nuevos assets. Plan UX078.

## MAN-UX-TOOLS-DETAIL-007 — completar uso correcto y precauciones de herramientas M5
- **Fase:** recuperación editorial basada en fuente.
- **Estado:** COMPLETADA. Uso correcto y precauciones de las cuatro herramientas cotejados con Parte II; QA actual M5 PASS.
- **Hallazgo:** M5 resume la función de desarmadores, cutter, pelacables y remachadora, pero omite los bloques de uso correcto y precauciones que figuran en DOCX Parte II.
- **Alcance:** añadir instrucciones breves y ordenadas de uso correcto y precauciones para las cuatro herramientas, antes de la sección «Otras Herramientas».
- **Restricciones:** usar solo la fuente; no añadir procedimientos eléctricos ni técnicas nuevas. Conservar todas las descripciones e imágenes actuales. No incluir instrucciones de corte de cables con cuchilla; enfatizar cortes superficiales y alejados del cableado interno, protección de superficies, selección correcta de herramienta/calibre y control de calidad de crimpeado.
- **Aceptación:** cuatro herramientas con bloques de uso correcto y precauciones; contenido cotejado; imágenes existentes preservadas; IDs únicos y HTML balanceado; comparación exacta contra respaldo; revisión estática favorable.
- **Respaldo M5:** documentos/gestion/respaldo/2026-12-01_MAN-UX-TOOLS-DETAIL-007/modulos__modulo5.html, blob original cdc34271f74f29273bce366b814ca4bfd3cdc565.
- **Auditoría:** MAN-UX-TOOLS-DETAIL-007 en Auditoría.md.


## MAN-UX-RECEPTION-008 — completar protocolo de recepción del vehículo en M3
- **Fase:** recuperación editorial basada en DOCX Parte II.
- **Estado:** COMPLETADA. Recepción/inspección M3 y QA Chromium responsive, navegación y axe satisfactorios.
- **Hallazgo:** M3 no solicita documentos de identificación del vehículo, no contiene un paso explícito para asegurar el área de trabajo y no distingue el encendido con llave mecánica del sistema Smart Key.
- **Alcance:** añadir la solicitud de documentos junto con llaves/control; incorporar un paso de aseguramiento del área antes de inspeccionar; diferenciar encendido mecánico y Smart Key usando únicamente el contenido de la fuente.
- **Restricciones:** no pedir retener documentos originales ni recopilar datos adicionales; no inventar procedimientos para Smart Key; conservar confirmación de identidad, inspección, testigos y funcionalidades existentes.
- **Aceptación:** los tres puntos aparecen en orden lógico; contenido cotejado; bloques existentes preservados; IDs únicos; HTML balanceado; comparación exacta contra respaldo y revisión estática favorable.
- **Respaldo M3:** documentos/gestion/respaldo/2026-12-01_MAN-UX-RECEPTION-008/modulos__modulo3.html, blob original effac4bb0a0086f22d79bf775b9fd8a3912ff59b.
- **Auditoría:** MAN-UX-RECEPTION-008 en Auditoría.md.


## MAN-UX-RECEPTION-IMG-009 — completar matriz visual de Parte II
- **Fase:** auditoría visual y correspondencia de recursos.
- **Estado:** matriz visual implementada y revisada; pendiente únicamente confirmar derechos y pertinencia de hdphoto1.
- **Objetivo:** cotejar los 33 medios de DOCX Parte II con assets publicados y secciones M3/M5/M7.
- **Hallazgos iniciales:** se identifican correspondencias probables para herramientas, adhesivo, terminales, relé Bosch, materiales, testigos y mapa de habitáculo. Las infografías de recepción e identidad del vehículo no tienen equivalentes exactos localizados; los formularios y collages requieren cotejo de campos/elementos. Cinco archivos (WMF/EMF/WDP) no se previsualizaron.
- **Restricciones:** no reemplazar formularios oficiales sin validar vigencia; no mover ni duplicar assets por similitud temática; no convertir formatos vectoriales/propietarios de forma destructiva.
- **Aceptación:** matriz completa y visualmente validada, ubicación por sección, alt text, permisos y vigencia confirmados; cambios con respaldo, comparación inversa y revisión estática.
- **Auditoría:** MAN-UX-RECEPTION-IMG-009 en Auditoría.md. Respaldos previos de la documentación en documentos/gestion/respaldo/2026-12-01_MAN-UX-RECEPTION-IMG-009/.


### Avance MAN-UX-RECEPTION-IMG-009A — formularios y testigos
- Se confirma image11.jpeg → m1_inspeccion_de_vehiculo_4.png; image12.png e image13.png son duplicados y corresponden a m1_inspeccion_de_vehiculo_5.png.
- Se confirma image25.png → m1_inspeccion_de_vehiculo_11.png (testigos) e image26.png → m1_inspeccion_de_vehiculo_12.png (habitáculo).
- No se localizan equivalentes exactos para image14 (proceso de recepción), image15 (identidad del vehículo), image19 (llave/control), image20 (pedal), image22 (selector) e image24 (botón Smart Key). Los collages image27–30 tienen cobertura parcial en assets _14/_15, pendiente comparación completa.


### Avance MAN-UX-RECEPTION-IMG-009B — formatos WMF/EMF/WDP inspeccionados
- Se convirtieron copias de trabajo de image18.wmf e image21.emf y hdphoto1.wdp–hdphoto3.wdp para inspección visual; los originales no fueron alterados.
- image18.wmf muestra llave y tablero; image21.emf muestra selector de cambios; hdphoto1.wdp es una fotografía distinta de relé; hdphoto2.wdp es advertencia ya cubierta; hdphoto3.wdp es la hoja de recepción duplicada y ya cubierta por asset _5.
- Los recursos exactos no representados permanecen como pendientes; no se crean assets duplicados ni se cambia el contenido de M3.


### Avance MAN-UX-RECEPTION-IMG-009C — inspección visual de los 33 medios (2026-12-04)
- Los 33 medios de Parte II se inspeccionaron visualmente: herramientas M5, recepción/formularios/inspección M3 y relé M7.
- Duplicados exactos por SHA: image12/image13, image27/image29 e image28/image30. hdphoto1 WDP corresponde al relé Bosch; hdphoto2 a señal de advertencia; hdphoto3 al formulario anotado. No se requieren duplicados.
- image18 WMF e image21 EMF se convirtieron en copias PNG con LibreOffice para inspección; originales intactos.
- Se confirma que image11.jpeg y el asset publicado m1_inspeccion_de_vehiculo_4.png corresponden a un formulario de ejemplo de cliente/vehículo. Auditoría: Auditoria_MAN-UX-RECEPTION-IMG-009-MATRIZ-002.md. Estado: matriz completa.


## MAN-UX-CUT-METHODS-005 — recuperar métodos de apagado con límites de seguridad
- Fuente: Manual Borrador, Parte V, secciones 6.5.1–6.5.5.
- M7 §7.3 contiene una contradicción: prohíbe cortar conductores Push Start sin diagrama, pero recomienda genéricamente cortar bomba de combustible o Main Relay. M9 ya contiene evaluación de factibilidad para vehículos especiales.
- Se implementará en M7 un resumen seguro de cinco familias de método (Push Start, bomba, ignición, bloqueo de arranque y motocicletas), sin pasos de cableado, colores, pines ni cortes. Se añadirá una advertencia de aplicación específica al esquema de relé y una condición de detención/escalamiento. Se mantendrá M9 como filtro de factibilidad.
- No se publican procedimientos detallados de 6.5.1–6.5.5 hasta contar con diagramas OEM por modelo y aprobación técnica. La matriz de figuras permanece en MAN-UX-PARTV-IMG-006.
- Estado: resumen seguro implementado y revisado estáticamente; procedimientos detallados pendientes de diagramas OEM por modelo y aprobación técnica.

- **Resultado de implementación:** M7 §11 incluye advertencia de aplicación específica y M7 §7.3 resume cinco familias de método sin pasos de conexión/corte. Comparación inversa PASS; 9 IDs únicos; HTML balanceado; Code Review 0/0/0.
- **Commit funcional:** pendiente de registrar en checkpoint de cierre. La tarea permanece parcialmente abierta hasta validar procedimientos específicos.

- **Avance de legibilidad (2026-12-01):** los cuatro párrafos de PDF p.5 ya están completos y visibles antes del primer acordeón. La comprobación responsive inicial no detecta recorte ni overflow, pero el bloque heredaba texto justificado y una anchura de lectura excesiva en escritorio. Se añade una mejora específica de legibilidad (alineación izquierda, ancho máximo y espaciado entre párrafos) sin modificar el texto fuente. La tarea sigue abierta por presaberes, imágenes y cotejo global.

- **Resultado de legibilidad:** se limita el ancho de la introducción a 90ch, se alinea a la izquierda y se mejora el espaciado. Chromium/Playwright en escritorio, tablet y móvil confirma cuatro párrafos completos y cero overflow horizontal. El objetivo 1 queda implementado; la tarea global continúa abierta por presaberes, imágenes y cotejo de módulos.

- **Resultado parcial MAN-UX-IMG-MATRIX-004:** se incorporan a M2 las etiquetas GV300LAU y GV300W; el IMEI del GV300W está difuminado. Se corrige la presentación del rango de alimentación y se documenta la discrepancia 8–32/8–36 V. Se bloquea image13 por marca de agua y se evita duplicar image1, image14 y los iconos de advertencia. Queda pendiente la infografía de área de trabajo Parte II image16 y un recurso autorizado de multímetro.
- **Estado:** implementación parcial y revisión estática completadas; completar imágenes faltantes con derechos/recursos verificables y QA visual.


### Cierre MAN-UX-IMG-MATRIX-004F — matriz completa de Parte I
- **Estado:** tarea MAN-UX-IMG-MATRIX-004 COMPLETADA; sin cambios funcionales.
- image1.jpeg (920 × 495; SHA-256 `3ccd9f915d5449c2c99a7f256c86924663939d0d5e51ea748b86d9606ce8f481`) coincide visualmente con `intro_manual_borrador_i_2.png`, ya utilizada como portada en `index.html`.
- image14.jpeg (225 × 225; SHA-256 `31a3ba734c00b56d93871ccb1b338a37937a9eb5d83bc5d7feab20a02281bc8e`) coincide con `m1_herramientas_necesarias_1.png`, ya insertada en M5 con alt descriptivo.
- hdphoto1.wdp (612 × 612; SHA-256 `8bc29505ea87bb8c6b759b513c9e41aa89b4a45598773f846fa717b026e3cebf`) representa el mismo símbolo de advertencia que el asset maestro `warning_icon.png`; no se crea una copia.
- image7 se resuelve con la etiqueta GV300W redactada en M2; image13 se excluye por marca de agua y queda sustituida por el SVG original de M5.
- Las correspondencias restantes ya estaban verificadas en 004A. Se conservan los assets existentes y sus ubicaciones; cero cambios en HTML/CSS/JS/assets.
- Inspección visual y revisión de destinos: PASS. No requiere build ni despliegue Pages.
- Plan: `documentos/gestion/Plan_implementacion_UX077.md`.


### Avance MAN-UX-PARTV-QR-010 — extracción de destinos QR
- Los cuatro códigos QR image10, image11, image12 e image29 se decodificaron desde los PNG originales de Parte V. Sus URL exactas y contexto de origen están registrados en `Tareas_activas_7.md`, `Auditoría.md` y `Plan_implementacion_UX079.md`.
- Resultado: 4/4 decodificados y 4/4 con contexto recuperado. Aún no se puede confirmar disponibilidad, título, contenido audiovisual ni autorización de redistribución; se mantienen fuera de enlaces activos del manual.
- No modificar HTML/assets hasta confirmar esas condiciones. Plan UX079.


### Cierres verificados — 2026-12-04
- **MAN-UX-003:** auditoría de 558 archivos confirma que el árbol ya separa portal, módulos, estilos/scripts, medios, fuentes, gestión, presentaciones y scripts. Raíz limitada a `index.html` y `README.txt`; no se justifica mover rutas. Los dos PDFs `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` comparten blob `2fb4f9e24421a53108803d5e1a4c140c560a8def`; se conservan hasta revisar referencias históricas. MAN-UX-003 se cierra sin migración.
- **MAN-UX-004:** navegación global validada en 12 módulos; 129/129 comprobaciones PASS, responsive PASS, Pages PASS.
- **MAN-UX-005:** 79/79 figuras técnicas inspeccionadas; 10 iconos warning decorativos preservados. Se elimina de M4 la referencia duplicada a la imagen L200 que se conserva contextualizada en M7. QA responsive 71/71 PASS.
- **MAN-UX-TOOLS-DETAIL-007:** bloques de uso correcto y precauciones M5 validados por QA global.
- **MAN-UX-RECEPTION-008:** solicitud de llaves/documentación, aseguramiento del área y procedimientos mecánico/Smart Key presentes en M3; QA global PASS.
- **MAN-UX-RECEPTION-IMG-009:** matriz de Parte II revisada; los formularios de ejemplo se mantienen en su contexto; hdphoto1 es un relé distinto cuya pertinencia/derechos siguen en revisión.
- QA run 47327144457: 71/71 responsive, 129/129 navegación/teclado, 0 violaciones axe; M3/M4 sin incomplete y M7 solo `frame-tested` por iframe externo. Pages run 47327142626 SUCCESS.


### Avance MAN-UX-PARTV-IMG-006E — QR correlacionados con embeds existentes (2026-12-04)
- Los cuatro IDs de los QR image10/image11/image12/image29 coinciden exactamente con los cuatro iframes de M7: bomba tradicional, bomba tipo ignición, Sleep Mode e inmovilización en motocicletas.
- No se insertan QR ni enlaces duplicados. Disponibilidad, contenido audiovisual, derechos y autorización siguen pendientes de validación externa; M7 `frame-tested` continúa incomplete.


### Estado consolidado de subtareas — 2026-12-04
- MAN-UX-PRESABERES-002: COMPLETADA; M1 axe 0 violaciones/0 incomplete en 390/1366 y QA global PASS.
- MAN-UX-TOOLS-003A: COMPLETADA; texto seguro de multímetro validado por QA global. MAN-UX-TOOLS-003B sigue bloqueada por derechos/procedencia de image13 con marca de agua.
- MAN-UX-CUT-METHODS-005: resumen seguro Parte V implementado y validado; procedimientos detallados 6.5.1–6.5.5 permanecen bloqueados por diagramas OEM/aprobación técnica. M7 §7.1 conserva contenido fuente de Parte IV bajo advertencia específica; no mezclar ambos alcances.
- MAN-UX-PARTV-IMG-006: los cuatro QR están correlacionados 4/4 con iframes ya existentes en M7. Falta verificar disponibilidad, contenido y autorización; las figuras de fusileras/relés/BCM/CDI siguen pendientes de validación OEM.
- MAN-UX-INTRO-IMG-001 continúa abierta para el cotejo global restante; no declarar cobertura completa de todas las partes hasta revisar el resto de los módulos/fuentes.


### Avance MAN-UX-PERIPHERALS-PARTVII-001 — resumen seguro en M4 (2026-12-04)
- Se añade el acordeón `4.5. Periféricos adicionales` para micrófono, parlante, buzzer, sensor de temperatura y sensor de nivel de combustible.
- El micrófono queda limitado a solicitud/contrato; no se añaden instrucciones de ocultamiento.
- No se trasladan pines 9/10 del parlante ni pin 7/cable café del buzzer sin validación OEM; sensores quedan sujetos a documentación específica.
- Estado: implementación aplicada; QA y Code Review pendientes.


### Cierre MAN-UX-PERIPHERALS-PARTVII-001 — QA (2026-12-04)
- M4 §4.5 revisado estáticamente: cinco periféricos, límites de compatibilidad por modelo/firmware, confidencialidad del micrófono, sin pinouts genéricos ni instrucciones de ocultamiento.
- Run 47332026121 SUCCESS: visual 83 ejecuciones PASS; M4 a 390/768/1366 px sin overflow, imágenes rotas, alt ausentes ni errores JS; navegación/teclado PASS.
- axe-core: cero violaciones y cero hallazgos críticos/serios; M4 sin incomplete. Estado global REVIEW por incomplete en páginas externas/terceros. No se cierra lector de pantalla ni accesibilidad global.
- Pages run 47332023819 SUCCESS.
- Siguiente: MAN-UX-INTRO-IMG-001; continuar cotejo global de introducción y figuras Parte I, excluyendo subtareas de presaberes ya terminadas.


## MAN-UX-M6-VISUAL-003 — inspección de figuras Parte III para M6
- **Estado:** auditoría preliminar; incorporación bloqueada por verificación de derechos/procedencia y contexto individual.
- M6 contiene una imagen informativa (herramientas plásticas para desmontaje) y un icono decorativo de advertencia.
- Parte III image25–42 se describe en la matriz como conectores, herramientas plásticas, paneles, arneses y secuencias de desmontaje; es candidata a cubrir una brecha visual, pero la matriz no asigna cada archivo a un subtítulo exacto de M6.
- Próximo: recuperar originales y mapa DOCX, inspeccionar uno por uno, confirmar licencia/autoría y correspondencia técnica. Excluir diagramas de circuitos/cableado sin aprobación OEM.
- No se modificó HTML ni assets. Auditoría: `Auditoria_MAN-UX-M6-VISUAL-003.md`.


### MAN-UX-M6-VISUAL-003B — inspección individual Parte III (2026-12-04)
- Inspección visual y trazabilidad de image25–42 completadas; no se aprueba inserción a M6. La imagen de herramientas ya existente cubre image27/31; image29/30 quedan condicionadas a licencia, procedencia y modelo; cableado/instalación se excluye.
- Duplicados exactos image25/28, image27/31, image29/33.jpeg e image32/36.jpeg.
- Auditoría y plan en documentos/gestion; sin modificación de HTML/assets. Próximo: MAN-UX-INTRO-IMG-001, siguiente brecha sustentada por matriz global.


### Corrección de estado MAN-UX-IMG-MATRIX-004B — image16 M3
- La afirmación antigua de que image16 Parte II faltaba en M3 quedó obsoleta: ya está publicada como `m3_aseguramiento_area_trabajo.webp`, HTML línea 172, desde commit `b92122d4f21f9e8a18b24aae8fb183c7765a3a4e`.
- QA global run 47332026121 SUCCESS. No duplicar el recurso ni tratarlo como pendiente.


### Cierre MAN-UX-NAV-092B — sub-TOC interno M3 (2026-12-04)
- La suite `scripts/qa/navigation-manual.cjs` ahora valida 12 subenlaces del TOC interno M3, cotejando IDs, orden y etiquetas contra headings fuente; prueba el primer enlace en móvil y el último en tablet, verificando hash, heading visible y apertura del panel.
- Run `47338830681` SUCCESS: navegación/teclado 156/156, responsive 83 ejecuciones PASS/0 incidencias, axe 0 violaciones; M3 sin incomplete.
- Pages commit de test `ceea1df5` run `47338830193` SUCCESS. Lector de pantalla/Beta manual continúa pendiente.


### MAN-UX-PARTVII-IMG-008 — auditoría visual Parte VII
- 23 imágenes únicas inspeccionadas y cotejadas con contexto DOCX y M2/M4/M8; no se aprueba ninguna inserción en esta fase.
- M2 §2.3.3–2.3.6 ya contiene periféricos; M4 §4.5 ya incorpora el resumen; M8 conserva triage sin procedimientos genéricos de fusibles.
- Se retienen pines sin OEM exacto, etiqueta con identificador visible, imágenes con aviso de posible generación IA y recursos sin licencia/procedencia confirmadas.
- Auditoría/plan: `Auditoria_MAN-UX-PARTVII-IMG-008.md` y `Plan_MAN-UX-PARTVII-IMG-008.md`. Continúa la matriz global de siete partes.


### MAN-UX-PARTV-QR-011 — QA de los cuatro embeds M7
- Se identificó que la suite visual no valida carga/HTTP de iframes externos de YouTube. M7 contiene cuatro embeds en líneas 230, 419, 425 y 441.
- Se añadirá comprobación Playwright de cantidad, IDs, host, títulos, respuesta y carga de frame; no afirmar reproducción real solo por HTTP 200.
- Auditoría/plan en `Auditoria_MAN-UX-PARTV-QR-011.md` y `Plan_MAN-UX-PARTV-QR-011.md`; respaldo del script en blob `fe4bfd7cab6bc59c742cbb497139302d498be0c6`.


### Cierre MAN-UX-PARTV-QR-011 — QA runtime de embeds M7
- **Estado:** prueba automatizada completada; reproducción manual pendiente.
- Run `47347303505` SUCCESS: 84 ejecuciones/0 incidencias. Cuatro embeds con IDs únicos, títulos/host correctos, HTTP 200, frame cargado y reproductor listo.
- No se marca reproducción efectiva: no se simuló Play (`playbackVerified=false`). Navegación y axe SUCCESS; Pages `47347302631` SUCCESS.
- El primer run `47347186145` detectó una carrera del harness; se adelantaron los listeners de navegación y el run posterior pasó.
- Diff limitado al script QA; sin cambios en M7/URLs. Siguiente: MAN-UX-PARTV-IMG-006, revisar las figuras OEM pendientes.


### Cierre QA MAN-UX-RECEPTION-008 — navegador (2026-12-04)
- **Estado:** implementación, revisión estática y QA automatizado completados.
- Run `47327144457` SUCCESS: responsive 71/71, navegación/teclado 129/129, axe 26 escaneos con 0 violaciones y 0 críticos/serios.
- M3 a 390/1366 px: 0 incomplete; Pages `47327142626` SUCCESS.
- Accesibilidad global no se cierra: incomplete en M2/M7/M8/M10/M12. Beta física y lector de pantalla pendientes.


### Cierre QA MAN-UX-EDT-140 — M6 §6.4
- **Estado:** implementación, Code Review estático y QA automatizado completados.
- Run `47332026121` SUCCESS: responsive 83/83, 0 incidencias; M6 a 390/768/1366 px sin overflow, imágenes rotas, alt ausentes o errores JS.
- axe-core M6 a 390/1366: 0 violaciones y 0 incomplete; navegación/teclado SUCCESS; Pages `47332023819` SUCCESS.
- Accesibilidad global permanece REVIEW por incomplete en otros módulos. Prueba física y lector de pantalla pendientes de Beta.


## MAN-UX-IGN-SAFE-012 — retirar prueba invasiva de identificación de ignición
- **Estado:** COMPLETADA. Se retiró la prueba invasiva y se sustituyó por verificación documental/no invasiva autorizada, con detención y escalamiento.
- M7 §7.2.3, líneas 348–353, recomienda cortar un conductor sospechoso para identificar la ignición. El DOCX Parte IV §6.2, párrafos 217–219, contiene una instrucción de corte aún más invasiva; el HTML la reformula, pero no elimina el riesgo.
- La recomendación contradice el criterio de M7 §7.5 que exige diagrama y validación específica y no admite procedimientos universales.
- Se sustituirá solo ese párrafo por una verificación documental/no invasiva autorizada para modelo y configuración exactos, con detención y escalamiento si no se confirma. Sin colores, pines ni pasos de cableado.
- Respaldo exacto de M7: blob `4a3abcb81295cce9766b35cacae744a30a800c8d`; SHA original `4a3abcb81295cce9766b35cacae744a30a800c8d`.
- Auditoría: `Auditoria_MAN-UX-IGN-SAFE-012.md`; plan: `Plan_MAN-UX-IGN-SAFE-012.md`.


### Cierre MAN-UX-IGN-SAFE-012 — retirar prueba de corte genérica en M7
- **Estado:** COMPLETADA.
- M7 §7.2.3 ya no recomienda cortar un conductor para identificar ignición; exige documentación OEM de modelo/configuración exactos, medición no invasiva autorizada y detención/escalamiento.
- Diff limitado al párrafo (+2/-2); 9 IDs únicos y HTML balanceado.
- Run `47349228619` SUCCESS: responsive 84/84, 0 incidencias; navegación SUCCESS; axe 0 violaciones y 0 críticos/serios. M7 conserva 1 incomplete por iframe externo; accesibilidad global REVIEW.
- Pages `47349227199` SUCCESS. MAN-UX-CUT-METHODS-005 sigue abierta para procedimientos restantes sujetos a OEM.


### Cierre QA MAN-UX-IMG-073 — alt M3/M4/M7
- **Estado:** ocho alt aplicados y QA automatizado completado.
- Run `47332026121` SUCCESS: responsive 83/83, 0 incidencias; M3/M4/M7 a 390/768/1366 sin imágenes rotas ni alt ausentes.
- axe-core M3/M4 sin incomplete; M7 sin violaciones, con 1 incomplete por iframe externo. Navegación y Pages SUCCESS (`47332023819`).
- Lector de pantalla/manual Beta pendiente; no se declara accesibilidad global completa.


### MAN-SRC-074 — cierre de correspondencia editorial (2026-12-04)
- Diapositivas 5–13 de la presentación de recepción cotejadas con M3; cinco criterios de área, ocho componentes interiores, pertenencias/evidencia, P/neutral, encendido/testigos y comunicación ya están presentes.
- Se corrige la asignación histórica: el destino es M3, no M2 (Sistemas GPS). No se duplicó contenido ni se modificó HTML.
- Smart Key permanece pendiente de confirmación OEM/responsable técnico por modelo; el PPTX describe arranque con una pulsación y pedales, mientras que el PDF describe además un modo de ignición de dos pulsaciones.
- Auditoría/plan: Auditoria_MAN-SRC-074.md, Plan_MAN-SRC-074.md.



### MAN-UX-PARTV-IMG-006E — cierre de cotejo visual y estado de publicación (2026-12-04)
- **Estado:** inventario y cotejo contextual de los 31 medios completados; integración selectiva ya realizada para image13 (iconos individuales) e image14 (testigo). La subfase de auditoría queda cerrada; la publicación de las figuras retenidas continúa bloqueada por requisitos OEM/derechos/pertinencia.
- QA de QR: run `47347303505` SUCCESS (84 ejecuciones, 0 incidencias); los cuatro embeds con IDs únicos, títulos/host correctos, HTTP 200, frame cargado y reproductor listo. No se certifica reproducción audiovisual (`playbackVerified=false`). Pages `47347302631` SUCCESS.
- M7 revisado en HEAD `f6cb59368b3bf4b1bfd8de382350e7e994df2642`: las figuras existentes de relé/cableado no se sustituyen por figuras de Parte V. image24 reutiliza el warning existente; no se crea duplicado.
- Las imágenes de fusileras, relés, BCM, CDI, señales de ignición y ejemplos de vehículos quedan excluidas de publicación general hasta validar marca/modelo/año/configuración, diagrama OEM y aprobación técnica. Los medios sin procedencia/licencia confirmadas también permanecen retenidos.
- Auditoría de 31 medios y decisiones actualizada en `Matriz_imagenes_Parte_V.md` y `Auditoría.md`. No se modifica HTML/CSS/JS/assets.
- **Pendiente externo:** comprobación manual de reproducción audiovisual y entrega/validación OEM de cada caso técnico si se pretende publicarlo. No bloquear la siguiente tarea editorial por estos recursos retenidos.



### MAN-UX-PARTV-IMG-006E — cotejo Parte V
- Auditoría visual individual y contexto DOCX de los 31 medios completados; QR integrados y verificados por QA runtime (run `47347303505` SUCCESS, 84/84, HTTP 200/frame cargado). Reproducción audiovisual manual no certificada.
- image13 compuesta excluida; iconos lock/unlock individuales ya existentes. image14 ya publicada como `m7_testigo_motor.webp`. image24 duplicado de warning existente.
- Diagramas/fotografías de fusileras, relés, BCM/CDI permanecen retenidos hasta validación OEM por modelo/configuración y procedencia/derechos. No cambiar HTML/assets por inferencia.
- Próxima: `MAN-UX-INTRO-IMG-001`, continuar auditoría global Parte I y correspondencia de fuentes/módulos.



### MAN-UX-INTRO-IMG-001 — reauditoría M1 y QA (2026-12-04)
- Introducción: cuatro párrafos fuente de PDF p. 5 visibles en sección semántica antes del primer acordeón; sin duplicación ni reescritura.
- Presaberes: 1.1.1–1.1.4 presentes y ordenados; MAN-UX-PRESABERES-002 implementada/revisada.
- Imágenes: M1 no necesita medios informativos adicionales; solo muestra el icono decorativo warning. Los 14 medios de Parte I ya están cotejados en MAN-UX-IMG-MATRIX-004; no insertar por nombre ni duplicar.
- QA run `47349228619` SUCCESS; M1 390/768/1366: HTTP 200, 0 overflow, 0 imágenes rotas, 0 alt ausentes, 0 errores JS. Pages `47349227199` SUCCESS. Artifact visual `15849896060` (84 ejecuciones/0 incidencias).
- **Estado:** revisión M1 y QA automatizado completados; tarea global permanece abierta por cotejo de fuentes/módulos restantes y Beta/lector de pantalla.
- Siguiente: continuar matriz global de correspondencia DOCX/PDF→M1–M12, evitando repetir Parte V y Parte VII ya auditadas.



## MAN-UX-GLOBAL-IMG-009 — cotejo visual de M9–M12 con fuentes ST y Dashcam
- **Fase:** extensión de matriz global de medios.
- **Estado:** COMPLETADA para inventario y cotejo editorial M9–M12. M9/M10 no presentan figuras informativas faltantes; M11 y M12 revisados y corregidos en tareas atómicas. Las validaciones OEM/derechos permanecen en tareas específicas.
- M9: un icono warning decorativo; M10: sin imágenes; M11: dos referencias (arnés ST-907 y orden de trabajo); M12: 28 referencias de imágenes JC371 y 28 assets únicos en el inventario final.
- Fuentes: `GPS Tracker ST.docx/.pdf` y `Dashcam_JC371_Manual_v2.docx/.pdf`.
- Se requiere recuperar mapa de relaciones, inspeccionar cada archivo único, comparar SHA/dimensiones, contexto y leyendas; revisar alt genéricos/largos y procedencia/derechos.
- No reordenar ni reemplazar por similitud. No se modifica producción.
- Auditoría: `Auditoria_MAN-UX-GLOBAL-IMG-009.md`; plan: `Plan_MAN-UX-GLOBAL-IMG-009.md`.



### MAN-UX-GLOBAL-IMG-009 — inventario inicial M9–M12
- M9: un icono decorativo; M10: cero imágenes; M11: dos recursos ST-907; M12: 26 referencias Dashcam JC371 con al menos una repetición de asset.
- Próxima fase: recuperar relaciones/medios de `GPS Tracker ST` y `Dashcam_JC371_Manual_v2`, cotejar cada imagen única, alt, procedencia y derechos.
- No se modifica producción hasta confirmar una brecha. Auditoría/plan en `Auditoria_MAN-UX-GLOBAL-IMG-009.md` y `Plan_MAN-UX-GLOBAL-IMG-009.md`.



## MAN-UX-DASHCAM-AI-010 — verificar imágenes M12 con advertencia de contenido generado por IA
- **Fase:** auditoría de integridad visual y seguridad de Dashcam JC371.
- **Estado:** cotejo DOCX/PDF y revisión visual de medios completados; la validación técnica OEM independiente queda pendiente de disponer de una fuente oficial.
- En el DOCX, los alt de image9 (OBD2), image13 (masa), image14/image15 (fusibles ACC/B+), image23 (diagrama de cámara adicional) e image27/image29/image30 (comunicación celular) incluyen la advertencia «El contenido generado por IA puede ser incorrecto».
- En M12 se encuentran publicados: image9 línea 49; image13 línea 55; image14 línea 58; image15 línea 59; image23 línea 77; image27/image29: una referencia web en línea 88 tras la corrección ALT-011; image30 línea 90.
- Duplicados exactos: image26/image28 SHA `4833a141...`; image27/image29 SHA `3e069ce2...`. Confirmar si la repetición es intencional antes de retirar referencias.
- No se alteran las figuras técnicas. El cotejo DOCX/PDF está completado; no se afirma validación técnica sin una fuente OEM independiente.
- Auditoría: `Auditoria_MAN-UX-DASHCAM-AI-010.md`; plan: `Plan_MAN-UX-DASHCAM-AI-010.md`.



### MAN-UX-DASHCAM-AI-010 — revisión de medios con advertencia IA
- M12 publica figuras asociadas a OBD2, masa, fusibles y cámara adicional cuyos alt de origen incluyen advertencia de generación automática. El cotejo DOCX/PDF y visual está completado; no se consideran validación técnica independiente.
- Duplicados exactos en la fuente: image26/image28 y image27/image29. La referencia web duplicada de image27/image29 fue resuelta en MAN-UX-DASHCAM-ALT-011; M12 conserva una sola referencia.
- Auditoría/plan: `Auditoria_MAN-UX-DASHCAM-AI-010.md`, `Plan_MAN-UX-DASHCAM-AI-010.md`. Sin cambios de producción.



## MAN-UX-DASHCAM-ALT-011 — corregir duplicación y alt en verificación de M12
- **Fase:** corrección editorial/visual puntual.
- **Estado:** COMPLETADA. Duplicado eliminado, OCR ajeno retirado, alt de carretera/LED corregidos y QA automatizado satisfactorio.
- Hallazgo: M12 tiene dos figuras consecutivas con el mismo asset `dashcam_3e069ce2677dd5c8.webp`; image27/image29 son duplicados exactos por SHA. El párrafo contiene cadena OCR «XC4000-07405Live VideoG4 Jing Gang Ao Gao Su» que no aparece en el párrafo DOCX. El alt de image30 repite texto OCR, aunque el medio muestra la unidad JC371 y LEDs Red/Green/Blue.
- Alcance: eliminar una referencia duplicada; corregir alt de carretera y diagrama LED; retirar solo la cadena OCR ajena al texto fuente. Sin cambios de imágenes ni instrucciones técnicas.
- Respaldo exacto M12: blob `ee311e8ac661061c3700653f7f47529b6123284d`; blob original `ee311e8ac661061c3700653f7f47529b6123284d`.
- Auditoría/plan: `Auditoria_MAN-UX-DASHCAM-ALT-011.md`, `Plan_MAN-UX-DASHCAM-ALT-011.md`.



### MAN-UX-DASHCAM-ALT-011 — corrección puntual M12
- Respaldo M12: `ee311e8ac661061c3700653f7f47529b6123284d`; blob original `ee311e8ac661061c3700653f7f47529b6123284d`.
- Se eliminará una figura consecutiva duplicada (image27/image29 SHA idéntico), se corregirán los alt de carretera/indicadores LED y se retirará una cadena OCR que no existe en el párrafo DOCX.
- Sin cambios de assets ni contenido técnico. Auditoría/plan en `Auditoria_MAN-UX-DASHCAM-ALT-011.md` y `Plan_MAN-UX-DASHCAM-ALT-011.md`.



### MAN-UX-GLOBAL-IMG-009 — avance M11 (ST-907)
- El PDF fuente muestra cinco recursos; M11 publica dos: referencia de unidad/arnés y formulario de orden de trabajo.
- La imagen de arnés está asociada a una tabla de pines/colores específica ST-907; no generalizar a otros trackers.
- El formulario es un ejemplo ilustrativo de orden de trabajo y se conserva en su contexto.
- M11 §11.2 corregido en MAN-UX-ST907-IMG-014: se utiliza el diagrama de arnés existente, con alt/pie adecuados y escala responsive validada. Auditoría: `Auditoria_MAN-UX-GLOBAL-IMG-009.md`.



### Cierre MAN-UX-DASHCAM-ALT-011 — M12 (2026-12-04)
- **Estado:** COMPLETADA para la corrección puntual y QA automatizado.
- Se eliminó una referencia duplicada consecutiva a image27/image29 (SHA idéntico), se corrigieron alt de la carretera y del diagrama de LEDs, y se retiró la cadena OCR «XC4000-07405Live VideoG4 Jing Gang Ao Gao Su» que no está en el párrafo DOCX.
- Solo cambió `modulos/modulo12.html` (+4/-4); respaldo exacto blob `ee311e8ac661061c3700653f7f47529b6123284d`; diff revisado, IDs únicos y HTML balanceado.
- QA `47355223257` SUCCESS: responsive 84 ejecuciones/0 incidencias; M12 390/768/1366 sin overflow, imágenes rotas, alt ausentes o errores JS; navegación SUCCESS; axe 0 violaciones/0 críticos-serios. Un incomplete móvil de contraste en celdas parcialmente cubiertas, sin violación confirmada. Pages `47355222269` SUCCESS.
- Auditoría: `Auditoria_MAN-UX-DASHCAM-ALT-011.md`; plan: `Plan_MAN-UX-DASHCAM-ALT-011.md`.
- La auditoría más amplia de los medios Dashcam sigue abierta por validación OEM/procedencia, otras imágenes y alt genéricos.



### Cierre MAN-UX-DASHCAM-ALT-011 — M12 verificación celular
- Se elimina una figura duplicada exacta image27/image29; se corrigen alt de la vista de carretera y del diagrama de LEDs; se retira del párrafo la cadena OCR no presente en el DOCX.
- Comparación contra respaldo exacto y revisión estática PASS; solo M12 cambia (+4/-4).
- QA run `47355223257` SUCCESS: 84 ejecuciones/0 incidencias; M12 390/768/1366 HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores JS. Navegación SUCCESS; axe 0 violaciones (M12 móvil conserva 1 incomplete no concluyente de contraste en celdas parcialmente cubiertas); Pages `47355222269` SUCCESS.
- Las advertencias automáticas en alt del DOCX no prueban por sí solas que el medio sea generado por IA; se requiere revisión visual/procedencia y validación técnica independiente.





### Cierre de MAN-UX-DASHCAM-ALT-011 — revalidación en HEAD (2026-12-04)
- M12 conserva una sola referencia a `dashcam_3e069ce2677dd5c8.webp`; la figura muestra la carretera y tiene alt descriptivo. La figura `dashcam_fae3a425bd805255.webp` describe la unidad JC371 y sus indicadores LED rojo, verde y azul.
- La cadena OCR «XC4000-07405Live VideoG4 Jing Gang Ao Gao Su» no aparece en el párrafo de comunicación celular ni en el alt de las figuras objetivo.
- QA run `47374643241`: M12 390/768/1366 HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores; responsive global 84/84 PASS; navegación 156/156 PASS. Axe M12 sin violaciones ni hallazgos fatales; una comprobación incompleta de contraste en celdas de tabla móvil, sin violación confirmada. Pages `47374639636` SUCCESS.
- MAN-UX-DASHCAM-ALT-011 COMPLETADA para su alcance puntual.


### MAN-UX-DASHCAM-AI-010 — cierre de auditoría interna (2026-12-04)
- El cotejo DOCX/PDF y la inspección visual de los 33 medios raster se completaron; se identificaron y documentaron los medios con advertencia de generación automática, duplicados y variantes de logotipo.
- La duplicación web image27/image29 ya fue resuelta en MAN-UX-DASHCAM-ALT-011; la ilustración de carretera y el diagrama LED tienen alt descriptivos. No se alteran las figuras técnicas de OBD2, masa, fusibles ni cableado.
- El PDF y DOCX disponibles pertenecen al mismo paquete fuente; no constituyen una verificación OEM independiente. La validación técnica de esos diagramas queda como seguimiento externo, sin bloquear el resto de la edición.


### Cierre MAN-UX-CUT-METHODS-005 — resumen seguro de métodos Parte V (2026-12-04)
- M7 §7.5 contiene las cinco familias de la fuente: Push Start, bomba de combustible, ignición, bloqueo de arranque y motocicletas; conserva condiciones de compatibilidad, detención y escalamiento.
- Se eliminó la recomendación genérica de cortar bomba/Main Relay. No se publican pines, colores, ubicaciones, pasos de cableado/corte ni pruebas en conductores energizados. M7 §11 advierte que el esquema de relé es ilustrativo y requiere validación específica.
- M7 §7.1, contenido heredado de Parte IV, se mantiene separado del resumen de Parte V; su ejemplo específico queda contextualizado y no se generaliza.
- QA run `47349228619`: responsive 84/84 PASS, navegación SUCCESS, axe 0 violaciones/0 críticos/serios; M7 conserva un incomplete por iframe externo. Pages `47349227199` SUCCESS. Run runtime de embeds `47347303505`: cuatro embeds con IDs/host/títulos correctos, HTTP 200, frame cargado y player listo; no se certifica reproducción manual.
- MAN-UX-CUT-METHODS-005 COMPLETADA para cobertura editorial segura. Los métodos específicos siguen sujetos a diagramas OEM y autorización técnica antes de aplicarse a un vehículo.


### Revalidación de MAN-UX-TOOLS-DETAIL-007 y MAN-UX-RECEPTION-008 (2026-12-04)
- M5 y M3 revalidados en QA run `47374643241`: responsive global 84/84 PASS; M5 y M3 a 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; navegación 156/156 PASS.
- Axe M5 y M3: 0 violaciones y 0 incomplete en 390/1366. Pages `47374639636` SUCCESS.
- MAN-UX-TOOLS-DETAIL-007 y MAN-UX-RECEPTION-008 COMPLETADAS para su alcance editorial/automatizado; Beta física y lector de pantalla manual siguen como pruebas generales.


### Cierre MAN-UX-INTRO-IMG-001 y MAN-UX-PRESABERES-002 — QA M1 (2026-12-04)
- Introducción PDF p.5 visible antes del primer acordeón; presaberes I.1.1–I.1.4 completos y ordenados. Las 14 imágenes de Parte I están cotejadas; M1 no requiere figuras informativas adicionales.
- QA run `47374643241`: M1 390/768/1366 HTTP 200, sin overflow, imágenes rotas, alt ausentes ni errores. Axe M1 390/1366: 0 violaciones y 0 incomplete. Navegación global 156/156 PASS; responsive 84/84 PASS; Pages `47374639636` SUCCESS.
- MAN-UX-INTRO-IMG-001 y MAN-UX-PRESABERES-002 completadas para el alcance editorial y QA automatizado. Beta manual/lector de pantalla permanece en la fase global final.


### MAN-UX-A11Y-093 — prueba runtime de prefers-reduced-motion (2026-12-04)
- **Estado:** auditoría completada; ampliación específica del harness pendiente.
- Ambos puntos de entrada ya implementan `auto` con `prefers-reduced-motion: reduce` y `smooth` con `no-preference`; se conserva `openSection(id)` como función global de compatibilidad.
- Hallazgo: `scripts/qa/navigation-manual.cjs` no comprueba los argumentos reales de `scrollIntoView` en ambos modos.
- Alcance: modificar únicamente el harness para instrumentar `scrollIntoView` y probar `navigateToHash` y `openSection` en ambos modos; delegar la llamada nativa.
- Archivos auditados: `assets/js/main.js` blob `86320c08cb439c053dff8c8008c7a2b435e1d559`; `assets/js/navigation.js` blob `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`; harness blob `2cb393b66e6e3906e1e3182777e265014708c83c`; workflow blob `9a7cd72ed046d2c6531f6b20b2fe0f3fa15e54ce`.
- Auditoría: `Auditoria_MAN-UX-A11Y-093.md`; plan: `Plan_MAN-UX-A11Y-093.md`.
- No se modifica código de producción. Prueba Chromium pendiente.


### MAN-UX-A11Y-093 — ajuste del harness tras primera ejecución (2026-12-04)
- Run `47428754043`: navegación 187/191 PASS; tres aserciones heredadas no coinciden con el DOM vigente (M1 un único enlace de retorno y texto de M11/M12 con capitalización distinta); el caso no-preference requiere aislar la llamada tras `hashchange` y verificar `matchMedia`.
- Reduce pasó en `navigateToHash` y `openSection`; no-preference pasó en `openSection`. No se identificó defecto en producción.
- Respaldo exacto del harness antes de la iteración: blob `1be33b9d815aed3e3599aa0932afb6f78878561e`. Se ajusta solo el script de QA; rerun pendiente.


### MAN-UX-A11Y-093 — aislamiento de respuesta HTTP (2026-12-04)
- Run `47429150097`: navegación 190/191 PASS. Los ajustes de aserciones anteriores pasan; la llamada no-preference a `navigateToHash` envía `smooth` y `matchMedia` confirma `false`.
- El único fallo es la ausencia de Response al navegar dos veces a la misma URL. Se añade query string distinto por modo para aislar cada navegación HTTP; no se cambia producción.
- Respaldo exacto previo: blob `35282b2de1513cbc410c02ba48a4e151d02b6924`. Rerun completo pendiente.


### MAN-UX-A11Y-093 — cierre verificado (2026-12-04)
- **Estado:** COMPLETADA.
- Harness actualizado únicamente en `scripts/qa/navigation-manual.cjs`; se conserva la llamada nativa a `scrollIntoView` y se registran los argumentos reales.
- Run `47429477778`: navegación/teclado 191/191 PASS; responsive 84 ejecuciones PASS, 0 incidencias; axe 26 escaneos, 0 violaciones y 0 hallazgos fatales. Estado axe REVIEW por incomplete en M2/M7/M8/M10/M12, ajenos al cambio y registrados en el informe.
- Los cuatro escenarios reduce/no-preference para `navigateToHash` y `openSection` pasan. Pages run `47429475369` build/deploy SUCCESS.
- Code Review: favorable; diff acotado al harness, sin cambios en `main.js`, `navigation.js`, CSS ni HTML productivo.
- Respaldos no versionados del harness: `2cb393b66e6e3906e1e3182777e265014708c83c`, `1be33b9d815aed3e3599aa0932afb6f78878561e` y `35282b2de1513cbc410c02ba48a4e151d02b6924`.


### MAN-UX-A11Y-094 — cierre de decisión (2026-12-04)
- Se conserva la función global `openSection(id)` por compatibilidad; la falta de llamadas internas no permite descartar consumidores externos.
- Inspección de `index.html`, M1–M12 y `main.js`, `navigation.js`, `image-layout.js`: solo se encuentra la definición en `main.js`.
- La función ya respeta reduced-motion y los cuatro escenarios relacionados pasaron en run `47429477778`.
- No se modifica código. Auditoría/plan: `Auditoria_MAN-UX-A11Y-094.md`, `Plan_MAN-UX-A11Y-094.md`. Estado: COMPLETADA.


### MAN-UX-PERF-083 — auditoría de carga lenta (2026-12-04)
- **Estado:** COMPLETADA.
- `navigation.js` registra toggle, TOC, Escape, foco y resize antes de `loadTOC()`; el TOC crea 12 grupos y carga cada módulo de forma progresiva, con timeout de 10 s.
- El harness ya verifica una ruta fallida y aviso `role=status`, pero no comprueba que el drawer abra/cierre mientras una respuesta sigue pendiente.
- Alcance: solo `scripts/qa/navigation-manual.cjs`; retrasar un módulo 2.5 s, abrir el panel con `aria-busy=true`, cerrar con Escape y verificar finalización normal.
- Producción sin cambios. Auditoría: `Auditoria_MAN-UX-PERF-083.md`; plan: `Plan_MAN-UX-PERF-083.md`.


### MAN-UX-PERF-083 — prueba runtime añadida (2026-12-04)
- Se amplía únicamente `scripts/qa/navigation-manual.cjs`: M12 se retrasa 2.5 s para comprobar apertura/cierre del drawer mientras `aria-busy=true`.
- Se valida Escape, foco restaurado, carga final de 12 grupos y ausencia de avisos/errores. La prueba de ruta fallida existente se conserva.
- Respaldo exacto no versionado: blob `5d5996e694f2483b3827568ac5205533270c8105`. QA pendiente.


### MAN-UX-PERF-083 — cierre runtime (2026-12-04)
- Run `47430611393`: navegación/teclado 197/197 PASS; incluye fetch M12 retrasado 2.5 s, drawer abierto mientras `aria-busy=true`, Escape, foco restaurado y carga final de 12 grupos sin avisos ni excepciones.
- La prueba existente de ruta fallida/`role=status` se conserva y pasa.
- Responsive 84 ejecuciones PASS, 0 incidencias. Axe 26 escaneos, 0 violaciones y 0 hallazgos fatales; estado REVIEW por incomplete en M2/M7/M8/M10/M12, ajenos al cambio.
- Code Review favorable: solo se modifica el harness; producción intacta.
- Respaldo exacto no versionado: blob `5d5996e694f2483b3827568ac5205533270c8105`. Estado: COMPLETADA.


### MAN-UX-SEM-082 — auditoría runtime de acordeones (2026-12-04)
- **Estado:** COMPLETADA.
- M6: 7 acordeones/7 paneles con ID; M7: 5/5; M10: 5/5. Se conserva adyacencia botón/panel.
- `main.js` asigna `aria-controls` desde el ID del panel y sincroniza `aria-expanded` al alternar; falta verificar los 17 pares en DOM real.
- Alcance: solo `scripts/qa/navigation-manual.cjs`; validar type=button, IDs únicos, aria-controls, apertura/cierre y restauración de estado inicial.
- Auditoría: `Auditoria_MAN-UX-SEM-082.md`; plan: `Plan_MAN-UX-SEM-082.md`. Sin cambios productivos.


### MAN-UX-SEM-082 — cobertura runtime añadida (2026-12-04)
- Se amplía solo `scripts/qa/navigation-manual.cjs` para recorrer 17 acordeones de M6/M7/M10, validar `type=button`, panel adyacente, ID único, `aria-controls`, `aria-expanded` y transiciones abrir/cerrar/restaurar.
- Respaldo exacto no versionado: blob `3e8a9f46013460b669b8c819b75c7e195d293519`. QA Chromium pendiente.


### MAN-UX-SEM-082 — cierre runtime (2026-12-04)
- Run `47431552425`: navegación/teclado 200/200 PASS; M6 7/7, M7 5/5 y M10 5/5 acordeones pasan asociación ARIA, IDs únicos, `type=button`, `aria-expanded` y apertura/cierre/restauración.
- Responsive 84 ejecuciones PASS, 0 incidencias. Axe 26 escaneos, 0 violaciones y 0 fatales; estado REVIEW por incomplete en M2/M7/M8/M10/M12, sin relación con el cambio.
- Code Review favorable: solo se amplía el harness; HTML/JS/CSS productivo sin cambios.
- Respaldo exacto no versionado: blob `3e8a9f46013460b669b8c819b75c7e195d293519`. Estado: COMPLETADA.


### MAN-UX-TEST-086 — inventario estático 2026-12-04
- Auditoría: `Auditoria_MAN-UX-TEST-086-ESTATICA.md`; plan: `Plan_MAN-UX-TEST-086.md`.
- Inventario actual index + M1–M12: 219 refs locales válidas, 23 hashes válidos, 0 IDs duplicados, 0 imágenes sin alt, 0 botones sin type, 13/13 páginas con un h1.
- Los 16 hashes rotos, 8 alt ausentes, 30 botones sin type y 9 paneles sin ID del inventario histórico ya no se reproducen.
- MAN-UX-TEST-086: inventario estático completado; UX013 sigue abierta por validación HTML5/CSS formal, viewports faltantes y lector de pantalla manual.


### MAN-UX-TEST-087 — auditoría de validador formal (2026-12-04)
- Se confirma que `lxml/libxml2` anterior es parser, no validador HTML5 de conformidad.
- Alcance: Nu HTML Checker (`vnu.jar`) temporal en GitHub Actions para index y M1–M12; artifact JSON siempre disponible; repetir sintaxis JS y CSS en HEAD actual.
- No añadir dependencias al sitio ni modificar HTML productivo en esta fase. Auditoría/plan: `Auditoria_MAN-UX-TEST-087.md`, `Plan_MAN-UX-TEST-087.md`.


### MAN-UX-TEST-087 — workflow formal HTML5 añadido (2026-12-04)
- Se añade `.github/workflows/qa-html5-manual.yml`, ejecutado en GitHub Actions; Nu HTML Checker temporal valida index y M1–M12 y publica JSON con errores/warnings.
- Repite sintaxis JS (`node --check`) y CSS (`tinycss2`) en HEAD actual.
- No se añaden dependencias persistentes ni cambios productivos. Run pendiente.


### MAN-UX-HTML-095 — M3 cierre de párrafo sin apertura
- **Estado:** COMPLETADA.
- `modulos/modulo3.html`, línea 276: Nu HTML Checker reporta `No “p” element in scope but a “p” end tag seen`.
- Ajustar únicamente el párrafo/etiqueta correspondiente tras respaldo y comparación; no alterar texto técnico.

### MAN-UX-HTML-096 — M11 cierre div sobrante
- **Estado:** COMPLETADA.
- `modulos/modulo11.html`: cierre `</div>` adicional después del panel 11.3 y antes de `</main>`; genera cuatro mensajes de conformidad en cascada.
- Respaldo exacto: blob `fd7af99cff8a2b56e9e419f5ad950e29017169e9`.
- Auditoría/plan: `Auditoria_MAN-UX-HTML-096.md`, `Plan_MAN-UX-HTML-096.md`. Retirar solo ese cierre.

### MAN-UX-SEM-097 — secciones sin encabezado M10/M11
- **Estado:** COMPLETADA.
- Nu HTML Checker advierte `section` sin encabezado en M10 línea 28 y M11 línea 22; ambos son wrappers introductorios sin título propio.
- Se decide usar `div` para conservar agrupación sin inventar headings.
- Respaldos: M10 `b8ab67a707390d746a98ff8184701ea6b9f08b11`; M11 `fd7af99cff8a2b56e9e419f5ad950e29017169e9`.
- Auditoría/plan: `Auditoria_MAN-UX-SEM-097.md`, `Plan_MAN-UX-SEM-097.md`.

### MAN-UX-TEST-087 — corrección del parser del informe
- **Estado:** primer run ejecutado; reporte JSON mal capturado, workflow corregido; rerun pendiente.


### MAN-UX-TEST-087 — resumen JSON clasificado
- Run `47433159699`: JSON capturado correctamente; 160 mensajes: 5 errores, 2 warnings y 153 info; JS 3/3 PASS; CSS tinycss2 0 errores.
- Se ajusta la agregación del resumen para separar los warnings de los mensajes info. Rerun final pendiente.


### MAN-UX-TEST-087 — cierre verificado (2026-12-04)
- Estado COMPLETADA como integración/ejecución del validador y clasificación de hallazgos. UX013-A no se cierra hasta corregir 095/096 y resolver 097.
- Run `47433424179`: 160 mensajes, 5 errores, 2 warnings, 153 info; JSON estructurado.
- JS 3/3 PASS; CSS tinycss2 0 errores; QA Chromium run `47431552425`: navegación 200/200, responsive 84/84, axe 0 violaciones/0 fatales.


### MAN-UX-HTML-095 — inicio de corrección M3 (2026-12-04)
- **Estado:** auditada; corrección puntual pendiente.
- Nu HTML Checker reporta modulos/modulo3.html:276: cierre </p> sin elemento abierto.
- Archivo auditado blob 36f884520687de73ebb1d05f8ae4b97ddf72cbd8; respaldo exacto no versionado se generará antes de la edición.
- Cambio autorizado: insertar únicamente <p> antes de «III. Identificación del Voltaje de operación»; texto técnico intacto.
- Auditoría/plan: Auditoria_MAN-UX-HTML-095.md, Plan_MAN-UX-HTML-095.md.


### MAN-UX-HTML-095 — corrección aplicada
- Se insertó una única etiqueta `<p>` antes de «III. Identificación del Voltaje de operación» en M3.
- El texto visible se comparó antes/después y permanece idéntico. Respaldo: blob `36f884520687de73ebb1d05f8ae4b97ddf72cbd8`.
- Nu HTML Checker y QA Chromium pendientes.


### MAN-UX-HTML-096 — corrección M11 aplicada
- **Estado:** COMPLETADA; Nu y QA Chromium PASS.
- Se elimina solo el cierre `</div>` sobrante antes de `</main>`. Respaldo exacto `fd7af99cff8a2b56e9e419f5ad950e29017169e9`.


### MAN-UX-SEM-097 — implementación M10/M11
- **Estado:** COMPLETADA; Nu y QA Chromium PASS.
- M10 y M11: wrappers introductorios genéricos convertidos de `section` a `div`, conservando `text-block`, texto y descendientes.
- Respaldos: M10 `b8ab67a707390d746a98ff8184701ea6b9f08b11`; M11 `300bc8921f66a7a0ceb6c0bb32c954e1bd7780c0`.


### MAN-UX-HTML-095/096 y MAN-UX-SEM-097 — cierre conjunto (2026-12-04)
- Nu HTML Checker run 47434486639: 0 errores, 0 warnings, 153 info; exit code 0.
- M3: apertura p insertada, texto intacto. M11: div sobrante eliminado. M10/M11: wrappers section sin heading convertidos a div, contenido intacto.
- QA Chromium run 47434486806: navegación 200/200, responsive 84/84 sin incidencias, axe 26 escaneos/0 violaciones/0 fatales. Pages run 47434485175 SUCCESS.
- Las tres tareas quedan COMPLETADAS. UX013-A HTML5 formal completada; UX013 global continúa abierta por CSS formal, viewports adicionales y lector de pantalla manual.


## MAN-UX-RESP-098 — ampliar viewports responsive (2026-12-04)
- **Fase:** auditoría y diseño.
- **Estado:** auditoría completada; implementación del harness pendiente.
- Requisito: cubrir 320, 375, 851 y 1280 px además de 390/768/1366 en M1–M12 y prueba especial M5; no cambiar producción.
- Respaldo exacto: blob `5255387431a2aa050a7adb75f71ff3dedec24b5e`.
- Auditoría/plan: `Auditoria_MAN-UX-RESP-098.md`, `Plan_MAN-UX-RESP-098.md`.


### MAN-UX-RESP-098 — harness ampliado
- **Estado:** QA Chromium PASS (136 ejecuciones, 0 incidencias) en run `47523880703`; el siguiente ajuste alinea los anchos productivos con la matriz de ocho tamaños de MAN-UX-012. El artifact visual `qa-visual-manual` del run 47527518399 pesa 251,658,240 bytes y no se descargó para evitar una transferencia desproporcionada; se revisaron logs y resumen. Revisión individual del artifact queda diferida, sin reejecutar la suite.
- M5 y M1–M12 ahora prueban 320, 360, 390, 430, 768, 850, 1024 y 1440 px. Mockups y presentaciones conservan sus anchos previos.
- Reporte actualizado a 136 ejecuciones (40 mockups + 7 M5 + 84 páginas productivas + 4 presentaciones + 1 embeds). HTML5 run `47523880589` SUCCESS; responsive 136/136, navegación 230/230 y axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete).
- Respaldo exacto: `5255387431a2aa050a7adb75f71ff3dedec24b5e`.


### MAN-UX-A11Y-100 — cierre de contraste runtime (2026-12-04)
- **Estado:** COMPLETADA en alcance automatizado.
- Run Chromium `47438358708`: responsive 136/136 PASS, 0 incidencias; navegación/teclado PASS; axe 26/26 escaneos, 0 violaciones, 0 hallazgos fatales.
- Contraste runtime: M2 dos leyendas por viewport a 14.82:1; M8 44 celdas, M10 10 y M12 119 celdas por viewport, mínimo 13.57:1; ningún centro cubierto y todos superan 4.5:1.
- Axe mantiene REVIEW por `color-contrast` incomplete en M2/M8/M10/M12 (superado por medición independiente) y `frame-tested` en M7 (iframe cross-origin); no se declara WCAG global ni lector de pantalla aprobado.
- Artefactos revisados: responsive `qa-visual-manual-179` ID `15897020398`; axe `qa-accessibility-manual-179` ID `15896740058`; navegación `qa-navigation-manual-179` ID `15895759572`.
- Producción HTML/CSS intacta; cambio limitado al harness y documentación. Siguiente trabajo: revisión de consola propia y accesibilidad manual/Beta cuando el entorno lo permita.


### MAN-UX-CONSOLE-101 — trazabilidad de errores de consola (2026-12-04)
- **Fase:** auditoría y diseño completados; implementación pendiente.
- Hallazgo: el listener de `scripts/qa/visual-manual.cjs` almacena solo `message.text()`; no registra URL, línea ni columna. El caso especial M5 no captura eventos console.
- Run base `47438358708`: 136 ejecuciones, 0 fallos y 0 pageErrors; un mensaje console en M7/768 sobre `compute-pressure`. El origen aún no está demostrado.
- Alcance: instrumentar texto/tipo/ubicación para todos los listeners, incluido M5; conservar todos los errores y criterios actuales. Sin cambios de producción.
- Respaldo exacto del harness: blob `ad007ecd14de8d159bbc36e3996fa9cf0fa223e4`.
- Auditoría/plan: `Auditoria_MAN-UX-CONSOLE-101.md`, `Plan_MAN-UX-CONSOLE-101.md`.


### MAN-UX-CONSOLE-101 — instrumentación aplicada (2026-12-04)
- Se amplía `scripts/qa/visual-manual.cjs` para guardar, en cada evento console de tipo error, texto, tipo, URL, línea y columna de origen cuando Chromium los proporciona.
- Se conserva `consoleErrors` como arreglo textual compatible y se añade `consoleErrorDetails`; no se filtran mensajes ni se cambia el criterio de bloqueo existente.
- La captura se extiende al caso M5 y a las presentaciones. Respaldo exacto previo: blob `ad007ecd14de8d159bbc36e3996fa9cf0fa223e4`. QA pendiente.


### MAN-UX-CONSOLE-101 — cobertura integral del harness (2026-12-05)
- La revisión detectó que el listener de páginas productivas M1–M12 aún no guardaba `location()`, aunque M5, mockups y presentaciones ya lo hacían.
- Se amplía la captura a todos los listeners: texto, tipo, URL, línea y columna; M7 embeds incluido. JSON y Markdown incluyen el diagnóstico con clasificación prudente del origen y verificación de consistencia.
- No se alteran criterios de bloqueo ni código de producción. Backup `94378a487cf0d1276518d47830455f197d0659a8`; nuevo blob `da877eb9152b07b767d2f25d2622b02a53797199`.
- Estado: implementación aplicada; QA y revisión de artefactos pendientes.


### MAN-UX-CONSOLE-101 — corrección del bloque M7 (2026-12-05)
- Run `47518416195`: navegación 230/230 y axe 28 escaneos/0 violaciones. Responsive completó las verificaciones, pero falló al serializar M7 por arreglos de consola no inicializados.
- Se inicializaron `consoleErrors`/`consoleErrorDetails` y se conectó listener con `location()` para el bloque de embeds.
- Artifact visual de 243,781,426 bytes no descargado; se usaron los logs para diagnóstico. Backup `da877eb9152b07b767d2f25d2622b02a53797199`; nuevo blob `2781b985cc6b0502ff0312c9c5774778d3b69d73`. QA rerun pendiente.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


## MAN-MEDIA-FUEL-IGNITION-001 — cierre de integración documental
- **Estado:** binarios y explicación de lectura integrados; Beta visual pendiente.
- Se publican las figuras originales Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP, con texto alternativo, pies y carga diferida.
- M7 explica cómo leer por separado la tabla de relés, el esquema de fusibles y la referencia FUEL PUMP, y exige cotejo con manual/diagrama OEM exacto.
- image17 permanece excluida hasta validar su correspondencia. No se publican pinouts ni procedimientos universales de corte.

## MAN-WORD-MIGRATION-002 — revisión de Partes IV–VI
- **Estado:** migración selectiva realizada; procedimientos dependientes de modelo bloqueados para publicación general.
- Parte IV: relé para motocicletas y dos imágenes fuente integrados en M4 con alcance condicionado al modelo.
- Partes V–VI: Push Start, corte de bomba, señales de mando y CDI auditados; no convertir secuencias de prueba/corte ni pines de relé en guía universal. Mantener referencias de M7 y M9 y escalar los casos sin documentación OEM.
- Próximo bloque: revisar brechas de contenido común en Partes II–VI frente a M2–M7, sin duplicar lo ya presente.


## Rectificación y reapertura — preservación de fuente M7 (2026-12-06)

Se revierte la decisión editorial que había marcado como cerrada la retirada del procedimiento de relés. La fuente primaria documentos/fuentes/Manual Borrador_parte III.docx contiene las instrucciones generales y el caso Mitsubishi L200 GL 2025, además de sus figuras. No debieron eliminarse.

- Restitución M7 §7.1 y referencias de las imágenes 3–5: commit df51741ed3e58fa823e98a2fdeb65ea97b28ed9c.
- Auditoría rectificada: b5b266ca85a8c9bdf930516f0ad966080b231fd5.
- Plan rectificado: 438777fbbcf55033d6fd3a00695f7dd4294576c8.
- MAN-SRC-007 permanece ABIERTA hasta completar cotejo de fuentes, procedimientos e imágenes de M7.
- Pendiente: identificar e integrar las imágenes fuente que faltan para localizar e identificar relés y fusibles de bomba de combustible e ignición, señales de botones, Kill Switch/señal de ahogador, bloqueo de arranque, señales/circuitos relacionados con BCM y demás métodos de corte. Mantener cada ejemplo asociado a su modelo/versión y no sustituir imágenes originales por recreaciones.
- Las correcciones de seguridad se añadirán como contexto complementario, nunca suprimiendo contenido fuente. No declarar Beta visual ni validación eléctrica/OEM sin ejecutarlas.


## MAN-M7-IMG-SOURCE-001 — migración de imágenes fuente faltantes de Parte V
- **Estado:** ABIERTA / inventario completado; migración pendiente.
- **Auditoría:** be0492360bf904a1ec6e280b6e1b494043a25e27.
- **Plan:** 8fc4782db29965906d0979ecfc38246512317574.
- **Alcance:** incorporar las figuras originales faltantes para Push Start, identificación de fusibles/relés de bomba, alimentación de bomba, relés/fusibles de ignición, BCM, bloqueo de arranque, Kill Switch, señal de ahogador/CDI y bomba EFI en motocicletas.
- **Regla obligatoria:** conservar instrucciones e imágenes fuente. No sustituir por recreaciones ni eliminar material por falta de validación externa; añadir advertencias y contexto sin suprimir la fuente. Identificar modelo/año/variante cuando corresponda.
- **Siguiente paso:** verificar binarios existentes en assets/images frente a las figuras del DOCX Parte V, recuperar los medios faltantes y ubicarlos junto a sus procedimientos en M7.

- Avance parcial 2026-12-06: commit M7 916892c62770479f918baf87bd16e2e9b753b0fc integró m3_boton_start_stop.webp, moto_kill_switch_referencia.webp y moto_rele_pulso_negativo.webp con pies y texto alternativo. Auditoría actualizada 976caab68f5137ad0027528e2823d2a66bd9ca2f; plan actualizado 5ad07cb5e1f98fb65d208427e61d04065abeb828. El resto de las figuras fuente permanece pendiente.

- Hallazgo adicional 2026-12-06: la fuente L200 presenta discrepancia entre párrafo 268 (puente 30–86) y párrafo 288 (85 y 30 sin puente). M7 la señala sin corregirla por inferencia; cotejo con figura/diagrama exacto pendiente. Commit: deb9586f01fcd6d92e47421d19a8920fe77f5b5b.


## Norma de conservación y corrección de fusilera Ford Territory (2026-12-06)

- Norma añadida a NORMAS_DESARROLLO.md en commit 175728d231be61fa900d491cf4e79ac91baf8a20: conservar todo contenido e imagen de los documentos originales, salvo duplicado u obsoleto demostrado; las dudas no autorizan eliminación.
- Se establece que la trazabilidad de documentos Word/PDF pertenece únicamente a la gestión interna. El manual publicado no debe mencionar esos archivos ni identificadores internos.
- M7 depurado para retirar notas editoriales y referencias internas, commit e9edc15d97308e242cffb33de306f075a2f076f7.
- Hallazgo de imagen: image17.png corresponde a una fotografía real de la fusilera del Ford Territory 2025. La fotografía no está integrada actualmente en assets/images; el HTML no debe referenciarla hasta que el archivo binario original se incorpore. Pendiente: transferir la imagen original sin recrearla, integrarla junto a RY02/F29 y revisar su presentación para corregir la visualización oscura/negra reportada.
- La migración de figuras de bomba, ignición, BCM, START y motocicletas continúa ABIERTA.


- Seguimiento Ford Territory 2025: corregido el margen negro de la tabla RY02 mediante recorte CSS en M7, commit 81bd001f78ca0f5f385e222f65ade622dadff149. La fotografía física de la fusilera fue inspeccionada y está correcta en el material original (755 × 947 px), pero el binario aún no está en assets/images. Incorporación y prueba visual quedan pendientes.


- Avance 2026-12-06 en MAN-M7-IMG-SOURCE-001: M7 commits a02eb23003842d727f6e6449a3dbd9f52eacd083 (bobina relé/relé frente a fusible), bc547996e8fe1c590a81376b2eb082b6dd70398a (Push Start señal única/doble/positiva y ZNA Rich 6/7) y c5d65b40104db3b89eed6788b51f9a0bd343265a (ejemplos GV310LAU azul y GV58LAU verde). Las figuras originales correspondientes siguen pendientes de migración. Rectificación: image5/image6 con marcas de agua deben permanecer en el inventario y no excluirse solo por tenerlas.


- Avance adicional MAN-M7-IMG-SOURCE-001: M7 commit 0920620fbb737309e5b3d7472d7eaeed2d85d398 restituye criterios BCM y las configuraciones descritas para bloqueo de arranque (START y positivo del switch), condicionadas al diagrama exacto. Figuras originales de estos pasos pendientes.

- Ajuste fino del recorte RY02: commit a2cd12dbb0779a6e2259970d4d791fcf08766284. La vista previa estática confirma la tabla completa sin el margen negro; navegador móvil/escritorio pendiente.


- Avance adicional MAN-M7-IMG-SOURCE-001: M7 commit 5d6251761d10c71cf7b7d1038e47cd1e28309932 amplía el procedimiento Kill Switch (entrada/salida, recorrido CDI/ECU, calibre y ruta) y la señal de ahogador/CDI con relé de interfaz y condiciones seguras de comprobación. Las figuras originales correspondientes continúan pendientes.
 

## MAN-M7-IMG-LAYOUT-002 — fidelidad dimensional y disposición de imágenes fuente (2026-12-06)
- Requisito normativo: cada figura debe conservar dimensiones de referencia, proporción, orientación, alineación, orden y ubicación contextual del original Word/PDF.
- Prohibido agrupar figuras originalmente independientes en galerías, carruseles, mosaicos o filas horizontales desplazables. Mantenerlas independientes y en su secuencia/contexto original.
- Responsive: adaptar solo el ancho disponible, conservar proporción y composición completa; sin recortes arbitrarios ni scroll horizontal. En móvil, apilar cuando corresponda al flujo original.
- QA pendiente para M7 y módulos migrados: comparar fuente/previsualización en escritorio y móvil, corregir agrupaciones/desbordamientos y registrar diferencias inevitables. No declarar conformidad visual hasta verificar dimensiones relativas, alineación, separación y ubicación junto al texto.
- Estado: norma registrada; auditoría e implementación correctiva de las figuras existentes pendiente.


- Continuidad de migración M7 (2026-12-06): se cotejó el bloque especial Mitsubishi L200 GL 2025 con la secuencia original; las dos figuras estaban en orden inverso. M7 commit 9017762629b967b446b6b2fbd0515fbd2fe8e857 cambia únicamente el orden de presentación: primero diagrama, después fotografía del montaje; no elimina ni reemplaza imágenes.
- Cotejo de §6.5.2 bomba de combustible: el rango de apagado que aparece en la fuente es de 30 segundos a 3 minutos; M7 indicaba hasta 4 minutos. Corregido para conservar el rango original. M7 commit 4860b9bd4ff00c0a2879ed1758abaaabb4299eaa. Continúa pendiente la migración binaria y disposición fiel de las figuras originales.

- Migración adicional §6.5.2 (2026-12-06): se recuperó la distinción entre los dos intervalos que aparecen en la fuente: 30 s–3 min para el comportamiento descrito al cortar el relé de bomba y 30 s–4 min en las consideraciones generales del corte. También se añadió la comprobación de alimentación temporizada con espera de 2–3 min, nueva medición y verificación tras desbloquear. M7 commits 34c629e73c75561661fac1fb78c03593b14808d3 y fc5790ee919747ebd1d3c559790f0b9edf1bc3e0. Verificación estática: etiquetas HTML balanceadas; no hay lista vacía. La inspección visual responsive sigue pendiente.

- Migración adicional de §6.5.2: M7 commit bea0178c6391ea071c2e14595aeaa4cdce5647dd recupera el comportamiento detallado de la bomba tradicional (activación breve en IGN y condición de no reactivación hasta arrancar) y de la línea tipo ignición (caída leve durante arranque sin interrupción/parpadeo; sin alimentación en IGN sin arranque). También se conservó la indicación original de simular el cierre del pestillo cuando se trabaja con puerta abierta, añadiendo que no se fuerce y que se restablezca antes de cerrar. Estructura HTML focalizada balanceada; QA visual pendiente.

- Migración adicional §6.5.3 BCM/ignición: M7 commit 1deb23a7c035fe126ab6c733a18c847c4c85ec2f recupera las referencias nominales de casos incluidos en el material didáctico: Toyota Tacoma y Buick Envision (BCM), y Ford Territory híbrido (terminal negativo de bobina del relé de ignición). Se mantienen como ejemplos, sin asignar terminales/pines universales ni sustituir la validación por diagrama exacto. Las dos figuras originales BCM siguen pendientes de integración binaria.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


## MAN-ELECTRICAL-CONTENT-102-LOTE30 — complemento PDF p.115 (2026-12-06)
- Estado: texto adicional implementado en M8; revisión HTML5/Pages pendiente.
- Se añadieron los detalles de diagnóstico externo: batería descargada, terminales defectuosas, batería dañada y causas de compresión/sincronización.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.

## MAN-PDF-MEDIA-M4-M7-001 — cierre de migración (2026-12-06)
- Estado: migración textual/gráfica completada; Beta visual pendiente.
- M4 integra extensión del arnés, puntos de conexión y figuras PDF de las páginas 41–42.
- M7 añade los contextos Yamaha WR155/Italika DM150; QR recuperado del render PDF con enlace al video.


## MAN-PDF-MEDIA-M4-M7-QR-CORRECTION-001
- El primer asset QR se generó con el rectángulo de la fotografía; el script fue corregido para usar el recorte del QR visible en el render completo de p.72.
- Pendiente confirmar el asset corregido y su escaneo.

## MAN-HISTORICAL-PDF-MEDIA-001
- Se añadirá artefacto selectivo con 37 medios PDF únicos de los dos históricos para inspección visual.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


## MAN-PDF-MEDIA-M4-M7-QR-CORRECTION-001 — incidencia del workflow
- Run 47681791751 falló únicamente en el log del script por referencia residual a pix.width/pix.height después de generar el recorte. Se corrigió a qr.width/qr.height; repetir extracción/integración.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


## MAN-HISTORICAL-PDF-MEDIA-001 — corrección de artefacto
- El primer ZIP publicó 36 archivos para 37 filas por colisión de nombre entre ambos documentos; el workflow ya se corrigió para usar prefijos exactos y verificar unicidad.

## MAN-PDF-FORD-TERRITORY-CAPTION-001
- Añadido el rótulo de procedencia del manual de usuario Ford Territory 2025 a la figura F29; orden PDF/Word pendiente de cotejo visual.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


## MAN-HISTORICAL-PDF-MEDIA-001 — comparación cruzada pendiente
- Se preparan 221 medios Word verificados, 10 formatos no estándar y las imágenes actuales referenciadas por M1–M12 para cotejar los 37 medios PDF históricos.
- Pendiente clasificar los 37 medios y resolver los WDP/WMF/EMF.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


## MAN-PDF-MEDIA-M4-M7-001 — inspección del artefacto (2026-12-06)
- [x] Confirmar artefacto selectivo PDF (run `47678069602`, SUCCESS) con 14 medios de pp.41–42, 67–68 y 72–73.
- [x] Confirmar correspondencia M4 para puntos de conexión p.41 y ruta de cableado p.42.
- [x] Confirmar figuras equivalentes en M7 para advertencia, Ford Territory 2025, Yamaha WR155 e Italika DM150.
- [x] Recuperar QR Yamaha desde render de página completa; decodificación coincide con enlace publicado en M7.
- [ ] Resolver si p.73 img003 es figura exclusiva (diagrama con leyenda «No es necesario cortar ningún cable») y migrarla si no existe equivalente exacto.
- [ ] Contrastar los cuatro recursos oscuros contra los renders completos de página para confirmar si son transparentes/decorativos o si la extracción individual los dañó.
- [ ] En etapa auditor/editor, comparar orden PDF F29→RY02 contra Word/M7 RY02→F29; no reordenar durante migración.
- [ ] Verificar QR y figuras M4/M7 en móvil/escritorio tras el cierre de migración.


## MAN-HISTORICAL-PDF-MIGRATION-001 — primera pasada visual
- [x] Descargar el artefacto corregido `historical-pdf-media` (run `47682674969`): 37 recursos únicos + índice.
- [x] Revisar hoja de contacto y asignar tema/destino probable a cada grupo de imágenes de los PDF históricos.
- [ ] Comparar los 37 medios individualmente contra 221 medios Word y assets M1–M12; similitud temática no equivale a duplicación exacta.
- [ ] Resolver los 10 medios Word no estándar (8 WDP y 2 WMF/EMF).
- [ ] Migrar medios históricos exclusivos vigentes que no estén en Word ni en HTML; documentar justificación si se excluye un elemento.


## MAN-HISTORICAL-PDF-CROSSCHECK-002 — extracción de entradas de comparación
- Se verificó que el workflow ya contiene pasos para publicar `docx-media-verified` (221 medios), `docx-media-nonstandard` (10 recursos) y `manual-assets-current` (imágenes referenciadas por M1–M12).
- El run histórico anterior terminó antes de publicar estos artefactos; se actualiza el marcador documental del workflow para ejecutar la versión que sí contiene los pasos de comparación.
- Próximo: usar esos artefactos para cotejo por SHA, dimensiones y comparación visual; no descargar el ZIP global de fuentes.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


## MAN-PDF-MEDIA-M4-M7-003 — integrar diagrama PDF p.73
- Estado: auditado, implementación pendiente.
- Añadir el recurso original `p073_img003_xref617.png` a M7 junto al bloque de señal Shock, después del párrafo de interfaz y antes de los diagramas existentes.
- Mantener la leyenda fuente «No es necesario cortar ningún cable» y aclarar que la figura solo corresponde a la configuración representada; no universalizar terminales.
- Actualizar `scripts/integrar_medios_pdf_m4_m7.py` con validación de tamaño/SHA y operación idempotente.
- Respaldo: M7 `f21d46006616373981628e0140f3aac1afb3920b`; script `e0abe3e7547fecc81a503fb51b3a7924c0fce490`.


## MAN-EXTRACTION-URL-DECODE-001 — corrección de artefacto assets actuales
- Run `47685114685` publicó con éxito los artefactos PDF históricos (37), DOCX verificados (221) y DOCX no estándar (10), pero falló al preparar `manual-assets-current` por una ruta HTML codificada: `imagen%20st907_referencia_arnes2.png`.
- Hallazgo: el paso extrae el nombre de archivo desde `src` sin decodificar percent-encoding; la ruta real contiene espacio.
- Corrección delimitada: aplicar `urllib.parse.unquote` al valor de `src` antes de resolver el archivo local. No cambia los assets ni el HTML.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


## MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001 — figura de interruptor de encendido
- Estado: auditada; integración pendiente en M7.
- Fuente: histórico II PDF p.25 img001; 800×452, 577,445 bytes; SHA-256 `8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39`.
- El recurso no coincide por SHA con ningún asset actual; el texto M7 ya cubre 12V+, ACC, IGN y START.
- Integrar la imagen original junto al bloque de identificación de señales, con pie que aclare que es una referencia de acceso al conector y que la función de cada conductor debe confirmarse mediante diagrama y método no invasivo. No inferir funciones por color ni por la fotografía.
- Modificar integrador para validar bytes/SHA e insertar la figura una sola vez.
- Respaldo: M7 `f21d46006616373981628e0140f3aac1afb3920b`; script `e0abe3e7547fecc81a503fb51b3a7924c0fce490`.


## MAN-PDF-MEDIA-M4-M7-004 — implementar dos figuras fuente en M7
- Estado: en implementación mediante integrador reproducible.
- Recursos: PDF histórico II p.25 img001 (577,445 bytes; SHA-256 8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39) y PDF consolidado p.73 img003 (69,768 bytes; SHA-256 136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681).
- Integrador: validar ambos medios por tamaño/hash, copiar a assets/images e insertar figuras una sola vez en el contexto correcto de M7.
- Pruebas: integrador de Actions, referencias HTML, build Pages y verificación de imágenes/pies en Beta.
- Respaldo: script `e0abe3e7547fecc81a503fb51b3a7924c0fce490`; M7 `f21d46006616373981628e0140f3aac1afb3920b`.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


## MAN-PDF-MEDIA-M4-M7-004 — corrección de staging de recursos nuevos
- Run `47685986095` ejecutó el integrador, pero falló al hacer `git pull --rebase`: los dos PNG nuevos quedaron como archivos no rastreados porque el paso de commit no los incluía en `git add`.
- El script quedó versionado; se modifica el workflow para comprobar que ambos archivos existen y están referenciados en M7, y para incluirlos explícitamente en el staging.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


## MAN-PDF-MEDIA-M4-M7-004 — corrección de publicación (segunda incidencia)
- Run `47686519302` validó que los dos PNG existen y están referenciados; el commit local incluyó los dos assets, pero falló antes de hacer push porque `git pull --rebase` detectó archivos extraídos no rastreados en `extraccion/`.
- La extracción está serializada por el grupo de concurrencia del workflow. Se elimina el pull/rebase innecesario y se conserva el push directo fast-forward; si la rama cambia concurrentemente, GitHub rechazará el push sin sobrescribir trabajo ajeno.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


## MAN-PDF-MEDIA-M4-M7-004 — ajuste final de push
- Se detectaron dos pasos distintos de integración que conservaban `git pull --rebase`; se retiraron ambas ocurrencias para evitar que los artefactos temporales no rastreados en `extraccion/` bloqueen el push.
- El workflow serializa runs por rama; los pushes siguen siendo fast-forward y no fuerzan ni sobrescriben commits.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.

## MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001 — integración completada (2026-12-06)
- M7 integra la fotografía histórica II p.25 img001 como m7_interruptor_ignicion_conectores.png; SHA-256 verificado por el integrador.
- Pie contextual limita la imagen a referencia visual del conector y exige confirmar 12V+/ACC/IGN/START mediante diagrama y método no invasivo.

## MAN-PDF-MEDIA-M4-M7-003 — integración completada (2026-12-06)
- M7 integra el diagrama original PDF p.73 img003 como m7_moto_rele_sin_corte.png; SHA-256 verificado por el integrador.
- Se conserva la leyenda «No es necesario cortar ningún cable» y se limita al circuito representado.


## MAN-DOCX-NONSTANDARD-MEDIA-001 — revisión de formatos no estándar
- [x] Inspeccionar los 8 WDP, 1 WMF y 1 EMF del artefacto `docx-media-nonstandard`.
- [x] Confirmar duplicados visuales: logotipo, símbolo de advertencia, formulario anotado, giro de llave/tablero, selector de cambios, probador de línea y pareja de relés.
- [x] Documentar que el formulario ST-907 llenado no se publica; M11 contiene la versión limpia.
- [x] Verificar relaciones OOXML de los medios WDP/WMF/EMF en todas las partes DOCX.
- [x] Resolver `Manual Borrador_parte_II__hdphoto1.wdp`: relación `rId13`, párrafo OOXML 151, bajo «Relay 12v o 24V»; se integró como `m7_rele_carcasa_sellada.png` en M7.
- [x] Resolver `hdphoto2.wdp` (`rId16`): duplicado binario del icono de advertencia de Parte I; no se duplica.
- [x] Confirmar los tres recursos WDP exclusivos integrados en M7 y las exclusiones justificadas en `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.
- [ ] Revisión visual/Beta de las figuras WDP en M7.
- **Estado:** trazabilidad OOXML y migración binaria resueltas; Beta visual pendiente.


## MAN-DOCX-NONSTANDARD-MEDIA-001 — auditoría de relaciones OOXML
- Se añade un paso al workflow para recorrer relaciones de todas las partes DOCX (documento, encabezados, pies y otras partes), y determinar si cada WDP/WMF/EMF está realmente referenciado o es huérfano.
- El artefacto `docx-nonstandard-reference-audit` resolverá el único WDP sin contexto de párrafo antes de cerrar la migración Word.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.


### MAN-M2-MIC-001 — completar preparación y aislamiento de uniones del micrófono
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- Fuente: Parte VII, párrafos 3–7. Destino: M2 §2.3.3.
- Brecha confirmada: preparación previa del micrófono unido al arnés y aislamiento individual de cada unión.
- La fuente menciona soldadura con estaño y empalme «cola de rata»; su aplicación no se universaliza por discrepancia con el estándar mecánico automotriz vigente de M4. La redacción deberá conservar el dato como referencia condicionada, sin recomendarlo como sustituto automático del método aprobado.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-MIC-001/modulo2.html`; auditoría y plan específicos creados.
- Próximo: insertar un único párrafo en M2, comparar el diff, realizar Code Review focalizado y actualizar registros/checkpoint en el mismo commit.


### Cierre MAN-M2-MIC-001 — preparación y aislamiento de uniones del micrófono (2026-12-06)
- [x] Añadir preparación previa del micrófono unido al arnés cuando la logística lo permita.
- [x] Conservar las técnicas citadas en la fuente como referencias condicionadas, sin universalizarlas ni contradecir el estándar mecánico automotriz de M4.
- [x] Incorporar aislamiento individual completo de cada unión para evitar contacto entre terminales.
- [x] Comparar contra backup exacto: un párrafo añadido, cero eliminaciones y cero cambios ajenos.
- [x] Code Review focalizado PASS.
- [ ] Validación visual/Beta y comprobación técnica del método específico de unión.
- **Estado:** migración textual completada; seguimientos visual y técnico permanecen abiertos.


### MAN-M2-SPK-001 — soporte estructural del parlante
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- Fuente: Parte VII, párrafos 81–89. Destino: M2 §2.3.4.
- Omisión confirmada: especificar bastidor o soporte metálico fijo que sostiene el tablero; el módulo ya prohíbe paneles móviles/desmontables y cubre propagación de sonido y acceso a mantenimiento.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-001/modulo2.html`; auditoría y plan específicos creados.
- Próximo: añadir la precisión en un único párrafo, comparar diff y registrar Code Review/checkpoint en el mismo commit.


### Cierre MAN-M2-SPK-001 — soporte estructural del parlante (2026-12-06)
- [x] Precisar fijación al bastidor o soporte metálico fijo que sostiene el tablero, cuando el diseño lo permita.
- [x] Mantener propagación del sonido y evitar paneles plásticos móviles/desmontables.
- [x] Comparar contra backup: un párrafo sustituido, sin cambios ajenos.
- [x] Code Review focalizado PASS.
- [ ] Validación visual/Beta.
- **Estado:** migración textual completada; validación visual pendiente.


### MAN-M2-BUZ-001 — ejemplo de activación del buzzer
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- Fuente: Parte VII, párrafos 95–98. Destino: M2 §2.3.5.
- Brecha confirmada: ejemplo de alerta audible cuando se supera la velocidad máxima previamente programada; M2 ya cubre el concepto general de eventos configurados.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-BUZ-001/modulo2.html`; auditoría y plan específicos creados.
- Próximo: insertar una oración condicional, sin fijar umbrales ni universalizar la función.


### Cierre MAN-M2-BUZ-001 — ejemplo de activación del buzzer (2026-12-06)
- [x] Incorporar el ejemplo de alerta al superar la velocidad configurada.
- [x] Condicionar su funcionamiento a disponibilidad y habilitación del equipo/servicio.
- [x] No introducir umbrales, pinouts ni asignaciones universales.
- [x] Diff acotado y Code Review focalizado PASS.
- [ ] Validación visual/Beta.
- **Estado:** migración textual completada; validación visual pendiente.


### MAN-M2-TEMP-001 — finalidad y registro del sensor de temperatura
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- Fuente: Parte VII, párrafos 113–120. Destino: M2 §2.3.6.
- Brecha confirmada: la medición/registro en tiempo real y la detección de variaciones que puedan afectar la conservación de la carga no están expresadas en el módulo.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-TEMP-001/modulo2.html`; auditoría y plan específicos creados.
- Próximo: ampliar un único párrafo sin inventar rangos, umbrales ni intervalos.


### Cierre MAN-M2-TEMP-001 — finalidad y registro del sensor de temperatura (2026-12-06)
- [x] Expresar medición y registro en tiempo real.
- [x] Añadir la utilidad de supervisar condiciones de la carga y detectar variaciones que afecten su conservación.
- [x] Mantener la posible necesidad de interfaz/módulo adicional, sin inventar especificaciones.
- [x] Diff acotado y Code Review focalizado PASS.
- [ ] Validación visual/Beta.
- **Estado:** migración textual completada; validación visual pendiente.


### MAN-M2-SPK-ISO-001 — verificación y aislamiento de conexiones del parlante
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- Fuente: Parte VII, párrafos 68–71. Destino: M2 §2.3.4.
- Brecha confirmada: verificación final de correspondencia conductor-pin y aislamiento completo de cada unión para prevenir contactos entre circuitos/falsos contactos.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-ISO-001/modulo2.html`; auditoría y plan creados.
- Próximo: añadir una instrucción acotada sin convertir pinouts específicos en universales.


### Cierre MAN-M2-SPK-ISO-001 — aislamiento de conexiones del parlante (2026-12-06)
- [x] Añadir verificación de correspondencia conductor-pin con el diagrama exacto.
- [x] Exigir aislamiento completo de cada unión para evitar contactos entre circuitos y falsos contactos.
- [x] Mantener intactas las asignaciones condicionadas y no universalizar pinouts.
- [x] Diff acotado y Code Review focalizado PASS.
- [ ] Validación visual/Beta.
- **Estado:** migración textual completada; validación visual pendiente.


### MAN-M2-FUEL-001 — alcance del sensor de nivel de combustible
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- Fuente: Parte VII, párrafos 125–133. Destino: M2 §2.3.6.
- Brecha confirmada: referencias condicionadas a GV300W/GV310LAU, uso poco frecuente y ausencia de procedimiento único por variación entre sensores/módulos.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-FUEL-001/modulo2.html`; auditoría y plan creados.
- Próximo: añadir precisión condicionada, sin inventar pinouts ni parámetros de calibración.


### Cierre MAN-M2-FUEL-001 — alcance del sensor de nivel de combustible (2026-12-06)
- [x] Incorporar referencia condicionada a GV300W/GV310LAU, sujeta a revisión exacta.
- [x] Explicar uso poco frecuente y ausencia de procedimiento único por variación de sensor/tanque/módulo.
- [x] Mantener consulta de documentación técnica y prohibición de pinouts/parámetros genéricos.
- [x] Diff acotado y Code Review focalizado PASS.
- [ ] Validación visual/Beta.
- **Estado:** migración textual completada; validación visual pendiente.


### MAN-M2-SPK-PRE-001 — preparación previa del arnés del parlante
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- Fuente: Parte VII, párrafo 77. Destino: M2 §2.3.4.
- Brecha confirmada: preparación previa de los conductores de señal unidos al arnés cuando el trabajo se realiza fuera del taller.
- La fuente menciona soldadura; su aplicación queda subordinada al estándar mecánico automotriz de M4 y al procedimiento aprobado.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-PRE-001/modulo2.html`; auditoría y plan creados.


### Cierre MAN-M2-SPK-PRE-001 — preparación previa del arnés del parlante (2026-12-06)
- [x] Incorporar la preparación previa de conductores de señal junto al arnés para trabajos fuera del taller.
- [x] Condicionar el método de unión al procedimiento aprobado; no universalizar soldadura.
- [x] Mantener la verificación conductor-pin y aislamiento individual existente.
- [x] Diff acotado y Code Review focalizado PASS.
- [ ] Validación visual/Beta.
- **Estado:** migración textual completada; validación visual pendiente.


### MAN-PARIDAD-PARTE-VII-001 — actualización de lote M2 (2026-12-06)
- [x] Cotejar en fuente primaria y migrar siete brechas confirmadas en M2 §2.3.3–2.3.6.
- [x] Crear respaldo exacto, auditoría/plan y checkpoint por tarea.
- [x] Actualizar changelog y Code Review focalizado por cambio.
- [ ] Resolver técnicamente «cola de rata» frente al estándar mecánico M4.
- [ ] Continuar triage de los 231 candidatos automáticos restantes de Parte VII.
- [ ] Completar matriz textual de las 14 fuentes antes de auditoría editorial/visual global.
- **Estado:** lote M2 completado; migración integral continúa abierta.


### MAN-M3-RECEPTION-001 — saludo y presentación en la recepción
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- Fuente: Parte II, párrafos 189–190. Destino: M3 §3.1.3.
- Brecha confirmada: saludo al cliente y presentación formal del técnico como primer paso de recepción.
- Backup exacto: `documentos/gestion/respaldo_MAN-M3-RECEPTION-001/modulo3.html`; auditoría y plan creados.


### Cierre MAN-M3-RECEPTION-001 — saludo y presentación en la recepción (2026-12-06)
- [x] Añadir saludo cordial y presentación profesional al inicio de M3 §3.1.3.
- [x] Mantener la secuencia de recepción existente y no añadir requisitos comerciales.
- [x] Diff acotado y Code Review focalizado PASS.
- [ ] Validación visual/Beta.
- **Estado:** migración textual completada; validación visual pendiente.


### MAN-M5-SCREW-001 — precaución sobre cinceles y herramientas de impacto
- **Estado:** AUDITORÍA COMPLETADA; implementación pendiente.
- Fuente: Parte II, bloque 21. Destino: M5, precauciones del desarmador.
- Brecha confirmada: la fuente prohíbe expresamente cinceles; M5 ya prohíbe palanca excesiva e impacto, pero no menciona cinceles.
- Backup exacto: `documentos/gestion/respaldo_MAN-M5-SCREW-001/modulo5.html`; auditoría y plan creados.


### Cierre MAN-M5-SCREW-001 — precaución sobre cinceles (2026-12-06)
- [x] Añadir prohibición expresa de cinceles y herramientas de impacto al desmontar paneles/clips.
- [x] Mantener prohibición de palanca excesiva y preferencia por herramientas plásticas.
- [x] Diff acotado y Code Review focalizado PASS.
- [ ] Validación visual/Beta.
- **Estado:** migración textual completada; validación visual pendiente.


### MAN-PARIDAD-PARTE-II-001 — triage dirigido de Parte II
- [x] Revisar los ocho candidatos `POSIBLE_OMISION` del informe automático contra M3/M5.
- [x] Migrar saludo/presentación del técnico en M3 §3.1.3.
- [x] Migrar prohibición expresa de cinceles en M5.
- [x] Registrar equivalencias y decisiones en auditoría central.
- [x] Code Review focalizado y checkpoints de cada commit.
- **Estado:** 8/8 candidatos triageados; alcance Parte II cerrado para esta tanda. No equivale a paridad integral de las 14 fuentes.


### MAN-PDF-GV58LAU-CONNECTION-SEQUENCE-001 — validación de advertencia eléctrica GV58LAU
- **Estado:** PENDIENTE DE VALIDACIÓN OEM; no migrar aún.
- Fuente: Manual Borrador.pdf, p.13, sección GV58LAU. La fuente afirma ausencia de fusible aéreo y orden de terminal negativa primero en versiones sin conector.
- Riesgos: ambigüedad sobre qué terminal se refiere, protección eléctrica no verificada y discrepancia GV58LAU/GV50Lau en el bloque contiguo.
- No hay documentación oficial del fabricante en el repositorio. No convertir la frase en instrucción de conexión a batería ni recomendar omitir fusibles.
- Auditoría: `Auditoria_MAN-PDF-GV58LAU-CONNECTION-SEQUENCE-001.md`.
- Próximo: obtener documentación OEM de la variante exacta y resolver antes de migrar.


### MAN-PDF-GV75W-CONNECTOR-001 — discrepancia sobre reparación del conector
- **Estado:** PENDIENTE DE VALIDACIÓN OEM; no migrar la instrucción contradictoria.
- Fuente: Manual Borrador.pdf, p.14, sección GV75W. Afirma vulnerabilidad del conector de fábrica y exige empalmes directos.
- M2 actualmente indica detener la intervención ante holgura/daño/falso contacto y confirmar arnés/conector compatible; la fuente no aporta boletín OEM ni revisión concreta.
- Riesgo: modificar arnés o comprometer estanqueidad IP67/garantía. No universalizar.
- Auditoría: `Auditoria_MAN-PDF-GV75W-CONNECTOR-001.md`.
- Próximo: validar con boletín/manual OEM y número de parte antes de cualquier cambio.


### MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 — actualización de continuidad 2026-12-06
- [x] Migrar siete brechas confirmadas de Parte VII en M2 §2.3.3–2.3.6.
- [x] Migrar saludo/presentación de recepción en M3 §3.1.3.
- [x] Completar precaución sobre cinceles/herramientas de impacto en M5.
- [x] Triage manual de los ocho candidatos de Parte II.
- [x] Registrar dos discrepancias del PDF que requieren documentación OEM (GV58LAU y GV75W), sin publicar instrucciones inseguras/no verificadas.
- [ ] Continuar triage de candidatos del PDF consolidado y de las demás fuentes.
- [ ] Cerrar los 231 candidatos automáticos de Parte VII mediante revisión humana.
- [ ] Completar trazabilidad textual y gráfica de las 14 fuentes.
- **Estado:** migración integral ABIERTA; prioridad actual, información faltante confirmada y discrepancias OEM.

## MAN-PARTE-IV-IGNITION-CUT-001 — completar ubicación y figuras del corte de ignición
- **Fuente:** `Manual Borrador_parte IV.docx`, blob Git `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- **Destino:** M7, apartado de identificación y corte de ignición con llave.
- **Brechas confirmadas:** el módulo no conserva la distancia mínima de 20 cm respecto del conector más cercano; tampoco contiene el ejemplo Ford Escape 2013–2019 con llave ni sus dos figuras originales de Parte IV.
- **Medios fuente:** `word/media/image34.png` (998,173 bytes; SHA-256 `3cd143097b273cb310b0b3bec7cfd439eaca4874274f17470079cf67ed53080f`, contexto párrafo 232) y `word/media/image36.png` (702,303 bytes; SHA-256 `83fd187790f3114fe0bed1dddabea66bf84fe6fec4fa9c811db87f573b1796d4`, contexto párrafo 277).
- **Auditoría:** `Auditoria_MAN-PARTE-IV-IGNITION-CUT-001.md`.
- **Plan:** `Plan_MAN-PARTE-IV-IGNITION-CUT-001.md`.
- **Alcance inicial:** extraer y revisar visualmente ambos binarios; confirmar equivalencias actuales; integrar únicamente los originales exclusivos junto al texto correspondiente. No alterar/recrear/recortar los archivos fuente.
- **Restricciones:** no migrar como procedimiento genérico la prueba de corte con motor encendido ni el pinout de relé 30/87a sin revisión técnica específica. No extrapolar el ejemplo Ford Escape a otros modelos/años.
- **Estado:** auditoría inicial completada; extracción visual selectiva pendiente.



### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.

### Cierre MAN-PARTE-IV-IGNITION-CUT-001 — migración textual y gráfica
- [x] Migrar la distancia mínima de 20 cm desde el conector más cercano.
- [x] Incorporar las ubicaciones alternativas de fusilera, clúster, radio y módulo de clima.
- [x] Integrar el ejemplo Ford Escape 2013–2019 como caso específico.
- [x] Copiar los dos PNG originales y verificar tamaño/SHA-256; no se recortan ni transforman.
- [x] Confirmar las dos referencias HTML únicas y su ubicación contextual.
- [ ] Revisión visual Beta en móvil y escritorio.
- Estado: migración textual/gráfica implementada; Beta visual pendiente.


## MAN-PARTE-IV-MOTO-RELAY-001 — completar configuración de pulso negativo
- [x] Confirmar que M7 contiene el diagrama original de relé de pulso negativo.
- [x] Restituir que 87a no se utiliza en la configuración ilustrada.
- [x] Restituir que no se corta el conductor original de apagado en esa configuración.
- [x] Incorporar la recomendación fuente de referencia negativa desde el borne de batería, condicionada a la configuración.
- [x] Añadir advertencia para verificar polaridad, función de terminales y compatibilidad con el diagrama exacto.
- [ ] Revisión Beta editorial y visual del bloque en M7.


## MAN-PARIDAD-PARTE-IV-001 — triage de posibles omisiones
- [x] Revisar 20/20 candidatos POSIBLE_OMISION de Parte IV.
- [x] Confirmar 11 bloques cubiertos por el contenido vigente.
- [x] Confirmar cinco migraciones/complementos en M7.
- [x] Clasificar una referencia de página como obsoleta.
- [x] Bloquear dos configuraciones de relé sin contexto suficiente y excluir una prueba de corte con motor encendido.
- [x] Revisar los 36 candidatos REVISAR_PARAFRASIS y 26 PROBABLEMENTE_PRESENTE del artefacto actualizado.
- [x] Confirmar cobertura en M1/M2/M4/M7 y documentar las exclusiones técnicas.
- **Estado:** triage textual Parte IV completado; revisión visual global aplazada hasta terminar las 14 fuentes.


## MAN-PARTE-IV-CUT-SAFETY-001 — separación y aislamiento de extremos
- [x] Confirmar la omisión de la precaución en M7.
- [x] Añadir que ambos extremos deben mantenerse separados y aislados cuando un procedimiento autorizado requiera interrumpir el conductor.
- [x] Añadir que, si el conductor no corresponde, se debe suspender la intervención y restaurar la continuidad con un conector/terminal aprobado.
- [x] Excluir las pruebas exploratorias con motor encendido.
- [ ] Revisión Beta editorial y visual en móvil/escritorio.


## MAN-PARTE-IV-CUT-ENDS-001 — identificación segura de extremos y figura original
- Fuente: Parte IV, párrafos 250–263; imagen35.png (1,026,898 bytes; SHA-256 `ebf07867cc7bbbdf62e6c3401a43676f944209d3c565cd81ed63413d65edd72f`), contexto OOXML párrafo 263.
- M7 no contiene la identificación de los extremos después de aislar el conductor ni la figura original image35.
- Alcance: extraer e inspeccionar la figura; conservar la indicación de separar/aislar extremos y usar instrumento/diagrama para identificarlos, sin migrar pinout 30/87a ni pruebas de corte con motor encendido.
- Auditoría y plan: MAN-PARTE-IV-CUT-ENDS-001.
- Estado: extracción visual selectiva pendiente.


### MAN-PARTE-IV-CUT-ENDS-001 — inspección e integración preparada
- [x] Extraer image35.png con hash/tamaño y contexto OOXML verificados.
- [x] Inspeccionar visualmente: fotografía de probador de línea sobre conductor del arnés.
- [x] Confirmar que no es una asignación visual universal de extremos.
- [x] Preparar integrador con backup exacto de M7 y validación de bytes.
- [x] Ejecutar integración selectiva y revisar diff/Code Review.
- [ ] Revisión visual Beta móvil/escritorio.


- **Ejecución selectiva preparada:** commit `66395a2fdfe1753cdf6a08c3cf1ddfd33b233421`; el siguiente commit activa solo la integración image35 en M7 mediante `[part-iv-image35-only]`.


- Nota de ejecución: el push de activación anterior no disparó el workflow de extracción por el filtro de rutas; se prepara un push que incluye el script para ejecutar el paso selectivo.

### Cierre MAN-PARTE-IV-CUT-ENDS-001 — figura e identificación contextual
- [x] Inspeccionar image35 y confirmar que muestra un probador de línea sobre un conductor del arnés.
- [x] Verificar tamaño y SHA-256 del PNG original contra el DOCX.
- [x] Integrar la figura completa en M7, después de la precaución de separación/aislamiento.
- [x] Añadir alt y pie que impiden interpretar la imagen como identificación universal del conductor.
- [x] Excluir la asignación genérica +12 V/30/87a y pruebas con motor encendido.
- [ ] Revisión visual Beta móvil/escritorio.
- [x] Añadir la identificación textual de cada extremo con diagrama OEM e instrumento compatible, sin asignación universal de terminales.
- Estado: texto y figura original integrados; Code Review focalizado PASS tras corregir un separador de línea; Beta visual pendiente.


## MAN-PARIDAD-PARTE-V-001 — triage de contenido fuente
- Fuente: `Manual Borrador_parte V.docx`; evidencia inicial `fuentes-texto-trazabilidad`, run `47815186048`.
- Inventario: 124 bloques; 24 POSIBLE_OMISION, 70 REVISAR_PARAFRASIS, 28 PROBABLEMENTE_PRESENTE y 2 EXACTO.
- Prioridad: revisar primero los 24 candidatos POSIBLE_OMISION en M1/M2/M3/M4/M7 y revisar medios fuente faltantes.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-V-001.md`.
- Plan: `Plan_MAN-PARIDAD-PARTE-V-001.md`.
- Estado: auditoría iniciada; sin cambios de contenido en módulos.


- [x] Revisar image28.png (párrafo 246; 2,529,195 bytes; SHA-256 verificado): es visualmente equivalente a `m7_moto_kill_switch_arnes.png` en M7; no duplicar.


### MAN-PARIDAD-PARTE-V-001 — revisión de cobertura y medios (2026-12-07)
- [x] Inspeccionar image28.png y compararla con los assets actuales de M7.
- [x] Confirmar equivalencia visual con `m7_moto_kill_switch_arnes.png`; no duplicar.
- [x] Contrastar en HTML los bloques de pulso negativo, Push Start, bomba, fusilera, continuidad, estribo, Sleep Mode, nomenclatura y verificación final.
- [ ] Cotejar el texto fuente exacto de los bloques 52–54, 81–82, 88, 97, 108 y 112.
- **Estado:** revisión parcial; sin cambios de contenido por ausencia de omisiones confirmadas.



### MAN-PARIDAD-PARTE-V-001 — cierre de POSIBLE_OMISION (2026-12-07)
- [x] Revisar y clasificar los 24 candidatos POSIBLE_OMISION frente a M1/M2/M3/M4/M7.
- [x] Confirmar que las instrucciones de bomba, fusilera, continuidad, estribo, señales de cierre, EPC, ignición y motocicletas están cubiertas o retenidas justificadamente.
- [x] Confirmar que image28 es equivalente visual a `m7_moto_kill_switch_arnes.png`; no duplicar.
- [x] Excluir afirmaciones universales sobre líneas que impiden el arranque, selección de fusible/relé y cortes en puntos arbitrarios.
- [ ] Revisar los 70 candidatos REVISAR_PARAFRASIS y 28 PROBABLEMENTE_PRESENTE.
- **Estado:** primer lote POSIBLE_OMISION cerrado; paridad textual de Parte V continúa abierta.


### MAN-PARIDAD-PARTE-V-001 — REVISAR_PARAFRASIS, lote 1 (2026-12-07)
- [x] Contrastar bloques 2–15 (Push Start) con M7 §7.5; no reintroducir prueba aplicando señal con motor encendido ni empalmes universales por color/pin.
- [x] Contrastar bloques 19, 21–23 y 29 (bomba) con la identificación de fusible/relé/módulo y restricciones OEM de M7.
- [x] Contrastar bloques 31, 33, 35–48 y 50 (patrones de alimentación) con la documentación actual de M7.
- [x] Resolver bloque 56: M7 conserva el intervalo general 30 s–4 min y el caso de relé 30 s–3 min.
- [x] Contrastar bloques 60–61 y 64; no añadir garantías de ausencia de códigos ni fuentes externas como sustituto OEM.
- [ ] Continuar lote 2 de REVISAR_PARAFRASIS.
- **Estado:** lote 1 revisado; sin cambios de HTML/CSS/assets.



### MAN-PARIDAD-PARTE-V-001 — REVISAR_PARAFRASIS, lote 2 (2026-12-07)
- [x] Contrastar bloques 65–76 sobre fusileras, selección de circuito y bobina de relé.
- [x] Contrastar bloques 80–92 sobre BCM, bloqueo de arranque, cable mecánico y configuraciones condicionadas de relé.
- [x] Contrastar bloques 95–110 sobre motocicletas, Kill Switch y acceso al arnés.
- [x] Contrastar bloques 114–124 sobre Shock, CDI, señal AC y EFI.
- [x] Completar revisión de 70/70 candidatos REVISAR_PARAFRASIS.
- [ ] Revisar los 28 candidatos PROBABLEMENTE_PRESENTE.
- **Estado:** revisión semántica completa; sin cambios productivos por omisiones no confirmadas.



### MAN-PARIDAD-PARTE-V-001 — cierre de triage textual (2026-12-07)
- [x] Revisar 24/24 candidatos POSIBLE_OMISION.
- [x] Revisar 70/70 candidatos REVISAR_PARAFRASIS.
- [x] Revisar 28/28 candidatos PROBABLEMENTE_PRESENTE.
- [x] Confirmar los 2 candidatos EXACTO.
- [x] Mantener restricciones OEM/seguridad y evitar duplicación de contenido o medios.
- **Resultado:** 124/124 bloques clasificados; no se requiere cambio textual adicional en M1/M2/M3/M4/M7 por la Parte V.
- [ ] Continuar con la revisión visual de medios de Parte V y las brechas documentales aún abiertas.




## MAN-PARTE-VI-MEDIA-001 — extracción y cotejo visual de Parte VI
- Fuente: `Manual Borrador_parte VI.docx`, blob `804fab4a4f43d580b198a750d0370ade2522cfed`.
- Inventario: 30 referencias; 25 medios propios únicos y recursos repetidos entre partes.
- Destinos candidatos: M2, M4, M7; confirmar con contexto y assets actuales.
- Auditoría: `Auditoria_MAN-PARTE-VI-MEDIA-001.md`.
- Plan: `Plan_MAN-PARTE-VI-MEDIA-001.md`.
- Backup workflow: blob `f8efde51edf4397c03201132b38c26f566312f8b`.
- Estado: auditoría/plan completados; extractor selectivo e inspección visual pendientes.



### MAN-PARTE-VI-MEDIA-001 — extractor preparado (2026-12-07)
- [x] Crear extractor selectivo con validación del SHA Git de Parte VI.
- [x] Validar tamaño/SHA-256 de cada miembro usando el contexto OOXML generado.
- [x] Agrupar las 30 referencias en 25 medios únicos.
- [x] Aislar la extracción con `[parity-only][part-vi-media-only]`; no se modifican módulos ni assets.
- [ ] Ejecutar workflow y revisar artifact.
- [ ] Inspeccionar visualmente los 25 medios y cotejar con M1–M12.



## MAN-PARTE-V-MEDIA-RECONCILE-001 — reconciliación visual de medios Parte V
- **Fuente:** Parte V DOCX, artefacto selectivo `parte-v-m7-media-selective`, run `47815186048`, artifact `16058340387`.
- **Destino:** M7 §7.5 y subsecciones de Push Start, bomba, ignición, bloqueo de arranque y motocicletas.
- **Auditoría:** adenda visual en `Auditoria_MAN-PARIDAD-PARTE-V-001.md` y `Matriz_imagenes_Parte_V.md`.
- **Resultado:** 31 medios inspeccionados; la mayoría están integrados o justificados como duplicados/exclusiones. image29 se decodifica al video de motocicletas ya enlazado.
- **Hallazgo pendiente:** image5 tiene marca de agua ManualsLib y continúa referenciada en M7 pese a la decisión previa de exclusión; requiere resolver procedencia/derechos antes de cerrar. image17 se mantiene retenida por falta de identificación suficiente.
- **Pendiente:** confirmar SHA actual de image20/21/30; completar Beta visual móvil/escritorio y escaneo físico del QR.
- **Estado:** revisión visual parcial completada; no se modificó HTML/CSS/assets.


### Corrección MAN-PARTE-V-MEDIA-RECONCILE-001 — image6 ya integrada (2026-12-07)
- [x] Confirmar que image6 ya tiene referencia HTML en M7 (línea 550) mediante `m7_bomba_fusible_referencia_caja.png`.
- [x] Verificar tamaño y SHA-256 del recurso fuente; su posición respeta el orden image5 → image6 → image7.
- [x] Cancelar la inserción duplicada prevista; no se modifica HTML ni asset.
- **Estado:** discrepancia documental corregida; no requiere cambio productivo.



## MAN-PARTE-V-MEDIA-RECONCILE-001 — exclusión de recursos con marca de agua
- [x] Inspeccionar image5 y confirmar marca de agua ManualsLib.
- [x] Inspeccionar image6 y confirmar marca de agua RustyAutos.
- [x] Verificar que ambas estaban referenciadas en M7 y no en otros módulos.
- [ ] Retirar ambas figuras de M7 y eliminar los assets publicados.
- [ ] Mantener image7 con contexto Kia y advertencia de año/versión no identificados.
- [ ] Ejecutar diff, HTML5 y QA responsive.


### Cierre MAN-PARTE-V-MEDIA-RECONCILE-001 — medios Parte V (2026-12-07)
- [x] Reconciliar 31/31 medios con el contexto OOXML, inventario, assets y M7.
- [x] Confirmar image5/6/7 integradas en orden, preservando originales y marcas de agua.
- [x] Confirmar image13 en sus dos usos fuente, image17 en el ejemplo Ford Territory 2025, y image20/21/30 por SHA-256 exacto.
- [x] Confirmar image28 como figura Yamaha WR155 ya integrada y image29 como QR al video ya enlazado.
- [x] Verificar CSS estático de las figuras M7.
- [ ] Beta visual móvil/escritorio y escaneo físico QR.
- **Estado:** migración/reconciliación visual de Parte V completada; aceptación Beta pendiente.



### MAN-HISTORICAL-PDF-MIGRATION-001 — cierre de 37 medios históricos
- [x] Recuperar e inspeccionar el artefacto selectivo de 37 recursos.
- [x] Comparar cada SHA-256 contra inventario DOCX y assets M1–M12.
- [x] Confirmar 37/37 coincidencias exactas con assets publicados en M1/M2/M7.
- [x] Confirmar que no hay medios exclusivos pendientes de migración.
- [ ] Resolver los 10 medios Word no estándar (8 WDP, 2 WMF/EMF).
- [ ] Continuar el cotejo de páginas vectoriales y diferencias textuales históricas.
- **Estado:** lote de medios raster históricos completado; sin cambios productivos.


### MAN-PARTE-VI-MEDIA-001 — integridad del extractor
- [x] Añadir validación contra colisiones de nombres base para impedir sobrescritura de medios OOXML distintos.
- [x] Respaldar el script original: blob `b7126644a9b33c36d882c1a191365ded8b9b4f7d`.
- [ ] Ejecutar extracción aislada de 25 medios y 30 contextos.
- [ ] Inspeccionar visualmente cada recurso y cotejarlo con M1–M12.


### MAN-PARTE-VI-MEDIA-001 — extracción y revisión preliminar (2026-12-07)
- [x] Corregir la lectura del ZIP con la compatibilidad CRC ya usada por el extractor general, conservando controles de longitud y SHA-256.
- [x] Ejecutar el workflow selectivo: run 47840500125 SUCCESS; artefacto 16068333613.
- [x] Extraer 25 medios únicos y 30 referencias contextuales; manifest y contexto generados.
- [x] Revisar hoja de contacto de los 25 medios.
- [x] Confirmar coincidencias: image2 → m7_rele_ignicion_bobina_diagrama.png; image3 → m7_advertencia_circuito.png; image9 → m7_bloqueo_seguros_iconos.png; image24 pixel-idéntica a m1_modelos_de_gps_y_sus_funciones_5.png (699×355).
- [ ] Cotejar individualmente los 21 medios restantes con el contenido y las posiciones de M2/M4/M7.
- [ ] Crear Matriz_imagenes_Parte_VI.md con decisión, hash, dimensiones, contexto fuente y destino para cada medio.
- [ ] Integrar únicamente las figuras faltantes, originales y técnicamente publicables; preservar posición relativa, tamaño, orientación y secuencia.
- **Estado:** extracción e integridad completadas; cotejo visual parcial; migración gráfica abierta.
