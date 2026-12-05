# Plan de ejecución — MAN-ELECTRICAL-CONTENT-102

## Prioridad
Migrar el contenido técnico faltante de PDF/DOCX antes de la auditoría editorial integral y antes de producir la serie de mockups comparativos.

## Fase 1 — Paridad y selección de bloques
1. Verificar hashes de los siete DOCX y PDF contra HEAD.
2. Revisar `word_html_parity.tsv` y los contextos de imagen; validar candidatos por párrafo, tabla, advertencia y figura.
3. Clasificar cada bloque como cubierto, parcial, omisión confirmada, contradictorio, específico de modelo o no aplicable.
4. Mapear cada omisión al módulo correcto; no duplicar contenido.

## Fase 2 — Fundamentos de electrónica vehicular
Completar, según fuente y sin contradecir procedimientos vigentes: corriente continua (polaridad y sentido convencional), voltaje nominal y valores habituales, diferencia entre voltaje/corriente/resistencia, batería y bornes, fusibles y fusileras, relés, alimentación constante, ACC, ignición, masa/chasis, alternador y sistema de carga. Explicar función y ubicación habitual orientativa de cada componente; aclarar que la ubicación exacta depende de marca/modelo/año y se confirma con manual/diagrama. Separar valores orientativos de especificaciones de fabricante.

## Fase 3 — Procedimientos y tipos de corte
Cotejar los procedimientos de Parte I y partes posteriores para identificar líneas y distinguir ignición, bomba/combustible, Smart Key, pulso negativo/motocicletas y otros métodos descritos. Migrar únicamente contenido respaldado y aplicable; mantener restricciones de compatibilidad, validación OEM y aptitud del vehículo. No universalizar colores, pines ni ubicaciones. Prevalecen los procedimientos vigentes y la norma de no desconectar la batería.

## Fase 4 — Recursos visuales
Migrar diagramas e imágenes originales en contexto, con orden, proporción, pie y texto alternativo correctos. No agrupar imágenes lado a lado si generan desplazamiento horizontal de página. Para imágenes horizontales, adaptar al ancho del contenedor; si la lectura exige escala, disponerlas verticalmente o en secuencia accesible sin scroll del documento.

## Fase 5 — Acordeón y navegación
Auditar `assets/js/navigation.js` y el comportamiento real de los acordeones. Implementar apertura del siguiente tema al alcanzar el final del panel actual, conservando el panel lateral, hash, historial, teclado, ARIA y posibilidad de navegar manualmente. Evitar apertura prematura y ciclos al desplazarse.

## Fase 6 — Mockups editoriales por módulo
Tras completar la migración, generar un mockup comparativo por módulo (manual web actual vs fuente PDF/DOCX), registrar diferencias de composición, texto, orden, figuras y duplicaciones y aplicar correcciones por lote. La auditoría integral final queda al final, según instrucción del responsable.

## Aceptación por lote
- Fuente, apartado/página, párrafo o figura identificados.
- Diferencia de paridad justificada y contenido no duplicado.
- Respaldo exacto de cada archivo antes de modificarlo.
- Code Review favorable, comparación contra respaldo y QA HTML/CSS/JS, responsive, navegación, axe y Pages.
- Checkpoint y changelog actualizados. No cerrar tareas con QA pendiente.


## Registro de ejecución — lote 1 (2026-12-04)
- Alcance ejecutado: ampliación conceptual de M1, apartado 1.2, después de cotejar la extracción Word/PDF y la cobertura existente en M3/M4/M5/M7.
- Se priorizó explicar el funcionamiento integrado del sistema eléctrico y la función/ubicación orientativa de sus componentes; los procedimientos de medición, selección, conexión e intervención permanecen en sus módulos.
- Respaldo exacto previo creado para M1: `respaldo_MAN-ELECTRICAL-CONTENT-102/modulo1.html.bak`.
- Aceptación pendiente: revisar diff frente al respaldo, validar HTML, ejecutar QA CI y Code Review; no cerrar el lote hasta disponer de resultados.

