# Auditoría MAN-PARIDAD-PARTE-V-001 — triage de posibles omisiones

- Fecha: 2026-12-07.
- Fuente: `Manual Borrador_parte V.docx`, blob Git a verificar antes de cualquier modificación de contenido.
- Evidencia inicial: `word_html_parity.tsv`, artefacto `fuentes-texto-trazabilidad`, run `47815186048`.
- Destinos candidatos: M1, M2, M3, M4 y M7.
- Inventario: 124 bloques; 24 clasificados `POSIBLE_OMISION`, 70 `REVISAR_PARAFRASIS`, 28 `PROBABLEMENTE_PRESENTE` y 2 `EXACTO`.

## Alcance de esta fase
Revisar primero los 24 candidatos `POSIBLE_OMISION`, comparar con el HTML actual y registrar si están cubiertos, omitidos, duplicados, obsoletos o deben bloquearse por riesgo o falta de contexto. No migrar instrucciones de prueba que puedan detener el motor durante la marcha ni conexiones genéricas sin diagrama específico.

## Candidatos POSIBLE_OMISION

| Bloque | Módulo | Tema fuente resumido | Estado inicial |
|---:|---|---|---|
| 6 | M7 | Efecto de mantener activa la señal negativa de apagado | Pendiente de contraste puntual |
| 16 | M4 | Push Start no aplicable a todos los vehículos; alternativas | Contraste con variabilidad y alternativas ya documentadas |
| 18 | M4 | Corte de alimentación de bomba y límites de aplicación | M7 contiene restricciones para turbodiésel/LPG; confirmar alcance |
| 24 | M7 | Tiempo de apagado al interrumpir bomba (30 s–3 min) | Cubierto en M7 con intervalo orientativo y advertencia de no activar en marcha |
| 26 | M3 | Localización de líneas del relé de bomba | Contrastar con M7 y documentación OEM |
| 27 | M4 | Acceso posterior a la fusilera | Contrastar con ubicaciones y acceso descritos en M4 |
| 28 | M7 | Continuidad con fusible/relé retirado | Pendiente; no migrar sin condición de circuito desenergizado y procedimiento OEM |
| 30 | M7 | Seguimiento del conductor por estribos | Contrastar con ubicación de cableado en estribos documentada en M4 |
| 52–53 | M2/M3 | Verificación de conductores durante cierre/desbloqueo | Pendiente de contraste con el método vigente de señales de seguros |
| 54 | M4 | Testigo EPC tras corte de bomba | Cubierto en M7; confirmar enlace a solución de problemas |
| 58 | M7 | Restricciones de bomba en turbodiésel y LPG | Cubierto en M7 |
| 62 | M7 | Nomenclatura de fusibles/relés de ignición | Cubierto en M7 con variantes de nomenclatura |
| 68–69 | M7 | Ubicación del conductor y elección entre fusible/relé | Contrastar con procedimiento actual; evitar elección genérica |
| 77 | M3 | Acceso a conductores detrás de la fusilera | Pendiente de contraste M3/M4 |
| 81–82 | M4 | Consulta de fuentes técnicas y advertencia de testigos/códigos BCM | Pendiente de contraste y de mantener límites de diagnóstico |
| 88 | M1 | Cualquiera de las líneas puede impedir el arranque | No generalizar; requiere identificación de circuito y arquitectura exacta |
| 97 | M3 | Corte después de verificar comportamiento | Contrastar con restricciones vigentes de seguridad |
| 104 | M4 | Verificación final antes de intervenir | Contrastar con procedimiento vigente |
| 105 | M7 | Fotografía de seguimiento del conductor Kill Switch hacia ECU | Revisar paridad visual del medio fuente |
| 108 | M7 | Acceso a cableado en motocicletas de alta cilindrada | Cubierto en M7 con accesos y desmontaje condicionados |
| 112 | M4 | Alternativas para motocicletas de sistemas básicos | Contrastar con sección de motocicletas y señal Shock |

