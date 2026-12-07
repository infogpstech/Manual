# Plan por fases — MAN-WORD-MIGRATION-002 y MAN-IMG-GROUPS-AUDIT-003

Fecha: 2026-12-03  
Rama de trabajo: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (no modificar).

## Objetivo
Completar la migración del contenido técnico útil de los siete DOCX del borrador al manual web, sin duplicar texto ni imágenes, y corregir los grupos visuales que producen desplazamiento horizontal no deseado. El DOCX es la fuente de prioridad; el PDF se utiliza para cotejar diagramas, paginación y disposición cuando exista discrepancia.

## Ejecución por fases

### Fase 1 — Inventario y extracción verificable
- [x] Localizar los siete documentos Word en `documentos/fuentes/Manual Borrador_parte I.docx` a `parte VII.docx` y el PDF consolidado.
- [x] Localizar el workflow `.github/workflows/extraccion-fuentes.yml`, el mapa de imágenes DOCX, el inventario de medios y el generador de paridad Word→HTML.
- [ ] Ejecutar/recuperar el artefacto completo `fuentes-extraidas` y el artefacto ligero `fuentes-texto-trazabilidad`; verificar que los siete TXT, mapa TSV, inventario TSV y contextos de imágenes correspondan al HEAD actual.
- [ ] Registrar hashes de fuentes y conteos por documento; no asumir que una extracción anterior corresponde al último commit.

### Fase 2 — Auditoría de paridad Word→manual
- [ ] Comparar todos los párrafos, listas, tablas, advertencias y pies de figura de las siete partes contra M1–M11.
- [ ] Ampliar el auditor para contemplar todos los módulos existentes (incluido M11); mantener candidatos de omisión/paráfrasis como revisión humana, nunca como inserción automática.
- [ ] Clasificar cada bloque: ya cubierto, cubierto parcialmente, omisión confirmada, contradictorio/ambiguo, específico de modelo, obsoleto o no aplicable.
- [ ] Resolver contradicciones dando prioridad al DOCX vigente frente al PDF cuando sean versiones distintas; no inventar especificaciones ni pasos. Registrar toda exclusión técnica con su motivo.

### Fase 3 — Migración editorial
- [ ] Integrar omisiones confirmadas en el módulo temáticamente correcto, conservando el tono técnico y profesional del manual.
- [ ] Crear un módulo nuevo solo si el contenido no encaja sin duplicación en los existentes.
- [ ] No copiar programación interna, comandos AT/APN/servidor ni instrucciones específicas de un modelo como procedimiento universal.
- [ ] Incorporar tablas y listas con estructura accesible; normalizar unidades y aclarar límites de aplicabilidad.
- [ ] Registrar en checkpoint y changelog cada lote de cambios y su trazabilidad al documento, sección y página.

### Fase 4 — Auditoría y corrección visual de imágenes
- [ ] Cruzar `docx_image_context.tsv` e `inventario_medios_fuentes.tsv` con assets y referencias HTML; deduplicar por hash, no por nombre.
- [ ] Revisar manualmente cada grupo de imágenes en M1–M11: contexto, orden, proporción, nitidez, leyendas, alt, anchura renderizada y comportamiento móvil/escritorio.
- [ ] Corregir específicamente el grupo de testigos del tablero: Check Engine y EPC deben quedar alineados en una composición compacta; el contenedor no debe imponer `width:max-content`, ancho fijo ni scroll horizontal al documento.
- [ ] Auditar todos los grupos dentro de `.image-sequence`, `.inspection-image-pair` y otros contenedores de imágenes. El scroll interno solo se permite cuando la legibilidad requiere conservar el tamaño de las imágenes y está claramente indicado.
- [ ] Crear mockups de composición antes de alterar grupos ambiguos; aprobar por inspección visual y capturas a 390 px, 768 px y escritorio.

### Fase 5 — QA y cierre
- [ ] Ejecutar navegación, teclado, responsive, axe y revisión visual de cada módulo afectado.
- [ ] Verificar que no exista overflow horizontal del documento; distinguirlo del scroll interno deliberado y accesible.
- [ ] Comprobar enlaces, rutas y carga de imágenes; revisar consola y red.
- [ ] Confirmar despliegue Pages y mantener `main` intacta.
- [ ] Cerrar la tarea solo cuando no queden omisiones confirmadas y todas las pruebas pasen.