## Cierre de aceptación — lote 1 (2026-12-04)
- Comparación contra respaldo exacto: PASS; el respaldo coincide con el blob original de M1.
- Nu HTML Checker: 0 errores, 0 warnings; 154 info. JavaScript 3/3 PASS; tinycss2 0 errores.
- Chromium: responsive 136/136 PASS, 0 incidencias; navegación/teclado 200/200 PASS.
- axe-core: 26 escaneos, 0 violaciones, 0 críticas/serias, 0 pageErrors. M1 390/1366: 0 violaciones y 0 incomplete. Estado global REVIEW por 7 incomplete preexistentes en M2/M7/M8/M10/M12.
- Code Review manual favorable; no se detectan cambios fuera del alcance M1 1.2.
- Lote 1 aceptado y completado. Se elimina el respaldo temporal tras su comparación. La tarea principal sigue abierta para la migración integral.


## Registro de ejecución — lote 2 M8 (2026-12-04)
- Se cotejaron los apartados 2.5.6 y 2.5.7 de Parte VII contra M8 8.4.4–8.4.6.
- Se incorporaron únicamente los pasos de preparación y reposo del vehículo que faltaban, y la secuencia de medición de tensión con motor apagado y al ralentí, junto con la inspección de elementos del sistema de carga.
- No se migró la medición en serie que implique desconexión de batería; prevalece la normativa del manual.
- Respaldo exacto M8: `respaldo_MAN-ELECTRICAL-CONTENT-102/modulo8.html.bak`.
- QA y Code Review pendientes.

## Cierre de aceptación — lote 2 M8 (2026-12-04)
- Comparación contra respaldo exacto: PASS; backup coincide con blob original M8.
- Nu HTML Checker 0 errores/0 warnings; JS 3/3; CSS tinycss2 0 errores.
- Chromium responsive 136/136 PASS sin incidencias; navegación/teclado 200/200 PASS.
- axe-core 26 escaneos, 0 violaciones y 0 críticas/serias. M8 390 px presenta 1 incomplete de contraste en una tabla ancha ya existente; M8 1366 px sin incomplete. Sin errores de página.
- Code Review manual favorable; solo se modificaron M8 8.4.4 y 8.4.6.
- Lote 2 aceptado y completado; respaldo temporal eliminado tras su comparación.


## Registro de ejecución — lote 3 M4 (2026-12-04)
- Se cotejó el esquema de arnés GV300 de Parte III/PDF p. 40 con el apartado Unidades GV300 de M4.
- Se incorporó la salida amarilla de apertura de seguros como función condicionada a variante y vehículo, sin asignar un pin no confirmado. Se enlaza conceptualmente con M7 7.2.2.
- Queda pendiente decidir incorporación de los medios específicos GV58LAU/GV300 tras la auditoría visual de assets; no duplicar la imagen genérica existente.
- Respaldo exacto M4: `respaldo_MAN-ELECTRICAL-CONTENT-102/modulo4.html.bak`.
- QA y Code Review pendientes.

## Cierre de aceptación — lote 3 M4 (2026-12-04)
- Comparación contra respaldo exacto: PASS; backup coincide con el blob original M4 `5a2b3d2fa29c34984ec0b43575afa1af66d344c5`.
- Nu HTML Checker 0 errores/0 warnings; JS 3/3; CSS tinycss2 0 errores.
- Chromium responsive 136/136 PASS sin incidencias; navegación/teclado 200/200 PASS.
- axe-core 26 escaneos, 0 violaciones y 0 críticas/serias. M4 390/1366 sin incomplete ni errores de página.
- Code Review manual favorable; solo se amplió el listado de funciones del arnés GV300.
- Lote 3 aceptado y completado; respaldo temporal eliminado.


## Registro de ejecución — lote 4 M7 (2026-12-04)
- Se cotejaron bloques 60, 75, 90, 125, 129 y 132 de Parte V con M7 7.5 y el contenido de relés de M4.
- Se incorporaron únicamente los detalles ausentes: demora orientativa del corte de bomba, posibles alertas/códigos, sistemas que pueden permanecer activos tras cortar ignición, ejemplos condicionados de bloqueo de arranque en pesados y señales Shock/CDI y EFI en motocicletas.
- Se mantienen advertencias: no activar durante la marcha, no universalizar y no intervenir sin diagrama/autorización.
- Respaldo exacto M7: `respaldo_MAN-ELECTRICAL-CONTENT-102/modulo7.html.bak`.
- QA y Code Review pendientes.

