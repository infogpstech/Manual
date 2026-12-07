# Tareas activas — continuación 37

Repositorio: infogpstech/Manual
Rama: `redesign/manual-ux-2026-11-30`
Base protegida: `main` (NO MODIFICAR).

## MAN-PARTE-VII-NOSTART-FUSE-001 — diagnóstico de no arranque y revisión de fusibles
- **Fase:** migración textual Parte VII → M7 §7.1.
- **Fuente:** Parte VII, bloques de paridad 479–508.
- **Brecha confirmada:** M8 contiene solo triage y remisión al procedimiento autorizado; M7 no desarrolla el diagnóstico técnico de un vehículo que no enciende después de intervenir el circuito de bloqueo.
- **Requisitos derivados:** identificar causas posibles sin atribución automática al GPS; inspeccionar circuito intervenido; localizar fusibles mediante manual/leyenda/fuente confiable; medir ambos lados en el estado eléctrico requerido; no medir continuidad con circuito energizado; reemplazar solo por tipo y amperaje especificados; no puentear ni sobredimensionar; detenerse si el fusible vuelve a abrirse.
- **Auditoría:** `Auditoria_MAN-PARTE-VII-NOSTART-FUSE-001.md`.
- **Plan:** `Plan_MAN-PARTE-VII-NOSTART-FUSE-001.md`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-VII-NOSTART-FUSE-001 — diagnóstico de no arranque y fusibles
- [x] Incorporar causas posibles y revisión del circuito intervenido sin atribución automática al GPS.
- [x] Añadir identificación y comprobación de fusibles con interpretación de ambos lados.
- [x] Prohibir continuidad en circuito energizado, puentes y fusibles de mayor capacidad.
- [x] Exigir reemplazo por mismo tipo/amperaje y detenerse si vuelve a abrirse.
- [x] Comparación exacta contra respaldo PASS; Code Review focalizado PASS.
- [ ] Validación Beta visual/práctica pendiente.
- **Implementación:** commit `6bc518aee963177ae0fe6ef250ccc9572fe66748`.
- **Estado:** migración textual implementada.


## MAN-PARTE-VII-BATTERY-IGN-TRIAL-001 — prueba temporal de alimentación por ignición
- **Fase:** migración textual Parte VII → M8 §8.4.4.
- **Fuente:** Parte VII, bloques de paridad 706–720.
- **Brecha confirmada:** M8 cubre la comparación de consumo y el diagnóstico de batería/carga, pero no documenta la prueba temporal opcional de alimentar el GPS desde una línea de ignición verificada ni la coordinación con Monitoreo para comandos de ahorro.
- **Requisitos derivados:** prueba solo autorizada y compatible con modelo/firmware; advertir pérdida de funciones de estacionamiento y alertas; coordinar cambios con Monitoreo; no convertirla en configuración permanente; restaurar y verificar funciones al finalizar.
- **Auditoría:** `Auditoria_MAN-PARTE-VII-BATTERY-IGN-TRIAL-001.md`.
- **Plan:** `Plan_MAN-PARTE-VII-BATTERY-IGN-TRIAL-001.md`.
- **Backup:** M8 blob `8e2760edec760546ff3ef772affdaad57bae9bb1`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-VII-BATTERY-IGN-TRIAL-001 — prueba temporal de alimentación
- [x] Añadir prueba opcional condicionada al modelo, firmware y procedimiento autorizado.
- [x] Incluir coordinación con Monitoreo y advertir sobre funciones de estacionamiento/alertas.
- [x] Exigir restaurar configuración y verificar funciones antes del cierre.
- [x] Comparación exacta contra respaldo PASS; Code Review focalizado PASS.
- [ ] Validación Beta visual/práctica pendiente.
- **Implementación:** commit `0d635eb5bc6bc2b39f7637848b1aecda61611eb4`.
- **Estado:** migración textual implementada.


