

## MAN-UX-CONT-089 — cobertura editorial M6/M8/M9/M10
- **Estado general:** auditoría comparativa completada; implementación por módulos en curso, con validaciones técnicas pendientes.
- **Subfase M8:** desarrollar únicamente clasificación de síntomas y diagnóstico inicial no invasivo. No publicar pasos de fusibles, relés, corte, restauración de circuitos, medición de corriente en serie ni alimentación temporal por ignición sin revisión técnica aprobada.
- **Fuente:** Parte VII, «2. Fallas comunes de la instalación» y diagnóstico de problemas reportados por clientes.
- **Plan base:** documentos/gestion/Plan_implementacion_UX033.md.

## MAN-UX-EDT-143 — ampliar triage no invasivo de M8
- **Fase:** UX038 — diagnóstico por síntoma y límites de intervención.
- **Estado:** implementación completada y revisión estática PASS; GitHub Pages SUCCESS; navegador real pendiente.
- **Alcance:** ampliar M8 con el flujo general de diagnóstico y una tabla de síntomas/primera acción segura, basada en la Parte VII. Mantener las intervenciones eléctricas detalladas fuera de alcance.
- **Hallazgos:** M8 contiene solo dos filas («Sin GPS» y «No reporta»). La fuente incluye flujo de identificación, inspección, pruebas manuales, consulta con monitoreo y determinación de causa, además de síntomas de arranque, periféricos, ignición, botón de pánico, relay y batería.
- **Riesgos:** la fuente incluye procedimientos eléctricos que requieren revisión técnica: circuitos de corte/relé/fusibles, restauración de circuitos, corriente parasitaria con multímetro en serie, prueba temporal de alimentación por ignición y pruebas de batería. También presenta numeración duplicada «2.4» y un criterio de ±0,60 mA que no debe convertirse en límite universal.
- **Respaldo:** modulo8.html blob SHA edd42d335e336298392c93bc72ee5c87fc104ff9 (commit base 9ecffbf5aeca8517110bd67b542a407ed9f1cc97).
- **Restricciones:** no añadir valores, pinouts, instrucciones de relé/fusible, métodos de medición ni procedimientos de batería; no atribuir automáticamente una falla al GPS; derivar a monitoreo o técnico responsable cuando corresponda.
- **Plan:** documentos/gestion/Plan_implementacion_UX038.md.


## Resultado MAN-UX-EDT-143 — triage no invasivo M8
- **GitHub Pages:** build/deploy SUCCESS, run 46742053769 para el commit 16fc2c17847c038eb76d9da43443361f0fa00438. La prueba real responsive/teclado en navegador sigue pendiente.
- **Estado:** implementación completada y revisión estática PASS; GitHub Pages en ejecución; prueba real de navegador responsive/teclado pendiente.
- **M8:** se añadió el flujo inicial de seis pasos y se amplió la tabla de fallas de dos a ocho síntomas, con primera verificación segura y derivación a monitoreo/procedimiento autorizado.
- **Límites:** no se incluyeron pasos de fusibles, relés, corte, restauración de circuitos, medición de corriente, alimentación temporal por ignición ni procedimientos de batería.
- **Revisión estática:** 5 IDs, 0 duplicados, 0 desbalances de etiquetas; tabla con 9 filas HTML (1 encabezado + 8 síntomas). No se modificaron CSS, JS, imágenes, IDs ni navegación.
- **Commit:** 16fc2c17847c038eb76d9da43443361f0fa00438.

- **GitHub Pages:** build/deploy SUCCESS, run 46742053769 para el commit 16fc2c17847c038eb76d9da43443361f0fa00438. La prueba real responsive/teclado en navegador sigue pendiente.