## Avance registrado en esta ejecución
- Se verificó directamente el árbol GitHub recursivo: existen los siete DOCX, el PDF consolidado y el workflow de extracción.
- El workflow publica `fuentes-extraidas` y `fuentes-texto-trazabilidad`; el script `auditar_paridad_word_html.py` produce `word_html_parity.tsv` y `word_html_parity.md`, pero actualmente compara solo M1–M10. La fase 2 debe ampliar la cobertura a M11.
- Se modificó M3 para colocar la lámina compacta de testigos y EPC en una cuadrícula de dos columnas responsiva, con anchos mínimos controlados y sin desbordamiento del documento. Commits: M3 `60508e6404a8f1fff529f1fde833f19d87be9b87`; CSS `6f8d690e72730cecb51a053bfe5b1ddce5856c5d`. QA visual aún pendiente.
- El contenido de M3/M8/M9/M2 ya tiene integraciones parciales documentadas en checkpoint; no se considerarán terminadas hasta completar la matriz de paridad de las siete partes.


## Registro de ejecución — lote 1 (2026-12-03)
La migración editorial ya está en marcha; no se limita a la auditoría. Se recuperó el artefacto de extracción con los siete TXT Word y el TXT del PDF consolidado, además del informe de paridad de 1,649 bloques. El informe sirve para localizar candidatos, no para copiar automáticamente.

Cambios integrados en la rama de trabajo:
- **M1 §1.4:** glosario operativo procedente de Parte I.
- **M2 §2.1:** introducción temática de Sistemas GPS, separada del propósito general del manual.
- **M5, probador de línea:** diferencias entre probadores digitales e incandescentes, limitaciones, confirmación con multímetro y precauciones para circuitos electrónicos, airbags y redes multiplexadas. Fuente: Parte I.
- **M8 §8.3:** diagnóstico de relé con zumbido/vibración y criterios de revisión de periféricos. Fuente: Parte VII.

Cada módulo modificado tiene respaldo previo en `documentos/gestion/respaldo_previo/`. La QA automatizada del lote sigue pendiente; run 47194816151 en curso y run 47188744038 requiere análisis por FAILURE. Las fases 1–3 permanecen abiertas hasta cotejar todos los bloques, verificar la extracción contra HEAD y completar los lotes restantes.


## Registro de ejecución — lote 2A: preparación logística M3 (2026-12-03)
- [x] Verificar el blob SHA de `Manual Borrador_parte II.docx` en HEAD y en el commit de extracción; ambos coinciden: `ca4b40a7f713224b93b77fc8923445afa6a94cf0`.
- [x] Auditar M3 §3.1.1 y registrar que el inventario anterior estaba resumido y omitía elementos explícitos.
- [x] Respaldar `modulos/modulo3.html` mediante blob exacto no versionado: `b5ca13a6aeabb855b3dc97d49d4b828f883c3d5e`.
- [x] Incorporar el inventario logístico en lista semántica, sin añadir especificaciones ni pasos de conexión.
- [ ] Comparar diff contra respaldo y ejecutar Code Review.
- [ ] QA responsive, navegación/teclado, axe y Pages; inspeccionar a 390/768/1366 px.
- [ ] Continuar con las siguientes omisiones confirmadas de Parte II.


## Registro de auditoría — lote 2B: Pelacables M5 (2026-12-03)
- [x] Verificar el SHA de Parte II Word en HEAD y commit de extracción.
- [x] Auditar M5 §5.1: el módulo ya comprueba daños visibles en filamentos; falta el criterio de conservación máxima.
- [x] Definir cambio mínimo: una frase en «Uso correcto».
- [ ] Respaldar M5 e implementar.
- [ ] Code Review y QA automatizado.


## Registro de ejecución — lote 2B: Pelacables M5 (2026-12-03)
- [x] Respaldo exacto de M5: blob no versionado `39bad30c222eb50c0d88bf0ac4eb93311733e5bf`.
- [x] Añadir el criterio fuente de conservación de filamentos, especialmente en líneas de alimentación y tierra.
- [x] Mantener el cambio en una sola viñeta, sin modificar el resto de la sección.
- [ ] Code Review y QA automatizado; no cerrar hasta PASS.


## Registro de ejecución — lote 2C: protección de líneas al cortar (2026-12-03)
- [x] Auditar M5 «Navaja o cúter» frente a Parte II Word.
- [x] Respaldar M5: blob no versionado `bcdc94bfa4cc3b16a44b3e4d23cceb333d5ea9e6`.
- [x] Añadir una viñeta para evitar dañar líneas CAN, fibra óptica y coaxial al cortar recubrimientos.
- [ ] Code Review y QA automatizado.