## MAN-PARTE-VII-DIAGNOSTIC-TRIAGE-002 — cotejo de periféricos, no arranque y descarga de batería
- **Fase:** conciliación textual Parte VII → M2/M4/M7/M8.
- **Fuente:** Parte VII, bloques 522–808.
- **Resultado:** bloques 522–533 cubiertos en M2/M4/M8; 535–571 cubiertos en M8 con las brechas de fusibles y zumbido ya migradas a M7; 572–592 con cobertura general en M2/M4/M7/M8, quedan pendientes referencias de cable blanco/café/pin 85 por configuración exacta; 593–808 cubiertos mayoritariamente en M8 §8.4, con la prueba temporal por ignición integrada.
- **Decisiones:** no duplicar texto; no generalizar pinout de arnés; no usar ±0,60 mA como umbral universal; no recomendar desconexión de batería en el vehículo como prueba general.
- **Auditoría:** adenda en `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`.
- **Estado:** triage textual de estos grupos completado; cotejo gráfico y revisión por modelo pendientes.



## MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — limpieza del área de estacionamiento
- **Fase:** migración textual Parte VII → M4 §4.4.5.
- **Fuente:** Parte VII, párrafos 536–539; el párrafo 539 exige retirar restos de cable del área donde estuvo estacionado el vehículo.
- **Brecha:** M4 ya cubre residuos dentro del vehículo y limpieza de superficies, pero no identifica expresamente el área exterior de estacionamiento.
- **Migración prevista:** añadir un único punto en la lista de limpieza final para revisar esa zona y retirar recortes/restos de cable de la instalación.
- **Auditoría:** `Auditoria_MAN-PARTE-VII-PARKING-AREA-CLEANUP-001.md`.
- **Plan:** `Plan_MAN-PARTE-VII-PARKING-AREA-CLEANUP-001.md`.
- **Backup M4:** blob `fbe99e9e3eb87f7a5a662ad5a803ae8bd4cbf1c2`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — limpieza del área de estacionamiento
- [x] Añadir la revisión del área donde estuvo estacionado el vehículo y retirar restos de cable.
- [x] Mantener intacta la lista de limpieza interior y el resto del módulo.
- [x] Comparación exacta contra backup PASS: una línea agregada y cero eliminaciones.
- [x] Code Review focalizado PASS.
- [ ] Validación Beta visual/operativa pendiente.
- **Estado:** migración textual implementada.

- **Commit de implementación:** `03a4fd57398948f9e80a6e35375fdfddea5ebb83`.


## MAN-PARTE-VII-GPS-STARTUP-001 — secuencia de puesta en marcha del GPS
- **Fase:** migración textual Parte VII → M4 §4.4.2.
- **Fuente:** Parte VII, párrafos 264–279.
- **Brecha:** M4 verifica los indicadores según el modelo, pero no expresa el orden de esperar el inicio y la comunicación antes de continuar con las pruebas.
- **Migración prevista:** confirmar el conector, esperar la inicialización/comunicación y remitir estados anormales a M8/Monitoreo.
- **Límite técnico:** no copiar secuencias LED como universales ni recomendar desconectar la batería; condicionar la conexión con vehículo apagado al procedimiento del modelo.
- **Auditoría:** `Auditoria_MAN-PARTE-VII-GPS-STARTUP-001.md`.
- **Plan:** `Plan_MAN-PARTE-VII-GPS-STARTUP-001.md`.
- **Backup M4:** blob `ecf9d1bebfe1d6174adccc27e981295a891fc3d3`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-VII-GPS-STARTUP-001 — puesta en marcha del GPS
- [x] Confirmar conector completamente insertado y asegurado.
- [x] Indicar espera de inicio y comunicación antes de continuar con las pruebas.
- [x] Condicionar conexión con vehículo apagado al procedimiento del modelo.
- [x] Mantener indicadores según documentación exacta; no copiar secuencia LED universal.
- [x] No recomendar desconexión de batería; remitir incidencias a M8/Monitoreo.
- [x] Comparación contra backup y Code Review focalizado PASS.
- [ ] Validación Beta visual pendiente.
- **Estado:** migración textual implementada.