## MAN-UX-EDT-144 — añadir evaluación de factibilidad para vehículos especiales en M9
- **Fase:** UX039 — criterios de factibilidad y límites de intervención.
- **Estado:** auditoría y respaldo completados; implementación pendiente.
- **Alcance:** añadir a M9 una evaluación general previa para motocicletas, vehículos pesados/refrigerados, híbridos/eléctricos, Push Start/Smart Key y vehículos de alta gama, basada en Parte V §6.5.1–6.5.2, Parte VI §6.5.6 y Parte VII §11.
- **Hallazgos:** M9 solo contiene una advertencia de cables naranjas y un caso de parabrisas térmico. La fuente exige evaluación adicional y detener el procedimiento cuando no exista información técnica suficiente.
- **Restricciones:** no añadir métodos de bloqueo, conexiones Push Start, cortes de bomba, pinouts, voltajes específicos ni modelos restringidos sin validación OEM; separar aptitud para ubicación GPS de aptitud para bloqueo; no intervenir HV/propulsión.
- **Respaldo:** modulo9.html blob SHA 67a5f7872ec32f4f658a6fb7ea8ab835b10a932a (commit base 05b46cca11f3b0aeaf87363504b079e0aae31eff).
- **Plan:** documentos/gestion/Plan_implementacion_UX039.md.


## MAN-UX-EDT-145 — normalizar afirmaciones de fabricantes sin respaldo OEM
- **Fase:** UX040 — validación documental de particularidades por fabricante.
- **Estado:** corrección editorial implementada y revisión estática PASS; GitHub Pages SUCCESS (run 46743132684); navegador real pendiente.
- **Alcance:** revisar M10 secciones VAG, Toyota/Lexus y BMW/Mini; retirar afirmaciones específicas no respaldadas por las fuentes del proyecto y sustituirlas por criterios generales de consulta OEM por modelo/año/versión.
- **Hallazgos:** VAG: no se localizó fuente OEM para gestión de energía/sensor de corriente/sleep; Parte V solo menciona bomba temporizada en algunos vehículos europeos, no esa afirmación. Toyota/Lexus: no se localizó fuente para DC/DC ni instrucción de arranque auxiliar. BMW/Mini: no se localizó fuente para el intervalo 15–20 minutos de accesorios. Parte VI §6.5.6 solo respalda que ciertos vehículos de alta gama requieren método de bloqueo comprobado, no esos detalles.
- **Restricciones:** no añadir valores, tiempos, procedimientos de batería, arranque auxiliar ni comportamientos eléctricos específicos sin manual/boletín OEM por modelo/año/versión/mercado.
- **Respaldo:** modulo10.html blob SHA 1b85816a3525fa4df7f8284d0270ea34745cf688 (commit base 61ba35d91de85e16a7cd24e0879c18119f8aeafe).
- **Plan:** documentos/gestion/Plan_implementacion_UX040.md.


## Resultado MAN-UX-EDT-144 — factibilidad M9
- **Implementación:** M9 incorpora evaluación previa de factibilidad, cinco pasos de revisión y criterios para híbridos/eléctricos, Push Start/Smart Key, pesados/refrigerados, motocicletas y alta gama.
- **Seguridad:** se establece detener y escalar cuando no hay documentación o método validado; no se publican cortes, relés, pinouts, voltajes ni procedimientos HV.
- **Comparación inversa:** M9 coincide exactamente con el respaldo al retirar el bloque añadido. Respaldo blob 67a5f7872ec32f4f658a6fb7ea8ab835b10a932a.
- **Revisión estática:** 6 IDs, 0 duplicados, 0 desbalances de etiquetas. Pages SUCCESS, run 46742798746, commit 61ba35d91de85e16a7cd24e0879c18119f8aeafe. Navegador real pendiente.

## Resultado MAN-UX-EDT-145 — normalización de M10
- **Implementación:** se reemplazan tres afirmaciones no respaldadas por advertencias generales de consulta OEM y no generalización por marca.
- **Se retiraron:** afirmación de sensor de corriente/sleep VAG, DC/DC y arranque auxiliar Toyota/Lexus, y tiempo fijo 15–20 minutos BMW/Mini.
- **Comparación inversa:** al restaurar los tres párrafos anteriores, M10 coincide exactamente con el respaldo blob 1b85816a3525fa4df7f8284d0270ea34745cf688.
- **Revisión estática:** 7 IDs, 0 duplicados, 0 desbalances de etiquetas. GitHub Pages y navegador real pendientes.

