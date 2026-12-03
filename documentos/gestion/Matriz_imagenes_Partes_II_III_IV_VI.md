# Matriz visual de imágenes y tablas — Partes II, III, IV y VI

**Proyecto:** Manual de Capacitación Técnica GPS  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Fecha:** 2026-12-02  
**Fuente:** artifact GitHub Actions 15602995648, workflow 46878861942, HEAD de extracción `c3307d8e50362aba284a0e4bb3f4284d6929e1ef`.  
**Mapa:** `docx_image_context.tsv` (260 referencias en siete DOCX; 260 con estado OK y 0 relaciones sin resolver).  
**Apoyo visual:** contacto visual de todos los medios raster de Partes II–VI y cotejo con las etiquetas img/alt de M1–M10.

## 1. Resultado cuantitativo

| Parte | Referencias de imagen | Medios distintos por nombre | Huellas SHA distintas | Repeticiones por uso/copia |
|---|---:|---:|---:|---:|
| II | 43 | 30 | 27 | 16 |
| III | 58 | 57 | 46 | 12 |
| IV | 37 | 36 | 36 | 1 |
| V | 34 | 31 | 31 | 3 |
| VI | 30 | 25 | 25 | 5 |
| **Total II–VI** | **202** | **179** | **159** | **37** |

Las diferencias entre medios por nombre y huellas SHA identifican copias idénticas dentro de cada fuente. Entre las cinco partes se detectan cuatro grupos de duplicados exactos entre partes. No deben subirse ni publicarse dos veces.

## 2. Cotejo por parte y decisión

### Parte II — modelos, herramientas, recepción e inspección

| Medios de origen | Contexto visual confirmado | Cobertura web | Decisión |
|---|---|---|---|
| image1–4 | Puntas de desarmador, cutter, pelacables y remachadora/crimpeadora | M5 ya contiene herramientas equivalentes y descripciones; algunos recursos son visualmente distintos | Reutilizar el material web existente. No duplicar. Cualquier reemplazo exige revisar derechos y calidad |
| image5–10 | Adhesivo, terminales, relé, cinta y advertencia | M4/M5/M7 cubren terminales, materiales y relés; M5 ya usa iconografía de advertencia | No importar en bloque. **image10 es visualmente un icono de advertencia**, aunque su alt original menciona un relé; no tratarlo como fotografía de relé |
| image11–13 | Formulario/orden de trabajo y ejemplos de llenado | M3 contiene el formato de recepción y la infografía de orden de trabajo | Cobertura existente; conservar el formato web actual como referencia |
| image14–17 | Acercamiento, recepción, identidad del vehículo y seguridad del área | M3 contiene infografías de recepción, identificación y aseguramiento | Cobertura existente; no duplicar |
| image18–24 | Pedales, freno/embrague, selector, encendido y Smart Key | M3 contiene imágenes de freno, selector, Start/Stop, giro de llave y testigos | Cobertura existente en lo esencial. Los gráficos de secuencia Smart Key no se publican como instrucciones universales |
| image25–30 | Testigos del tablero y controles/funciones interiores | M3 incluye panel de testigos y controles de inspección | Cobertura existente; mantener el alcance de inspección visual |

**Duplicados internos confirmados:** image12/image13, image27/image29 e image28/image30 son copias exactas por SHA; image14, image18.wmf, image19.png, image20.jpeg, image21.emf y image22.jpeg se reutilizan en varios párrafos. Los formatos WMF/EMF tienen alternativas raster en la misma fuente; no duplicar conversiones.

### Parte III — preinstalación, baterías, cableado y desmontaje

