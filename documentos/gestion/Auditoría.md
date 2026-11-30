# REGISTRO DE AUDITORÍA - SESIÓN 2

| Fecha | Archivo Afectado | Líneas | Descripción del Hallazgo | Dependencias | Impacto Potencial |
|-------|------------------|--------|--------------------------|--------------|-------------------|
| 2025-05-22 | index.html | 1487-1540 | Secciones 17 a 21 presentan contenido extremadamente minimalista que no cumple totalmente con el detalle requerido en el checklist de README.txt (ej. falta detalle de ECM, ABS, SRS en CAN BUS). | README.txt | Calidad educativa del manual. |
| 2025-05-22 | index.html | N/A | Las imágenes carecen de clases CSS responsivas globales, lo que puede causar desbordamiento en viewports pequeños. | N/A | Experiencia móvil. |
| 2025-05-22 | index.html | 600-1400 | Los capítulos de seguridad y empalmes no profundizan en los riesgos técnicos de la soldadura ni en la descarga de capacitores de SRS de forma detallada. | N/A | Seguridad técnica. |
| 2025-05-22 | index.html | N/A | El manual es un archivo único de +1500 líneas, dificultando el mantenimiento y la carga. | N/A | Rendimiento y Mantenimiento. |
| 2025-05-22 | index.html | 1029-1120 | El procedimiento de relés está duplicado o tiene explicaciones redundantes que pueden confundir al técnico. | N/A | Claridad técnica. |
| 2025-08-31 | Presentaciones/Plantilla.html | Global | La plantilla original de presentación corresponde a un instituto académico con cuestionario y referencias a clases. | Presentaciones/Capacitacion_Tecnica_GPS.html | Requiere conversión completa a presentación técnica de TRACKLINK. |
| 2025-08-31 | Presentaciones/Capacitacion_Tecnica_GPS.html | 255 | La diapositiva del Tema 3 utilizaba m1_inspeccion_de_vehiculo_1.png (materiales) en lugar del formulario de orden e inspección de vehículo. | images/m1_inspeccion_de_vehiculo_4.png | Inconsistencia visual resuelta. |
| 2025-09-01 | Presentaciones/Plantilla.html | 180, 196, 407 | La plantilla contenía rutas de imagen no existentes (`../../imagenes/...`) y referencias académicas desactualizadas. | images/tracklink_logo.png | Ruptura visual e incumplimiento de identidad corporativa TRACKLINK. |


## Auditoría P1 — 2026-11-30
| Fecha | Archivo | Hallazgo | Impacto | Estado |
|---|---|---|---|---|
| 2026-11-30 | index.html | Tarjetas y portada con estilos inline y paleta azul. | Jerarquía visual y mantenibilidad. | Modificado |
| 2026-11-30 | style.css | Estilos con azul dominante y espacios generosos. | Consistencia y móvil. | Modificado |
| 2026-11-30 | main.js | Acordeón sin sincronización ARIA. | Accesibilidad. | Modificado |
| 2026-11-30 | modulo1-10.html | Encabezados largos/genéricos. | Navegación y legibilidad. | Parcial |
| 2026-11-30 | documentos/Manual Borrador.pdf | Fuente pesada no inspeccionada visualmente desde esta sesión. | Cotejo de contenido e imágenes pendiente. | Beta |
| 2026-11-30 | documentos/manual.pdf | Archivo de 1 byte en el árbol. | Fuente ilegible. | Pendiente |