- **GitHub Pages:** build/deploy SUCCESS, run 46743132684 para el commit 5828ffa0c760f8d182377117331f84cae02bf0d3. La prueba real responsive/teclado en navegador sigue pendiente.


## MAN-UX-EDT-146 — completar procedimiento seguro de desmontaje M6
- **Fase:** UX041 — precisión del desmontaje, conectores y almacenamiento.
- **Estado:** auditoría y respaldo completados; implementación pendiente.
- **Alcance:** corregir la indicación de fuerza en M6 §6.2 para que sea gradual y uniforme; ampliar el manejo de conectores y añadir almacenamiento/registro de daños, basándose en Parte II «Durante el desmontaje» y Parte III §1.4–1.6.
- **Hallazgos:** M6 ya incluye herramientas plásticas, tornillos ocultos, conectores periféricos, protección de bordes y limpieza; §6.2 actualmente recomienda fuerza «firme y constante», menos precisa que la fuente que indica presión suave y uniforme.
- **Restricciones:** no recomendar desconectar la batería; limitarse a apagar el vehículo antes de desconectar conectores periféricos, como indica la fuente. No añadir instrucciones eléctricas ni procedimientos de instalación.
- **Respaldo:** modulo6.html blob SHA ea5f17faaf0a8752d6092e9fdc2f385e300fa42e (commit base aa3c1c0a4d2d9bd5b599d1b285cb39f771ddb24b).
- **Plan:** documentos/gestion/Plan_implementacion_UX041.md.


## MAN-UX-CONT-089 — cobertura editorial M6/M8/M9/M10
- **Estado general:** auditoría comparativa completada; implementación por módulos en curso, con validaciones técnicas pendientes.
- **Subfase M8:** desarrollar únicamente clasificación de síntomas y diagnóstico inicial no invasivo. No publicar pasos de fusibles, relés, corte, restauración de circuitos, medición de corriente en serie ni alimentación temporal por ignición sin revisión técnica aprobada.
- **Fuente:** Parte VII, «2. Fallas comunes de la instalación» y diagnóstico de problemas reportados por clientes.
- **Plan base:** documentos/gestion/Plan_implementacion_UX033.md.

## MAN-UX-EDT-143 — ampliar triage no invasivo de M8
- **Fase:** UX038 — diagnóstico por síntoma y límites de intervención.
- **Estado:** implementación completada y revisión estática PASS; GitHub Pages SUCCESS; navegador real pendiente.
- **Alcance:** ampliar M8 con el flujo general de diagnóstico y una tabla de síntomas/primera acción segura, basada en la Parte VII. Mantener las intervenciones eléctricas detalladas fuera de alcance.
- **Hallazgos:** M8 contiene solo dos filas («Sin GPS» y «No reporta»). La fuente incluye flujo de identificación, inspección, pruebas manuales, consulta con monitoreo y determinación de causa, además de síntomas de arranque, periféricos, ignición, botón de pánico, relay y batería.
- **Riesgos:** la fuente incluye procedimientos eléctricos que requieren revisión técnica: circuitos de corte/relé/fusibles, restauración de circuitos, corriente parasitaria con multímetro en serie, prueba temporal de alimentación por ignición y pruebas de batería. También presenta numeración duplicada «2.4» y un criterio de ±0,60 mA que no debe convertirse en límite universal.
- **Respaldo:** modulo8.html blob SHA edd42d335e336298392c93bc72ee5c87fc104ff9 (commit base 9ecffbf5aeca8517110bd67b542a407ed9f1cc97).
- **Restricciones:** no añadir valores, pinouts, instrucciones de relé/fusible, métodos de medición ni procedimientos de batería; no atribuir automáticamente una falla al GPS; derivar a monitoreo o técnico responsable cuando corresponda.
- **Plan:** documentos/gestion/Plan_implementacion_UX038.md.