## Validación de lotes editoriales 2A y 2B — 2026-12-03
- [x] Lote 2A M3: preparación logística, inventario verificable y condición de kit completo; QA PASS en run 47197732692.
- [x] Lote 2B M5: conservación de filamentos en líneas de alimentación y tierra; QA PASS en run 47197732692.
- [ ] Lote 2C M5: protección de líneas CAN, fibra óptica y coaxial al cortar; integrado después del commit probado, QA pendiente.


## Ajuste editorial M3 lote 2A
- [x] Inspección visual de capturas M3 a 390 y 1366 px: lista semántica correcta, sin overflow.
- [x] Eliminar un párrafo redundante previo a la instrucción de kit completo; conservar instrucción y ocho elementos.
- [ ] Repetir QA después del ajuste.


## Auditoría visual de grupos — fase automatizada (2026-12-03)
- [x] QA M1–M11 a 390/1366 px: cero overflow del documento, imágenes rotas, alt ausentes o errores JS.
- [x] Check Engine/EPC M3: composición compacta y sin scroll horizontal, con dimensiones responsive correctas.
- [x] Secuencias M2/M3/M4/M5/M7: regiones etiquetadas e indicaciones de scroll.
- [ ] Revisión visual manual de cada grupo y justificación de scroll interno. El plan permanece abierto.


## Validación final de lotes 2A–2C (2026-12-03)
- [x] Lote 2A M3 preparación logística: PASS, run 47197732692 y revalidación 47198693799.
- [x] Lote 2B M5 conservación de filamentos: PASS, run 47197732692 y revalidación 47198693799.
- [x] Lote 2C M5 precaución CAN/fibra/coax: PASS, run 47198210320 y revalidación 47198693799.
- [x] Limpieza M3 §3.1.1, eliminación de párrafo repetido: PASS, run 47198693799.
- [ ] Revisión visual manual de grupos M1–M11.


## Registro de ejecución — M4 §4.2 empalmes y encintado (2026-12-03)
- [x] Verificar SHA de Parte IV Word en HEAD y commit de extracción.
- [x] Respaldar M4 y auditar 4.2.
- [x] Reestructurar el contenido con encabezados, párrafos y listas semánticas.
- [x] Incorporar uso del Wester Short para extensión del arnés y pulsador SOS.
- [x] Sustituir medida 4–5 cm no respaldada por longitud necesaria, siguiendo Parte II.
- [ ] Revisar diff y ejecutar QA.
- [ ] Mantener detalles de empalme T por calibre pendientes de validación técnica.


## Auditoría M4 §4.3 — terminales remachables
- [x] Comparar M4 con Parte IV.
- [x] Confirmar que las recomendaciones generales de crimpado, terminales de anillo/horquilla, chasis y batería ya están presentes.
- [x] Identificar como bloqueados el pinout blanco/café 85/30, expansión de terminal con probador y modificación de terminal redonda.
- [ ] Obtener validación técnica específica.
- [ ] Estructurar HTML semántico solo para contenido aprobado.


## Validación M4 §4.2 — 2026-12-03
- [x] Estructurar Wester Short, empalme T y encintado con HTML semántico.
- [x] Añadir uso del Wester Short para extender arnés y conectar pulsador SOS.
- [x] Sustituir medida 4–5 cm no respaldada por longitud necesaria.
- [x] Preservar corte mecánico sin espacio y cobertura con guarda de goma.
- [x] QA run 47200306280: 69/69 PASS; navegación y axe-core SUCCESS.
- [ ] M4 §4.3 sigue pendiente de validación técnica para instrucciones específicas.


## Auditoría Partes V–VI — métodos de apagado remoto
- [x] Comparar fuente con M7 §7.5.
- [x] Confirmar cobertura general de riesgos y condiciones de detención.
- [x] Bloquear procedimientos de corte específicos para migración general hasta aprobación por modelo.
- [ ] Continuar con bloques no condicionados por pinouts ni cortes específicos.


## Lote 2D — desarmadores (2026-12-03)
- [x] Comparar M5 §5.1 con Parte II.
- [x] Aclarar que los desarmadores planos se usan solo cuando el diseño lo permite.
- [x] Priorizar herramientas plásticas para liberar clips de presión y actualizar la identificación de clips ocultos.
- [ ] Code Review y QA.