## Auditoría MAN-UX-004 — Navegación global y panel lateral — 2026-11-30
| Fecha | Archivo | Hallazgo | Dependencias / impacto | Estado |
|---|---|---|---|---|
| 2026-11-30 | modulos/modulo1.html | La tabla de contenido está dentro del acordeón inicial «Cubierta y Tabla de Contenido» y mezclada con el control de versiones y presaberes. | Duplica contenido, ocupa espacio de lectura y no ofrece navegación persistente. | Pendiente de separar sin eliminar el control documental ni los presaberes |
| 2026-11-30 | modulos/modulo1.html–modulo10.html | Las páginas son independientes y carecen de estructura compartida de navegación lateral. | Requiere un shell de navegación consistente y rutas relativas entre módulos. | Pendiente |
| 2026-11-30 | modulos/modulo1.html–modulo10.html | La mayoría de los temas se representan con botones .accordion y paneles .panel; módulos 6 y 10 contienen apartados directos sin paneles. | Un índice que solo busque .panel no puede localizar todos los temas. | Pendiente: admitir paneles y secciones directas |
| 2026-11-30 | modulos/modulo1.html–modulo10.html | Los botones de acordeón no tienen identificadores estables propios; los identificadores existentes pertenecen a paneles y algunos apartados directos carecen de id. | Enlaces profundos y navegación entre páginas pueden fallar si no se asignan destinos estables. | Pendiente |
| 2026-11-30 | assets/js/main.js | El script solo inicializa acordeones y la función openSection(id); no procesa enlaces globales, hash inicial ni navegación móvil. | No puede dirigir al usuario desde un índice global hasta el tema de otra página. | Pendiente |
| 2026-11-30 | assets/css/style.css | No hay layout de dos columnas, sidebar fijo/colapsable ni reglas responsive para panel de navegación. | La navegación solicitada no está soportada por el diseño actual. | Pendiente |
| 2026-11-30 | index.html | El portal funciona como selector de módulos, separado de las páginas de contenido. | Debe mantenerse como punto de entrada y no confundirse con el índice temático lateral. | Sin cambio funcional previsto |


## Auditoría de verificación MAN-UX-004 — 2026-11-30
| Fecha | Archivo | Hallazgo / comprobación | Impacto | Resultado |
|---|---|---|---|---|
| 2026-11-30 | modulos/modulo1.html–modulo10.html | Se incorporó una estructura compartida con sidebar, botón móvil y región de navegación en cada página. | Navegación consistente en todos los módulos. | Implementado; estructura estática verificada |
| 2026-11-30 | assets/js/navigation.js | Genera grupos por módulo y enlaces a temas detectados desde botones .accordion; asigna IDs deterministas, gestiona hash, apertura de paneles, selección activa y cierre móvil. | Navegación temática entre páginas y enlaces profundos. | Implementado; revisión de código pendiente de prueba de navegador |
| 2026-11-30 | assets/css/style.css | Añadidos layout de dos columnas, sidebar sticky, estados de enlace y menú móvil con backdrop. | Lectura adaptable a escritorio y móvil. | Implementado; prueba visual pendiente |
| 2026-11-30 | modulos/modulo1.html | Eliminada la lista de contenido interna; se conserva control de versiones y presaberes. | Evita duplicación del índice y libera el contenido del módulo. | Verificado por inspección |
| 2026-11-30 | documentos/gestion/respaldo_MAN-UX-004/ | Respaldos exactos de style.css, main.js y diez páginas HTML. | Reversibilidad y comparación post-cambio. | Creado |
| 2026-11-30 | Navegación global | Validación estructural: diez páginas con un shell/sidebar/toggle/TOC y ambos scripts; hash y apertura de acordeón revisados en código. | Integridad del layout y rutas. | Parcial; navegador real pendiente |


### Code Review MAN-UX-004 — 2026-11-30
- **Blocking issue detectado:** expresiones regulares de detección de nombre de módulo y normalización de espacios tenían escapes duplicados al generar el archivo JS. Esto impedía detectar el número del módulo y normalizar correctamente los títulos.
- **Corrección:** se normalizaron las expresiones a `/modulo(\\d+)\\.html$/i` y `/\\s+/g`; se retiró una función slug no utilizada.
- **Revisión posterior:** sintaxis JavaScript validada mediante compilación de `new Function`; regex de rutas comprobada con módulo 1 y 10; regex de espacios confirmada. Sin errores de sintaxis detectados.
- **No bloqueante:** no se dispone de prueba real de navegador/deployment en esta fase; verificar visualmente sidebar, fetch de módulos y comportamiento táctil durante beta.
- **Resultado:** favorable para revisión estática; pendiente validación de navegador antes de declarar aceptación final.


