# Auditoría MAN-M7-IMG-SOURCE-001 — brecha de imágenes Parte V

Fecha: 2026-12-06  
Rama: redesign/manual-ux-2026-11-30  
Fuente primaria: documentos/fuentes/Manual Borrador_parte V.docx  
Destino: modulos/modulo7.html

## Objetivo

Cotejar las figuras del documento fuente sobre identificación de circuitos y métodos de corte con las imágenes que realmente se muestran en M7. No basta con que un archivo exista en assets/images: debe estar referenciado en el módulo, acompañado por contexto, texto y pie que identifique el modelo/variante cuando corresponda.

## Hallazgos de la fuente

El DOCX Parte V contiene imágenes y procedimientos vinculados a estos temas:

| Tema | Figuras de la fuente | Párrafos fuente |
|---|---|---|
| Señales de botones de encendido / Push Start | image1.jpg, image2.jpeg, image3.jpeg, image4.png | 11, 23, 26, 31–33 |
| Identificación de fusible/relé de bomba de combustible | image5.png, image6.png, image7.png, image8.jpeg, image9.jpg | 42–63 |
| Comportamiento de alimentación de bomba | image10.png, image11.png, image12.png, image13.png, image14.png | 67–100 |
| Ejemplos de leyendas y fusileras / identificación de relé y fusible de ignición | image15.png, image16.png, image17.png, image18.png, image19.png | 117–161 |
| Corte de ignición asociado a BCM | image20.jpg, image21.jpg | 164–171 |
| Bloqueo de arranque / circuito START y alimentación del switch | image22.png, image23.png, image24.png | 189–207 |
| Corte de ignición en motocicleta | image25.png | 210 |
| Identificación de Kill Switch y conductores de entrada/salida | image26.png, image27.png, image28.png, image29.png | 218–229 |
| Señal de ahogador / CDI y uso de relé | image30.jpg, image4.png | 236–243 |
| Fusible de bomba en motocicleta EFI | image31.png | 252 |

Las imágenes image10–image12 y image29 son códigos QR/recursos gráficos, no deben confundirse con fotografías de componentes. Las figuras image5/image6 contienen marcas de agua visibles en la inspección de la extracción; no se deben recortar ni alterar para ocultarlas. Su tratamiento debe conservar procedencia y decidirse con la regla editorial vigente, no descartarlas silenciosamente.

## Contraste con M7 publicado

La revisión estática de modulos/modulo7.html detecta 14 referencias de imagen. M7 ya muestra las referencias Ford Territory 2025 (RY02/F29), Honda Africa Twin 2022 (FUEL PUMP 10 A), el testigo de motor, controles de Sleep Mode y las cinco figuras de configuración/terminales de relé. No obstante, el conjunto de procedimientos de Parte V no está ilustrado de forma completa.

La restitución de las tres imágenes de relé de Parte III se realizó en commit df51741ed3e58fa823e98a2fdeb65ea97b28ed9c. Esa corrección no cierra esta auditoría.

## Brechas confirmadas

1. Push Start: falta completar el conjunto de imágenes que muestra la identificación de la señal y la configuración positiva con relé.
2. Bomba de combustible: falta el recorrido visual desde la leyenda de la fusilera hasta el fusible/relé y el conductor correspondiente; falta ilustrar los estados de medición y las variantes de alimentación descritas en la fuente.
3. Ignición: falta integrar figuras del acceso posterior a la fusilera, identificación de bobina/relé IG1 y sus conductores.
4. BCM: faltan las dos figuras fuente del caso ilustrado.
5. Bloqueo de arranque: faltan las figuras del cable mecánico, el diagrama de START y el esquema de alimentación del switch.
6. Motocicletas: falta el procedimiento ilustrado de fusible de ignición, Kill Switch, entrada/salida de señal, recorrido del conductor y señal de ahogador/CDI.
7. Cada figura debe tener texto alternativo y pie descriptivo; los ejemplos específicos deben identificar modelo, año y variante. No asignar terminales ni colores a otros modelos por analogía.

## Criterio de conservación

No eliminar instrucciones ni imágenes por falta de validación externa. Conservar el contenido fuente y añadir advertencias/contexto cuando sean necesarios. No sustituir las imágenes originales por recreaciones. No mostrar una imagen como disponible si su archivo binario no se ha incorporado o no se puede verificar.

## Estado

ABIERTA. Inventario de brechas completado; migración visual y verificación de correspondencia pendientes. La revisión de inventario no equivale a validación OEM, prueba eléctrica ni Beta visual.


## Avance parcial de integración visual (2026-12-06)

