# Matriz visual — Parte V del Manual

**Fuente:** Manual Borrador_parte V.docx  
**Artifact:** GitHub Actions 46871152142 / 15596249451  
**Mapa:** docx_image_context.tsv (260 referencias en las siete fuentes DOCX; 260 OK, 0 relaciones sin resolver).  
**Criterio:** la posición de origen está confirmada por el mapa XML; la publicación sigue condicionada a contexto, identificación del vehículo, validación técnica y derechos.

| Medio | Párrafo fuente | Contexto confirmado | Decisión |
|---|---:|---|---|
| image1.jpg | 11 | 6.5.1, señal única del botón Push Start | Pendiente: fotografía de conexión; validar circuito/modelo y seguridad |
| image2.jpeg | 23 | 6.5.1, señal doble | Pendiente: fotografía de conexión; validar aplicación exacta |
| image3.jpeg | 26 | 6.5.1, señal positiva | Pendiente: fotografía de conexión; validar conmutación y aplicación |
| image4.png | 31 | Diagrama del relé para señal positiva | No sustituir diagramas M7; cotejo técnico individual |
| image5.png | 42 | Localización de fusible/relé de bomba | Pendiente: identificar vehículo y fuente OEM |
| image6.png | 42 | Localización de fusible/relé de bomba | Pendiente: identificar vehículo y fuente OEM |
| image7.png | 44 | Diagrama de fusilera | Pendiente: confirmar modelo/año y sección |
| image8.jpeg | 55 | Acceso a parte posterior de fusilera/relé de bomba | Pendiente: foto de cableado, modelo no confirmado |
| image9.jpg | 64 | Ejemplo rotulado «Corte de bomba de combustible BAIC X55» | Solo con identificación del modelo y validación técnica |
| image10.png | 69 | QR, sección de bomba tradicional | Embed insertado en M7 §7.3; reproducción en navegador pendiente de QA |
| image11.png | 78 | QR, sección de bomba tipo ignición | Embed insertado en M7 §7.3; reproducción en navegador pendiente de QA |
| image12.png | 96 | QR/identificación de líneas y estado de reposo | Embed insertado en M7, junto a Sleep Mode; reproducción pendiente de QA |
| image13.png | 98, 100 | Extracción compuesta errónea de candados para bloqueo/desbloqueo durante Sleep Mode | Excluida: no publicar como lámina compuesta. El usuario confirmó que la fuente original estaba recortada para mostrar iconos individuales; M7 utiliza los PNG lock/unlock individuales como referencias de botón. DOCX fuente sin alterar. |
| image14.png | 108 | Advertencia/testigo de motor tras corte de bomba | Integrada en M7 como `assets/images/m7_testigo_motor.webp` (MAN-UX-PARTV-IMG-006C); WebP lossless, transparencia y alt verificados. QA visual responsive pendiente. |
| image15.png | 125 | Tabla de relés Ford Territory 2025; RY02 = relé de encendido n.º 1 | Integrada en M7 como WebP; ejemplo limitado a Ford Territory 2025 y cotejo OEM obligatorio |
| image16.png | 133 | Tabla/esquema de fusibles Ford Territory 2025; F29 = 10 A, fusible principal de encendido bajo el capó | Integrada en M7 como WebP; ejemplo limitado a Ford Territory 2025 y cotejo OEM obligatorio |
| image17.png | 151 | Fotografía de caja de fusibles/relés en contexto Ford Territory 2025 | Inspección visual completada; 755×947 px, SHA-256 `f1c89c5d4dc981ccd2d375139a0dacc01bce748d80de321da736fad4d3ecd131`. Sin identificación legible de modelo/variante o referencia de caja; mantener excluida, correspondencia con image15/image16 no demostrada |
| image18.png | 167 | Diagrama de relé recomendado para Ford Territory híbrido | Retener: diagrama técnico específico; validación independiente |
| image19.png | 177 | Corte negativo de bobina de relé de ignición Ford Territory híbrido | Retener: intervención específica; no generalizar |
| image20.jpg | 191 | Corte de ignición al BCM Toyota Tacoma | Retener: intervención específica al BCM; revisión OEM obligatoria |
| image21.jpg | 191 | Corte de ignición al BCM Buick Evision | Retener: intervención específica al BCM; revisión OEM obligatoria |
| image22.png | 212 | 6.5.4, bloqueo de arranque | Pendiente: identificar vehículo y correspondencia con el texto |
| image23.png | 223 | Diagrama de relé para bloqueo de arranque | Retener hasta validar cada terminal y variante |
| image24.png | 229, 260 | Icono de advertencia en dos posiciones | Duplicado exacto de assets/images/warning_icon.png; reutilizar el existente |
| image25.png | 232 | 6.5.5, corte de ignición en motocicletas | Pendiente: identificar motocicleta/modelo y confirmar uso |
| image26.png | 240 | Identificación del Kill Switch en mando derecho | Pendiente: confirmar modelo/contexto |
| image27.png | 241 | Acceso al cableado del botón Kill Switch | Pendiente: confirmar modelo/contexto |
| image28.png | 246 | Ejemplo rotulado Yamaha WR155 | Solo como caso específico, con validación técnica |
| image29.png | 253 | QR, sección de métodos de apagado en motocicletas | Embed insertado en M7 §7.3, subsección Motocicletas; reproducción pendiente de QA |
| image30.jpg | 265 | Señal de ahogador, Italika DM150 | Solo como caso específico, con validación técnica |
| image31.png | 284 | Fusilera Honda Africa Twin 2022 | Retener: específico de modelo/año y fuente OEM |