## Auditoría inicial MAN-UX-005 — Normalización visual de imágenes — 2026-11-30
| Fecha | Archivo / alcance | Líneas | Hallazgo | Dependencias | Impacto potencial | Estado |
|---|---|---|---|---|---|---|
| 2026-11-30 | assets/css/style.css | reglas globales img y .img-container | Las imágenes generales usan max-width:100%, height:auto y márgenes centrados; .img-container mantiene ancho completo y centrado. La altura es 75vh y en móvil se elimina el límite. | HTML de diez módulos y estilos de advertencias | Las imágenes horizontales pueden ocupar demasiado ancho y no existe límite de altura uniforme; no hay flujo de texto alrededor. | Requiere normalización |
| 2026-11-30 | modulos/modulo2.html | imágenes de .img-container | Se detectan grupos de imágenes consecutivas sin texto intermedio en apartados de modelos GPS y botón de pánico. | assets/images, .img-container | Flotar todas las imágenes consecutivas en el mismo lado puede crear columnas densas y confundir la secuencia. | Requiere estrategia de grupos |
| 2026-11-30 | modulos/modulo3.html | imágenes de .img-container | Varias secuencias de 2–3 imágenes consecutivas, además de advertencias con iconos propios. | CSS de figuras y advertencias | Debe distinguirse imagen técnica de iconos de advertencia; grupos de pasos deben mantener orden y legibilidad. | Requiere estrategia de grupos |
| 2026-11-30 | modulos/modulo4.html | imágenes de .img-container | Imágenes técnicas de empalmes y terminales remachables aparecen en secuencias. | CSS de figuras | Deben conservar asociación con instrucciones y no flotar de forma aislada en medio de una secuencia. | Requiere estrategia de grupos |
| 2026-11-30 | modulos/modulo5.html | imágenes de .img-container | Alto volumen de imágenes sobre herramientas, seguridad y prevención de cortocircuitos; existen secuencias de hasta tres imágenes consecutivas. | CSS, navegación y contenido textual | Riesgo de acumulación de flotantes y pérdida de contexto si se aplica float indiscriminadamente. | Requiere inspección en mockup |
| 2026-11-30 | modulos/modulo7.html | imágenes de .img-container | Diagramas de relés aparecen en pares y elementos individuales. | CSS de figuras | Requiere tamaño suficiente para leer diagramas, con ancho automático y límite de altura. | Requiere inspección en mockup |
| 2026-11-30 | modulos/modulo1.html, modulo6.html, modulo8.html, modulo9.html, modulo10.html | imágenes generales | No contienen imágenes técnicas normales; solo el módulo 1 y 9 incluyen icono warning con clase propia. | CSS de warning-icon | Los iconos pequeños no deben recibir las reglas de imágenes técnicas. | Excluir warning-icon |
| 2026-11-30 | modulos/modulo2.html–modulo5.html, modulo7.html | inventario | Inventario estático detecta 15, 22, 18, 5 y 5 etiquetas de imagen respectivamente (incluidos iconos warning); módulos 6, 8 y 10 no registran imágenes; módulos 1 y 9 solo iconos warning. | assets/images | Mockup debe incluir todos los activos técnicos y distinguir iconos decorativos. | Pendiente de inspección visual |
| 2026-11-30 | assets/js/navigation.js | generación TOC | La navegación no controla presentación de imágenes ni debe asumir esa responsabilidad. | scripts compartidos | Mantener separación de responsabilidades; evitar mezclar auditoría visual con TOC. | Sin cambios previstos |
| 2026-11-30 | HTML de los módulos | estructura de contenido | .img-container contiene una imagen y se intercala con .text-block; algunas secuencias están separadas de su explicación inmediata. | HTML y CSS | Flotación puede habilitar texto alrededor, pero la asociación imagen-instrucción debe verificarse por tema. | Requiere mockup y auditoría por módulo |