- **Commit de implementación MAN-PARTE-VII-GPS-STARTUP-001:** `967e12dcde21b4acd4ab3d4726b74efcef181ae0` (HTML5 PASS; QA responsive en ejecución).


## MAN-PDF-BLOCK-ACTIVE-LOCK-001 — contexto de bloqueo activo por solicitud autorizada
- **Fase:** migración del PDF consolidado → M8 §8.1.2.
- **Fuente:** `Manual Borrador.pdf`, bloque de paridad 627.
- **Brecha:** M8 ya indica confirmar el estado del bloqueo con Monitoreo, pero no conserva que puede existir una solicitud vigente de otro usuario autorizado o de un tercero autorizado según el contrato.
- **Migración prevista:** ampliar la celda existente para confirmar la solicitud con Monitoreo, registrar el resultado y mantener el procedimiento eléctrico autorizado.
- **Límite técnico:** no indicar cómo desactivar o eludir el bloqueo; no tocar relés/fusibles durante el triage.
- **Auditoría:** `Auditoria_MAN-PDF-BLOCK-ACTIVE-LOCK-001.md`.
- **Plan:** `Plan_MAN-PDF-BLOCK-ACTIVE-LOCK-001.md`.
- **Backup M8:** blob `d32b7f544d775282aff73e0fb0d567f96d801e5a`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PDF-BLOCK-ACTIVE-LOCK-001 — contexto de bloqueo activo
- [x] Ampliar la fila existente de M8 §8.1.2 con la verificación de solicitudes vigentes de usuarios/terceros autorizados.
- [x] Condicionar el ejemplo de entidad financiera a las condiciones del contrato.
- [x] Mantener consulta y registro con Monitoreo y derivación eléctrica autorizada.
- [x] No añadir pasos para eludir el bloqueo ni modificar relés/fusibles durante el triage.
- [x] Comparación contra backup y Code Review focalizado PASS.
- [ ] Validación Beta de tabla en móvil/escritorio pendiente.
- **Estado:** migración textual implementada.


- **Commit de implementación MAN-PDF-BLOCK-ACTIVE-LOCK-001:** `6d99740d90377e58338dde17261284bbb8ca301b` (HTML5 PASS; QA responsive en ejecución).

## MAN-PARTE-VII-FUSE-FORMATS-001 — formatos físicos de fusibles
- **Fase:** migración Parte VII → M7.
- **Fuente:** Parte VII, imagen 23 / párrafo 838.
- **Brecha:** M7 no enumera Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC, Maxi Blade y PAL.
- **Migración prevista:** incorporar la lista en texto y advertir que formato, amperaje y especificación deben coincidir con la documentación OEM.
- **Exclusión:** no copiar la tabla de colores y cargas protegidas de la imagen 22 como regla universal.
- **Auditoría:** `Auditoria_MAN-PARTE-VII-FUSE-FORMATS-001.md`.
- **Plan:** `Plan_MAN-PARTE-VII-FUSE-FORMATS-001.md`.
- **Backup M7:** blob `a10c1cdd7c96551f43e013beae98ad637981a3c9`.
- **Estado:** auditoría y plan completados; implementación pendiente.

## MAN-DOCX-MEDIA-CROSSCHECK-001 — cotejo de imágenes fuente y recursos actuales
- **Inventario:** 221 medios únicos Word; 170 recursos actuales; 18 coincidencias SHA-256 exactas; 133 coincidencias perceptuales preliminares; 88 candidatos sin coincidencia cercana.
- **Auditoría:** `Auditoria_MAN-DOCX-MEDIA-CROSSCHECK-001.md`.
- **Plan:** `Plan_MAN-DOCX-MEDIA-CROSSCHECK-001.md`.
- **Estado:** cotejo visual/contextual por lotes pendiente; los 88 candidatos no se consideran omisiones confirmadas hasta revisarlos.