## Resultado del cotejo
- Los diagramas de relé image4, image18 e image23 pertenecen a contextos diferentes; no son intercambiables ni sustituyen automáticamente los diagramas actuales de M7.
- Las figuras de fusileras image5–7 y image15–17/image31 son ejemplos específicos o no identificados; no deben presentarse como universales.
- Los ejemplos de BCM, Ford Territory híbrido, Yamaha WR155, Italika DM150 y BAIC X55 requieren conservar explícitamente su alcance por modelo y validar la fuente técnica.
- image24 se reutiliza mediante el icono existente; no se crea duplicado.
- Los cuatro QR se decodificaron y sus destinos se integraron como reproductores YouTube Privacy Enhanced Mode en M7. El usuario confirmó la propiedad de los videos. La reproducción efectiva, disponibilidad pública y restricciones de inserción requieren QA en navegador real; no se declara validación audiovisual del contenido.

## Estado actualizado — 2026-12-02
- La relación medio→párrafo fuente queda trazada.
- image13 queda excluida como lámina compuesta; los dos iconos PNG individuales lock/unlock se utilizan en M7, M3 y M4 conforme a MAN-UX-IMG-LOCK-001. No reconstruir ni publicar la extracción compuesta.
- image14 ya está integrada en M7 como `m7_testigo_motor.webp`; no solicitarla ni crear una copia adicional.
- Los QR image10/11/12/29 están integrados como reproductores YouTube Privacy Enhanced Mode; reproducción, disponibilidad y restricciones de inserción siguen pendientes de QA en navegador real.
- Las demás figuras técnicas mantienen sus restricciones de identificación de vehículo, validación OEM, seguridad y derechos. Esta matriz no autoriza su publicación.
- La integración existente de image13/image14 consta en MAN-UX-PARTV-IMG-006C y en el checkpoint. Esta actualización solo corrige la trazabilidad documental; no modifica HTML, CSS ni assets.


## Actualización de verificación — 2026-12-04 (MAN-UX-PARTV-IMG-006E/QR-011)
- Se confirma en `modulos/modulo7.html` que los cuatro QR están representados por los embeds únicos `qtF-RcteLsk`, `gukqmK_ywoU`, `Cn7qpCiL9WU` e `IfSSr1jprfs`, con títulos y host `www.youtube-nocookie.com` correctos.
- QA runtime `47347303505` SUCCESS: 84 ejecuciones, 0 incidencias; los cuatro frames respondieron HTTP 200, cargaron y expusieron elemento de video / `playerReady=true`. `playbackVerified=false`: no se simula reproducción audiovisual completa. Pages `47347302631` SUCCESS.
- M7 tiene 11 etiquetas `img` en HTML, de las cuales 10 son informativas/visuales y una es icono decorativo con alt vacío. Las figuras de relé y cableado ya publicadas pertenecen a contexto anterior y permanecen con sus advertencias de no universalidad; no se sustituyen por medios de Parte V.
- image13 se mantiene excluida como lámina compuesta; M7 usa los dos iconos individuales lock/unlock existentes. image14 está publicada como `m7_testigo_motor.webp`, con transparencia y alt descriptivo.
- image24 es duplicado exacto de `warning_icon.png`; no duplicar.
- La inspección individual y el mapa fuente→contexto de los 31 medios están completados. Las figuras técnicas no integradas siguen retenidas por falta de documentación OEM/variante exacta, confirmación de terminales/polaridad, procedencia/licencia o pertinencia contextual. La matriz registra la decisión de exclusión/retención; no constituye autorización para publicar.
- No se realizan cambios en HTML/CSS/JS ni assets en esta actualización documental.