- M7 actualizado en commit 916892c62770479f918baf87bd16e2e9b753b0fc.
- Se añadieron referencias a tres recursos ya existentes, inspeccionados visualmente: m3_boton_start_stop.webp (referencia visual del botón Start/Stop), moto_kill_switch_referencia.webp (mando derecho/Kill Switch) y moto_rele_pulso_negativo.webp (diagrama de relé de interfaz para pulso negativo).
- Se añadieron pies que aclaran que las imágenes identifican el mando o muestran un ejemplo, pero no sustituyen el diagrama de la variante atendida.
- Verificación estática posterior: 17 referencias de imagen únicas; 0 recursos inexistentes; div 35/35, p 65/65 y figure 6/6.
- Estado sigue ABIERTA: faltan las figuras fuente específicas de bomba, relés/fusibles de ignición, BCM, bloqueo de arranque y señal de ahogador/CDI, entre otras. No se considera completada la migración de Parte V.

- Nota adicional de cotejo: M7 ahora deja constancia de una discrepancia interna en la fuente L200: el párrafo 268 menciona que no se haga puente 30–86, mientras el párrafo 288 indica que 85 y 30 ya no comparten puente. No se corrigió por inferencia; queda pendiente cotejar la figura original y el diagrama exacto. Commit M7: deb9586f01fcd6d92e47421d19a8920fe77f5b5b.


## Corrección de presentación editorial y hallazgo de fusilera Ford Territory (2026-12-06)

- Se establece en la norma de desarrollo que los originales son la referencia de verdad y que no se elimina contenido/imagen salvo duplicado u obsoleto demostrado.
- El manual publicado no debe mencionar Word/PDF ni identificadores internos; las referencias de procedencia se conservan en esta auditoría y en la gestión interna.
- M7 depurado de notas y menciones editoriales internas. Commit: e9edc15d97308e242cffb33de306f075a2f076f7.
- Se inspeccionó visualmente image17.png: corresponde a la fotografía física de la fusilera del Ford Territory 2025, no a un diagrama negro. El archivo original es visible y contiene los relés y fusibles instalados; incluye marcas de señalamiento en la propia imagen, que se mantienen.
- El archivo binario todavía no está en assets/images. No crear una referencia rota ni sustituirlo por una recreación. Próximo paso: incorporar el binario original, enlazarlo junto a las referencias RY02/F29 y comprobar la presentación visual.
- La integración de image17 queda ABIERTA; no afirmar que la foto ya está publicada.


## Corrección de imagen Ford Territory RY02 y verificación de fusilera física (2026-12-06)

- Se inspeccionó el recurso publicado ford-territory-2025-rele-encendido-ry02.webp. El bloque negro visible corresponde a un margen incluido en la composición de la tabla RY02, no a la fotografía física de la fusilera.
- M7 actualizado en commit 81bd001f78ca0f5f385e222f65ade622dadff149: el contenedor recorta el margen izquierdo negro para presentar el área útil de la tabla. El archivo original no se eliminó ni se sobrescribió.
- Se extrajo e inspeccionó la fotografía física de la fusilera del Ford Territory 2025 (image17.png): 755 × 947 px, RGB, 1,105,773 bytes. La imagen está visible y no presenta el bloque negro; muestra la caja física, fusibles y relés, con el señalamiento naranja que ya forma parte de la fotografía.
- La fotografía física todavía no está incorporada en assets/images de la rama. No se agregó una ruta inexistente al HTML. Su incorporación binaria y figura correspondiente siguen ABIERTAS.
- La tabla F29 se visualiza correctamente y contiene el resaltado de F29 (10 A). La tabla RY02 ahora oculta el margen negro mediante recorte de presentación.
- No se ha hecho una prueba visual en navegador real ni se ha comprobado la imagen en todos los tamaños de pantalla.


## Migración de contenido textual adicional — Push Start y relé de ignición (2026-12-06)