## Resultado MAN-UX-EDT-143 — triage no invasivo M8
- **GitHub Pages:** build/deploy SUCCESS, run 46742053769 para el commit 16fc2c17847c038eb76d9da43443361f0fa00438. La prueba real responsive/teclado en navegador sigue pendiente.
- **Estado:** implementación completada y revisión estática PASS; GitHub Pages en ejecución; prueba real de navegador responsive/teclado pendiente.
- **M8:** se añadió el flujo inicial de seis pasos y se amplió la tabla de fallas de dos a ocho síntomas, con primera verificación segura y derivación a monitoreo/procedimiento autorizado.
- **Límites:** no se incluyeron pasos de fusibles, relés, corte, restauración de circuitos, medición de corriente, alimentación temporal por ignición ni procedimientos de batería.
- **Revisión estática:** 5 IDs, 0 duplicados, 0 desbalances de etiquetas; tabla con 9 filas HTML (1 encabezado + 8 síntomas). No se modificaron CSS, JS, imágenes, IDs ni navegación.
- **Commit:** 16fc2c17847c038eb76d9da43443361f0fa00438.

- **GitHub Pages:** build/deploy SUCCESS, run 46742053769 para el commit 16fc2c17847c038eb76d9da43443361f0fa00438. La prueba real responsive/teclado en navegador sigue pendiente.


## MAN-UX-EDT-144 — añadir evaluación de factibilidad para vehículos especiales en M9
- **Fase:** UX039 — criterios de factibilidad y límites de intervención.
- **Estado:** implementación completada y revisión estática PASS; GitHub Pages en ejecución; navegador real pendiente.
- **Alcance:** añadir a M9 una evaluación general previa para motocicletas, vehículos pesados/refrigerados, híbridos/eléctricos, Push Start/Smart Key y vehículos de alta gama, basada en Parte V §6.5.1–6.5.2, Parte VI §6.5.6 y Parte VII §11.
- **Hallazgos:** M9 solo contiene una advertencia de cables naranjas y un caso de parabrisas térmico. La fuente exige evaluación adicional y detener el procedimiento cuando no exista información técnica suficiente.
- **Restricciones:** no añadir métodos de bloqueo, conexiones Push Start, cortes de bomba, pinouts, voltajes específicos ni modelos restringidos sin validación OEM; separar aptitud para ubicación GPS de aptitud para bloqueo; no intervenir HV/propulsión.
- **Respaldo:** modulo9.html blob SHA 67a5f7872ec32f4f658a6fb7ea8ab835b10a932a (commit base 05b46cca11f3b0aeaf87363504b079e0aae31eff).
- **Plan:** documentos/gestion/Plan_implementacion_UX039.md.


## MAN-UX-EDT-145 — normalizar afirmaciones de fabricantes sin respaldo OEM
- **Fase:** UX040 — validación documental de particularidades por fabricante.
- **Estado:** corrección editorial implementada y revisión estática PASS; GitHub Pages SUCCESS (run 46743132684); navegador real pendiente.
- **Alcance:** revisar M10 secciones VAG, Toyota/Lexus y BMW/Mini; retirar afirmaciones específicas no respaldadas por las fuentes del proyecto y sustituirlas por criterios generales de consulta OEM por modelo/año/versión.
- **Hallazgos:** VAG: no se localizó fuente OEM para gestión de energía/sensor de corriente/sleep; Parte V solo menciona bomba temporizada en algunos vehículos europeos, no esa afirmación. Toyota/Lexus: no se localizó fuente para DC/DC ni instrucción de arranque auxiliar. BMW/Mini: no se localizó fuente para el intervalo 15–20 minutos de accesorios. Parte VI §6.5.6 solo respalda que ciertos vehículos de alta gama requieren método de bloqueo comprobado, no esos detalles.
- **Restricciones:** no añadir valores, tiempos, procedimientos de batería, arranque auxiliar ni comportamientos eléctricos específicos sin manual/boletín OEM por modelo/año/versión/mercado.
- **Respaldo:** modulo10.html blob SHA 1b85816a3525fa4df7f8284d0270ea34745cf688 (commit base 61ba35d91de85e16a7cd24e0879c18119f8aeafe).
- **Plan:** documentos/gestion/Plan_implementacion_UX040.md.