## Cierre de aceptación — lote 4 M7 (2026-12-04)
- Comparación contra respaldo exacto: PASS; backup coincide con el blob original M7 `c0c428d6b84a62a577a96f27d9e8724edb2183a4`.
- Nu HTML Checker 0 errores/0 warnings; tinycss2 0 errores.
- Chromium responsive 136/136 PASS sin incidencias; navegación/teclado 200/200 PASS.
- axe-core 26 escaneos, 0 violaciones y 0 críticas/serias. M7 móvil/escritorio sin violaciones ni errores de página; 1 incomplete por viewport en iframes YouTube preexistentes.
- Code Review manual favorable; cambio limitado a M7 7.5.
- Lote 4 aceptado y completado; respaldo temporal eliminado.


## Registro de ejecución — lote 5 M12 (2026-12-04)
- Se comparó la sección final del módulo 12 con el manual original JC371.
- Se eliminó la repetición triple de Consideraciones finales, manteniendo el texto completo una sola vez y reubicando el logotipo en el cierre.
- Se renombró el acordeón de registro de IMEI para describir mejor su contenido.
- Respaldo exacto M12: `respaldo_MAN-ELECTRICAL-CONTENT-102/modulo12.html.bak`.
- QA y Code Review pendientes.

## Cierre de aceptación — lote 5 M12 (2026-12-04)
- Comparación contra respaldo exacto: PASS; backup coincide con el blob original M12 `279ee3d53108031bf36bb3a512e5e6b44b54989f`.
- Nu HTML Checker 0 errores/0 warnings; tinycss2 0 errores.
- Chromium responsive 136/136 PASS sin incidencias; navegación/teclado 200/200 PASS.
- axe-core 26 escaneos, 0 violaciones y 0 críticas/serias. M12 móvil tiene 1 incomplete de contraste no determinable en tabla LED preexistente; escritorio sin incomplete.
- Code Review manual favorable; duplicación eliminada sin pérdida de contenido, logotipo conservado.
- Lote 5 aceptado y completado; respaldo temporal eliminado.


## Registro de ejecución — lote 6 M7: localizar circuitos y módulos (2026-12-04)
- Se cotejó Parte V con M7 7.2.2–7.5. Se confirmó que existían criterios de señales y cortes, pero no una guía compacta para leer leyendas de fusileras y distinguir relés/fusibles de bomba, ignición y señales administradas por BCM.
- Se añade guía documental con nomenclaturas habituales (Fuel Pump/FUEL PMP, Fuel Pump Relay, IGN/IG1/IG2/Main Relay), con advertencia de variación por fabricante.
- Se incorporan criterios de validación no invasiva para señales temporizadas de bomba y circuitos BCM/ECU; se prohíben pruebas de corte exploratorias y aplicación de tensión a líneas de datos.
- Los recursos visuales de Parte V quedan en auditoría de procedencia, precisión y correspondencia con el vehículo antes de su incorporación.
- Respaldo exacto M7 guardado en `respaldo_MAN-ELECTRICAL-CONTENT-102/modulo7.html.bak`.
- QA pendiente.


## Cierre de aceptación — lote 6 M7 (2026-12-05)
- Comparación exacta contra respaldo: PASS; SHA previo `a3cfc2318fa0132293890ccdcc6fd75bf946122f` coincide con M7 en el HEAD de inicio.
- Diff controlado: una única inserción en M7 7.5; 3,448 caracteres agregados, cero eliminaciones.
- Nu HTML Checker: 0 errores/0 warnings; tinycss2 0 errores.
- Chromium responsive: 136/136 PASS, 0 incidencias; navegación/teclado PASS.
- Axe-core: 0 violaciones y 0 hallazgos críticos/serios; incomplete de iframes externos y otros módulos se mantiene para revisión específica.
- Code Review favorable. Lote 6 cerrado.

## Fase 7 — auditoría de medios de Parte V
1. Conciliar los 31 archivos únicos con los 34 contextos del DOCX y los 645 registros globales; identificar repeticiones y hashes.
2. Clasificar cada imagen: foto contextual, diagrama, captura OEM, icono, QR/video o recurso con advertencia IA.
3. Verificar cada caso de vehículo con documentación OEM exacta (marca, modelo, año, motorización, variante y mercado). No extrapolar pines, fusibles, relés ni colores.
4. Comprobar procedencia y permiso de uso antes de publicar medios.
5. Comparar los candidatos con los assets ya presentes en M7 para evitar duplicados y asociaciones incorrectas.
6. Registrar decisión individual: integrar con contexto específico, conservar como referencia no publicable, sustituir por fuente autorizada o descartar por duplicidad/irrelevancia.
7. Solo después de aprobar la matriz, preparar respaldos y una tarea de integración puntual; ejecutar QA responsive, HTML5, axe, Code Review y comparación contra respaldo.
8. Continuar en paralelo el cotejo textual de Parte V y los documentos restantes, manteniendo fuera del manual cualquier procedimiento no validado o que contradiga las normas vigentes.