### Cierre MAN-PARTE-VII-FUSE-FORMATS-001 — formatos físicos de fusibles
- [x] Enumerar Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC, Maxi Blade y PAL.
- [x] Advertir que se deben confirmar formato, amperaje y especificación OEM.
- [x] No copiar la tabla de colores/amperajes como regla universal.
- [x] Comparar contra backup y realizar Code Review focalizado PASS.
- [ ] Validación Beta de lectura en móvil/escritorio pendiente.
- **Estado:** migración textual implementada.


- **Commit de implementación MAN-PARTE-VII-FUSE-FORMATS-001:** `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220` (HTML5 PASS; QA responsive en ejecución).

## MAN-PARTE-VII-FUSE-TEST-001 — inspección y comprobación de fusibles
- **Fase:** migración Parte VII, imágenes 20–21 → M7.
- **Brecha:** M7 explica la localización de fusibles y sus formatos, pero no la secuencia de inspección visual y comprobación de un fusible sospechoso.
- **Migración prevista:** inspección del elemento fusible, uso condicionado de probador/multímetro y sustitución por el mismo formato/capacidad OEM.
- **Límites:** no fijar posición de llave o tierra universal; no probar continuidad con circuito energizado; no recomendar desconexión general de batería; no aumentar amperaje ni puentear.
- **Auditoría:** `Auditoria_MAN-PARTE-VII-FUSE-TEST-001.md`.
- **Plan:** `Plan_MAN-PARTE-VII-FUSE-TEST-001.md`.
- **Backup M7:** blob `251ffadde407ea560697b24523063f422dd03d8d`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-VII-FUSE-TEST-001 — inspección y comprobación de fusibles
- [x] Añadir inspección visual y comprobación con instrumento adecuado según OEM.
- [x] Condicionar la continuidad a circuito desenergizado.
- [x] Mantener sustitución por mismo formato/capacidad; sin mayor amperaje, adaptaciones ni puentes.
- [x] Comparar contra backup y realizar Code Review focalizado PASS.
- [ ] Validación Beta móvil/escritorio pendiente.
- **Estado:** migración textual implementada.


- **Ampliación MAN-PARTE-VII-FUSE-TEST-001:** se añade apagado del vehículo antes de retirar/sustituir, revisión de conexiones antes de reiniciar y suspensión de pruebas si el fusible vuelve a fundirse. No se recomienda desconexión general de batería.

- **Commits de implementación MAN-PARTE-VII-FUSE-TEST-001:** `f1374f98d475370a39e2f7f198b66e2e134fc611` y `bfa45b632714221fcd2bbb4db4f44107542c41bf`.


## MAN-PARTE-VII-MEDIA-TRIAGE-001 — cotejo de 20 imágenes fuente
- **Fuente:** Parte VII, 20 imágenes sin coincidencia perceptual cercana.
- **Resultado:** 20 casos revisados y clasificados; 3 imágenes migradas en texto (20, 21 y 23), 1 tabla excluida como universal (22), LED/sensor combustible sujetos a validación y ocultamiento del micrófono pendiente de revisión de privacidad.
- **Auditoría:** `Auditoria_MAN-PARTE-VII-MEDIA-TRIAGE-001.md`.
- **Plan:** `Plan_MAN-PARTE-VII-MEDIA-TRIAGE-001.md`.
- **Siguiente:** Parte VI, lote A2 (21 candidatos).
- **Estado:** lote revisado y clasificado; integración visual sigue abierta.