## Hallazgos preliminares de seguridad
- M7 ya contiene restricciones para el corte de bomba en turbodiésel/LPG, el intervalo orientativo de apagado y la advertencia de no activar el corte mientras el vehículo está en movimiento.
- M7 documenta nomenclaturas de fusibles/relés y la necesidad de confirmar circuitos con diagrama OEM; no se debe asumir que todo vehículo utiliza un relé independiente.
- La continuidad en fusibles/relés y cualquier prueba que implique aplicar señales al circuito requieren contraste con el procedimiento OEM y condición eléctrica segura. No se migrarán pruebas de corte con el motor en marcha.
- El bloque 88 no se debe publicar como regla general: la capacidad de impedir el arranque depende del circuito exacto y de la arquitectura del vehículo.

**Estado:** auditoría iniciada; revisión individual de candidatos y medios visuales pendiente.


## Hallazgo visual asociado al candidato 105 — 2026-12-07
- Contexto OOXML de Parte V, párrafo 246: `word/media/image28.png`.
- Contexto: fotografía relacionada con la localización de la salida del botón Kill Switch en el arnés principal de una Yamaha WR155.
- Tamaño: 2,529,195 bytes; SHA-256: `7b4845b4cb94de29db418f375cda3a29e48f4889fd1bbab9b62b76cb1d6b059f`.
- El texto de M7 ya describe localizar la salida y seguir su recorrido hacia CDI/ECU, pero la correspondencia visual de image28 y su posible equivalencia con los recursos actuales aún no se ha inspeccionado.
- Acción: extracción selectiva e inspección visual antes de decidir integración; no insertar hasta confirmar original, contexto y duplicados.


## Inspección visual de image28 — 2026-12-07
- Artefacto selectivo run `47829359578`, artifact ID `16064445803`; extracción de `word/media/image28.png` completada con tamaño 2,529,195 bytes y SHA-256 `7b4845b4cb94de29db418f375cda3a29e48f4889fd1bbab9b62b76cb1d6b059f`.
- La imagen muestra una Yamaha WR155 con la zona del arnés señalada y una ampliación de los conductores/conectores.
- Comparación visual con `assets/images/m7_moto_kill_switch_arnes.png`: coincide la misma composición, motocicleta, recuadro y ampliación del arnés. La imagen ya está integrada en M7 con alt y pie específico Yamaha WR155.
- **Decisión:** equivalente visual existente; no duplicar ni insertar un segundo archivo.
- El texto de M7 ya indica verificar el recorrido hacia CDI/ECU, calibre y función mediante diagrama, y no identificar por color.


## Triage textual — contraste directo de HTML (2026-12-07)

La inspección de los módulos actuales permite cerrar provisionalmente estos puntos de la lista POSIBLE_OMISION, sin alterar el contenido publicado:

- **Bloque 6 (M7):** el bloque de relé para motocicleta ya describe el pulso negativo constante, la no utilización de 87a y que esa configuración no requiere cortar los cables originales. El alcance se limita al diagrama ilustrado; no debe extenderse a otros modelos.
- **Bloques 16 y 18 (M4/M7):** M4 reconoce que Push Start depende de la arquitectura; M7 advierte que una señal directa no funciona en todos los vehículos. La bomba queda limitada por compatibilidad OEM y por las restricciones turbodiésel/LPG.
- **Bloques 24, 26–30 (M3/M4/M7):** M7 conserva tiempo orientativo de apagado, localización por documentación, acceso posterior a fusilera, continuidad solo con circuito desenergizado y seguimiento variable por estribo. No se encontró motivo para duplicar esas instrucciones.
- **Bloques 52–53:** M2/M7 contienen procedimiento de identificación de señales de cierre/apertura y Sleep Mode, con verificación por estado. El detalle de la fuente todavía debe cotejarse antes de cerrar equivalencia exacta.
- **Bloques 54, 58, 62 y 68–69:** M7 ya contiene advertencias sobre testigos, restricciones de bomba, nomenclatura IG/IGN y criterios para diferenciar fusible/relé. Mantener pendiente la comprobación de la mención específica EPC y el alcance de cada frase de origen.
- **Bloques 77 y 104:** M7 describe acceso posterior de fusilera y M4 incluye verificación final por funciones instaladas.
- **Bloque 105:** image28 se inspeccionó y se determinó equivalente a `assets/images/m7_moto_kill_switch_arnes.png`, ya contextualizada como Yamaha WR155; no duplicar.

**Pendientes de cotejo exacto:** bloques 52–54, 81–82, 88, 97, 108 y 112. El bloque 105 queda resuelto por equivalencia visual. No se migran pruebas de corte con motor en marcha ni asignaciones genéricas sin diagrama OEM.