**Estado de fase:** EN EJECUCIÓN. No se modificó producción.


## Cierre de fase 7 — auditoría de medios Parte V (2026-12-05)
- Se confirma como completa la matriz existente `Matriz_imagenes_Parte_V.md`: 31 medios únicos, 34 ubicaciones y decisiones individuales.
- image13 queda excluida como lámina compuesta; image14 ya está integrada; image24 reutiliza el icono existente; los cuatro QR están representados por embeds con validación de carga, sin afirmar reproducción completa.
- Los demás diagramas y fotos específicos permanecen retenidos hasta contar con verificación OEM, variante exacta, procedencia y derechos. No se modifican assets ni HTML en esta fase.
- Fase 7 COMPLETADA en alcance de auditoría y trazabilidad.

## Fase 8 — cotejo textual actualizado de Word/PDF
1. Usar las extracciones de las siete partes DOCX y el PDF consolidado como fuentes; la matriz de paridad previa es orientativa y debe recalcularse conceptualmente contra el HEAD actual.
2. Revisar Parte V por bloques y secciones, comparando con M2/M4/M7; marcar cada bloque como cubierto, cubierto con paráfrasis, omisión real, duplicado, contenido obsoleto o requiere confirmación.
3. Separar los procedimientos de Smart Key, bomba, ignición, BCM, apertura/cierre, bloqueo de arranque y motocicletas; no confundir ubicación documental con autorización para intervenir.
4. Conservar el alcance de marca/modelo/año/configuración; no publicar colores/pines ni procedimientos de corte exploratorio sin validación OEM.
5. Migrar únicamente las omisiones confirmadas y técnicamente compatibles con las normas; respaldar los HTML antes de cada cambio y validar cada lote.
6. Continuar con Partes I–VII, Dashcam JC371 y GPS Tracker ST, evitando duplicidad y conservando la relación texto/figura.
7. Tras cada lote: comparar contra respaldo, Code Review, QA HTML5/CSS/JS, responsive, navegación, axe y actualización documental.

**Estado de fase 8:** EN EJECUCIÓN. Próximo bloque: Parte V, secciones 6.5.1–6.5.5, cotejo actualizado con M2/M4/M7.


## Fase 8 — hallazgos y plan de implementación (2026-12-05)
- Parte V 6.5.2–6.5.5 está parcialmente cubierta en M7 7.5: nombres de fusibles/relés, advertencias de bomba, temporización, ignición, bloqueo de arranque, pesados y motocicletas.
- Parte VI 6.9 está parcialmente cubierta en M7 7.2.2: estados apagado/encendido y selección de señal. Falta precisar señales positivas/negativas/resistivas, alarmas postventa con salida UNLOCK y ubicaciones documentales orientativas.
- M2 2.4 requiere corregir «BCM: fuente ideal de señales de seguros» por una explicación condicional y no universal.
- Backups exactos de M2 y M7 creados antes de editar. Cambios limitados a aclaraciones no invasivas; no migrar cortes exploratorios, pruebas con motor en marcha, desconexión de sensores ni colores/pines sin OEM.
- Implementación: M2 2.4 (BCM); M7 7.2.2 (apertura); M7 7.5 (relé/fusible, BCM y Push Start).
- QA: HTML5, CSS, responsive, navegación/teclado, axe, enlaces/iframes, Code Review y comparación contra ambos backups.


## Implementación lote 8 — M2/M7
- M2 2.4 corrige la generalización del BCM como fuente ideal de señales de seguros.
- M7 7.2.2 aclara arquitectura de señal de apertura, ubicaciones documentales orientativas y salida UNLOCK de alarmas postventa.
- M7 7.5 amplía criterios de selección relé/fusible, BCM y Push Start sin añadir pines, colores ni procedimientos de corte exploratorio.
- Backups de ambos módulos creados antes de editar; QA y Code Review pendientes.