- M7 actualizado en commit a02eb23003842d727f6e6449a3dbd9f52eacd083: se restituye y desarrolla la comparación relé/fusible y las consideraciones de la bobina de ignición (85/86), incluyendo la posibilidad de alimentación positiva constante y la necesidad de medir ambos terminales.
- M7 actualizado en commit bc547996e8fe1c590a81376b2eb082b6dd70398a: se amplían las variantes Push Start de señal única, doble y positiva; se agrega el ejemplo ZNA Rich 6/Rich 7 y la nota de seguridad para identificación con vehículo inmovilizado.
- M7 actualizado en commit c5d65b40104db3b89eed6788b51f9a0bd343265a: se precisan los ejemplos de cable de salida de bloqueo azul para GV310LAU y verde para GV58LAU, aclarando que se debe confirmar el modelo y el diagrama del dispositivo.
- Se eliminó del HTML una nota editorial interna incompleta que mencionaba el control de medios; la trazabilidad permanece en esta auditoría.
- Rectificación de conservación: las figuras image5 e image6 que tienen marcas de agua no deben excluirse de la migración por ese solo motivo. La norma exige conservar las imágenes originales; mantenerlas sin alterar y registrar cualquier consideración de atribución/licencia sin descartarlas.
- Figuras aún pendientes de incorporación binaria desde el material original: image1–image14 (Push Start y bomba), image17 (fotografía física de fusilera Ford), image18–image24 (relé de ignición/BCM/bloqueo de arranque), image25–image31 (motocicletas, Kill Switch, CDI/ahogador y EFI). Algunas imágenes existentes ya cubren parte de los temas, pero no sustituyen las figuras fuente faltantes.


## Migración textual adicional BCM y bloqueo de arranque (2026-12-06)

- M7 actualizado en commit 0920620fbb737309e5b3d7472d7eaeed2d85d398: se completó la explicación del uso de señales gestionadas por BCM, diferenciando la señal de ignición de la alimentación positiva del módulo y aclarando que la intervención positiva es excepcional.
- Se restituyeron las dos configuraciones de relé descritas para bloqueo de arranque: circuito START con alimentaciones 85/86 independientes y sin puente 30–85; y alimentación positiva del switch con el puente 30–85 y salida 87a hacia el cilindro. Se conservaron también las precauciones de positivo constante y secuencia de conexión, condicionadas al esquema exacto del vehículo y relé.
- Las imágenes originales que acompañan estos pasos siguen pendientes de incorporación binaria; no se han reemplazado por ilustraciones genéricas.

- Ajuste fino del recorte RY02 en commit a2cd12dbb0779a6e2259970d4d791fcf08766284: se corrigió el porcentaje de desplazamiento considerando que el margen CSS porcentual se calcula respecto al contenedor. Vista previa estática del recorte basada en las dimensiones originales confirma que se conserva la tabla completa; la verificación en navegador sigue pendiente.


## Migración textual adicional de motocicletas (2026-12-06)

- M7 actualizado en commit 5d6251761d10c71cf7b7d1038e47cd1e28309932: se amplió el procedimiento de identificación de entrada/salida del Kill Switch, incluyendo recorrido hacia CDI/ECU, comprobación del calibre y ruta, y criterios para detener la prueba si puede apagar el motor.
- Se amplió el contenido de señal de ahogador/CDI: se conserva la función de la señal negativa y el uso de relé de interfaz, con advertencias para no realizar pruebas exploratorias ni provocar apagados fuera de un entorno de taller controlado.
- Se reforzó la recomendación de priorizar fusible/relé de ignición y se incluyeron consideraciones de acceso en motocicletas de alta cilindrada.
- Se reutiliza el diagrama de relé negativo ya presente en assets como apoyo complementario; no reemplaza las figuras originales faltantes de CDI/ahogador ni las fotografías de acceso al mando y arnés.


## Nuevo requisito de fidelidad de composición visual (2026-12-06)

Se registra como criterio obligatorio para la migración visual: cada imagen debe conservar las dimensiones de referencia, proporción, orientación, alineación, orden y ubicación relativa que presenta en el documento original. Las figuras independientes no deben convertirse en galerías, carruseles, mosaicos ni filas horizontales desplazables. La adaptación móvil debe reducir proporcionalmente cada figura, mantener su composición completa y evitar scroll horizontal. La verificación debe comparar la fuente con el módulo en escritorio y móvil. La disposición actual de las figuras de M7 queda pendiente de auditoría específica; esta anotación no certifica que ya cumpla.


## Cotejo adicional de secuencia y dato operativo (2026-12-06)

- Mitsubishi L200 GL 2025: se verificó que la secuencia original presenta primero el diagrama del relé (392 × 459 px) y luego la fotografía del montaje (1200 × 1600 px). En M7 se invirtió el orden; se corrigió para reproducir la secuencia, manteniendo ambos recursos. Commit 9017762629b967b446b6b2fbd0515fbd2fe8e857.
- Bomba de combustible: el texto original indica que el apagado puede tardar de 30 segundos a 3 minutos según el modelo y condiciones ambientales. M7 indicaba 30 segundos a 4 minutos; se restituyó el rango original en commit 4860b9bd4ff00c0a2879ed1758abaaabb4299eaa.
- Estos cambios son cotejos de contenido y orden; no constituyen validación OEM ni aprobación visual responsive. Las figuras fuente restantes continúan pendientes.