## MAN-DOCX-MEDIA-CROSSCHECK-001 — clasificación inicial cerrada
- [x] Inventariar 221 imágenes únicas de los documentos Word.
- [x] Comparar con 170 recursos gráficos actuales mediante SHA-256 y pHash.
- [x] Refinar coincidencias con SSIM y revisión visual de seis pares atípicos.
- [x] Revisar y clasificar 88/88 candidatos sin coincidencia perceptual cercana.
- [x] Registrar las exclusiones por privacidad, especificidad de modelo, vigencia y contenido ya representado.
- **Resultado:** clasificación inicial completa; no se añadieron ni eliminaron recursos gráficos. La migración integral sigue abierta por el triage textual y Beta.


## MAN-PDF-GV50LAU-VALIDATION-001 — validar vigencia del modelo
- **Fuente:** PDF consolidado, bloques 54–56.
- **Hallazgo:** la fuente contiene pinout y precauciones del GV50LAU; el modelo no aparece en M1–M12 ni en M2.
- **Riesgo:** instrucciones de conexión específicas de modelo/versión; no migrar sin confirmar vigencia y ficha OEM.
- **Auditoría:** `Auditoria_MAN-PDF-GV50LAU-VALIDATION-001.md`.
- **Plan:** `Plan_MAN-PDF-GV50LAU-VALIDATION-001.md`.
- **Backup M2:** blob `37059a661acf464fc40e4b36cdc355880615243a`.
- **Estado:** pendiente de confirmación operativa; el triage de otros bloques continúa.


## MAN-PARTE-VII-TRIAGE-BATCH-001 — primer lote de candidatos textuales
- **Fuente:** Parte VII, primeros 60 de 231 candidatos `POSIBLE_OMISION` ordenados por menor similitud.
- **Resultado:** 59 cubiertos o migrados en M1–M9; 1 retenido por privacidad (bloque 9, instrucción de ocultar micrófono).
- **Auditoría:** adenda en `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`.
- **Plan:** `Plan_MAN-PARIDAD-PARTE-VII-001.md`.
- **Siguiente:** revisar candidatos 61–120; no duplicar contenido ya cubierto.
- **Estado:** lote 1 completado; 171 candidatos pendientes de triage.


### MAN-PARTE-VII-TRIAGE-BATCH-001 — lote 2
- [x] Revisar candidatos 61–120.
- [x] Confirmar cobertura en M2/M4/M7/M8/M9 para calibres 16/22 AWG, antena, periféricos, bloqueo, alimentación, batería y diagnóstico.
- [x] No duplicar secuencias LED, pinouts ni valores específicos de modelo.
- **Acumulado:** 120/231 revisados; 119 cubiertos/migrados y 1 retenido por privacidad; 111 pendientes.
- **Siguiente:** candidatos 121–180.


### MAN-PARTE-VII-TRIAGE-BATCH-001 — lote 3
- [x] Revisar candidatos 121–180.
- [x] Confirmar cobertura en M2/M3/M4/M5/M6/M7/M8/M9/M12 para diagnóstico, batería, sistema de carga, arnés, documentación, monitoreo y retiro.
- **Acumulado:** 180/231 revisados; 179 cubiertos/migrados y 1 retenido por privacidad; 51 pendientes.
- **Siguiente:** candidatos 181–231.


### Cierre MAN-PARTE-VII-TRIAGE-BATCH-001
- [x] Revisar los 231 candidatos automáticos de Parte VII en cuatro lotes.
- [x] Confirmar cobertura o migración para 230 candidatos.
- [x] Registrar el bloque 9 como pendiente de privacidad/aviso; no migrar el requisito de ocultamiento del micrófono.
- **Estado:** triage textual completado; 231/231 clasificados.


## MAN-PARIDAD-PARTE-I-001 — triage textual completado
- [x] Revisar los 52 candidatos vigentes de Parte I.
- [x] Confirmar una omisión ya migrada a M10: «Datos de instalación».
- [x] Confirmar cobertura de 48 candidatos en M1/M2/M3/M4/M5/M7/M8/M10 o clasificarlos como elementos sin contenido técnico.
- [ ] Validar GV50Lau/GV50LAU frente a GV58LAU y ficha OEM (tarea `MAN-PDF-GV50LAU-VALIDATION-001`).
- [ ] Validar la afirmación sobre el diodo LED interno de probadores digitales antes de migrarla.
- **Estado:** triage de 52/52 completado; dos validaciones técnicas abiertas.