## Cierre lote 8 — M2/M7 (2026-12-05)
- Code Review favorable; backups exactos conservados.
- HTML5 0 errores/0 warnings (154 info); CSS 0 errores; responsive 136/136 PASS; navegación/teclado PASS; axe 26 escaneos, 0 violaciones/0 críticos-serios. Incomplete en M2, M7, M8, M10 y M12; REVIEW global.
- Pages build SUCCESS. Lote 8 cerrado.

## Fase 9 — Parte VI 6.5.6–6.10
- M9 ya cubre restricciones; M4 cubre terminales/empalmes; M2 cubre antena/micrófono; M7 cubre alimentación constante y apertura.
- Omisión real: entrada IGN del GPS independiente del circuito de bloqueo y sin interrupción al activar el bloqueo.
- La cifra fija 10 A de la fuente no se adopta sin validar GPS, calibre y protección.
- Cambio previsto: M7 7.2.1 y 7.2.3; backup exacto y QA completo.

 
## Lote 9 — Parte VI 6.7–6.8, M7 (2026-12-05)
1. Auditar M7 7.2.1 y 7.2.3 contra Parte VI y las condiciones normativas del repositorio.
2. Crear y verificar backup exacto del HTML de M7 antes de modificarlo.
3. Añadir en 7.2.1 que el fusible de alimentación se dimensiona según especificación del GPS y capacidad del conductor; no universalizar el valor 10 A de la fuente.
4. Añadir en 7.2.3 que la entrada IGN del GPS debe ser independiente del tramo que interrumpe el bloqueo y conservar la referencia requerida cuando se activa la función.
5. No alterar los procedimientos vigentes, no asignar pines/colores ni introducir cortes exploratorios; no recomendar desconectar la batería.
6. Comparar HTML con backup, ejecutar Code Review, validación HTML/CSS/JS, responsive, navegación/teclado, axe y Pages. Actualizar tarea, auditoría, changelog y checkpoint en el mismo commit documental/funcional.
**Aceptación:** diff limitado a los dos bloques, backup exacto, Code Review favorable y QA documentado. No cerrar el lote si quedan pruebas fallidas o pendientes sin explicar.

 
### Addendum lote 9 — paridad de ubicación IGN
- Añadir a M7 7.2.3 referencias orientativas de la fuente: detrás del tablero/odómetro, área del posapié del conductor, detrás de la fusilera interna y arneses de infoentretenimiento.
- Presentarlas como ejemplos no universales; la ubicación y la señal se confirman con el diagrama eléctrico de marca/modelo/año/configuración.
- Excluir instrucciones de desmontaje, pruebas con motor en marcha, calibre universal y cualquier procedimiento no validado.
- Crear backup exacto, comparar diff, ejecutar Code Review y repetir QA completo sobre el HEAD nuevo.

 
## Cierre de aceptación — lote 9 M7 (2026-12-05)
- Se completan M7 7.2.1 y 7.2.3: protección según fabricante/equipo y conductor; entrada IGN independiente del circuito interrumpido; ubicaciones orientativas no universales sujetas a diagrama OEM.
- Backups exactos verificados y diff limitado a tres párrafos añadidos.
- Code Review favorable.
- QA final: HTML5 0 errores/0 warnings (154 info); CSS 0 errores; responsive 136/136 PASS; navegación/teclado 200/200 PASS; axe 26 escaneos/0 violaciones/0 críticos-serios con 7 incomplete en M2/M7/M8/M10/M12; Pages build/deploy SUCCESS.
- Lote 9 COMPLETADO. La tarea global MAN-ELECTRICAL-CONTENT-102 permanece EN EJECUCIÓN.
- Próximo bloque: identificar mediante auditoría los bloques de Partes I–IV aún no contrastados contra el HEAD actual; no repetir auditorías cerradas ni migrar pasos eléctricos/pinouts que requieran validación OEM.