## Cotejo adicional de alimentación temporizada de bomba (2026-12-06)

- La fuente presenta dos intervalos en contextos distintos: 30 s–3 min en la descripción del comportamiento al cortar el relé de bomba y 30 s–4 min en las consideraciones generales. M7 conserva ahora ambas referencias diferenciadas; no se unificaron ni se descartó una de ellas.
- Se añadió el procedimiento de comprobación de alimentación temporizada: registrar conductores con voltaje, bloquear el vehículo, esperar 2–3 min para el reposo de módulos, volver a medir y verificar qué conductor recupera alimentación al desbloquear.
- Commits M7: 34c629e73c75561661fac1fb78c03593b14808d3 y fc5790ee919747ebd1d3c559790f0b9edf1bc3e0. Verificación estructural estática correcta; inspección visual responsive pendiente.


## Cotejo adicional de estados eléctricos de bomba (2026-12-06)

- Bomba tradicional: se restituyó el comportamiento de activación breve en IGN y la condición de que, al repetir IGN sin arrancar, la línea puede no reactivarse hasta que el vehículo vuelva a ponerse en marcha.
- Alimentación tipo ignición: se detalló la caída leve de tensión durante arranque, sin interrupción ni parpadeo, y la ausencia de voltaje al seleccionar IGN sin arrancar.
- Alimentación temporizada: se incorporó el paso de simulación de cierre del pestillo cuando se requiere mantener una puerta abierta, con precaución de no forzar el mecanismo y restablecerlo antes de cerrar.
- M7 commit bea0178c6391ea071c2e14595aeaa4cdce5647dd. Sin prueba física ni validación OEM; revisión visual responsive pendiente.


## Cotejo adicional de ejemplos BCM e ignición (2026-12-06)

Se recuperaron en el texto de M7 las referencias nominales de los casos Toyota Tacoma y Buick Envision con intervención BCM, y Ford Territory híbrido con intervención en el terminal negativo de la bobina del relé de ignición. Se presentan como ejemplos particulares, no como asignaciones universales. M7 commit 1deb23a7c035fe126ab6c733a18c847c4c85ec2f. Las figuras originales asociadas a los casos BCM continúan pendientes de incorporación binaria; no se afirma que estén publicadas.


## MAN-M7-IMG-LAYOUT-002 — hallazgo RY02 (2026-12-06)
- Archivo: `modulos/modulo7.html`, figura Ford Territory 2025 RY02.
- Respaldo exacto previo: blob `e93a153508d801d67eafd0d5a0418a404bf59aef`.
- Hallazgo: la figura se presentaba con `width:132%`, `max-width:none`, desplazamiento negativo y `overflow:hidden`; la composición se ampliaba y recortaba, por lo que no conservaba el recurso completo ni su dimensión relativa.
- Corrección: retirar el recorte y los estilos inline; mostrar la imagen completa dentro de su figura independiente, con escalado proporcional del estilo general.
- La fotografía física image17 sigue sin binario publicado; el texto no debe dar a entender que ya aparece como figura hasta incorporar el recurso original.
- Alcance: corrección puntual de presentación, no reconstrucción ni modificación del archivo gráfico. Revisión real en navegador móvil/escritorio pendiente.


## MAN-M7-IMG-SOURCE-001 — integración de image17 Ford Territory (2026-12-06)
- Fuente: `Manual Borrador_parte V.docx`, párrafo 151, `word/media/image17.png`; SHA-256 `f1c89c5d4dc981ccd2d375139a0dacc01bce748d80de321da736fad4d3ecd131`; 1,105,773 bytes; 755 × 947 px RGB.
- Contexto: después de la explicación de identificación del fusible/relé en Ford Territory 2025 y antes del apartado «II. Relay vs Fusible». El texto M7 ya anunciaba la fotografía física, pero la figura no estaba publicada.
- Hallazgo del integrador: solo procesaba image15, image16 e image31; además, su inserción HTML dependía de que image15 aún no existiera.
- Corrección: añadir image17 a la lista de medios validados y un bloque de inserción independiente e idempotente después de F29; incorporar la figura al HTML en el punto contextual, sin recrearla ni alterar el archivo fuente.
- Respaldo previo del integrador: blob `57a140ad19ad761e1f7e8e960f9c62906eba0012`.
- Pendiente: confirmar ejecución del workflow, publicación del asset y referencia en la rama. Este lote es migración de un recurso, no auditoría visual global.