### Auditoría visual preliminar y verificación de activos MAN-UX-005 — 2026-11-30
| Módulo | Figuras técnicas | Iconos warning | Revisión / hallazgos visuales preliminares |
|---|---:|---:|---|
| 1 | 0 | 1 | Sin imágenes técnicas; icono de advertencia excluido de la normalización. |
| 2 | 13 | 2 | Incluye comparativas de equipos GPS, conectores, pinout y botón de pánico. Algunas imágenes compuestas tienen rótulos incrustados como «IMAGEN 3» y «IMAGEN B1»; no son textos añadidos por CSS y requieren decisión editorial independiente. |
| 3 | 19 | 3 | Incluye consumibles, terminales, formatos de recepción, esquemas de llave y baterías. Hay grupos consecutivos que deben conservarse como secuencias; algunas imágenes son altas y otras panorámicas. |
| 4 | 17 | 1 | Incluye fotografía de botón de pánico, esquemas y fotografías de empalmes; los esquemas con texto deben conservar ancho suficiente y permanecer asociados a la instrucción. |
| 5 | 25 | 2 | Mayor densidad de imágenes: herramientas, seguridad y prevención de cortocircuitos; requiere inspección específica de grupos y contexto en el mockup. |
| 6 | 0 | 0 | Sin imágenes técnicas. |
| 7 | 5 | 0 | Fotografías verticales de relés y diagramas de conexión; se requiere mantener detalle legible y relación con los pasos explicativos. |
| 8 | 0 | 0 | Sin imágenes técnicas. |
| 9 | 0 | 1 | Sin imágenes técnicas; icono warning excluido. |
| 10 | 0 | 0 | Sin imágenes técnicas. |
| **Total** | **79** | **10** | **89 etiquetas img; 79 figuras técnicas.** |

- Se verificó que los 80 nombres de archivo usados por los módulos (79 figuras técnicas y el recurso warning) existen en `assets/images/`; no se detectaron rutas de imagen inexistentes. De los 84 archivos del directorio, los cuatro restantes no son referenciados como imágenes en las páginas de módulos.
- Se creó el mockup `documentos/gestion/mockups/auditoria_visual_imagenes.html`, que carga los diez módulos y presenta cada figura técnica con el título de sección, texto cercano, nombre de archivo y dimensiones/orientación detectadas por el navegador. Debe abrirse servido desde el repositorio/deployment o un servidor local para que funcionen los fetch relativos.
- Se implementó un primer patrón editorial: figura individual flotante a izquierda/derecha en pantallas amplias; grupos consecutivos presentados juntos; imágenes centradas y apiladas en pantallas estrechas.
- Se estableció altura máxima de 340 px en escritorio y 280 px en móvil, con `width:auto`, `height:auto`, `max-width:100%` y `object-fit:contain`; las figuras individuales limitan su ancho al 56% del área de lectura en escritorio.
- **Limitación:** se hizo inspección visual directa de muestras de los módulos 2, 3, 4 y 7; la revisión exhaustiva de las 79 figuras debe completarse recorriendo el mockup en navegador. No se afirma validación visual completa.


### Code Review y comparación MAN-UX-005 — 2026-11-30
- **Blocking issues:** no se detectaron en la revisión estática. Las expresiones JS compilan y el CSS mantiene balance de llaves.
- **Non-blocking:** no se ejecutó el mockup en un navegador real ni se verificó el comportamiento de carga en GitHub Pages; la auditoría visual completa sigue pendiente.
- **Observaciones editoriales:** algunas figuras contienen rótulos dentro del propio archivo, como «IMAGEN 3», «IMAGEN B1» y «Imagen C1». No deben confundirse con captions HTML; requieren revisar el original y decidir si se reemplazan por una imagen limpia o se corrigen en la fuente, no ocultarlos con CSS.
- **Comparación con respaldos:** el contenido original de `style.css` se conserva íntegro como prefijo y solo se añadieron reglas MAN-UX-005; los diez módulos son idénticos a sus respaldos salvo la incorporación del script `image-layout.js`.
- **Validaciones:** 10/10 módulos cargan `image-layout.js`; 79/79 imágenes técnicas están dentro de `.img-container`; 80/80 nombres de imagen referenciados existen en `assets/images/`; JS del layout y mockup compilan; balance de llaves CSS = 0.
- **Resultado:** revisión estática favorable; no equivale a aceptación visual final.