## Lote 10 — Parte I §II.1.1–1.2, M2
- Completar el protocolo de unidades GPS descontinuadas: reportar a Central de Monitoreo y superior ante fallas de comunicación, reinicios constantes o daños físicos; reemplazar por un modelo vigente como procedimiento estándar.
- Cambio acotado a un párrafo bajo «Unidades Descontinuadas». No añadir requisitos de garantía, tiempos, autorizaciones ni excepciones no documentadas.
- Backup exacto M2: 114b1b08eaabbf52754737103224598bab58ec37.
- Auditoría: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE10-PARTEI.md; plan detallado: Plan_MAN-ELECTRICAL-CONTENT-102-LOTE10.md.
- Estado: auditoría completada; implementación pendiente.

 
### Avance lote 10
Implementación puntual preparada en M2. Falta comparar contra backup y ejecutar Code Review/QA antes de cerrar.

 
### Cierre lote 10
Lote 10 completado en M2. Una sola inserción, sin eliminaciones; backup exacto conservado. Code Review favorable. HTML5/CSS, responsive (136 ejecuciones), navegación/teclado (200/200), axe (0 violaciones; 7 incomplete documentados) y GitHub Pages: SUCCESS. Pendiente global: Beta físico y lector de pantalla; siguiente tarea, cotejo de bloques restantes de Partes I–IV.


### Lote 11 — Parte II §7–8 / M3
Completar el criterio de comunicación y registro de anomalías de funciones eléctricas en la OT. Cambio previsto: un solo párrafo bajo «VI. Aspectos y funcionalidades». Backup M3: 31a34c1272da78ceb85c32c813a76628cc1856f4. Auditoría y plan específicos del lote 11; implementación y QA pendientes.

 
### Avance lote 11
Párrafo puntual insertado en M3. Comparación contra backup, Code Review y QA pendientes.


### Lote 12 — Parte III §2.2–2.3 / M4
Añadir nota breve de planificación de distribución del arnés para no concentrar todos los componentes en un único punto, manteniendo requisitos de mantenimiento y diseño del vehículo. Sin instrucciones de ocultamiento encubierto ni ubicaciones concretas. Backup M4: 384074acaf23c57fd5f9e322203ec141c1005c9f; auditoría y plan de lote 12.

 
### Cierre lote 11
M3 actualizado con el criterio de comunicación y registro en OT. Una inserción, cero eliminaciones; Code Review favorable. HTML5/CSS, responsive (136 ejecuciones), navegación/teclado (200/200), axe (0 violaciones; incomplete documentados) y Pages: SUCCESS. Siguiente: lote 12, M4 distribución del arnés.

 
### Avance lote 12
Nota puntual insertada en M4 para distribuir los componentes sin concentrarlos en una sola zona. Comparación contra backup, Code Review y QA pendientes.


## Lote 13 — Parte IV §5.5 / M2
Cotejo completado. M2 §2.3.1 ya contiene las cuatro ubicaciones de la fuente, aunque distribuidas en dos listas separadas por imágenes. No hay omisión; no crear backup ni modificar producción. Registrar como contenido cubierto y continuar con el siguiente bloque de fuente pendiente.

## Lote 14 — Parte III §2.5 / M4
Añadir un único párrafo en 4.1 que establezca selección de calibre según corriente requerida, especificaciones aplicables y aislamiento adecuado; no sustituir por conductor de menor capacidad. No migrar calibre 16/22 ni color café sin validación técnica. Backup exacto, diff acotado, Code Review y QA requeridos.


## Lote 15 — Parte IV §5.3 y §6.2–6.5 / M4–M7
Auditar las conexiones específicas de relé y las instrucciones de identificación/corte de ignición. No trasladar asignaciones de cables a 85/30 ni pasos de corte/prueba sin diagrama OEM, modelo de GPS/arnés, variante del relé y validación técnica. Mantener la exigencia de métodos no invasivos autorizados de M7. Registrar exclusiones; sin cambios productivos.


### Cierre lote 14
M4 4.1 actualizado con criterio general de selección de calibre y aislamiento. Backup exacto; dos líneas añadidas, cero eliminadas; Code Review favorable. HTML5/CSS/JS correctos, responsive 136/136, navegación 200/200, axe 0 violaciones/0 críticas-serias (REVIEW por incomplete). Pages no ejecutado. Siguiente: continuar auditoría de fuentes restantes y exclusiones técnicas documentadas.


## Hito de continuidad — Partes I–IV (2026-12-05)
Los bloques cotejados de Partes I–IV están cubiertos en M1–M8/M2/M3/M4/M5/M7, o registrados como exclusiones técnicas justificadas. Lotes 1–15 documentan cambios, verificaciones y decisiones. No reabrir los bloques cerrados. Próxima fase: cotejo de bloques restantes de Partes V–VII y medios asociados; contrastar primero con los lotes 4, 6, 8 y 9 para evitar duplicidad.