## Resultado MAN-UX-EDT-144 — factibilidad M9
- **Implementación:** M9 incorpora evaluación previa de factibilidad, cinco pasos de revisión y criterios para híbridos/eléctricos, Push Start/Smart Key, pesados/refrigerados, motocicletas y alta gama.
- **Seguridad:** se establece detener y escalar cuando no hay documentación o método validado; no se publican cortes, relés, pinouts, voltajes ni procedimientos HV.
- **Comparación inversa:** M9 coincide exactamente con el respaldo al retirar el bloque añadido. Respaldo blob 67a5f7872ec32f4f658a6fb7ea8ab835b10a932a.
- **Revisión estática:** 6 IDs, 0 duplicados, 0 desbalances de etiquetas. Pages SUCCESS, run 46742798746, commit 61ba35d91de85e16a7cd24e0879c18119f8aeafe. Navegador real pendiente.

## Resultado MAN-UX-EDT-145 — normalización de M10
- **Implementación:** se reemplazan tres afirmaciones no respaldadas por advertencias generales de consulta OEM y no generalización por marca.
- **Se retiraron:** afirmación de sensor de corriente/sleep VAG, DC/DC y arranque auxiliar Toyota/Lexus, y tiempo fijo 15–20 minutos BMW/Mini.
- **Comparación inversa:** al restaurar los tres párrafos anteriores, M10 coincide exactamente con el respaldo blob 1b85816a3525fa4df7f8284d0270ea34745cf688.
- **Revisión estática:** 7 IDs, 0 duplicados, 0 desbalances de etiquetas. GitHub Pages y navegador real pendientes.

- **GitHub Pages:** build/deploy SUCCESS, run 46743132684 para el commit 5828ffa0c760f8d182377117331f84cae02bf0d3. La prueba real responsive/teclado en navegador sigue pendiente.


## MAN-UX-EDT-146 — completar procedimiento seguro de desmontaje M6
- **Fase:** UX041 — precisión del desmontaje, conectores y almacenamiento.
- **Estado:** auditoría y respaldo completados; implementación pendiente.
- **Alcance:** corregir la indicación de fuerza en M6 §6.2 para que sea gradual y uniforme; ampliar el manejo de conectores y añadir almacenamiento/registro de daños, basándose en Parte II «Durante el desmontaje» y Parte III §1.4–1.6.
- **Hallazgos:** M6 ya incluye herramientas plásticas, tornillos ocultos, conectores periféricos, protección de bordes y limpieza; §6.2 actualmente recomienda fuerza «firme y constante», menos precisa que la fuente que indica presión suave y uniforme.
- **Restricciones:** no recomendar desconectar la batería; limitarse a apagar el vehículo antes de desconectar conectores periféricos, como indica la fuente. No añadir instrucciones eléctricas ni procedimientos de instalación.
- **Respaldo:** modulo6.html blob SHA ea5f17faaf0a8752d6092e9fdc2f385e300fa42e (commit base aa3c1c0a4d2d9bd5b599d1b285cb39f771ddb24b).
- **Plan:** documentos/gestion/Plan_implementacion_UX041.md.


## Resultado MAN-UX-EDT-146 — desmontaje M6
- **Implementación:** se corrigió la aplicación de fuerza en §6.2 para que sea suave, uniforme y gradual; se amplió el manejo de conectores (vehículo apagado, revisar seguro/orientación, no tirar de cables, referencia fotográfica) y se añadió el acordeón 6.5 para almacenamiento y reporte de daños.
- **Comparación inversa:** al retirar los bloques y restaurar las dos frases anteriores, M6 coincide exactamente con el respaldo blob ea5f17faaf0a8752d6092e9fdc2f385e300fa42e.
- **Revisión estática:** 9 IDs, 0 duplicados, 0 desbalances de etiquetas; sin cambios CSS, JS, imágenes, IDs existentes ni navegación.
- **Restricción:** no se añadió recomendación de desconectar batería ni procedimientos eléctricos.
- **Commit:** 61588526cfedc667cd3fcfbe404b8b47a175eb61.