## Auditoría de ubicación por imagen — MAN-UX-005 / Fase 1

| Fecha | Módulo | Imagen | Hallazgo | Acción | Estado |
|---|---|---|---|---|---|
| 2026-11-30 | 2 — Sistemas GPS | m1_modelos_de_gps_y_sus_funciones_5.png | La imagen muestra el conector de 16 pines GV300, con terminales numeradas 1–8 y 9–16. Estaba colocada después del bloque de GV75W y de su advertencia de conector, por lo que quedaba asociada visualmente al modelo equivocado. | Movida inmediatamente después de la imagen general del GV310LAU/pinout y antes del desglose de funciones de pines GV300. | Corregido en e204992 |
| 2026-11-30 | 2 — Sistemas GPS | m1_modelos_de_gps_y_sus_funciones_11.png | La imagen muestra el equipo GV75W y su tabla de cableado; su ubicación sigue al texto de GV75W y a la advertencia correspondiente. | Sin cambio. | Correspondencia visual provisional; cotejo PDF pendiente |

**Límite de esta fase:** se identificó una ubicación incorrecta mediante inspección directa de la imagen y su contexto HTML. No se declara cotejo documental final con el PDF porque el archivo fuente no pudo leerse desde el conector.

| 2026-11-30 | 2 — Sistemas GPS | m2_boton_de_panico_3.png | La fotografía muestra el empalme/aislamiento de los conductores del botón. Estaba agrupada con imágenes de ubicaciones físicas sugeridas (debajo del volante), lejos de la explicación de conexión eléctrica. | Movida junto al párrafo que explica el empalme de la terminal de pánico y la conexión a negativo. | Corregido en e3fc4f0 |

| 2026-11-30 | 3 — Preparación y recepción | m1_inspeccion_de_vehiculo_7.png | El diagrama representa LOCK/ACC/IGN/START y está citado como Imagen C1 en el procedimiento de encendido, pero aparecía después del inicio de identificación del voltaje y de la explicación de baterías en serie. | Movido al cierre del procedimiento de encendido, inmediatamente antes del encabezado de identificación del voltaje. | Corregido en 25a2b3c |

| 2026-11-30 | 4 — Arnés y empalmes / 7 — Señales y relés | m2_empalmes_1.png | El diagrama muestra una configuración de relé para motocicleta (30, 85, 86, 87 y 87a), pero estaba dentro del apartado Wester Short, que explica un empalme de conductores. | Retirado del módulo 4 y ubicado en el módulo 7, bajo “Relay para algunos modelos de motocicletas”, entre la descripción del caso y la explicación del funcionamiento del diagrama. | Corregido en b1bffec / 296d047 / 170502e |
| 2026-11-30 | 5 — Seguridad y herramientas | m1_herramientas_necesarias_2.png | La imagen muestra tipos de puntas de desarmador; aparecía después de la explicación del probador de línea y antes de la navaja/cutter. | Movida al apartado “Desarmadores”, inmediatamente antes de “Probador de línea”. | Corregido en 277de71 |

| 2026-11-30 | 4 — Arnés y empalmes / 7 — Señales y relés | m2_empalmes_2.png | La imagen muestra el interruptor corta corriente de una motocicleta y estaba agrupada con el texto e imágenes del empalme Wester Short. | Trasladada al módulo 7, junto al diagrama de relé de motocicleta y su explicación. | Corregido en bad29b6 / b9d51be |