| Medios de origen | Contexto visual confirmado | Cobertura web | Decisión |
|---|---|---|---|
| image1–11 | Interior/exterior, interacción con cliente y revisión inicial | M3 contiene inspección, recepción y comunicación al cliente | Reutilizar cobertura existente |
| image12–17 | Baterías en serie/paralelo, tablero, tacómetro y toma de encendedor | M3 incluye el esquema de baterías y referencias de inspección eléctrica | Cobertura parcial suficiente para el contenido actual; no añadir gráficos de medición sin validar su exactitud |
| image18–24 | Probador, arneses, conductores, coaxial/fibra y advertencias | M5/M2 contienen medidas de seguridad y tipos de cable, pero no se confirma equivalencia exacta de todas las figuras | Candidatos editoriales; no publicar hasta verificar origen/licencia y que la ilustración no induzca a probar líneas sensibles |
| image25–42 | Conectores, herramientas plásticas, paneles, arneses y secuencias de desmontaje | M5 cubre herramientas; M6 sigue sin figuras contextuales en HTML | Candidatos para el inventario de brechas de M6, pero quedan pendientes derechos, contexto y confirmación de que no sean imágenes generadas/incorrectas |
| image43–57 | Relés, cableado y ejemplos de instalación/vehículos | M7 contiene diagramas y procedimientos relacionados | Retener. No incorporar imágenes de circuitos, cortes o aplicaciones específicas sin documentación OEM y aprobación P0 |

**Duplicados internos:** 11 repeticiones/copies exactas identificadas, incluidas image6/image8, image7/image9, image10/image11, image20/image21, image21/image23, image25/image28, image27/image31, image29/image33, image32/image36 y image43/image44; image38 se reutiliza en dos ubicaciones. Reutilizar un solo medio canónico si posteriormente se aprueba su publicación.

### Parte IV — relés de motocicleta, empalmes, encintado y terminales

| Medios de origen | Contexto visual confirmado | Cobertura web | Decisión |
|---|---|---|---|
| image1–2 | Kill Switch y configuración de relé para motocicleta | M7 contiene el tema de bloqueo de motocicletas | Bloqueado por seguridad y dependencia OEM; no usar como guía universal |
| image3–12 | Empalme Western Short, derivaciones y técnicas de encintado | M4 ya contiene secuencias de empalmes, derivaciones y protección del arnés | Cobertura existente; cotejar duplicados antes de cualquier reemplazo |
| image13–25 | Terminales hembra, remachado, crimpeado, anillo/horquilla y fijación | M4 ya contiene un conjunto de imágenes de terminales y conexiones | Cobertura existente; no duplicar. La idoneidad de cada técnica sigue sujeta a revisión técnica |
| image26–30 | Pulsador de pánico y ejemplos de ubicación | M2 contiene imágenes del pulsador y su instalación | Cobertura existente para el pulsador; las ubicaciones fotografiadas son ejemplos, no posiciones universales |
| image31–36 | Switch de encendido, identificación y corte de conductores | M7 trata señales y métodos de bloqueo | Retener por P0: no importar secuencias de corte o prueba invasiva |

### Parte V — métodos de bloqueo

La matriz independiente `Matriz_imagenes_Parte_V.md` contiene el inventario individual de 31 medios y sus decisiones. Se conserva como fuente de detalle; no se duplica aquí. Los diagramas de fusibles/relés de Ford Territory 2025, BCM, BAIC X55 y motocicletas siguen restringidos a su modelo y requieren documentación OEM. Los QR se tratan por separado; su destino codificado no valida el contenido ni los derechos del video.

### Parte VI — señales, seguros, antena y micrófono

