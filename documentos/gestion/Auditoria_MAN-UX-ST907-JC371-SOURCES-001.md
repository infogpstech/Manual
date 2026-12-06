# Auditoría de fuentes — GPS Tracker ST-907 y Dashcam JC371
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
Commit de extracción: e510c262b85e269b15b4897d55941c81cd39acf3
Workflow: [47132772301](https://github.com/infogpstech/Manual/actions/runs/47132772301) — SUCCESS
Artifacts: `fuentes-texto-trazabilidad` (15739955147), `fuentes-extraidas` (15738585405).

## Método de extracción y deduplicación
- DOCX como fuente primaria de texto, contexto de párrafos/tablas y medios embebidos.
- PDF como cotejo de paginación, texto y revisión visual de diagramas. No se incorporan imágenes del PDF como una segunda copia si el recurso ya está representado en DOCX.
- Los medios se inventariaron por SHA-256; los duplicados exactos se reutilizan. Se aplicó comparación perceptual adicional entre medios DOCX y extracción PDF para detectar imágenes reexportadas con distinta compresión.
- Resultado global del inventario: 645 filas; 293 archivos PDF únicos nuevos; 24 páginas fallback; 261 medios DOCX auditados; 97 referencias duplicadas reutilizadas; 0 errores.
- Mapa DOCX: 296 referencias de imagen. Prueba local del extractor: 645 referencias, 524 archivos únicos y 97 referencias duplicadas reutilizadas.
- El flujo completo pasó extracción, mapeo, inventario, siete integradores idempotentes, auditoría de paridad y publicación de ambos artefactos.

## GPS Tracker ST-907
Fuentes:
- `documentos/fuentes/GPS Tracker ST.docx` y `GPS Tracker ST.pdf`.
- DOCX: 4 referencias, 3 imágenes raster únicas y un recurso WDP que no fue validado por el extractor.
- PDF: 2 páginas; los recortes de medios incluyen fotografía de la unidad, arnés y orden de trabajo.
- Imágenes canónicas para el futuro módulo:
  - `image2.jpeg` (500×500, SHA-256 `a90f2e57436920630ca3b0ddd428b21c1d7c8cd6ebc11bc5428485c14a2f7934`): imagen compuesta de la unidad ST-907 y su arnés.
  - `image3.png` (1280×622, SHA-256 `69a39a34853f1646026dcb09cb0dbbafc2b6a0b248ae3d3d6b1d2c69e8aae04a`): orden de trabajo con los campos resaltados.
- Se usará DOCX image2 como imagen única de unidad/arnés; no se importarán por separado los recortes PDF de unidad y arnés. El formulario del PDF es el mismo contenido que DOCX image3; usar solo DOCX image3. El logo se toma del recurso común ya existente del manual.

### Información técnica respaldada
- Uso exclusivo indicado por la fuente: vehículos financiados por CrediQ, como complemento de la unidad principal GV58LAU o GV310LAU.
- Recomendación explícita: instalar de forma independiente al GPS principal, en una ubicación física diferente y oculta para evitar que ambos sistemas puedan identificarse o deshabilitarse simultáneamente.
- Alimentación: el diagrama identifica pin 86/cable rojo como alimentación constante +12 V y pin 85/cable negro como negativo GND. Indica no utilizar pin 30/cable verde ni pin 87a/cable azul.
- La fuente recomienda que +12 V y GND provengan de puntos distintos.
- Orden de trabajo: anteponer prefijo `R2` al IMEI y al número SIM; registrar bajo Número de serie 1 y Número de serie 2, respectivamente.
- Nota de prueba: con monitoreo, solo ubicación.

### Límites de la fuente
- No aporta secuencia completa de desmontaje, selección de fusible, protección eléctrica, recorrido del cable ni distancia mínima cuantificada respecto al GPS principal.
- No se debe inventar amperaje, fusible, calibre, color adicional, pinout distinto ni una distancia exacta. La condición de alimentación constante y segura/independiente se incorpora como requisito del responsable, con los datos de pinout solo como los representa el diagrama.
- El WDP no se usa hasta disponer de una conversión fiable; la imagen compuesta DOCX cubre la identificación visual.

## Dashcam JC371
Fuentes:
- `documentos/fuentes/Dashcam_JC371_Manual_v2.docx` y `Dashcam_JC371_Manual_v2.pdf`.
- DOCX: 34 referencias de imagen, 33 archivos raster; contiene dos pares de duplicados exactos: image26/image28 y image27/image29. Un recurso WDP no se validó.
- PDF: 15 páginas, 52 referencias extraídas y 38 archivos de imagen únicos. Se identificaron 22 coincidencias visuales probables entre DOCX y PDF mediante hash perceptual (umbral Hamming ≤8); la reexportación PDF cambia el hash binario, por lo que no se trata cada recorte PDF como un recurso nuevo.
- Se selecciona DOCX como fuente canónica de medios; PDF se usa para verificar diagramas, texto y paginación. No se importan las imágenes PDF repetidas.

### Selección preliminar de imágenes DOCX para M12
- `image2.jpeg`: unidad JC371.
- `image6.png`: unidad y accesorios/herramientas; el botón SOS aparece en la lámina, pero la fuente prohíbe instalarlo en este servicio.
- `image8.jpeg`: esquema del arnés; distingue B+, GND, ACC y líneas auxiliares. No se deben presentar SOS/relés como conexiones a instalar.
- `image10.png`: ubicación en parabrisas, recorrido del cable y advertencias de no obstruir visión/airbag.
- `image13.png`: punto de masa.
- `image14.jpeg`, `image15.jpeg`, `image16.jpeg`: identificación de B+ constante, ACC bajo ignición y ejemplo de caja de fusibles.
- `image17.png` / `image18.png` y `image19.jpeg`: recorrido de cableado y conexión a la unidad; seleccionar solo las figuras que aporten pasos distintos.
- `image20.png`, `image21.png`, `image22.png`: base, adhesivo 3M y vista de la unidad instalada.
- `image23.png`, `image24.png`, `image25.png`: cámaras adicionales y ejemplos de instalación en vehículos pesados.
- `image31.png`: orden de trabajo.
- No usar image11/image12 para repetir desmontaje genérico de molduras; referenciar el procedimiento existente M1. Evitar image3/image4 por contraste/legibilidad; la identificación de componentes se puede presentar en texto/tablas. image9 es una alternativa de alimentación OBD2 y no debe mostrarse como conexión estándar.

### Información técnica respaldada
- JC371 4G AI multicanal; hasta tres cámaras simultáneas, frontal integrada y dos adicionales, hasta 1080P según la introducción de la fuente.
- Alimentación DC 9–30 V; la fuente advierte uso en vehículos a gasolina y precaución con vehículos eléctricos/híbridos.
- Conectar correctamente polaridad positiva/negativa; usar accesorios suministrados; retirar película protectora de lente; usar SIM y memoria recomendadas por fabricante, sin que la fuente consultada especifique modelos/capacidades concretas.
- Preparación: comprobar paquete, herramientas y funcionamiento original del vehículo; proteger superficies.
- Tierra: punto metálico del chasis, contacto directo, fijación firme; preferir masa original y evitar pintura/plástico.
- Identificar B+ constante y ACC con diagrama de fusibles y multímetro. El texto indica fusible ACC de 10 A o superior; la imagen de B+ indica que el fusible de reemplazo debe conservar la especificación del fusible del arnés. No fijar posiciones universales de fusibles.
- El cableado se guía bajo molduras, asegurado contra movimiento/aplastamiento/daño y a lo largo del pilar A. El diagrama advierte no obstruir la visión del conductor ni el airbag.
- Base: adhesivo 3M sobre superficie limpia; cámara frontal horizontal hacia la carretera; ajustar y asegurar tornillo.
- Cámaras adicionales: solo si el cliente las solicita. Cámara trasera en vehículos pequeños no sustituye ni funciona como cámara de reversa. En camiones/rastras, validar viabilidad y longitud de cable.
- La fuente indica que botón SOS y relé de apagado remoto no forman parte del servicio y no deben instalarse.
- Pruebas: LED rojo alimentación, verde GNSS, azul celular y cambio/imagen de todas las cámaras en aplicación móvil.
- Orden de trabajo: prefijo `Dash` para SIM; IMEI en Serie 1 y SIM en Serie 2, con reglas distintas si se instala con GPS Tracklink o Controlcar.

### Ambigüedades que requieren resolución antes de publicar
1. La sección 4.4 recomienda la parte inferior central del parabrisas, mientras el paso 6 y la figura de ubicación recomiendan la parte superior central detrás del retrovisor. La figura también advierte no obstruir visión ni airbag. No unificar estas ubicaciones hasta confirmación técnica; la propuesta preliminar es seguir paso 6/figura si se confirma.
2. La figura de arnés incluye líneas SOS y relés auxiliares, pero la sección 4.6 ordena no instalar botón SOS ni relé de apagado remoto. El módulo debe excluir esas conexiones del procedimiento.
3. OBD2 se menciona como disponible solo en algunos modelos y la figura lo denomina alimentación opcional; no presentarlo como método estándar.
4. No se especifica un modelo/capacidad concreta de SIM o tarjeta SD en el texto extraído; no inventar.

## Conclusión y siguiente etapa
- El método de extracción es suficiente y trazable: DOCX como fuente canónica, PDF para cotejo, hashes y comparación perceptual para deduplicar.
- M11 (ST-907) y M12 (JC371) quedan listos para redacción tras resolver los límites indicados; no se han creado módulos ni modificado contenido productivo en esta auditoría.
- Las demás tareas registradas (comandos SMS, imágenes, frase lock/unlock y disposición de imágenes 21/22) siguen pendientes de auditoría de contenido/recursos.


## Decisión final de medios M11
- Aunque el DOCX contiene image2.jpeg (unidad/arnés) e image3.png (orden de trabajo), el plan de implementación y el checkpoint registran la decisión posterior de utilizar las páginas 1 y 2 del PDF original para evitar duplicar recortes de los mismos medios.
- Los dos recursos se recuperaron del artefacto `fuentes-extraidas`; sus hashes SHA-256 coinciden con los registrados.
- QA responsive/navegación/axe PASS 69/69 (run 47200306280); Pages build 47201395343 SUCCESS.
- Las capturas headless muestran los iframes PDF en blanco. Se conserva el PDF y sus enlaces directos hasta verificar el visor en navegador real/Beta; no se presume fallo de renderizado solo por headless.


## Ajuste estructural M12 y hallazgo PDF página 15 (2026-12-06)
- Se preparó la restitución de la jerarquía fuente en M12: 01 Descripción General, 1.2 Indicación de luces LED, 02 Componentes, 03 Información de operación, 04 Instalación, 4.1 Avisos, 4.7 Pruebas de funcionamiento, 05 Funciones Básicas y 06 Orden de trabajo.
- Hallazgo PDF: página 15 contiene un medio incrustado único `p015_img002_xref146.png`, 7,885 bytes, SHA-256 `544394cb2c45fbfdb46d2379b43570b352d65b6c41d0b1f277bd7ed0e2bb14aa`, con contexto `Consideraciones finales`. El texto extraído de esa página no contiene texto independiente adicional.
- El integrador Dashcam actual no lee el PDF directamente; el bloque `Consideraciones finales` que añade es texto editorial, no una transcripción comprobada del PDF. No se debe atribuir al PDF hasta revisar el medio de página 15.
- Se amplía el workflow para publicar selectivamente los medios PDF únicos de GPS Tracker ST y Dashcam, sin descargar el artefacto masivo.
- Pendiente: inspeccionar los 14 medios únicos PDF de los manuales de dispositivo, determinar si image15 añade contenido visual, y ajustar M12 solo si procede. El cotejo visual final sigue aplazado.


## Corrección del alcance de medios PDF y M11 (2026-12-06)
- El artefacto selectivo contiene 43 medios PDF únicos: 38 Dashcam y 5 ST-907 (no 14 como se había registrado inicialmente).
- En ST-907 se identifica una fotografía interna del equipo en PDF p.1, no presente en las dos figuras actuales de M11. Se añade como recurso independiente con SHA-256 verificado; el diagrama del arnés ya tiene una figura equivalente y el formulario lleno se representa mediante el formulario sin datos manuscritos.
- El logotipo y la imagen negra sin información no se incorporan como contenido técnico.
- Dashcam: 38 medios únicos requieren comparación con los medios Word; no se declara cobertura PDF completa.
- Los encabezados M12 añadidos manualmente fueron reemplazados por el integrador automático. Se actualiza el script para inyectarlos de forma persistente en cada generación; publicación pendiente del siguiente workflow.


## Cotejo final de medios PDF y Word (2026-12-06)
- M11 contiene la fotografía interna del ST-907 procedente del medio PDF p.1 image1, con SHA-256 verificado. El arnés y formulario se mantienen; el formulario manuscrito no se duplica.
- M12 contiene 28 recursos visuales únicos (29 referencias HTML). Los 28 medios técnicos del PDF Dashcam están representados; dos logos y ocho elementos negros/transparentes sin contenido útil se excluyen.
- Texto ST-907: 7 bloques DOCX y 8 PDF; sin candidatos de omisión pendientes. La tabla de pines, alimentación independiente, registro R2 y prueba de ubicación están en M11.
- Publicación confirmada: M11 commit `0472e663a1677bdeefd7510997113395890f898f`; M12 commit `e492fe9ab3497bdeefd7510997113395890f898f` (ver commits de rama para SHA exacto); Pages build/deploy SUCCESS.