## MAN-M7-IMG-SOURCE-001 — ajuste de publicación binaria image17 (2026-12-06)
- La ejecución del workflow `47668179742` completó extracción y conversión sin error, y el integrador ejecutó el lote M7 correctamente.
- La inspección del árbol Git posterior confirmó que el HTML referenciaba `ford-territory-2025-fusilera-fisica.webp`, pero el archivo no estaba publicado. Causa: el paso `git add` del workflow enumeraba explícitamente los tres assets anteriores y omitía el nuevo nombre image17.
- Corrección: añadir el asset image17 a la lista explícita de archivos del commit automático. El nuevo workflow debe confirmar el binario publicado; hasta entonces, no marcar la migración del recurso como terminada.
- Respaldo exacto del workflow previo: blob obtenido antes de la modificación en este lote; se registra en el historial Git del archivo.


## MAN-M7-IMG-SOURCE-001 — extracción selectiva de medios Parte V
- Se amplía el workflow para publicar un artefacto selectivo con los medios DOCX de Parte V, separado del ZIP completo de extracción (195 MB aprox.).
- Objetivo: inspeccionar los recursos originales que aún faltan en M7 sin descargar el artefacto masivo. La extracción conserva los bytes originales y los nombres imageN; no altera el DOCX.
- Pendiente: revisar los medios individualmente y registrar hash/contexto antes de convertir o insertar.


## Lote de figuras Parte V — integración contextual preparada (2026-12-06)
- Se preparó la incorporación de 26 medios originales adicionales (image1–13 e image18–30), preservando bytes originales y verificando SHA-256 desde la extracción DOCX.
- Cobertura del inventario completo de 31 medios Parte V: image1–13 y image18–30 se incorporan en este lote; image14 ya está migrada como `m7_testigo_motor.webp` con hash fuente verificado por MAN-UX-PARTV-IMG-006C; image15, image16, image17 e image31 ya están representadas por assets derivados y validados. La publicación de este lote aún debe confirmarse en el árbol Git para declarar 31/31.
- Se conservaron las repeticiones de origen: image4 en Push Start y señal de ahogador; image13 en los dos pasos de bloqueo/desbloqueo; image24 en dos contextos de advertencia. Las referencias comparten un único binario original por imagen.
- Se reincorpora image13.png (iconografía compuesta de bloqueo/desbloqueo) como medio fuente independiente. Los PNG lock/unlock individuales existentes se mantienen; el compuesto original no es un duplicado binario ni se elimina por preferencia de maquetación.
- Se preservan los cuatro QR originales y sus destinos decodificados: bomba tradicional, bomba tipo ignición, alimentación temporizada y métodos de apagado en motocicletas. Los QR abren los mismos videos mediante enlace, además de conservar el recurso escaneable.
- Se añade el texto contextual del ejemplo Ford Territory híbrido: acceso a la parte posterior de la fusilera y referencia al conductor negativo de la bobina del relé IG1, condicionado a diagrama y variante exactos.
- No se inicia auditoría visual comparativa global; la colocación de figuras responde a su contexto fuente y queda pendiente la fase editorial/visual posterior a la migración integral.
- Pendiente: ejecución del workflow, confirmación de los 26 binarios, rutas HTML válidas y commit automático.


## Cierre de migración de medios Parte V en M7 (2026-12-06)
- **Resultado:** 31/31 medios originales de Parte V representados en M7, con hashes fuente verificados y correspondencia contextual registrada.
- Se publicaron 26 recursos originales adicionales (image1–13, image18–30) en bytes originales, sin recorte ni conversión. Commit de los assets: `9c933f6bbe47d19066338f135c2effcc0760c3a4`.
- Los cinco restantes ya estaban migrados: image14 `m7_testigo_motor.webp` (hash fuente validado por MAN-UX-PARTV-IMG-006C), image15/16/17 (Ford Territory) e image31 (Honda Africa Twin).
- Verificación HTML estática: 48 referencias de imagen, 44 nombres únicos; 31/31 recursos requeridos presentes; cero referencias faltantes. Repeticiones conservadas: image4, image13 e image24, dos apariciones cada una. Los cuatro QR se conservan y sus destinos se enlazan.
- Se incorporó el ejemplo contextual Ford Territory híbrido y su fotografía de intervención sobre el negativo de bobina IG1.
- Workflow HTML5 conformance `47669742505`: SUCCESS. El workflow de extracción `47669742439`: SUCCESS.
- **Alcance no cubierto:** no se declara auditoría visual manual, comparación de proporciones/dimensiones con Word/PDF ni QA móvil/escritorio final. La auditoría global sigue aplazada hasta terminar la migración de las 14 fuentes.
- Estado de esta sub-tarea: **MEDIOS PARTE V EN M7 COMPLETADOS**; paridad textual Parte V y migración integral global siguen abiertas.