## Reconciliación complementaria — Parte I / GV58LAU (2026-12-05)
- Se revisó el único candidato marcado `POSIBLE_OMISION` en `word_html_parity.tsv`: la tabla 4 de Parte I registra «Rojo | Positivo 8–32 Voltios» dentro del apartado GV58LAU. M2 ya incluía el conductor rojo como positivo, pero omitía el rango en texto.
- Se integró el rango en M2 con verificación de etiqueta/ficha técnica de la revisión exacta. La fuente presenta una inconsistencia editorial: el párrafo que introduce la tabla escribe «GV50Lau», aunque el encabezado/contexto es GV58LAU. La discrepancia no se corrige por inferencia.
- Respaldo M2 blob `0273c2f491102fe0b8b45c172f0004f8bc6d76e1`; auditoría/plan específicos creados. QA visual y confirmación OEM pendientes.


## Reconciliación textual — Parte II V.6–V.8 (2026-12-05)
- La revisión directa de M3 confirma que el texto fuente de V.6 (testigos), V.7 (funciones eléctricas) y V.8 (aspectos/funcionalidades) ya está cubierto en el bloque previo a §3.1.7. No se añade texto duplicado.
- Se detectan duplicados de medios en la fuente por SHA-256: image27=image29 e image28=image30. La auditoría visual se mantiene como fase separada; no se sustituye ni duplica ningún asset sin cotejo.


## Reordenamiento obligatorio — migración integral antes de auditoría editorial/visual (2026-12-06)
- Se establece el alcance ampliado a los 14 archivos PDF/DOCX presentes en `documentos/fuentes/`, incluidos los dos PDF históricos, el PDF consolidado y los manuales GPS Tracker ST y Dashcam JC371.
- La secuencia ahora es: (1) migrar contenido de todas las fuentes, (2) verificar integridad y trazabilidad fuente→manual, (3) solo entonces iniciar la auditoría/editoría comparativa de texto, imágenes y aspecto visual, (4) corregir diferencias y validar.
- La auditoría visual global de cierre no debe adelantarse a la migración. La inspección puntual necesaria para incorporar una figura correctamente sí forma parte de la migración.
- Ninguna fuente histórica se descarta por nombre/ubicación: comparar primero y registrar duplicidad/obsolescencia con evidencia.
- Referencia detallada e inventario/hash: `Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md`.
- Estado: migración integral ABIERTA. No se declara paridad completa.


## Ajuste de publicación de M12 — concurrencia Git (2026-12-06)
- Se detectó un rechazo non-fast-forward al publicar el commit generado por `integrar_dashcam_jc371.py` durante una ejecución con cambios remotos concurrentes.
- Se modifica el integrador para sincronizar mediante `git pull --rebase` antes del push y reintentar de forma acotada. No se relajan validaciones ni se omite contenido.
- Pendiente: confirmar ejecución exitosa, commit M12 y ausencia de pérdida de cambios concurrentes.


## Corrección del proceso de extracción y comparación de fuentes (2026-12-06)
- El comparador anterior omitía las partes Word II–VI por no retirar el marcador `[PARRAFO N]`; el resultado de 35 bloques no era cobertura suficiente.
- Los dos PDF históricos estaban excluidos porque el extractor solo recorría el directorio raíz de fuentes.
- Se actualizan los cuatro scripts para recorrer subdirectorios, conservar nombres únicos, mapear todos los medios y comparar todos los TXT PDF/DOCX con los marcadores eliminados.
- Próximo paso: ejecutar workflow y comprobar presencia de 14 archivos de texto fuente, resumen de paridad por archivo, inventario de medios y OCR por página. Los estados automáticos siguen siendo candidatos que requieren cotejo humano.


## Dashcam / GPS Tracker — cotejo de medios PDF únicos (2026-12-06)
- Se identificó un recurso único incrustado en página 15 del PDF Dashcam; pendiente inspección y posible integración.
- El integrador M12 actual procesa DOCX, no PDF. El bloque de consideraciones finales se considera texto editorial provisional hasta cotejarlo con el medio PDF.
- Workflow actualizado para publicar los medios PDF únicos de ST/Dashcam de forma selectiva.
- M12 recibe los encabezados fuente faltantes para conservar la jerarquía 01–06 y las subsecciones 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento.