## MAN-PART-I-DIGITAL-TESTER-LED-VALIDATION-001 — validar función interna del probador
- **Fuente:** Parte I, bloque 172.
- **Afirmación fuente:** el diodo LED del probador digital polariza la corriente y evita retornos eléctricos hacia las líneas del vehículo.
- **Cobertura actual:** M5 explica el uso, limitaciones y riesgos de probadores digitales; no generaliza el circuito interno.
- **Decisión:** no migrar la afirmación como característica universal sin conocer marca/modelo y ficha técnica del probador utilizado.
- **Auditoría:** `Auditoria_MAN-PART-I-DIGITAL-TESTER-LED-VALIDATION-001.md`.
- **Plan:** `Plan_MAN-PART-I-DIGITAL-TESTER-LED-VALIDATION-001.md`.
- **Estado:** pendiente de identificar el probador exacto; no bloquea el triage de otras partes.


## MAN-PARTE-III-M6-DISASSEMBLY-001 — completar detalles del desmontaje
- **Fuente:** Parte III, párrafos 175–177 (candidatos 92–94 del informe Word→HTML).
- **Destino:** M6 §§6.2 y 6.5.
- **Hallazgo:** falta especificar manijas/portavasos al localizar tapas y tornillos, conservar orientación/posición original de piezas y fotografiar paneles, clips y tornillos para el reensamble.
- **Cobertura existente:** M6 ya contempla tornillos ocultos, liberación gradual de clips, fotografía de orientación de conectores y almacenamiento ordenado.
- **Backup exacto M6:** blob `a5fc86155170e2c22e2f5e6087f539d6146df82d`.
- **Auditoría:** `Auditoria_MAN-PARTE-III-M6-DISASSEMBLY-001.md`.
- **Plan:** `Plan_MAN-PARTE-III-M6-DISASSEMBLY-001.md`.
- **Discrepancia relacionada:** Parte III, párrafo 172 sugiere lubricante en aerosol para clips rígidos; M6 prohíbe lubricantes genéricos. No añadirlo como recomendación general sin identificar producto compatible.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-III-M6-DISASSEMBLY-001 — 2026-12-06
- [x] Añadir referencias a manijas, portavasos y accesorios al localizar fijaciones ocultas.
- [x] Incorporar registro de orientación/posición original y fotografías de paneles, clips y tornillos.
- [x] Mantener el criterio de no aplicar lubricantes genéricos sin validar compatibilidad.
- [x] Comparar contra backup exacto M6 `a5fc86155170e2c22e2f5e6087f539d6146df82d`; dos reemplazos de texto, cero cambios estructurales.
- [x] Code Review focalizado PASS.
- [ ] Validación visual/Beta móvil y escritorio.
- **Commit de implementación:** pendiente de publicación en este registro.
- **Estado:** migración textual implementada; Beta pendiente.


## MAN-PARTE-III-M3-TACHOMETER-001 — referencia al indicador de voltaje del tacómetro
- **Fuente:** Parte III, párrafo 87; candidato 38 del cotejo Word→HTML.
- **Destino:** M3, sección de identificación del voltaje operativo.
- **Brecha:** M3 menciona voltímetro/indicador del tablero, pero no conserva expresamente que algunos vehículos pueden mostrarlo en el tacómetro.
- **Cambio:** ampliar una frase; conservar multímetro como confirmación y no presentar el indicador como universal.
- **Backup exacto M3:** blob `8f6ffb03dcebec0b839d068f75ba330b0aa03fc6`.
- **Auditoría:** `Auditoria_MAN-PARTE-III-M3-TACHOMETER-001.md`.
- **Plan:** `Plan_MAN-PARTE-III-M3-TACHOMETER-001.md`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-III-M3-TACHOMETER-001 — 2026-12-06
- [x] Incluir el tacómetro como posible ubicación del indicador de voltaje, cuando el vehículo disponga de esa función.
- [x] Mantener la lectura como referencia y la confirmación con multímetro.
- [x] Comparar contra backup M3 `8f6ffb03dcebec0b839d068f75ba330b0aa03fc6`; una sustitución de frase, sin cambios ajenos.
- [x] Code Review focalizado PASS.
- [ ] Validación visual/Beta móvil y escritorio.
- **Estado:** migración textual implementada; Beta pendiente.