## Actualización de inspección visual — 2026-12-05 / MAN-ELECTRICAL-CONTENT-102 lote 19
- image5.png (1291×718): diagrama de fusibles con marca de agua ManualsLib; excluir.
- image6.png (927×550): foto de fusilera Volvo con marca de agua RustyAutos; excluir.
- image7.png (583×1090): leyenda de fusibles Kia con «FUEL PUMP»; modelo/año no identificados, no usar como asignación para otros vehículos.
- image15.png (745×232): tabla que identifica RY02 como relé de encendido n.º 1 en el ejemplo Ford Territory 2025.
- image16.png (1581×946): tabla y diagrama que identifican F29, 10 A, como fusible principal de encendido debajo del capó en el ejemplo Ford Territory 2025.
- image17.png (755×947): fotografía de la caja de fusibles en el mismo contexto de fuente; confirmar variante antes de publicar.
- image8.jpeg (1626×3629) e image9.jpg (4096×3072): fotos de cableado/caso específico; no se publican ni generalizan sin identificación y validación.
- Las figuras sin marca de agua no se han integrado todavía en assets; conservarlas pendientes hasta confirmar procedencia y correspondencia exacta.


## Actualización de inspección visual — 2026-12-05 / Lote 20, Parte V
- image22.png: cable mecánico de apagado en vehículo pesado; no se identifica el modelo, conservar como referencia no publicable hasta validar.
- image23.png: esquema genérico de relé con terminales 30/85/86/87a; excluir del manual como pinout genérico.
- image25.png: fusilera de motocicleta con referencia IGNITION 15 A; no se identifica modelo/año, no publicar el amperaje como regla.
- image26.png: botón Kill Switch en manillar; modelo no identificado.
- image27.png: vista de entrada/salida del mando Kill Switch; modelo no identificado, sin asignaciones de color.
- image28.png: arnés de Yamaha WR155; caso específico, no generalizar colores ni terminales.
- image29.png: QR sin destino/contenido verificable; excluir.
- image30.jpg: señal Shock en conector con referencia de color; modelo no identificado, no publicar el color como asignación.
- image31.png: caja de fusibles Honda Africa Twin 2022; identifica FUEL PUMP de 10 A. Ejemplo específico que requiere conservar marca/modelo/año en su pie y alt.
- No se integran binarios en esta actualización; queda pendiente comprobar procedencia y publicar solo medios que mantengan contexto y trazabilidad.


## Actualización de integración de medios — 2026-12-05
- image15 e image16 publicadas en M7 como figuras separadas con alt y pies; no son diagramas universales.
- image31 (Honda Africa Twin 2022, FUEL PUMP 10 A) también está integrada en su contexto EFI.
- image17 permanece retenida. image5/image6 continúan excluidas por marcas de agua. No modificar el DOCX fuente.


## Reconciliación visual de los 31 medios — 2026-12-07

Se contrastó el ZIP selectivo `parte-v-m7-media-selective` (run `47815186048`, artifact `16058340387`) con el inventario de medios, el manifiesto de assets y las referencias HTML vigentes de M7.