## Medios PDF exclusivos de manuales de dispositivo — actualización 2026-12-06
- El inventario corregido de ST-907 y Dashcam contiene 43 medios PDF únicos (38 Dashcam y 5 ST-907).
- Se integra la fotografía interna del ST-907 cuando se confirme la ejecución del integrador; se omiten logo, imagen negra sin información y formulario manuscrito ya representado por la plantilla sin datos.
- Los 38 medios PDF Dashcam deben compararse con los medios Word y las imágenes actuales de M12. La cobertura no se da por cerrada solo por tener 29 referencias HTML.
- El integrador M12 debe preservar la jerarquía de secciones fuente 01–06 y sus subsecciones en cada regeneración.


## Cierre de lote — GPS Tracker ST y Dashcam JC371 (2026-12-06)
- Se cierra la migración de texto y medios de los dos manuales de dispositivo: M11 y M12.
- Evidencia: extracción/integración run `47674695819` SUCCESS; Pages build/deploy run `47674857613` SUCCESS; commits M11 `0472e663a16711a89f550e21023afbfdd470a45d` y M12 `e492fe9ab3497bdeefd7510997113395890f898f`.
- M12 cubre los 28 medios técnicos únicos PDF; se excluyen justificadamente dos logos y ocho recursos negros/transparentes sin contenido. Consideraciones finales PDF p.15 integradas.
- M11 integra la fotografía interna ST-907 y mantiene diagrama, tabla de pines, registro R2 y prueba limitada a ubicación.
- Siguiente lote: revisar fuentes generales e históricas y resolver candidatos de omisión reales. No comenzar todavía la auditoría/editoría visual global.


## Lote siguiente — PDF páginas 41–42 y 67–73
- Se abre cotejo de 14 medios PDF únicos en M4/M7. La revisión debe determinar correspondencia exacta con medios Word/HTML y registrar recursos decorativos o no autorizados sin insertarlos.
- Se priorizan el contexto de tendido del arnés, la referencia Ford Territory 2025, el rótulo Yamaha WR155/QR y las figuras de señal Shock/CDI.
- Los ejemplos de corte/relé se mantienen limitados a la fuente/modelo y no se transforman en procedimientos universales.


## Lote de medios PDF M4/M7 — revisión preliminar
- 14 medios únicos de pp.41–42 y 67–73 extraídos. Posibles faltantes: diagrama de ubicaciones p.41 y fotografía de ruta de cableado p.42.
- Los demás recursos relevantes se corresponden visualmente con figuras actuales de M7; se añade el rótulo Yamaha WR155 como contexto, no como procedimiento universal.
- Cuatro recursos negros pendientes de cotejo contra el render original de la página.


## PDF p.115 — diagnóstico externo M8 (2026-12-06)
- Se añadió a M8 el desarrollo de batería descargada, terminales defectuosas, batería dañada y compresión/sincronización, manteniendo la medición en reposo sin desconectar batería y la derivación fuera del alcance GPS.
- Backup M8: 9253ec5865d662d2ad2ae57d55162f21aef7c125; nueva versión preparada: 8e2760edec760546ff3ef772affdaad57bae9bb1.

## PDF consolidado — lote M4/M7 pp.41–73
- Se preparó integración reproducible para añadir texto e imágenes de extensión/tendido del arnés (M4), contextos Yamaha WR155/Italika DM150 y QR de video (M7).
- Artefactos de medios y renders revisados; publicación final pendiente del workflow de integración.


## Corrección QR y lote histórico (2026-12-06)
- El recorte QR de Yamaha fue corregido en el integrador tras detectar que la primera ejecución seleccionó la fotografía; falta confirmar el nuevo PNG.
- Se añade el artefacto selectivo de 37 medios PDF históricos (11 + 26) para su cotejo.
- QA automatizada de base: navegación PASS, accesibilidad FAIL (4 violaciones) y responsive FAIL (24 incidencias). Repetir tras la corrección y antes de auditoría visual global.


## Estado de ejecución del lote M4/M7 e históricos (2026-12-06)
- El primer run del script corregido falló al registrar las dimensiones del QR por una variable residual; el script ya está corregido.
- El artefacto de 37 medios históricos no se publicó en ese run; permanece pendiente de repetición.


## Actualización de trazabilidad PDF M4/M7 e históricos (2026-12-06)
- M7: se añadió el rótulo de procedencia del manual de usuario Ford Territory 2025 junto a F29. Se registra diferencia de orden entre PDF (F29→RY02) y Word/M7 (RY02→F29) para auditoría visual.
- Histórico: el primer artefacto registró 37 filas pero publicó 36 archivos por colisión de nombre entre ambos documentos; el workflow se corrigió con prefijos exactos y control de unicidad.


