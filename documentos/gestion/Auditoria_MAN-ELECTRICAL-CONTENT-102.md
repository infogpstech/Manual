# Auditoría de migración prioritaria — MAN-ELECTRICAL-CONTENT-102

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main`, sin modificar.
- Fuentes recuperadas: `Manual Borrador_parte I.docx` a `parte VII.docx`, `Manual Borrador.pdf` y sus artefactos de texto/contexto del run 47132772301 (artifact `fuentes-texto-trazabilidad`, ID 15739955147).
- Alcance inicial: fundamentos de electricidad vehicular y cotejo de procedimientos de identificación/corte presentes en la fuente, con prioridad a los apartados que aún no estén representados íntegramente en M3/M4/M5/M7.
- Hallazgo confirmado: Parte I presenta como conocimientos básicos voltaje, corriente y resistencia; batería, caja de fusibles, ignición, multímetro, diagramas y puntos de alimentación. M4 ya contiene una explicación resumida de 12/24 V, baterías en serie/paralelo, medición y selección de relé; M5 explica el multímetro. La cobertura actual es parcial y distribuida.
- Hallazgo confirmado: el índice de Parte I identifica procedimientos específicos sobre cable de apagado, funciones del switch, identificación de extremos, Smart Key, corte a bomba de combustible, motocicletas y otros métodos. Su presencia en el índice no demuestra paridad textual; cada apartado debe cotejarse con los siete DOCX y el PDF.
- Riesgos: duplicar explicaciones ya incorporadas; convertir datos de un vehículo/modelo en regla universal; alterar la recomendación de no desconectar batería; introducir instrucciones de corte que contradigan normas o procedimientos vigentes.
- Respaldo de auditoría: blobs consultados en HEAD para M4 `5a2b3d2fa29c34984ec0b43575afa1af66d344c5`, M5 `b97bd50176a3beedd4f809930229bf61559afde8`, M7 `c0c428d6b84a62a577a96f27d9e8724edb2183a4`; no se modifican en esta fase.
- Resultado: autorizar migración por lotes, primero fundamentos eléctricos faltantes y después procedimientos documentados; cotejo humano obligatorio, sin inserción automática basada en similitud.


## Lote 1 — Fundamentos de electrónica vehicular en M1 (2026-12-04)

- **Fuente de referencia:** artefacto `fuentes-texto-trazabilidad`, workflow run `47132772301`, artifact ID `15739955147`; extracción revisada en `Manual Borrador_parte I.docx.txt`, `Manual Borrador.pdf.txt`, `Manual Borrador_parte VII.docx.txt` y `word_html_parity.tsv`.
- **Paridad fuente→manual:** Parte I, bloque 109 (fundamentos de electricidad) y bloque 111 (batería/caja de fusibles/arranque) aparecen ya resumidos en M1. No se vuelven a copiar. Los apartados de voltaje, batería y relé de la Parte I están representados parcialmente en M4/M3; el multímetro se desarrolla en M5. Parte VII incluye el diagnóstico del sistema de carga/alternador y batería; se toma solo la explicación conceptual básica para M1, reservando las pruebas diagnósticas para su módulo correspondiente.
- **Baseline M1:** blob `c0ec5194ab0e29665bf486b0b08f08e5cee2def6`; respaldo exacto: `documentos/gestion/respaldo_MAN-ELECTRICAL-CONTENT-102/modulo1.html.bak`.
- **Brecha:** M1 1.2 explicaba magnitudes y señales de forma muy breve, pero no describía el recorrido general de energía, almacenamiento, sistema de carga, distribución/protección, relés, retorno a masa ni ubicaciones orientativas de componentes.
- **Implementación:** se amplía únicamente `modulos/modulo1.html`, dentro de 1.2, con los apartados 1.2.3–1.2.10: funcionamiento general, batería, alternador/sistema de carga, fusileras/fusibles, relés, masa, BAT+/ACC/IGN y tabla de ubicaciones orientativas.
- **Control de duplicidad:** no se replica la selección de relés ni el cálculo de 12/24 V y baterías en serie/paralelo de M4; no se repiten el uso del multímetro de M5 ni los procedimientos de señales/cortes de M7. Se añaden referencias cruzadas a esos módulos.
- **Cautelas editoriales:** se evita presentar ubicaciones como universales; no se añaden colores ni pines; se conserva la prioridad de diagramas OEM y procedimientos vigentes. No se modifica la recomendación existente sobre batería.
- **Estado QA:** implementación preparada; validación HTML5, responsive, navegación, axe, comparación contra respaldo y Code Review pendientes de ejecución.

## QA y Code Review — lote 1 M1 (2026-12-04)
- Commit funcional: `aecaf8057cd765621c5b9a81473443428eadfce9`.
- Nu HTML Checker run `47444435813`: SUCCESS; 154 mensajes informativos, 0 errores y 0 warnings. Sintaxis JS 3/3 y tinycss2 0 errores CSS.
- Chromium responsive run `47444435734`: SUCCESS; 136 ejecuciones, 0 incidencias.
- Navegación y teclado: 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 hallazgos críticos/serios y 0 pageErrors. M1 móvil 390 px y escritorio 1366 px: 0 violaciones, 0 incomplete; 46 y 51 reglas PASS respectivamente. El reporte global conserva estado REVIEW por 7 comprobaciones incomplete en M2/M7/M8/M10/M12, ajenas al cambio M1.
- Revisión visual de capturas M1 a 390 y 1366 px: contenido y tabla legibles dentro del flujo; el QA responsive global no detecta overflow ni incidencias.
- Code Review manual: favorable; cambio productivo limitado al bloque 1.2 de M1. No se detectan IDs duplicados; se preservan encabezados previos, acordeones, navegación, assets y la recomendación sobre batería.
- Comparación: respaldo `c0ec5194ab0e29665bf486b0b08f08e5cee2def6` verificado idéntico al archivo M1 de HEAD previo. El respaldo temporal se elimina tras la comparación y QA.
- **Resultado:** lote 1 COMPLETADO. MAN-ELECTRICAL-CONTENT-102 permanece EN EJECUCIÓN hasta completar el cotejo/migración de los restantes contenidos y figuras de DOCX/PDF.


## Lote 2 — Completar diagnóstico de batería y sistema de carga en M8 (2026-12-04)

- **Fuente:** `Manual Borrador_parte VII.docx.txt`, apartados 2.5.6 (preparación del vehículo para evaluar consumo parasitario) y 2.5.7 (diagnóstico del sistema de carga y alternador); contenido contrastado con `Manual Borrador.pdf.txt` y `word_html_parity.tsv`.
- **Cobertura previa:** M8 8.4.4 ya incluye comparación de consumo con GPS conectado/desconectado, condiciones equivalentes, espera de reposo y precauciones; M8 8.4.6 ya explica el rango orientativo de carga, alternadores inteligentes y uso de pinza amperimétrica. No se copia nuevamente esa información.
- **Brechas confirmadas:** faltaba explicitar la verificación del sensor del capó y accesos electrónicos, mantener apagadas las luces interiores, evitar accionar mandos durante el reposo y repetir la espera si el vehículo sale del modo de reposo. En 8.4.6 faltaba el orden de comprobación de tensión con motor apagado y luego al ralentí, así como la inspección de correa, terminales, fusibles y caídas de tensión.
- **Respaldo exacto previo:** blob M8 `720367fd99a606bc47e2a974603a27166c9cd171`; archivo `documentos/gestion/respaldo_MAN-ELECTRICAL-CONTENT-102/modulo8.html.bak`.
- **Implementación:** se amplía solo M8 8.4.4 y 8.4.6 con los detalles faltantes de la fuente. Se mantienen los valores como orientativos y la prioridad de especificaciones del fabricante.
- **Exclusión por normativa vigente:** no se migra el procedimiento de medición en serie que requiera desconectar la batería ni se recomienda desconectarla; prevalece la regla del manual de no desconexión de batería. Se mantiene la advertencia existente sobre autorización y compatibilidad antes de comparar GPS conectado/desconectado.
- **Estado QA:** pendiente. No cerrar el lote hasta comparación contra respaldo, Code Review y QA CI.

## QA y Code Review — lote 2 M8 (2026-12-04)
- Commit funcional: `04005d5dc80668f7bd0f759d58a8000d5d6587ab`.
- Nu HTML Checker run `47445784016`: SUCCESS; 154 mensajes informativos, 0 errores y 0 warnings. JavaScript 3/3; tinycss2 0 errores.
- Chromium responsive run `47445783957`: SUCCESS; 136 ejecuciones, 0 incidencias.
- Navegación y teclado: 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 hallazgos críticos/serios. M8 390 px: 0 violaciones, 1 incomplete de contraste en tabla ancha preexistente fuera de los párrafos nuevos; M8 1366 px: 0 violaciones y 0 incomplete. 0 errores de página.
- Revisión visual de capturas M8 a 390 y 1366 px: contenido integrado sin desbordamiento ni incidencias reportadas por Chromium.
- Code Review manual: favorable; cambio productivo limitado a M8 8.4.4 y 8.4.6, sin IDs duplicados ni alteración de otras secciones.
- Comparación: respaldo `720367fd99a606bc47e2a974603a27166c9cd171` verificado idéntico al M8 de HEAD previo. Respaldo temporal eliminado tras comparación y QA.
- **Resultado:** lote 2 COMPLETADO. MAN-ELECTRICAL-CONTENT-102 continúa EN EJECUCIÓN para el cotejo y migración integral de fuentes DOCX/PDF.


## Lote 3 — Completar referencia de apertura en arnés GV300 (2026-12-04)

- **Fuente:** `Manual Borrador_parte III.docx.txt`, sección 2. Ensamble del Arnés Eléctrico / 2.2 Conexiones Principales; corroborado en la página 40 del PDF consolidado y en la imagen fuente `image37.png`.
- **Cobertura previa:** M4 ya enumera pines 11/6, 14, 3 y 13 para GV300W/GV310LAU, pero no reflejaba la salida amarilla de apertura de seguros que aparece en el esquema de referencia.
- **Implementación:** se incorpora la función de apertura asociada al conductor amarillo con una advertencia explícita de que presencia, pin y polaridad dependen de la variante y del vehículo. Se remite al procedimiento M7 7.2.2 para identificación y comprobación.
- **Control de seguridad:** no se añade un número de pin no indicado en la fuente ni se universaliza el color; se exige diagrama específico.
- **Medios fuente:** las fotografías de arnés GV58LAU/GV300 y el diagrama de conexiones se verificaron visualmente. M4 ya contiene una imagen genérica de arnés; la incorporación de imágenes específicas y la validación de su correspondencia quedan en la auditoría de medios, sin duplicar fotografías.
- **Respaldo exacto previo:** blob M4 `5a2b3d2fa29c34984ec0b43575afa1af66d344c5` (baseline del módulo en el artefacto auditado); se guardará copia exacta en el respaldo temporal.
- **Estado QA:** pendiente.

## QA y Code Review — lote 3 M4 (2026-12-04)
- Commit funcional: `269b8099038902c4b8d61849cf5b870e962af007`.
- Nu HTML Checker run `47447637098`: SUCCESS; 154 mensajes informativos, 0 errores y 0 warnings. JavaScript 3/3; tinycss2 0 errores.
- Chromium responsive run `47447637794`: SUCCESS; 136 ejecuciones, 0 incidencias.
- Navegación y teclado: 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 hallazgos críticos/serios. M4 a 390 y 1366 px: 0 violaciones, 0 incomplete y 0 errores de página.
- Code Review manual favorable: cambio limitado al apartado Unidades GV300 de M4; no se añaden pines no documentados ni se universaliza la señal amarilla.
- Comparación: respaldo `5a2b3d2fa29c34984ec0b43575afa1af66d344c5` idéntico al blob M4 del HEAD previo. Respaldo temporal eliminado tras comparación y QA.
- **Resultado:** lote 3 COMPLETADO. La incorporación de fotografías específicas del arnés sigue pendiente de auditoría de medios y de correspondencia con assets existentes.


## Lote 4 — Completar criterios de corte de bomba, ignición y motocicletas en M7 (2026-12-04)

- **Fuente:** `Manual Borrador_parte V.docx.txt`, bloques 60, 75, 90, 125, 129 y 132; contrastados con el PDF consolidado y la cobertura actual de M7 7.5 y M4.
- **Cobertura previa:** M7 ya describía las estrategias generales de corte de bomba, corte de ignición, bloqueo de arranque y motocicletas, pero omitía el retraso orientativo del corte de bomba, posibles avisos/códigos, permanencia de sistemas activos tras cortar ignición y ejemplos de arquitectura de vehículos pesados/motocicletas.
- **Implementación:** se amplía solo M7 7.5 con el rango orientativo de 30 s–4 min para corte de bomba, posibles testigos EPC/DTC, precaución con circuitos de ignición que mantienen otros sistemas activos, contexto de vehículos pesados con cable mecánico y descripción condicionada de señales Shock/CDI y bomba EFI.
- **Control de seguridad:** se recalca que el intervalo no es garantía, no activar cortes con el vehículo en movimiento, no universalizar métodos ni intervenir sin diagrama y autorización. No se añaden pines, colores ni instrucciones específicas de cableado.
- **Control de duplicidad:** se conserva la explicación general de relé y se remite a M4 para su interfaz; no se repite el procedimiento de identificación de señales de M7.
- **Respaldo exacto previo:** blob M7 `c0c428d6b84a62a577a96f27d9e8724edb2183a4`; ruta `documentos/gestion/respaldo_MAN-ELECTRICAL-CONTENT-102/modulo7.html.bak`.
- **Estado QA:** pendiente.

## QA y Code Review — lote 4 M7 (2026-12-04)
- Commit funcional: `ec9472c3028d9d9b0b36229762d5f57f1bb31398`.
- Nu HTML Checker run `47448731046`: SUCCESS; 154 mensajes informativos, 0 errores y 0 warnings. tinycss2 0 errores; scripts de sintaxis completados.
- Chromium responsive run `47448730906`: SUCCESS; 136 ejecuciones, 0 incidencias.
- Navegación y teclado: 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 hallazgos críticos/serios. M7 móvil y escritorio: 0 violaciones y 0 pageErrors; 1 incomplete en cada viewport por pruebas pendientes de cuatro iframes de YouTube ya existentes, no por el contenido añadido.
- Revisión visual de M7 a 390 px: nuevos textos legibles y sin desbordamiento.
- Code Review manual favorable: cambios limitados al apartado 7.5; no se agregan pines ni colores y se mantienen advertencias de no universalizar métodos ni activar cortes en movimiento.
- Comparación: respaldo `c0c428d6b84a62a577a96f27d9e8724edb2183a4` idéntico al blob M7 del HEAD previo. Respaldo temporal eliminado tras comparación y QA.
- **Resultado:** lote 4 COMPLETADO.


## Lote 5 — Eliminar duplicación en M12 Dashcam (2026-12-04)

- **Fuente:** `Dashcam_JC371_Manual_v2.docx.txt` y `Dashcam_JC371_Manual_v2.pdf.txt`, sección de consideraciones finales.
- **Hallazgo:** el bloque de Consideraciones finales aparecía dos veces seguidas dentro del panel de registro de IMEI y, además, una tercera vez en su propio acordeón final. El logotipo Tracklink también estaba asociado al panel de registro.
- **Implementación:** se elimina el texto repetido del panel de registro, se conserva íntegra la versión única del acordeón final y se traslada allí el logotipo. Se acorta el título del acordeón de registro de IMEI sin cambiar su contenido.
- **Control de contenido:** no se elimina información exclusiva; el texto final permanece completo una sola vez y el logotipo se conserva.
- **Respaldo exacto previo:** se guarda M12 en `documentos/gestion/respaldo_MAN-ELECTRICAL-CONTENT-102/modulo12.html.bak`.
- **Estado QA:** pendiente.

## QA y Code Review — lote 5 M12 (2026-12-04)
- Commit funcional: `2022f447fa4c50cce444fe1f3af228b92a584521`.
- Nu HTML Checker run `47449776691`: SUCCESS; 154 mensajes informativos, 0 errores y 0 warnings. tinycss2 0 errores.
- Chromium responsive run `47449776762`: SUCCESS; 136 ejecuciones, 0 incidencias.
- Navegación y teclado: 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 hallazgos críticos/serios. M12 390 px: 0 violaciones, 1 incomplete por contraste no determinable en celdas de la tabla LED preexistente; M12 1366 px: 0 violaciones y 0 incomplete. 0 errores de página.
- Revisión visual de M12 a 390 px: se conserva la estructura y el logotipo aparece en el cierre; no se observan desbordamientos.
- Code Review manual favorable: el bloque repetido se eliminó del panel de registro; la sección final completa permanece una sola vez y el logotipo se conserva.
- Comparación: respaldo `279ee3d53108031bf36bb3a512e5e6b44b54989f` idéntico al blob M12 del HEAD previo. Respaldo temporal eliminado tras comparación y QA.
- **Resultado:** lote 5 COMPLETADO.


## Lote 6 — Localización documental de circuitos y módulos en M7 (2026-12-04)

- **Fuente:** `Manual Borrador_parte V.docx.txt`, apartados de identificación del circuito de bomba, relé/fusible de ignición y corte de ignición al BCM; figuras y contextos de medios del mismo documento.
- **Cobertura previa:** M7 ya explicaba las señales de ignición, apertura de seguros, métodos de apagado y restricciones generales. Faltaba una guía transversal para interpretar las leyendas de fusileras, distinguir fusible/relé, reconocer nomenclaturas de bomba/ignición y ubicar la documentación requerida para circuitos gestionados por BCM.
- **Implementación:** se añade en M7 7.5 una guía documental para identificar Fuel Pump/FUEL PMP, Fuel Pump Relay, IGN/IG1/IG2/Main Relay y señales de BCM/cierre centralizado. Se incorporan criterios de validación de comportamiento sin imponer patrones universales.
- **Seguridad:** no se migran instrucciones de corte exploratorio, puentes ni aplicación de tensión a terminales. Se exige documentación OEM exacta, métodos no invasivos, herramientas de alta impedancia en circuitos electrónicos y escalamiento si la señal no se identifica inequívocamente.
- **Recursos visuales revisados:** Parte V incluye ejemplos de fusileras Volvo/Kia y Ford Territory 2025, además de fotografías de BCM, relé IG1 y arneses. No se insertan aún: algunos diagramas tienen procedencia/autoría de terceros o avisos de generación IA, y otros requieren confirmar modelo/legibilidad y evitar confundir un ejemplo con una asignación universal.
- **Respaldo exacto previo:** `documentos/gestion/respaldo_MAN-ELECTRICAL-CONTENT-102/modulo7.html.bak`; blob previo registrado por el HEAD de inicio.
- **Estado QA:** pendiente; no cerrar el lote hasta CI, revisión del diff y comparación contra respaldo.


## QA y Code Review — lote 6 M7 (2026-12-05)
- Commit funcional: `14544adec5bac61812c6ccf1cd8e8f96ee9dd407`.
- Respaldo previo `a3cfc2318fa0132293890ccdcc6fd75bf946122f` verificado contra el archivo M7 en el HEAD de inicio `a9e3a86d78e9bf2ed08ec0bd0684eefba8a653b3`.
- Comparación post-modificación: el respaldo completo es prefijo/sufijo coincidente del archivo modificado salvo un único bloque insertado en M7 7.5; 3,448 caracteres agregados, 0 eliminados y sin cambios adicionales.
- Code Review manual favorable: bloque centrado en consulta documental, validación no invasiva y límites de intervención; no agrega pines, colores ni instrucciones exploratorias.
- Nu HTML Checker run `47453984053`: SUCCESS; 0 errores y 0 warnings.
- Chromium run `47453984087`: SUCCESS; responsive 136/136, 0 incidencias; navegación/teclado PASS.
- Axe-core: 26 escaneos, 0 violaciones, 0 críticos/serios. M7 conserva 1 incomplete por viewport por iframe YouTube externo preexistente; no se interpreta como aprobación manual del reproductor.
- **Resultado:** lote 6 COMPLETADO dentro del alcance automatizado.

## Auditoría preliminar de medios — Parte V (2026-12-05)
- Se recuperaron los artefactos `fuentes-texto-trazabilidad` (`15739955147`) y `fuentes-extraidas` (`15738585405`) del run `47132772301`.
- `docx_image_context.tsv`: 34 ubicaciones/contextos para Parte V; 31 medios únicos. Repeticiones: `image4.png`, `image13.png` e `image24.png`, cada uno con dos referencias.
- `inventario_medios_fuentes.tsv`: 645 registros globales; 31 medios DOCX asociados a Parte V.
- Hoja de contacto revisada para los 31 archivos. Inspección individual adicional: `image15.png` y `image16.png` muestran referencias de fusibles/relés del manual indicado como Ford Territory 2025; `image19.png` muestra un área de arnés sin identificación visible de terminal; `image20.jpg` y `image21.jpg` son fotos de conectores/arneses en contextos rotulados Toyota Tacoma y Buick Envision; `image31.png` muestra una leyenda de fusilera rotulada Honda Twin Africa 2022 y un fusible Fuel Pump 10A.
- Las referencias de modelo no bastan para certificar compatibilidad: faltan confirmaciones independientes de mercado, versión, motorización, diagrama OEM aplicable y procedencia/licencia de las imágenes.
- QR `image10.png`, `image11.png`, `image12.png` y `image29.png` se clasifican como recursos audiovisuales, no como diagramas técnicos autónomos.
- Varios medios contienen advertencias de generación IA en los metadatos/alt de origen. No se utilizarán como fuente técnica ni se insertarán como autoridad de cableado.
- **Decisión:** no integrar ni sustituir imágenes en producción durante esta auditoría preliminar. Continuar con matriz individual y validación OEM/documental.


## Reconciliación de auditoría visual — Parte V (2026-12-05)
- Se consultó la matriz existente `Matriz_imagenes_Parte_V.md`, actualizada el 2026-12-04. La auditoría individual de los 31 medios y sus 34 ubicaciones ya constaba como completada; esta sesión confirmó su estado y restricciones, sin crear una segunda matriz.
- Decisiones vigentes: image13 excluida como lámina compuesta; iconos lock/unlock individuales ya utilizados; image14 integrada como `m7_testigo_motor.webp`; image24 duplicado exacto de `warning_icon.png`; QR image10/11/12/29 integrados como embeds. La prueba runtime previa confirmó HTTP 200, frame cargado y playerReady, no reproducción completa.
- Los diagramas/fotos de Ford Territory 2025/híbrido, Toyota Tacoma, Buick Envision, BAIC X55, Yamaha WR155, Italika DM150 y Honda Africa Twin 2022 se mantienen condicionados a variante exacta, fuente OEM, procedencia y derechos. Los medios con aviso IA no se utilizan como autoridad técnica.
- **Resultado:** auditoría visual de Parte V COMPLETADA en el alcance documental. No se modifica HTML/CSS/JS/assets. La retención de figuras específicas no bloquea el cotejo textual.

## Inicio de cotejo de paridad textual — lote 8 (2026-12-05)
- La matriz `word_html_parity.tsv` del artefacto `fuentes-texto-trazabilidad` (run `47132772301`) es una fotografía anterior a los últimos cambios de M1/M4/M7/M8/M12. Sus estados automáticos son señales de revisión, no prueba de omisión.
- Se inicia cotejo actualizado de Parte V contra M2/M4/M7, bloque por bloque; después se extiende a las siete partes DOCX y los PDF correspondientes.
- No se migran automáticamente instrucciones de corte exploratorio, pruebas que puedan apagar el motor, conexiones directas a BCM/ECU, pines o colores sin fuente OEM específica. Las diferencias de procedimiento o términos se documentan para resolverlas según las normas del manual.


## Lote 8 — auditoría de paridad textual Parte V/VI (2026-12-05)
- Apertura: M7 7.2.2 ya cubre variación por estado, verificación doble, no unir señales directamente y relé conmutador. Parte VI añade señales negativas/positivas/resistivas, seguros eléctricos OEM o alarma postventa y uso condicionado de salida UNLOCK dedicada. Omisión parcial, no total.
- Localización: Parte VI menciona arnés de puerta, fusilera interior y zona multimedia como ubicaciones posibles; se presentarán solo como referencias orientativas, nunca puntos universales.
- BCM: M2 2.4 contiene «Fuente ideal de señales de seguros», generalización que puede inducir a una conexión incorrecta. Se corrige con consulta OEM y exclusión de alimentación general y CAN/LIN.
- Bomba/ignición: M7 7.5 ya contiene nombres Fuel Pump/FUEL PMP, Fuel Pump Relay, IGN/IG1/IG2/Main Relay, temporización y restricciones. Se añadirá criterio conceptual de evaluar el mando de un relé documentado antes que una línea de potencia, sin asumir pines/polaridad; además, advertencia de fusibles compartidos.
- Push Start/BCM: se explicitarán variantes de uno o varios conductores y polaridad positiva/negativa, sin describir pruebas de aplicación de señal.
- Bloqueo de arranque/motocicletas: M7 ya distingue bloqueo de arranque de apagado en marcha, vehículos pesados y CDI/EFI/SHOCK/Kill Switch. No se añaden procedimientos de corte ni asignaciones de cable.
- Se excluyen pruebas con señales en cables desconocidos, apagar motor para identificar, probar CDI con motor en marcha, desconectar sensores o puentear sin OEM.
- Resultado: dos correcciones/aclaraciones puntuales; no reescribir secciones ya cubiertas.


## Implementación — lote 8 M2/M7 (2026-12-05)
- Backups previos creados en `respaldo_MAN-ELECTRICAL-CONTENT-102/modulo2_lote8.html.bak` y `modulo7_lote8.html.bak`; coinciden con los SHA de inicio M2 `4f835def9349abb5af26a8db0d4ab90b5cd5ceb3` y M7 `4f108d2c9cff31db47c40350a25ce4f1532ab2e6`.
- M2 2.4 reemplaza «Fuente ideal de señales de seguros» por descripción condicional del BCM; advierte contra líneas CAN/LIN y alimentación general.
- M7 7.2.2 añade tipos de señal, ubicaciones orientativas y salida UNLOCK dedicada para alarma postventa.
- M7 7.5 añade criterio de control de bobina de relé solo cuando OEM lo autorice, advierte de fusibles/relés compartidos, separa señal BCM de alimentación general y precisa variantes Push Start.
- No se migran pruebas exploratorias, colores/pines ni procedimientos de corte no verificados.
- **Estado:** cambios preparados; Code Review y QA pendientes.


## QA y Code Review — lote 8 M2/M7 (2026-12-05)
- Commit `130e6fd37fa5860778535e197dd990ac0ad96f0e`; backups previos M2 `4f835def9349abb5af26a8db0d4ab90b5cd5ceb3` y M7 `4f108d2c9cff31db47c40350a25ce4f1532ab2e6`.
- Code Review favorable; diff limitado a las aclaraciones planificadas.
- Nu HTML Checker run `47456146451`: 0 errores, 0 warnings, 154 informativos. CSS tinycss2: 0 errores.
- Chromium run `47456146472`: responsive 136/136 PASS, 0 incidencias; navegación/teclado PASS.
- Axe: 26 escaneos, 0 violaciones, 0 críticos/serios. Incomplete M2: captions de dos figuras con fondo parcialmente cubierto; M7: iframes externos no evaluados por axe; también incomplete en M8/M10/M12. Sin errores de página.
- Pages build/deploy run `47456145395`: SUCCESS. Lote 8 COMPLETADO; no se declara conformidad WCAG global.

## Inicio lote 9 — Parte VI (2026-12-05)
- M9 cubre restricciones de vehículos 6.5.6; M4 terminales/empalmes 6.6; M7 positivo constante 6.7; M2 antena/micrófono 6.10; M7 apertura 6.9.
- Omisión confirmada en 6.8: la entrada IGN del GPS debe ser independiente del circuito usado para el bloqueo y no interrumpirse al activar la función.
- No se copiará la cifra fija de fusible 10 A sin verificar equipo, conductor y protección. Próximo: backup M7 y aclaración 7.2.1/7.2.3.

 
## Lote 9 — auditoría Parte VI 6.7–6.8, M7 (2026-12-05)
- **Archivo:** `modulos/modulo7.html`.
- **7.2.1, líneas 199–202:** describe alimentación positiva constante y exclusión de líneas temporizadas, pero no especifica que la protección se seleccione según la especificación del GPS y la capacidad del conductor. La fuente incluye una cifra fija de 10 A o superior; no se traslada como regla universal porque no se valida para todos los equipos ni calibres.
- **7.2.3, líneas 323–361:** define BAT+, ACC, IGN y START y exige confirmación documental/no invasiva. Falta explicitar que la entrada IGN del GPS debe ser independiente del tramo de circuito que el bloqueo interrumpe, para que la activación del bloqueo no suprima esa referencia.
- **Dependencias:** alimentación del dispositivo, entrada de detección IGN, salida de bloqueo y arquitectura del vehículo; deben contrastarse con manual del GPS y diagrama OEM de marca/modelo/año/configuración.
- **Impacto:** sin la aclaración, puede confundirse la señal IGN de detección del GPS con el circuito que se interrumpe al inmovilizar; una selección inadecuada de fusible puede no proteger correctamente el equipo o conductor.
- **Decisión:** dos inserciones aclaratorias en M7 7.2.1 y 7.2.3. No se modifican procedimientos, pines, colores, polaridades ni valores universales; no se recomienda desconectar batería.
- **Backup exacto previo a edición:** blob `d1b7ef798978879a17c8c863e2d85d8d0c896bfc`, coincidente con SHA del M7 en HEAD `386088ef9329784d29f9c4c5e2d835aef22c6bcd`.
- **Estado:** auditoría completada; implementación y verificación pendientes.

 
### Addendum de auditoría lote 9 — ubicaciones de señal IGN (2026-12-05)
- **Fuente:** Parte VI, sección 6.8, apartado «Ubicación de la señal».
- **Hallazgo adicional:** la fuente cita como ubicaciones habituales detrás del odómetro/tablero, área del posapié del conductor, detrás de la fusilera interna y arneses de infoentretenimiento. En M7 7.2.3/7.3 no se encontraron estas referencias (búsqueda literal y revisión del bloque).
- **Riesgo:** omitirlas reduce la paridad documental; presentarlas como puntos universales podría inducir a una búsqueda incorrecta.
- **Decisión:** añadirlas únicamente como ejemplos orientativos, sujetos a marca/modelo/año/configuración y confirmación mediante diagrama OEM. No añadir instrucciones de desmontaje, pruebas en motor en marcha, calibres concretos ni procedimientos de conexión.
- **Backup exacto M7 antes de esta ampliación:** blob `48386a484baf2c82f9b4015d03371945ea77b7a7`, correspondiente al HEAD de rama tras commit `517dc0e93970afcbbbdcfa08ba057e3cc660ebad`.
- **Estado:** hallazgo registrado; inserción preparada; QA del commit anterior en curso y nueva validación pendiente.

 
## Cierre de lote 9 — QA y Code Review M7 (2026-12-05)
- Commits: `517dc0e93970afcbbbdcfa08ba057e3cc660ebad` y `4c01551198939f8a82161fdee448ca3f83666c5a`.
- Comparación contra backups exactos: el primer cambio añade dos párrafos (protección de alimentación e independencia de IGN); el addendum añade un párrafo de ubicaciones orientativas. Cero eliminaciones y cero cambios fuera de M7 7.2.1/7.2.3.
- Code Review: favorable. La entrada IGN del GPS se distingue del circuito de bloqueo; no se incluyen pines, colores, valores universales ni procedimientos invasivos.
- Nu HTML Checker run `47457787409`: SUCCESS; 154 mensajes informativos, 0 errores y 0 warnings. CSS tinycss2: 0 errores.
- Chromium responsive run `47457787462`: SUCCESS; 136/136 ejecuciones, 0 incidencias.
- Navegación/teclado: 200/200 PASS.
- Axe-core: 26 escaneos, 0 violaciones, 0 críticas/serias. Informe REVIEW por 7 incomplete: M2 (dos viewports), M7 (dos viewports, iframe externo), M8 (móvil), M10 (móvil) y M12 (móvil). No se declara conformidad WCAG global.
- GitHub Pages run `47457786533`: build/deploy SUCCESS.
- Backups: M7 baseline de lote `d1b7ef798978879a17c8c863e2d85d8d0c896bfc`; baseline antes del addendum `48386a484baf2c82f9b4015d03371945ea77b7a7`.
- **Resultado:** lote 9 COMPLETADO para alcance documental y automatizado. Beta física/lector de pantalla sigue pendiente y está registrada aparte.


## Lote 10 — auditoría de Parte I, unidades descontinuadas (2026-12-05)
- Se confirma que M2 define «Unidades Descontinuadas» pero omite el protocolo fuente ante fallas de comunicación, reinicios constantes o daños físicos: reportar a Central de Monitoreo y a un superior y gestionar reemplazo por un modelo vigente.
- M1 ya cubre presaberes, competencias, glosario y consulta de ubicación. «Pooling» se considera ambigüedad terminológica y no se introduce como término operativo.
- M2 ya cubre modelos actuales, funcionalidades, variantes, conexión rápida y pines con advertencias de revisión/etiqueta. No se reabren esos bloques.
- Backup M2: blob 114b1b08eaabbf52754737103224598bab58ec37; auditoría detallada Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE10-PARTEI.md; plan Plan_MAN-ELECTRICAL-CONTENT-102-LOTE10.md.
- Estado: auditoría completada; implementación y QA pendientes.

 
### Implementación lote 10 M2
- Se añade un único párrafo al bloque «Unidades Descontinuadas», sin cambios en otros contenidos. Comparación, Code Review y QA pendientes.

 
## Cierre de lote 10 — Parte I / M2 (2026-12-05)
- Estado: **COMPLETADO** para implementación, comparación, Code Review y QA automatizado.
- HEAD funcional validado: beef7a4d78320f7575867fd905f1efbc710df0fb.
- Diff funcional: una única inserción en M2 bajo «Unidades Descontinuadas», sin eliminaciones; backup previo exacto `114b1b08eaabbf52754737103224598bab58ec37`.
- Code Review: favorable. Texto limitado a los síntomas de fuente (fallas de comunicación, reinicios constantes, daños físicos), reporte a Central de Monitoreo y superior y reemplazo por modelo vigente. Sin condiciones inventadas.
- HTML5 run `47459474065`: SUCCESS; 154 mensajes informativos, 0 errores y 0 warnings.
- CSS tinycss2: 0 errores.
- Responsive Chromium run `47459474102`: SUCCESS, 136 ejecuciones, 0 incidencias.
- Navegación/teclado: SUCCESS, 200/200.
- axe-core: SUCCESS, 26 escaneos, 0 violaciones, 0 críticas/serias; quedan 7 comprobaciones incomplete en M2/M7/M8/M10/M12, incluyendo el iframe externo de M7. REVIEW/incomplete no se presenta como certificación WCAG.
- GitHub Pages run `47459472964`: build, report y deploy SUCCESS; URL publicada: https://infogpstech.github.io/Manual/.
- `main` permanece intacta en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- Beta físico y lector de pantalla siguen pendientes según `Pruebas_Beta_Manual.md`; son validaciones manuales externas y no se consideran ejecutadas.
- Siguiente: continuar el cotejo de contenido fuente aún no verificado en Partes I–IV, evitando duplicar los lotes/auditorías cerrados y respetando las exclusiones técnicas de OEM.


## Lote 11 — Parte II §7–8, M3 funciones eléctricas (2026-12-05)
- Brecha confirmada: M3 muestra las funciones en imágenes, pero omite la instrucción fuente de comunicar las anomalías encontradas al cliente, superior o encargado y registrarlas en la OT.
- Se conservarán las imágenes y solo se añadirá un párrafo en el bloque VI de M3. Backup M3: 31a34c1272da78ceb85c32c813a76628cc1856f4.
- Auditoría detallada: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE11-PARTEII.md; plan: Plan_MAN-ELECTRICAL-CONTENT-102-LOTE11.md.
- Estado: auditoría completada; implementación pendiente.

 
### Implementación lote 11 M3
Se añadió un párrafo en «VI. Aspectos y funcionalidades» para comunicar anomalías y registrarlas en la OT. Comparación y QA pendientes.


## Lote 12 — Parte III §2.2–2.3, distribución del arnés M4 (2026-12-05)
- Brecha: M4 cubre el tendido, la fijación y la ubicación del GPS, pero no la planificación para evitar concentrar unidad, alimentación, conexiones, relé y botón de pánico en un solo punto.
- Se propone una nota breve de distribución, sin instrucciones de ocultamiento encubierto ni ubicaciones concretas. Backup M4: 384074acaf23c57fd5f9e322203ec141c1005c9f.
- Auditoría: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE12-PARTEIII.md; plan: Plan_MAN-ELECTRICAL-CONTENT-102-LOTE12.md.
- Estado: auditoría completada; implementación pendiente.

 
## Cierre de lote 11 — Parte II / M3 funciones eléctricas (2026-12-05)
- Estado: **COMPLETADO** para implementación, comparación, Code Review y QA automatizado.
- Commit funcional probado: fc28b9825fc237d86633e3ac636871aadf215ead.
- Diff M3 contra backup exacto 31a34c1272da78ceb85c32c813a76628cc1856f4: una única inserción en «VI. Aspectos y funcionalidades», cero eliminaciones. Las dos imágenes y el resto del módulo permanecen intactos.
- Code Review: favorable; el párrafo se limita a revisar funciones disponibles, comunicar anomalías al cliente/superior/encargado y registrarlas en la OT. No añade diagnóstico ni reparación.
- HTML5 run 47465902325 SUCCESS: 154 mensajes informativos, 0 errores y 0 warnings; CSS tinycss2 0 errores.
- Responsive run 47465902294 SUCCESS: 136 ejecuciones, 0 incidencias.
- Navegación/teclado: SUCCESS, 200/200.
- axe-core: SUCCESS, 26 escaneos, 0 violaciones y 0 críticas/serias. El informe conserva estado REVIEW por comprobaciones incomplete; no se declara certificación WCAG.
- GitHub Pages run 47465902155: build/report/deploy SUCCESS.
- El commit 8d19ac4 posterior a fc28b98 solo agrega documentación de auditoría/plan del lote 12; no modifica producción, por lo que no altera el alcance del QA del lote 11.
- main permanece protegida e intacta.
- Siguiente: continuar lote 12, Parte III §2.2–2.3, distribución del arnés en M4; auditoría y backup ya registrados en 8d19ac4.

 
### Implementación lote 12 M4
Se añadió una nota de distribución de componentes en el bloque de tendido del cableado. Sin ubicaciones concretas ni procedimientos de ocultamiento. Comparación y QA pendientes.


## Lote 13 — Parte IV §5.5, ubicaciones del botón de pánico (2026-12-05)
- Revisión inicial parcial: M2 §2.3.1 parecía mostrar solo la ubicación debajo del volante.
- Verificación ampliada de líneas 292–344: las cuatro ubicaciones de Parte IV §5.5 ya están presentes en M2, en dos listas `<ol>` separadas por imágenes.
- Resultado: contenido ya cubierto; no existe omisión real. No modificar M2 ni duplicar ubicaciones.
- Auditoría específica: `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE13-PARTEIV.md`.
- Estado: AUDITORÍA COMPLETADA — sin cambios productivos. Continuar cotejo de otras secciones pendientes.

## Lote 14 — Parte III §2.5, selección de cables y terminales (2026-12-05)
- Hallazgo: M4 4.1 no expresa de forma explícita el criterio general de seleccionar calibre según corriente requerida ni la exigencia de aislamiento adecuado.
- Destino: M4 4.1. M5 ya cubre la selección de cavidad de herramienta y M4 4.3 la compatibilidad de terminal con calibre.
- Decisión: añadir un párrafo general sobre calibre/corriente, aislamiento y no sustituir por conductor de menor capacidad.
- Se excluyen los valores fuente calibre 16 café y calibre 22 como estándar universal por falta de datos técnicos que permitan validarlos para todas las configuraciones.
- Auditoría: `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE14-PARTEIII.md`; plan: `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE14.md`.
- Estado: auditoría completada; implementación pendiente.


## Lote 15 — Parte IV §5.3 y §6.2–6.5, revisión de conexiones específicas y procedimientos de corte (2026-12-05)
- Se cotejaron las instrucciones de conexión de cables blanco/café a terminales 85/30 del relé y los procedimientos de identificación/corte de ignición con M4/M7.
- La asignación de cables y terminales de §5.3 no identifica modelo exacto de GPS/arnés, variante de relé ni diagrama de vehículo; no se migra como regla general porque puede entrar en conflicto con otras configuraciones documentadas.
- Las instrucciones de prueba mediante corte, separación de extremos y conexión posterior de §6.2–6.4 no se trasladan: M7 ya exige confirmación documental y métodos no invasivos autorizados, y prohíbe cortes de prueba.
- §6.5 Smart Key se considera cubierto conceptualmente por M7 con variación por arquitectura y validación OEM.
- Resultado: sin cambios productivos; los detalles de conexión/corte quedan sujetos a validación técnica específica y no bloquean contenido independiente.
- Auditoría: `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE15-PARTEIV.md`; plan: `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE15.md`.


### Cierre lote 14 — Parte III §2.5 / M4 (2026-12-05)
- Estado: COMPLETADO para implementación, comparación, Code Review y QA automatizado.
- Cambio: subtítulo y párrafo de selección de calibre según corriente/especificaciones y aislamiento adecuado; no sustituir por conductor de menor capacidad.
- Backup M4 `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`; diff 2 inserciones, 0 eliminaciones.
- HTML5 154 informativos/0 errores/0 warnings; JS 3/3; CSS 0 errores; responsive 136/136; navegación/teclado 200/200; axe 0 violaciones/0 críticas-serias (REVIEW por incomplete). Pages no ejecutado.


## Hito de cotejo — bloques revisados de Partes I–IV (2026-12-05)
- **Parte I:** fundamentos y capacidades revisados en M1/M2/M4/M5/M8; protocolo de unidades descontinuadas completado en lote 10. No reabrir los bloques ya aceptados.
- **Parte II:** herramientas cotejadas con M5; preparación y recepción del vehículo cotejadas con M3; comunicación/registro de anomalías de funciones eléctricas completado en lote 11.
- **Parte III:** inspección y comunicación con cliente cubiertas en M3; preinstalación, arnés, empalmes, terminales y limpieza cubiertos en M4; desmontaje y herramientas en M5. Lote 12 y lote 14 completados.
- **Parte IV:** configuración general de relé, empalmes, encintado y terminales cubiertos en M4/M7; botón de pánico ya incluye las cuatro ubicaciones (lote 13, sin cambio); asignaciones de relé y cortes específicos de fuente se excluyen hasta validación OEM (lote 15).
- **Exclusiones técnicas:** no universalizar calibre 16/22 ni color café; no publicar conexiones blanco/café a pines 85/30 sin identificar equipo/arnés/relé/diagrama; no migrar cortes de prueba de ignición.
- **Resultado del hito:** los bloques revisados de Partes I–IV están cubiertos, corregidos o documentados como exclusión. La tarea global continúa con el cotejo de fuentes de Partes V–VII y recursos asociados.


## Inicio de fase 5 — MAN-UX-ACCORDION-AUTONEXT-001 (2026-12-05)
La revisión del plan de ejecución confirma que la siguiente fase es abrir automáticamente el siguiente acordeón al llegar al final del panel actual, preservando navegación manual y lateral.

### Estado actual
- `assets/js/main.js` SHA `86320c08cb439c053dff8c8008c7a2b435e1d559`: solo alterna `.active`, `aria-expanded` y `display`; no implementa avance automático.
- `assets/js/navigation.js` SHA `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`: controla TOC, enlaces profundos, hash/history, foco y drawer; no modificar su comportamiento existente.
- `assets/css/style.css` SHA `92ea3ae1f91dc11f5332fb890a6c32c83a61618d`: paneles con `overflow: visible`; el desplazamiento ocurre en la página.
- M1–M12: 64 botones acordeón, 64 paneles adyacentes, sin acordeones anidados.

### Criterios de aceptación
1. Abrir un panel no abre inmediatamente el siguiente.
2. El siguiente panel se abre al aproximarse el usuario al final del panel activo mediante scroll descendente (rueda, touch o teclado).
3. Scroll ascendente, scroll programático de hash y navegación del índice no provocan avance prematuro.
4. El panel anterior permanece abierto; el foco no salta y no se altera hash ni historial.
5. El usuario puede abrir/cerrar cualquier acordeón manualmente; cerrar el panel activo desarma el avance.
6. Actualizar `aria-expanded` y `.active` de forma sincronizada.
7. Evitar apertura en cascada por un solo gesto, ciclos o autoavance de paneles fuera del ámbito actual.
8. Probar desktop, móvil, teclado, enlaces profundos y drawer.

Estado: auditoría completada; plan registrado; implementación y QA pendientes.


## Lote 16 — cotejo final de Partes V–VII (2026-12-05)
- Reconciliados lotes 4, 6, 8 y 9, auditoría de periféricos y auditoría de 23 imágenes para evitar duplicar trabajo. Los métodos de apagado específicos y sus pinouts permanecen excluidos sin validación OEM.
- Parte VI §6.5.6–6.10 se encuentra cubierta por M9, M4/M5, M7 y M4 §4.5. Parte VII §8.4 y diagnóstico de batería ya están cubiertos por M8; §§8.5–8.9 por M4; desinstalación/reactivación por M6; fallas por M8.
- Hallazgo puntual: Parte VII §8.2 describe luces de arranque sin identificar todas las variantes de modelo/firmware. M4 §4.4.2 no explicitaba esta comprobación. Se añade una instrucción general para verificar indicadores según documentación exacta, sin universalizar colores ni secuencias.
- Evidencia fotográfica de Tracklink/ControlCar queda pendiente de cotejo con formularios/proceso operativo vigente; no se convierte en lista común ni se publican ubicaciones/identificadores sensibles por inferencia.
- Nuevo informe: `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE16-PARTES-V-VII.md`; plan: `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE16.md`.


## Cierre de adenda fotográfica — validación puntual (2026-12-05)
- Run HTML5 `47522222484`, commit `53c1195183bddbd61fa5a035e60410cc669365e4`: Nu HTML Checker exit 0; 154 mensajes informativos, 0 errores y 0 warnings. CSS tinycss2: 0 errores.
- El job `html5-conformance` terminó SUCCESS. El alcance del validador incluyó index, M1–M12 y el mockup editorial.
- No se ejecutó una suite responsive/axe adicional para esta modificación exclusivamente textual. El workflow visual iniciado por el push no se usa como criterio de aceptación de esta adenda.
- Lote 16 queda COMPLETADO en su alcance documental y de validación HTML5; quedan aparte las pruebas físicas/Beta y las validaciones OEM de medios excluidos.
- Integridad del árbol: el commit intermedio `429b5b6` se creó con una base de árbol incorrecta y generó una instantánea incompleta. Se restauró inmediatamente con `53c1195`, usando el árbol completo de su padre. La comparación entre `7dc4b80` y `53c1195` confirma únicamente seis archivos modificados; todos los demás archivos del repositorio están presentes. La rama `main` no fue modificada.


## Cierre global — MAN-ELECTRICAL-CONTENT-102 (2026-12-05)

### Alcance completado
- **Partes I–IV:** cotejadas por lotes 1–15. Se integraron los contenidos generales faltantes en M1/M2/M3/M4/M5/M7/M8/M12; los bloques ya cubiertos no se duplicaron.
- **Partes V–VII:** cotejadas en lote 16 contra M2–M9 y auditorías de periféricos/medios. Se integró en M4 §4.4.2 la comprobación de indicadores según modelo/servicio y en §4.4.7 el registro fotográfico diferenciado Tracklink/ControlCar con protección de evidencias.
- **Medios:** Parte V (31 únicos/34 contextos) y Parte VII (23 imágenes) revisados individualmente; matriz de Partes II–VI conservada. No se publicaron recursos cuya procedencia/licencia, correspondencia OEM o legibilidad no está acreditada.
- **Criterio de migración:** se trasladó el contenido general seguro y aplicable; no se universalizaron pines, colores, ubicaciones, secuencias LED, métodos de corte ni diagramas específicos.

### Exclusiones y seguimientos independientes
- Los procedimientos específicos de bomba/ignición, Push Start, BCM, CDI/EFI, relés y asignaciones de pines quedan excluidos hasta disponer de modelo/año/variante, diagrama OEM y validación técnica.
- Los formularios y fotografías con IMEI/SIM, datos del cliente, ubicación precisa del GPS o botón de pánico deben permanecer en sistemas internos autorizados y restringidos. El repositorio es público.
- La validación OEM/licencias de medios retenidos y las pruebas físicas/Beta con lector de pantalla permanecen en tareas independientes; no impiden cerrar el cotejo del contenido general seguro.

### Validación final proporcional
- Último cambio textual M4 §4.4.7: HTML5 run `47522222484` SUCCESS, 154 informativos, 0 errores y 0 warnings; CSS tinycss2 0 errores.
- No se repitieron suites responsive/axe completas para la adenda textual; no hubo cambios visuales, CSS, JS ni assets.
- Los lotes anteriores mantienen sus evidencias de QA y Code Review en sus registros respectivos.

**Resultado:** migración y cotejo documental general de MAN-ELECTRICAL-CONTENT-102 COMPLETADOS en el alcance aplicable y seguro. No se declara validación OEM ni Beta física donde no existe evidencia.


### QA final del cambio M4 §4.4.7 — run 47522222483
- Responsive Chromium: SUCCESS, `QA PASS: 136 ejecuciones; 0 incidencias`.
- Navegación/teclado: SUCCESS, `230/230`.
- axe-core: SUCCESS, 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios. El informe mantiene estado REVIEW por comprobaciones incomplete; no se declara certificación WCAG global.
- HTML5 run 47522222484: SUCCESS, 154 informativos, 0 errores, 0 warnings; CSS tinycss2 0 errores.
- Pages build/deploy run 47522221647: SUCCESS.
- Artefacto visual de 244,980,691 bytes no descargado; se conservaron logs compactos y resultados resumidos.


## Reconciliación de medios M7 — MAN-MEDIA-FUEL-IGNITION-001 (2026-12-05)

### Alcance revisado
- `modulos/modulo7.html`: tres referencias de figuras, cada una con `alt`, `figcaption`, `loading="lazy"` y `decoding="async"`.
- `assets/images/ford-territory-2025-rele-encendido-ry02.webp` — blob `7d953d10a47beb036076d958bc78071c2dfa6235`.
- `assets/images/ford-territory-2025-fusible-encendido-f29.webp` — blob `b19f4e8c2f52bbd8e1998db7f9e5217533ce10aa`.
- `assets/images/honda-africa-twin-2022-fusible-bomba-combustible.webp` — blob `2a397a72b0f658e566da466472deef0935ab449`.
- `assets/css/style.css`: `.m7-source-figure` mantiene ancho máximo, imagen fluida, altura automática, `object-fit:contain`, máximo 75vh y pies legibles.

### Resultado
La integración binaria y su vinculación contextual ya están completadas. Se corrige el estado histórico de “integración pendiente”. No se realizaron cambios en producción durante esta auditoría. image17 permanece retenida por falta de confirmación de correspondencia; image5/image6 siguen excluidas por marcas de agua.

### Límite de verificación
Se realizó inspección estática de HTML, CSS, referencias y blobs. No se ejecutó navegador visual ni prueba en dispositivo físico; por tanto, la aceptación responsive Beta continúa pendiente y no se declara aprobada.