| Medios de origen | Contexto visual confirmado | Cobertura web | Decisión |
|---|---|---|---|
| image1–3 | CDI, bobina de alta y diagramas de relé para motocicleta | M7 contiene métodos de bloqueo | Bloqueado por P0/OEM; no reutilizar como procedimiento genérico |
| image4–6 | Terminales y empalmes | M4 contiene material equivalente | Cobertura existente; evitar duplicación |
| image7–14 | Alimentación, fusilera, arnés y señal de ignición | M7 contiene explicación de señales | Retener cualquier fotografía o diagrama que identifique circuitos/cables concretos; validación OEM requerida |
| image15–19 | Ubicación de línea de apertura, seguros y módulo de alarma postventa | M2/M7 explican el concepto de apertura de seguros | No publicar como pinout o ubicación universal; requiere modelo, alarma y esquema exactos |
| image20–22 | Antena GPS externa, cable y micrófono | M2 §2.3.2 y §2.3.3 ya explican los periféricos | Candidatos visuales para M2 únicamente después de verificar derechos, marca/modelo y compatibilidad |
| image23–25 | Conductores de micrófono, conectores y tablas de pines | M2 deliberadamente remite al diagrama oficial y evita asignaciones genéricas | Bloqueado hasta disponer de ficha OEM del modelo y revisión exactos. No trasladar los pines/color del borrador a la web |

## 3. Duplicados exactos entre partes

| Huella SHA-256 | Partes / medios | Decisión |
|---|---|---|
| `8686e3e432836d3320ff03d77097b2701098623462498aa72378a1f4d0bd853f` | III, IV, V y VI: variantes de nombre image3/image24/image33/image38 | Icono de advertencia repetido; conservar el recurso maestro web |
| `638dc3f0bc29da9657ae0ad9d51b3ba876c717b53a232910653db0d2958ca0f5` | V image18 / VI image2 | Diagrama repetido; no duplicar y mantener bloqueada su publicación hasta validación |
| `b01100d5f330dd39faa6d5d8d5f0161bd9ca431b57fc84a08a67941ca664dbc0` | V image13 / VI image9 | Extracción compuesta de candados identificada por el usuario como error de extracción; la fuente original estaba recortada para mostrar un solo icono. No publicar como hoja de candados; M7 utiliza los dos iconos individuales lock/unlock |
| `c6e65ff5aae9e314887e05eca8fd5f7e2414ead605bebb9e9078ef1f8a9d785c` | III image14 / IV image52 | Fotografía repetida; conservar una sola copia si se aprueba su uso |

## 4. Tablas y diagramas tabulares

- El extractor de la ejecución consultada no registra bloques de tabla nativa `[TABLA]` en los TXT de Partes II–VI; tampoco hay referencias de imagen con `indice_tabla` asignado en el mapa DOCX.
- Sí hay **figuras rasterizadas con contenido tabular**: Parte V image15/image16 (tabla y distribución de fusibles Ford Territory 2025) y Parte VI image24/image25 (asignación de conectores/pines y micrófono). Son recursos técnicos, no tablas universales.
- Decisión: no recrear esas tablas ni copiar valores, colores o pines a HTML. Requieren manual OEM, modelo, año, versión, mercado y revisión de hardware confirmados.
- La extracción textual de las tablas nativas de Partes I y VII no forma parte del alcance de esta matriz.

## 5. Criterios de publicación y pendientes

1. No publicar imágenes sin identidad de origen, licencia/derechos verificables y contexto confirmado.
2. No usar imágenes con alt de stock, marcas de agua o avisos de generación automática como prueba técnica.
3. No generalizar diagramas de relés, ignición, fusibles, BCM, motocicletas, pinouts o señales de puerta.
4. Reutilizar los recursos web existentes cuando cubran la misma función; no confundir equivalencia temática con identidad visual.
5. M6 conserva una brecha visual: las figuras de desmontaje de Parte III son candidatas, pero requieren licencia y revisión editorial antes de incorporarse.
6. M2 §2.3 conserva sus instrucciones seguras de antena/micrófono; las imágenes de Parte VI no se agregan hasta verificar derechos y ficha técnica.
7. El QA de ubicación, proporción, legibilidad y responsive debe ejecutarse en navegador real después de cualquier integración.

**Resultado de esta subfase:** inventario y cotejo visual de medios II–VI completados a nivel de contexto y decisión preliminar. No se agregan imágenes ni se modifican módulos. La aprobación OEM/derechos y la verificación visual de tablas rasterizadas permanecen pendientes.