## Comparación cruzada de medios — siguiente etapa
- Se preparan 221 medios Word verificados, 10 formatos no estándar y assets actuales de M1–M12 para compararlos con los 37 medios PDF históricos.
- Los recursos no estándar (8 WDP, 2 WMF/EMF) requieren inspección/conversión antes de declararlos cubiertos.


## Actualización de continuidad — 2026-12-06

Se completaron tres migraciones textuales adicionales:
- Parte VII → M4 §4.4.5 (limpieza del área de estacionamiento).
- Parte VII → M4 §4.4.2 (puesta en marcha del GPS, sin secuencia LED universal).
- PDF consolidado → M8 §8.1.2 (confirmación de bloqueo activo con Monitoreo y solicitudes autorizadas).

Se inicia la clasificación de formatos físicos de fusibles de Parte VII en M7. La tabla de colores/amperajes de la fuente no se incorporará como regla general, porque las cargas protegidas dependen del vehículo y del estándar utilizado.

El cotejo de medios Word arroja 221 imágenes únicas frente a 170 recursos actuales: 18 coincidencias exactas por hash, 133 coincidencias perceptuales preliminares y 88 candidatos que requieren revisión visual/contextual. El pHash es solo una preselección; no equivale a declarar una omisión.

**Próxima etapa:** implementar la lista de formatos de fusibles y continuar el lote A del cotejo visual (Partes VII y VI). La migración de contenido y medios no está cerrada.


## Cierre del cotejo inicial de medios y siguiente etapa — 2026-12-06

La comparación de medios Word quedó clasificada: 221 imágenes únicas fuente; 133 coincidencias perceptuales con recursos actuales; 88 candidatos sin coincidencia cercana revisados y clasificados. No se añadieron imágenes redundantes ni se eliminaron recursos. Los casos específicos de modelo, interfaz antigua y privacidad permanecen documentados.

Se completaron cinco migraciones textuales en esta continuidad (M4 §4.4.5, M4 §4.4.2, M8 §8.1.2 y dos apartados de M7 sobre fusibles). La migración integral no está cerrada.

**Siguiente etapa:** continuar el triage textual del PDF consolidado y Partes I–VII; contrastar cada bloque con la cobertura actual, registrar omisiones reales y migrarlas con respaldo, Code Review y pruebas. La QA responsive conserva un fallo previo de 32 incidencias; HTML5, axe-core y navegación/teclado pasan.


## Candidato pendiente de validación — GV50LAU

Antes de seguir migrando modelos, validar si GV50LAU permanece en inventario/servicio. Si está vigente, migrar su pinout en una subsección independiente y condicionada a la versión; si está descontinuado, registrar su exclusión o referencia histórica. No publicar instrucciones de conexión sin confirmación OEM.


## Parte I — triage completado

Los 52 candidatos vigentes de Parte I quedaron revisados. La única omisión confirmada ya se migró a M10 («Datos de instalación»). Se mantienen dos validaciones técnicas sin migrar: GV50Lau/GV50LAU frente a GV58LAU y la explicación del diodo LED interno de probadores digitales. No se inventa contenido para el encabezado de unidades obsoletas que no tiene desarrollo fuente.


## Parte III — triage textual completado

Los 91 candidatos textuales quedaron clasificados: 85 cubiertos/sin contenido independiente, cuatro migrados y dos retenidos por conflicto con precauciones técnicas. Se mantiene pendiente la revisión visual de 13 medios originales de Parte III y la validación Beta.


## Parte III — medios originales

Se abre `MAN-PARTE-III-MEDIA-001` para inspeccionar 13 candidatos sin coincidencia perceptual cercana. La extracción selectiva preserva bytes, hash y contexto; no se declarará paridad visual hasta comparar las figuras con los assets actuales y revisar su ubicación.


## Parte III — integración de 11 medios originales

La inspección visual determinó 11 imágenes independientes para integrar en M2, M3 y M7 y dos equivalencias visuales que no deben duplicarse. Se conserva la extracción original con hashes y contexto. La integración y su validación Beta siguen pendientes.


## Parte III — integración visual

La integración de 11 imágenes originales quedó en el commit `6c3e22b9a7f8c396059b6075209b9791570941b0`; workflow run `47740334163` terminó con success. Queda pendiente la aceptación visual manual/Beta en móvil y escritorio.