## MAN-PARIDAD-PARTE-III-001 — cierre del triage textual
- [x] Revisar los 91 candidatos `REVISAR_PARAFRASIS` y `POSIBLE_OMISION` de Parte III.
- [x] Confirmar cobertura equivalente en M2–M7 para 85 candidatos o clasificarlos como encabezados/sin contenido técnico independiente.
- [x] Migrar la referencia al tacómetro como posible ubicación del indicador de voltaje en M3 (candidato 38).
- [x] Completar localización de fijaciones y registro de orientación/fotografías en M6 (candidatos 92–94).
- [x] Confirmar que los candidatos 114 (distribución diferenciada de componentes) y 152 (marcado de líneas de relé) ya están cubiertos en M4 y M7.
- [x] Retener sin publicación genérica el candidato 40 (brillo del probador como medición) y el 89 (lubricante aerosol para clips), por conflicto con precauciones vigentes.
- **Auditoría:** `Auditoria_MAN-PARIDAD-PARTE-III-001.md`.
- **Plan:** `Plan_MAN-PARIDAD-PARTE-III-001.md`.
- **Siguiente:** cotejo visual de los 13 medios originales de Parte III sin coincidencia perceptual cercana.
- **Estado:** triage textual completado; paridad visual pendiente.


## MAN-PARTE-III-MEDIA-001 — extracción selectiva y cotejo visual de imágenes originales
- **Fuente:** `Manual Borrador_parte III.docx`, SHA Git `3d1e74284d2afffedefe45fd91a540a8b7f69047`.
- **Hallazgo:** la auditoría perceptual identificó 13 medios de Parte III sin coincidencia cercana; la cobertura textual no demuestra paridad visual.
- **Acción:** extraer los medios originales de Parte III con integridad SHA-256 y contexto de párrafos, en un artefacto selectivo separado del ZIP completo.
- **Workflow:** `.github/workflows/extraccion-fuentes.yml`; backup blob `ad409925a7992fe9ab4c73bc5511298748869d3e`.
- **Auditoría:** `Auditoria_MAN-PARTE-III-MEDIA-001.md`.
- **Plan:** `Plan_MAN-PARTE-III-MEDIA-001.md`.
- **Regla:** no recrear, recortar, alterar ni sustituir imágenes originales. Comparar cada figura con los assets reales de M1–M12 y mantener su orden/contexto.
- **Estado:** extracción selectiva preparada; inspección visual e integración pendientes.


- Incidencia de extracción: workflow run `47738899788` falló porque el paso selectivo precedía a la creación del inventario. Se reubica después de `extraer_medios_fuentes.py`; no hubo discrepancia de hashes ni modificación de fuentes.