| Medio | Resultado verificado | Estado en M7 |
|---|---|---|
| image1.jpg–image3.jpeg | Coinciden en tamaño con las tres figuras Push Start de señal única, doble y positiva. | Integradas en M7; referencias específicas por tipo de señal. |
| image4.png | Coincidencia SHA-256 exacta con `m7_rele_interfaz_senal_positiva.png`. | Integrada como diagrama de interfaz positiva. |
| image5.png | Diagrama con marca de agua ManualsLib; asset presente y referencia HTML activa en M7. | **Discrepancia abierta:** la matriz previa lo clasificó para exclusión por marca de agua, pero M7 aún lo muestra. Requiere resolver procedencia/derechos antes de declarar el lote cerrado. |
| image6.png | Fotografía con marca de agua RustyAutos; asset en repositorio, sin referencia HTML vigente. | Excluida de la interfaz; conservar el registro de procedencia. |
| image7.png | Leyenda de fusibles Kia sin año/versión identificados; asset y referencia HTML presentes. | M7 lo limita a reconocer la denominación «FUEL PUMP» y advierte que no identifica un circuito aplicable a otro vehículo. Mantener esa limitación visible. |
| image8.jpeg | Coincide en tamaño con `m7_bomba_fusible_parte_posterior.jpeg`; contexto de parte posterior de fusilera. | Integrada en M7. |
| image9.jpg | Coincide en tamaño con `m7_bomba_cableado_baic_x55.jpg`; ejemplo BAIC X55. | Integrada con identificación explícita del modelo y sin ruta universal. |
| image10.png–image12.png | Coincidencias SHA-256 exactas con los tres QR de bomba tradicional, tipo ignición y alimentación temporizada. | Integradas; sus destinos corresponden a los videos ya embebidos. |
| image13.png | Lámina compuesta de iconos de bloqueo/desbloqueo; no se publica como collage. | Se conservan los iconos individuales en M7; no duplicar. |
| image14.png | Icono de testigo de motor. | Cubierto por la figura contextualizada de testigo en M7. |
| image15.png–image16.png | Tablas de relé/fusible Ford Territory 2025; ya integradas como recursos WebP separados. | Integradas con modelo/año y referencias RY02/F29 limitadas al ejemplo. |
| image17.png | Fotografía de fusilera sin identificación legible suficiente de modelo/variante. | Retenida; no se incorpora como asignación ni ejemplo identificable. |
| image18.png | Coincidencia SHA-256 exacta con `m7_rele_ignicion_bobina_diagrama.png`. | Integrada como diagrama de bobina, con condiciones OEM. |
| image19.png | Coincidencia SHA-256 exacta con `m7_ford_territory_hibrido_bobina_corte.png`. | Integrada como ejemplo Ford Territory híbrido, no universal. |
| image20.jpg–image21.jpg | Tamaños coincidentes con las fotografías M7 de Toyota Tacoma y Buick Envision; referencias actuales de M7 mantienen ambos modelos. | Integradas como casos BCM específicos. El manifiesto de extracción usado no aporta SHA actual para confirmar identidad binaria; conservar como coincidencia por tamaño/contexto, no declarar hash exacto. |
| image22.png–image23.png | Coincidencias SHA-256 exactas con los recursos de bloqueo de arranque/cable mecánico y diagrama de relé START. | Integradas con alcance de ejemplo y restricciones por esquema. |
| image24.png | Duplicado exacto del icono de advertencia existente. | Reutilizar el recurso común; no duplicar. |
| image25.png–image27.png | Coincidencias SHA-256 exactas con fusilera de motocicleta, mando Kill Switch y conductores de entrada/salida. | Integradas; la función se condiciona al modelo y al diagrama. |
| image28.png | Coincidencia SHA-256 exacta con `m7_moto_kill_switch_arnes.png`; Yamaha WR155. | Integrada; no duplicar. |
| image29.png | Coincidencia SHA-256 exacta con `m7_moto_kill_switch_video_qr.png`. Decodificación local del QR: `https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6`. | Integrada y enlazada al mismo video de referencia de motocicletas en M7. La disponibilidad/reproducción real sigue en Beta. |
| image30.jpg | Tamaño coincidente con `m7_moto_cdi_senal_apagado.jpg`; ejemplo de señal Shock en Italika DM150. | Integrada con marca/modelo del ejemplo. No declarar SHA exacto con el manifiesto anterior. |
| image31.png | Honda Africa Twin 2022, FUEL PUMP 10 A; ya integrada como WebP con modelo/año. | Integrada como ejemplo exclusivo de esa variante. |

### Revisión estática de presentación
- Las figuras M7 usan `.m7-source-figure`: ancho máximo 100 %, imagen `width:100%; height:auto; object-fit:contain`, límite de altura 75vh y pie legible.
- La regla específica evita que la altura editorial fija de `.img-container img` deforme estas figuras.
- La revisión de CSS es estática; no sustituye captura en navegador ni Beta en dispositivo físico.