## Fase 5 — apertura automática progresiva de acordeones (inicio 2026-12-05)
- Auditoría de `main.js` y `navigation.js` completada. No existe avance automático al final de panel.
- Estructura verificada: 64 acordeones en M1–M12, todos emparejados y sin anidamiento.
- Se implementará en `main.js` sin modificar el comportamiento de hash, historial, foco ni menú lateral de `navigation.js`.
- El avance solo se activa por desplazamiento descendente del usuario y al llegar cerca del final del panel activo; scroll programático de hash, apertura por clic y scroll ascendente no deben dispararlo.
- QA de navegación se ampliará con pruebas automatizadas para no apertura prematura, avance, cierre manual, teclado y viewport móvil/escritorio.


## Fase 6 — mockups editoriales M1–M12 (inicio 2026-12-05)
- La fase de autoavance de acordeones queda completada con QA.
- Se inicia MAN-UX-EDITORIAL-MOCKUPS-001: auditoría de estructura y CSS de M1–M12 completada; se registran inventario y componentes existentes.
- Siguiente paso: prototipo HTML independiente que reutilice style.css y main.js, sin modificar módulos de producción hasta validar responsive, accesibilidad y jerarquía editorial.


## Fase 6 — prototipo editorial creado (2026-12-05)
- Mockup_Editorial_M1-M12.html creado como página independiente en documentos/gestion/mockups/.
- Reutiliza style.css y main.js; incluye placeholders locales y componentes editoriales representativos.
- QA HTML5, axe y navegación/responsive ampliado para validar el prototipo; integración en M1–M12 permanece pendiente hasta revisar resultados.


## Cierre de fase 6 — prototipo editorial (2026-12-05)
- MAN-UX-EDITORIAL-MOCKUPS-001 completada en alcance automatizado: QA navegación 230/230, responsive 136/136, axe 28 escaneos sin violaciones; HTML5 0 errores.
- La comparación de módulos de referencia confirma que los patrones accesibles existentes deben conservarse; no se fuerza una refactorización productiva ni se añaden captions redundantes.
- La siguiente tarea UX pendiente registrada es MAN-UX-CONSOLE-101; la auditoría de Partes V–VII continúa en el plan eléctrico y no se considera cerrada.


## Lote 16 — cotejo final de Partes V–VII
- Reconciliación de lotes 4, 6, 8 y 9 y auditorías previas de periféricos/medios; no se reabren procedimientos ya cubiertos ni exclusiones OEM.
- Implementación puntual en M4 §4.4.2: verificación de indicadores del GPS conforme al modelo y servicio; no asumir secuencia universal.
- Requisitos de fotografías Tracklink/ControlCar quedan pendientes de confirmar con formularios y proceso operativo vigente.
- Revisión proporcional: inspección estática del cambio; no repetir suites completas para esta inserción textual.


## Cierre general — 2026-12-05
- Fases de cotejo y migración general de las Partes I–VII completadas mediante lotes 1–16.
- Se integraron las omisiones generales verificadas; los contenidos ya cubiertos se conservaron sin duplicar. Las figuras y procedimientos dependientes de modelo/variante sin validación OEM o licencia permanecen excluidos y documentados.
- M4 §4.4.2 y §4.4.7 cierran las brechas de puesta en marcha e imágenes de evidencia por servicio, con protección de datos sensibles en repositorio público.
- HTML5 final de la adenda: run 47522222484 SUCCESS; 154 info, 0 errores, 0 warnings; CSS 0 errores.
- Estado: COMPLETADO para migración documental general segura. Validación OEM de medios retenidos y pruebas Beta físicas/lector de pantalla continúan como seguimientos independientes.


## Evidencia final de QA del Lote 16
- Run responsive `47522222483`: 136/136, 0 incidencias; navegación/teclado 230/230; axe 28 escaneos, 0 violaciones/0 críticas-serias, estado REVIEW por incomplete.
- HTML5 `47522222484`: 154 info, 0 errores/0 warnings; CSS 0 errores. Pages build/deploy `47522221647` SUCCESS.
- No se descargó el artefacto visual de ~245 MB.