## MAN-PARTE-III-MEDIA-001 — selección visual e integración de medios
- **Fuente verificada:** Parte III DOCX SHA Git `3d1e74284d2afffedefe45fd91a540a8b7f69047`; artefacto selectivo run `47739108297`.
- **Resultado visual:** de los 13 candidatos sin coincidencia perceptual cercana, 11 son figuras independientes que faltan y se integrarán; imagen 22 (coaxial/fibra) e imagen 26 (guantes) son equivalentes visuales ya representados en M5/M6.
- **Destino:** 5 figuras en M3 (baterías, indicador de voltaje y toma 12/24 V), 3 en M2 (arnés GV300 y GV58LAU) y 3 en M7 (vistas del relé/arnés GV58LAU).
- **Script:** `scripts/integrar_medios_parte_iii_visuals.py`.
- **Workflow:** `.github/workflows/extraccion-fuentes.yml`; backup exacto previo: blob `27dbe1ce1ca755ee37a7ee302349492c52a0aea0`.
- **Criterios:** copiar bytes originales y verificar SHA-256; añadir alt/pies contextualizados; no universalizar conexiones GV300/GV58LAU.
- **Estado:** inspección visual completada; integración automatizada pendiente de ejecución.


- **Ejecución preparada:** commit `5b884704d3ade7e3e5f4fe0abd0b2abf8b20a784` contiene script y workflow. Siguiente commit de disparo usará `[parity-only][part-iii-media-only]` para ejecutar solo la validación e integración visual de Parte III.


- **Corrección de YAML:** se detectó que el nombre del nuevo script quedó concatenado dentro de la ruta del integrador M4 y faltaba en py_compile. Se separan las dos rutas y se agrega el script a la compilación sintáctica antes de ejecutar el workflow.


### Cierre MAN-PARTE-III-MEDIA-001
- [x] Verificar integridad de los 11 medios originales seleccionados.
- [x] Integrar batería serie/paralelo, indicador de voltaje y toma 12/24 V en M3.
- [x] Integrar arnés GV300/GV58LAU en M2.
- [x] Integrar vistas del relé/arnés GV58LAU en M7 con advertencia de especificidad.
- [x] Clasificar imagen 22 (coaxial/fibra) e imagen 26 (guantes) como equivalentes visuales ya representados; no duplicar.
- [ ] Validar visualmente orden, proporción y legibilidad en móvil/escritorio.
- Workflow run: 47740334163.
- **Estado:** integración visual realizada; Beta pendiente.


### MAN-PARTE-III-MEDIA-001 — integración verificada
- [x] Workflow run `47740334163` finalizado con success.
- [x] Commit de integración: `6c3e22b9a7f8c396059b6075209b9791570941b0`.
- [x] Se integraron 11 imágenes originales con SHA-256 verificado: 5 en M3, 3 en M2 y 3 en M7.
- [x] El workflow validó las referencias a imágenes del manual y publicó el artefacto de assets actuales.
- [ ] QA visual/Beta móvil y escritorio.


## MAN-M7-QR-VIDEO-EMBED-001 — reemplazo de QR por videos integrados
- **Fase:** migración visual M7; prioridad alta solicitada el 2026-12-07.
- **Requisito:** sustituir las cinco apariciones QR (bomba tradicional, bomba tipo ignición, alimentación temporizada, Yamaha WR155 y métodos de apagado en motocicletas) por reproductores en el mismo contexto. Mantener enlaces alternativos y orden original.
- **Auditoría:** `Auditoria_MAN-M7-QR-VIDEO-EMBED-001.md`.
- **Plan:** `Plan_MAN-M7-QR-VIDEO-EMBED-001.md`.
- **Backup M7:** blob `f50a9e255459b886d662eed4ef3305057d512852`.
- **Implementación:** seis reproductores en M7 (incluye Sleep Mode existente y dos contextos repetidos); cuatro IDs únicos; cero referencias HTML a QR. Los archivos QR originales permanecen en assets, sin uso en la página.
- **CSS:** se reutiliza `.video-embed-block` responsive existente; sin cambios de estilos.
- **Verificación estática:** PASS, 6 iframes, 4 IDs únicos, 6 bloques y 0 referencias `video_qr`.
- **Pendiente Beta:** confirmar reproducción audiovisual real de los cuatro videos y revisar 360/390/768/1366 px. El QA anterior solo confirmó HTTP 200 y player ready, no playback.
- **Estado:** implementación estática completada; aceptación de reproducción/Beta pendiente.