## Cierre del triage de los 24 candidatos POSIBLE_OMISION — 2026-12-07

Se contrastaron los textos fuente exactos del artefacto `word_html_parity.tsv` con el contenido HTML vigente y sus secciones relacionadas:

- **Bloques 52–53:** corresponden a identificar qué conductor pierde alimentación y cuál vuelve a energizarse al desbloquear. M7 §7.2.2 ya contempla la verificación de doble estado y la identificación mediante diagrama; la fuente no autoriza un corte por sí sola. **Cubierto; no duplicar.**
- **Bloques 54 y 82:** advertencia EPC/testigos y posibles códigos almacenados. M7 explica testigos EPC/avería y remite al diagnóstico autorizado. **Cubierto.**
- **Bloque 81:** la fuente sugiere recurrir a comunidades técnicas cuando no hay diagramas públicos. M7 exige documentación del modelo y detener la intervención si no existe diagrama fiable. **No migrar la sugerencia de fuentes informales como sustituto OEM.**
- **Bloque 88:** la fuente afirma que cualquiera de las líneas mencionadas puede impedir el arranque. La capacidad depende del circuito y arquitectura exactos. **Retenido; no publicar como regla universal.**
- **Bloque 97:** verificación de comportamiento antes de intervenir. M7 prohíbe cortes exploratorios y exige identificación inequívoca y método autorizado. **Cubierto por restricción vigente.**
- **Bloque 104:** verificación del conductor antes del corte. M4 y M7 exigen validar función, comportamiento y compatibilidad antes de cualquier intervención. **Cubierto.**
- **Bloque 108:** acceso a cableado en motocicletas de alta cilindrada. M7 ya describe desmontaje condicionado de tanque, paneles y asientos según el modelo. **Cubierto.**
- **Bloque 112:** métodos alternativos en motocicletas de sistema básico. M7 ya contempla ignición, Kill Switch, Shock y EFI, sujetos a diagrama y variante exactos. **Cubierto; no duplicar.**
- **Bloque 105 / image28:** la extracción visual confirmó equivalencia con `assets/images/m7_moto_kill_switch_arnes.png`, que ya está integrada y contextualizada como Yamaha WR155. **No duplicar.**

Los demás candidatos se mantienen según el contraste registrado: M7 cubre nomenclaturas, acceso a fusilera, continuidad únicamente con circuito desenergizado y procedimiento OEM, recorrido del arnés por estribo, restricciones de bomba, y tiempo orientativo de apagado; M2 documenta la salida negativa sostenida; M4/M7 cubren Push Start y alternativas. No se incorpora la instrucción de cortar en cualquier punto accesible, seleccionar genéricamente fusible/relé, ni intervenir líneas sin diagrama.

**Resultado final del lote:** 24/24 candidatos clasificados; ninguna omisión textual confirmada que requiera nuevo cambio de HTML. La figura image28 se resuelve por equivalencia visual. Se preservan las restricciones de seguridad y compatibilidad OEM.


## Primer lote REVISAR_PARAFRASIS — bloques 2–64 (2026-12-07)

Se contrastaron los textos exactos del TSV fuente con M7 §§7.5 y 7.2, M4 y M1. Los resultados se agrupan por procedimiento, no por similitud automática:

- **Bloques 2–15 (Push Start):** M7 ya conserva la distinción entre señales única, doble y positiva; los ejemplos de GV310LAU/GV58LAU y ZNA Rich 6/Rich 7 se limitan al modelo/equipo correspondiente. Se mantiene la advertencia de que la señal directa no funciona en todos los vehículos. No migrar los pasos de la fuente que aplican una señal negativa de prueba con el motor encendido ni el empalme directo por color/pin: la redacción vigente exige diagrama OEM, compatibilidad de nivel/polaridad e interfaz aprobada.
- **Bloques 19, 21–23 y 29 (bomba):** M7 diferencia fusible, relé y módulo de control, exige identificar la arquitectura y prioriza evaluación del mando de bobina solo cuando el diagrama confirme relé independiente. No publicar la afirmación general de que el relé es siempre el punto recomendado ni la instrucción de intervenir cualquier tramo de línea.
- **Bloques 31, 33, 35–48 y 50 (comportamiento de alimentación):** M7 documenta patrones de bomba tradicional, alimentación tipo ignición y temporizada, con la advertencia expresa de que no son universales y deben cotejarse con diagrama y especificación. Se conservan los estados de encendido, apagado, IGN y desbloqueo sin convertirlos en una secuencia de prueba universal. La fuente incluye activación de controles y pruebas en condiciones que pueden variar por vehículo; no se amplía el procedimiento sin método OEM.
- **Bloque 56:** M7 §7.5 contiene ambos alcances temporales: consideración general de 30 s–4 min y referencia de 30 s–3 min para el caso descrito de relé de bomba. Esto resuelve la aparente diferencia detectada en el lote POSIBLE_OMISION; no existe contradicción que requiera cambio.
- **Bloques 60–61:** M7 no presenta el corte de ignición como universal ni garantiza ausencia de códigos; el método depende del circuito y autorización técnica. La selección del punto de intervención ya está cubierta.
- **Bloque 64:** M7 prioriza manual del propietario, diagrama de cableado y manual de servicio OEM. No se añade un portal externo específico como sustituto de documentación del modelo.

**Resultado del lote:** cobertura funcional existente en el texto actual; las instrucciones fuente de prueba activa, aplicación de señales, colores/pines y corte genérico se mantienen fuera del manual por falta de universalidad y riesgo. Sin cambios productivos.



## Segundo lote REVISAR_PARAFRASIS — bloques 65–124 (2026-12-07)

- **Bloques 65–66:** M7 ya indica identificar el fusible/relé por diagrama y localizar el conductor asociado en la parte posterior de la fusilera; cualquier intervención queda condicionada a procedimiento OEM. No se migra la frase de corte genérico.
- **Bloques 70–76:** M7 contempla las consecuencias de interrumpir fusibles, la evaluación del mando de bobina cuando corresponda, la distinción de terminales 85/86 y la verificación de polaridad. Los esquemas y variantes permanecen limitados al circuito exacto.
- **Bloques 80 y 83:** M7 explica el posible control mediante BCM, incluye ejemplos de casos Toyota Tacoma/Buick Envision y aclara que no representan asignaciones universales. No se añade una regla general de corte positivo del BCM.
- **Bloques 85–92:** M7 diferencia bloqueo de arranque de apagado durante marcha, identifica el cable mecánico como caso específico y distingue START de positivo del switch. Incluye esquemas de relé con y sin puente 30–85, alimentación derivada condicionada a capacidad, y precaución de conexión en positivo constante. No se extrapolan terminales.
- **Bloques 95–110:** M7 contiene ubicación de fusileras de motocicleta condicionada al manual, Kill Switch, conductores de entrada/salida, seguimiento hacia CDI/ECU, verificación de calibre/recorrido y acceso a arnés de alta cilindrada. Las pruebas que puedan detener el motor durante identificación se excluyen.
- **Bloques 114–124:** M7 contempla Shock, señal de apagado, riesgo de activación accidental, interfaz mediante relé, señal AC pulsante en algunos CDI y alternativa EFI/bomba. La referencia a borne negativo se mantiene como ejemplo condicionado al esquema; no se recomienda una conexión directa GPS→Shock.

**Resultado del segundo lote:** los 35 candidatos restantes de REVISAR_PARAFRASIS quedan contrastados. La cobertura vigente preserva el sentido técnico con restricciones más precisas; no se confirma una omisión adicional que requiera cambio productivo.



## Cierre de 28 candidatos PROBABLEMENTE_PRESENTE — 2026-12-07

Se revisaron los 28 registros restantes contra las secciones actuales de M1/M2/M3/M4/M7. La clasificación automática correspondía mayoritariamente a encabezados, subtítulos o párrafos con coincidencia semántica; la comprobación directa confirma:

- **Bloques 1, 17, 20, 25, 32, 38, 41, 55, 57 y 59:** títulos/encabezados y divisiones temáticas de Push Start, bomba, tipos de alimentación y corte de ignición; están reflejados en la estructura de M7.
- **Bloques 39 y 40:** descripción de la alimentación tipo ignición, caída ligera de tensión durante arranque y comportamiento en IGN; presente en M7 §7.5.
- **Bloques 49 y 51:** cierre de puertas y espera para reposo; M7 contiene la espera de 2–3 minutos como referencia del flujo, pero para otros vehículos exige el tiempo de reposo OEM. No se mantiene el accionamiento forzado del pestillo con herramienta; se reemplazó por procedimiento de servicio y no forzar el mecanismo.
- **Bloques 63 y 67:** localización de fusileras y lectura de diagramas; presente en M7 con caja interior/compartimiento motor y validación de orientación/variante.
- **Bloque 79:** encabezado del corte al BCM; M7 contiene la sección y limita los casos documentados a variantes concretas, sin publicar un corte universal.
- **Bloques 84, 90 y 91:** bloqueo de arranque y configuraciones de relé; M7 diferencia START de positivo del switch, describe el puente 30–85 únicamente para el esquema correspondiente y condiciona la derivación de alimentación GPS a la capacidad del circuito.
- **Bloques 93, 94, 96, 109 y 111:** encabezados y accesos de motocicleta; M7 conserva el apartado, la ubicación de fusilera como ejemplo no universal y desmontaje condicionado al modelo.
- **Bloques 113, 117 y 119:** encabezado Shock, advertencia de apagado accidental y referencia negativa; M7 prohíbe conexión directa GPS→Shock, requiere interfaz/diagrama y limita la referencia de masa al esquema específico.
- **Bloque 120:** encabezado del método de bomba en motocicletas; M7 cubre EFI/bomba como alternativa sujeta a diagrama y autorización técnica.

**Resultado:** 28/28 candidatos PROBABLEMENTE_PRESENTE revisados; no se identificó pérdida de contenido que requiera nueva migración. Los encabezados fuente están integrados en la estructura actual o se presentan con una formulación más clara, y las diferencias de procedimiento se deben a restricciones técnicas registradas.


## Adenda visual Parte V — reconciliación de 31 medios (2026-12-07)

- Se inspeccionó el artefacto selectivo de 31 medios y se cruzó con `web_assets_manifest.tsv`, el árbol Git actual y M7.
- Coincidencias SHA-256 exactas confirmadas: image4, image10–13, image18–19, image22–24 y image25–29. image28 corresponde a Yamaha WR155; image29 decodifica al video ya enlazado en M7.
- Coincidencias por tamaño y contexto: image1–3 (Push Start), image8–9 (fusilera/BAIC X55), image20–21 (Toyota Tacoma/Buick Envision) e image30 (Italika DM150). Para image20/21/30 no se declara hash exacto porque el manifiesto disponible no aporta su SHA actual.
- image15/16/31 ya están integradas como figuras separadas y contextualizadas por modelo/año; image14 queda cubierta por el testigo de motor de M7.
- image17 continúa retenida por falta de identificación de modelo/variante. image6, con marca de agua RustyAutos, no tiene referencia HTML vigente. image7 se usa únicamente para reconocer una denominación de leyenda y M7 advierte que no identifica un circuito universal.
- **Hallazgo de consistencia:** image5, con marca de agua ManualsLib, está referenciada en M7 aunque la matriz previa la había clasificado para exclusión. No se modifica ni se elimina en esta pasada; queda pendiente resolver procedencia/derechos y decidir mediante tarea auditada.
- CSS estático de M7 confirma proporción conservada y ajuste responsive mediante `.m7-source-figure`; Beta real sigue pendiente.

**Estado:** revisión visual fuente→asset avanzada; cierre bloqueado únicamente por image5 y la confirmación de image20/21/30 por hash, además de Beta visual.


## Corrección de verificación HTML — image6 (2026-12-07)

La revisión directa del HTML vigente corrige la nota anterior que indicaba que image6 no tenía referencia:
- `image6.png` corresponde exactamente al asset `assets/images/m7_bomba_fusible_referencia_caja.png` (575,590 bytes; SHA-256 fuente `21ad0b661a98668812d5ebcf6c46530955c15b3d1bca29ee9beb62956f86b7c6`).
- M7 ya lo referencia en la línea 550, entre `m7_bomba_fusible_diagrama_manual.png` (image5) y `m7_bomba_fusible_diagrama.png` (image7), respetando el orden fuente.
- El alt y pie existentes describen la fotografía y advierten que se debe consultar la documentación del vehículo. No insertar una segunda copia ni modificar el HTML.
- La anotación previa «sin referencia HTML vigente» queda **reemplazada por esta corrección**; el asset está integrado.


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