**Resultado:** la correspondencia de la mayoría de los 31 medios está confirmada. La tarea visual no se cierra mientras la discrepancia de image5 (marca de agua y referencia activa) no tenga resolución de procedencia/derechos. image17 permanece retenida por identificación insuficiente; image6 no se referencia; image7 se conserva solo como ejemplo de lectura con advertencia.


## Corrección de verificación HTML — image6 (2026-12-07)

La revisión directa del HTML vigente corrige la nota anterior que indicaba que image6 no tenía referencia:
- `image6.png` corresponde exactamente al asset `assets/images/m7_bomba_fusible_referencia_caja.png` (575,590 bytes; SHA-256 fuente `21ad0b661a98668812d5ebcf6c46530955c15b3d1bca29ee9beb62956f86b7c6`).
- M7 ya lo referencia en la línea 550, entre `m7_bomba_fusible_diagrama_manual.png` (image5) y `m7_bomba_fusible_diagrama.png` (image7), respetando el orden fuente.
- El alt y pie existentes describen la fotografía y advierten que se debe consultar la documentación del vehículo. No insertar una segunda copia ni modificar el HTML.
- La anotación previa «sin referencia HTML vigente» queda **reemplazada por esta corrección**; el asset está integrado.



## Resolución de image5 e image6 — 2026-12-07
- image5 (1291×718): diagrama con marca de agua «ManualsLib.com»; se elimina la figura y el asset del repositorio.
- image6 (927×550): fotografía Volvo con marca de agua «RustyAutos.com»; la comprobación directa confirmó que sí estaba referenciada en M7; se elimina la figura y el asset del repositorio.
- Backup M7 previo: blob `59eefb9a024e21ba8092c8e12cc2d1bfc503caed`.
- image7 se conserva solo para reconocer «FUEL PUMP» en una leyenda Kia sin año/versión identificados; alt/pie advierten que no es una asignación utilizable en otro vehículo.
- No se sustituyen las imágenes excluidas por recursos aproximados.


## Cierre corregido de la reconciliación visual Parte V — 2026-12-07

La revisión directa de los contextos OOXML, del HTML M7 y de los blobs actuales corrige los estados provisionales anteriores:

- **image5 e image6:** ambas están referenciadas en M7 como `m7_bomba_fusible_diagrama_manual.png` y `m7_bomba_fusible_referencia_caja.png`, en el mismo orden que la fuente. Las marcas de agua forman parte de los originales; se conservan sin recorte/retocado. No se omiten por esa razón.
- **image7:** está referenciada como `m7_bomba_fusible_diagrama.png`; el texto M7 advierte que el año/versión del ejemplo Kia no está identificado y que solo sirve para reconocer una denominación, no para asignar un circuito.
- **image13:** es una lámina única usada en dos contextos del DOCX; M7 la referencia en ambos pasos. No sustituirla por iconos separados ni eliminar una de las referencias.
- **image17:** el contexto OOXML identifica el ejemplo como Ford Territory 2025; M7 ya la incorpora como `ford-territory-2025-fusilera-fisica.webp`, junto a las tablas RY02/F29. No queda retenida por falta de modelo.
- **image20, image21 e image30:** SHA-256 de los assets actuales verificados contra el inventario fuente; las tres coincidencias son exactas: Toyota Tacoma, Buick Envision e Italika DM150, respectivamente.
- **image29:** SHA-256 exacto; el QR decodifica a `https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6`, destino que ya está enlazado/embebido en M7.
- **image6:** se confirma integrada en la línea 550; no requiere inserción adicional. La nota previa que proponía insertarla por falta de referencia queda anulada por esta comprobación.
- image14 está representada por el testigo de motor M7; image15/16/31 se integraron como figuras WebP con contexto de modelo/año. image24 reutiliza el icono de advertencia existente; image28 es equivalente exacto a la figura Yamaha WR155 existente.

**Resultado corregido:** los 31 medios de Parte V están integrados, cubiertos por equivalencia, repetidos intencionalmente según contexto, o justificados como duplicado de un recurso existente. No se requiere modificar HTML/CSS/assets en este lote. La Beta visual y el escaneo físico de QR siguen pendientes.
