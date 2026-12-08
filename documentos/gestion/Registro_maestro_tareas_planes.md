# Registro maestro unificado — tareas y planes de implementación del Manual

- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main` — no modificar.
- Alcance: reestructuración documental. No comparar tareas con el código ni modificar código, HTML, CSS, JavaScript, assets o funcionalidades.
- Este documento será la fuente operativa central. Los documentos individuales de tareas y planes se consideran fuentes de requisitos que deben converger aquí.
- No se mostrarán estados de tarea (pendiente, completa, bloqueada, en curso ni equivalentes), porcentajes de avance ni casillas de verificación.
- La ausencia de un estado no significa que una tarea esté realizada. Cada tarea se expresa mediante alcance, requisitos, dependencias, criterios de aceptación y decisiones que deben consultarse.
- Las tareas equivalentes se fusionan en una sola ficha, conservando todos los requisitos no contradictorios y todas las referencias de origen.
- Cuando dos fuentes se contradigan, no se fusionan las instrucciones incompatibles ni se elige una por antigüedad o conveniencia: se registra una consulta de decisión previa a implementación, con ambas formulaciones, sus fuentes y el impacto de cada alternativa.
- Las auditorías se utilizarán como fuente de hallazgos y requisitos durante la consolidación; sus archivos se retirarán después de trasladar al registro maestro la información necesaria para no perder trazabilidad.
- No se realizará una comparación con el código para decidir qué tareas sobreviven, convergen o se eliminan. La unidad de trabajo es el requisito documental.

## Método de convergencia

Cada ficha unificada debe contener:
1. Identificador principal y todos los identificadores equivalentes.
2. Objetivo y resultado documental esperado.
3. Alcance funcional/editorial solicitado.
4. Requisitos completos, sin duplicados.
5. Fuentes Word/PDF, referencias, imágenes, módulos o apartados relacionados.
6. Dependencias y condiciones previas.
7. Criterios de aceptación verificables.
8. Consultas de decisión cuando existan contradicciones.
9. Referencias a los documentos de origen que se integraron.

## Registro de consultas previas a implementación

Una consulta se registra cuando las fuentes presentan instrucciones incompatibles, distinto alcance para el mismo elemento, criterios técnicos divergentes o una instrucción cuya aplicación depende de una aprobación externa. La ficha debe exponer las alternativas sin escoger una. La implementación solo podrá definirse después de que el responsable responda la consulta.

---

## Inventario y convergencia documental

La rama contiene registros de tareas numerados, documentos de planes de implementación, planes temáticos y auditorías. La consolidación debe recorrerlos por familias y por requisito, no limitarse a enlazarlos ni a copiar estados históricos.

### Familias de trabajo para unificar

- **Paridad y migración de fuentes:** MAN-CONTENT-PARITY, MAN-PARIDAD, MAN-PDF, MAN-WORD-MIGRATION, MAN-HISTORICAL-PDF-MIGRATION y MAN-ELECTRICAL-CONTENT.
- **Correcciones de contenido y exactitud técnica:** MAN-CORR-A/B/C, MAN-M2, MAN-M3, MAN-M4, MAN-M5, MAN-M7 y MAN-PARTE-III/IV/V/VI/VII.
- **Experiencia de usuario, arquitectura y navegación:** MAN-UX, MAN-UX-NAV, MAN-UX-SEM, MAN-UX-EDITORIAL y planes de módulos.
- **Diseño adaptable, estilos y rendimiento:** MAN-UX-RESP, MAN-UX-CSS, MAN-UX-PERF y planes de alineación/flujo visual.
- **Accesibilidad y comportamiento interactivo:** MAN-UX-A11Y, acordeones, teclado, foco, navegación e índice.
- **Imágenes, medios y recursos gráficos:** MAN-IMG, MAN-MEDIA, MAN-DOCX-MEDIA, QR, videos, agrupación, orden y validación de recursos.
- **Calidad y pruebas:** MAN-QA, Plan_QA, pruebas visuales/funcionales, responsive, Beta y validaciones específicas por módulo.
- **Documentación transversal y gestión:** arquitectura, checkpoints, planes generales y migración integral.

La agrupación anterior es una taxonomía inicial por identificadores y nombres de archivo. Cada documento fuente debe revisarse para incorporar sus requisitos concretos a las fichas temáticas; el nombre del archivo por sí solo no sustituye esa lectura.

## Fichas unificadas y consultas

## 1. Estado real de GitHub al consolidar

| Referencia | Estado |
|---|---|
| Rama de trabajo | Existe: `redesign/manual-ux-2026-11-30` |
| HEAD previo a esta consolidación | `1bc634a44fe08e6534dcec28cd1efcc4741e617c` |
| Commit previo | `fix: align M3 battery figures with source sequence [parity-only]` |
| Rama base `main` | `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; sin cambios en esta sesión |
| README | En la raíz existe `README.txt`; no existe `README.md` |
| Checkpoint | `documentos/gestion/checkpoint.md`; último checkpoint previo al HEAD actual: C12 inicio, HEAD previo `5c0571d1d9e999e7c2a1014e13bde086c80f0cd1` |
| Diferencia checkpoint/HEAD | El HEAD avanzó con C12: reordenamiento de figuras de baterías M3, CSS responsive y workflow/QA dedicado; los registros de tareas y checkpoint no reflejaban aún ese commit |

## 2. Registro activo unificado

### MAN-CORR-A06 — galerías y videos M7
- Evidencia histórica: se retiró una figura compuesta duplicada Lock/Unlock, se conservaron los iconos individuales, se ajustaron galerías responsive y se añadió fallback a seis iframes. real: probar reproducción de los cuatro videos externos con conexión real y validar el sitio desplegado. Los mockups focalizados no equivalen a render integrado.
- Referencias: `Auditoria_MAN-CORR-A06.md`, `Plan_MAN-CORR-A06.md`, checkpoint A06.

### MAN-CORR-B01 — competencias M1
- Evidencia histórica: restauración de siete competencias desde PDF/DOCX.: cotejo final de la versión actual y QA de contenido/visual; no asumir cierre solo por el registro histórico.
- Referencias: `Auditoria_MAN-CORR-B01.md`, `Plan_MAN-CORR-B01.md`.

### MAN-CORR-B02 — definiciones M1
- Evidencia histórica: 14 definiciones restauradas y tabla responsive.: revalidar trazabilidad y presentación en HEAD actual.
- Referencias: `Auditoria_MAN-CORR-B02.md`, `Plan_MAN-CORR-B02.md`.

### MAN-CORR-B03 — terminología GNSS
- Conflicto: la propuesta de terminología y el respaldo de fuente/norma no permiten una modificación inequívoca sin decisión técnica.
- Acción: conservar el texto actual hasta recibir decisión explícita; no resolver por inferencia.
- Referencias: `Auditoria_MAN-CORR-B03.md`, `Plan_MAN-CORR-B03.md`, `Decision_GNSS_B03.md`.

### MAN-CORR-B04 — trazabilidad M1 §1.2
- Conflicto: matriz de trazabilidad y criterio de aprobación técnica requieren resolución del responsable.
- Acción: no cambiar contenido sujeto a aprobación.
- Referencias: `Auditoria_MAN-CORR-B04.md`, `Plan_MAN-CORR-B04.md`.

### MAN-CORR-B05 — alternador
- Conflicto: la fuente PDF/DOCX no permite determinar por sí sola el criterio definitivo.
- Acción: mantener el contenido vigente hasta aprobación.
- Referencias: `Auditoria_MAN-CORR-B05.md`, `Plan_MAN-CORR-B05.md`, `Decision_Alternador_B05.md`.

### MAN-CORR-C05 — medios de periféricos M2
- Evidencia histórica: 14 medios originales integrados en seis galerías; QA focalizado M2 en ocho anchos y navegación/teclado 230/230 PASS.: revalidar el estado actual si se modifica contenido/estilo relacionado; no extrapolar el PASS M2 a QA global.
- Referencias: `Auditoria_MAN-CORR-C05.md`, `Plan_MAN-CORR-C05.md`, manifiesto de medios.

### MAN-CORR-C06 — fidelidad textual periféricos M2
- Evidencia histórica: ajustes de antena, micrófono, parlante y temperatura; buzzer/nivel combustible conservados.: el registro indica QA focalizado previo PASS, pero revalidar contra HEAD actual antes de cerrar administrativamente.
- Dependencia: CAN/LIN/BCM permanece sin fuente directa/aprobación; no modificar.
- Referencias: `Auditoria_MAN-CORR-C06.md`, `Plan_MAN-CORR-C06.md`.

### MAN-CORR-C07 — «Configuración de instalación estándar»
- No se localizó respaldo directo para medir ubicación oculta del GPS antes de cortar, cortar conductores no usados en diagonal ni reservar cable para futuras expansiones.
- La fuente sí respalda identificar funciones y aislar conductores no utilizados, y dimensionar cable según recorrido/puntos definidos.
- Acción: conservar íntegro el bloque actual hasta aprobación escrita o fuente verificable. No eliminar ni reescribir por ausencia de evidencia.
- Referencias: `Auditoria_MAN-CORR-C07.md`, `Plan_MAN-CORR-C07.md`, BLK-005.

### MAN-CORR-C08 — sticky M2
- Evidencia histórica: QA Chromium 8/8 y gap 31–32 px en viewports móviles/tablet.: conservar evidencia y revalidar si cambia el selector compartido; no asumir QA global.
- Referencias: `Auditoria_MAN-CORR-C08.md`, `Plan_MAN-CORR-C08.md`.

### MAN-CORR-C09 — offset sticky h1–h4
- Evidencia histórica: QA M1–M12, 24 páginas, 448 encabezados, gap mínimo 31 px; evidencia M11 focus.overlap=false.: revalidación después de cambios posteriores en módulos/estilos.
- Referencias: `Auditoria_MAN-CORR-C09.md`, `Plan_MAN-CORR-C09.md`.

### MAN-CORR-C10 — pin 87a / ST-907 M11
- Evidencia histórica: alt y pie identifican pin 87a como cable azul; literal \n retirado; QA M11 4/4.
- BLK-006: la fuente no confirma que pin 87a no se utilice. No cambiar tabla ni advertencia sin ficha OEM o aprobación escrita.
- Referencias: `Auditoria_MAN-CORR-C10.md`, `Plan_MAN-CORR-C10.md`.

### MAN-CORR-C11 — estructura/figuras M12 JC371
- Evidencia histórica: estructura, tablas, LED, marcadores, pares de fotos, figura celular y accesibilidad corregidos; QA final 390/768/1366 y repetición de axe/scroll LED no deben presumirse aprobados hasta localizar el resultado final.
- Próximo paso: ejecutar/revisar Chromium M12 a 390/768/1366; confirmar tabla LED con ancho mínimo 760 px y scroll interno; repetir axe.
- Referencias: `Auditoria_MAN-CORR-C11.md`, `Plan_MAN-CORR-C11.md`.

### MAN-CORR-C12 — secuencia de figuras de batería M3
- HEAD contiene el orden corregido: diagramas serie→paralelo y después fotografía compuesta serie izquierda/paralelo derecha; CSS responsive y workflow Chromium específico.
- Run 47987599617, job 147211756054: FAIL en 390/768/1366, tres incidencias. Artifact `qa-m3-battery-sequence-331`, ID 16135162528. El log resumido no expone los detalles por viewport; revisar `report.json` y capturas antes de atribuir causa.
- El QA visual global del mismo run también falló; el job Chromium M2, navegación/teclado, M12, sticky M1–M12 y axe-core finalizaron SUCCESS.
- HTML5 run 47987599565 SUCCESS; CSS run 47987599621 SUCCESS; render M11 run 47987599619 SUCCESS.
- Próximo paso: descargar/revisar artifact 16135162528, identificar las tres aserciones fallidas y registrar causa. Esta sesión no autoriza modificar código, por lo que cualquier corrección deberá quedar para una sesión de implementación.
- Referencias: `Auditoria_MAN-CORR-C12.md`, `Plan_MAN-CORR-C12.md`.

### MAN-CONTENT-PARITY-PART-III-001 — advertencia de batería
- El plan exige mantener el mandato de no desconectar la batería, describir riesgos como dependientes del modelo y no generalizar el ejemplo Honda.
- Contradicción potencial: existe contenido de advertencia en M3 y también un plan de inserción/ajuste; comparar texto actual, fuente y aprobación antes de ejecutar. No duplicar advertencias.
- Referencia: `Plan_MAN-CONTENT-PARITY-PART-III-001-BATERIA.md`.

## 3. Decisiones administrativas pendientes

1. B03: criterio final de terminología GNSS.
2. B04: aprobación de la matriz de trazabilidad M1 §1.2.
3. B05: criterio de alternador ante diferencias PDF/DOCX.
4. C07 / BLK-005: aprobación/fuente para las tres instrucciones de «Configuración de instalación estándar».
5. C06: aprobación/fuente directa para el bloque CAN/LIN/BCM.
6. C10 / BLK-006: confirmar si pin 87a debe permanecer sin uso.
7. Parte III: confirmar el alcance y ubicación final de la advertencia de batería para evitar duplicación y mantener el criterio técnico.

## 4. Backlog heredado y planes previos

Los archivos de gestión contienen un volumen amplio de planes heredados (MAN-ELECTRICAL-CONTENT-102 lotes, MAN-UX-*, MAN-SRC-*, migración PDF/Word, medios, accesibilidad, responsive, contenido por partes y planes de implementación antiguos). No se deben borrar ni considerar completados por el solo hecho de que exista un plan o checkpoint.

Regla de migración:
- Cada elemento heredado debe incorporarse a este registro por ID único, con archivo/artefacto afectado, fuente, estado comprobado, evidencia QA y siguiente acción.
- Los planes sin tarea enlazada se incorporan como tareas nuevas pendientes de clasificación.
- Los IDs duplicados o planes que discrepen del HTML actual se marcan como DECISIÓN ADMINISTRATIVA PENDIENTE.
- Los registros históricos permanecen como evidencia; este documento pasa a ser la única lista operativa. No seguir agregando tareas a los archivos numerados antiguos.
- No se ha certificado aún una migración línea por línea de todos los 67 registros numerados de tareas y todos los planes. Esa cobertura es una actividad pendiente explícita, no se declara terminada.

## 5. Pruebas Beta manuales pendientes

Todas las pruebas Beta se reinician administrativamente como pendientes. Ejecutar sobre la versión desplegada, no solo sobre mockups/CI:
- Portada, navegación, responsive y overflow M1–M12 en dispositivos reales.
- Revisión visual de títulos, tablas, avisos, imágenes, diagramas, pies y secuencia respecto a fuentes.
- Navegación por índice, enlaces profundos, acordeones, foco y teclado.
- M7: reproducción real de los cuatro videos externos.
- M11: carga/zoom/legibilidad de figura ST-907 y tabla de pines; confirmar ausencia de visor PDF.
- M12: cotejo integral de 18 secciones, 29 figuras/28 WebP únicas, responsive, navegación y lector de pantalla.
- M5: instrucciones de herramientas y protección frente a humedad/vibración/corrosión.
- M2: validar pines 4, 5, 7, 12, 15 y 16 contra revisión física/ficha vigente del GV300.
- M3/M8/M10/M11/M12: lector de pantalla y tablas accesibles en dispositivos/navegadores reales.
- Extracción PDF/DOCX: confirmar orden texto/tabla/imagen, OCR cuando corresponda, figuras independientes, sin páginas completas ni metatexto editorial.
- Registrar navegador, sistema, dispositivo, versión/commit desplegado, fecha, responsable y evidencia por prueba.

## 6. Protocolo de actualización del registro maestro

1. Auditar código actual antes de cambiar estado.
2. Identificar fuente primaria y alcance exacto.
3. Registrar resultado verificable y evidencia.
4. Ejecutar QA correspondiente y distinguir focalizado de global.
5. Si hay contradicción, no elegir por inferencia: crear decisión administrativa pendiente.
6. Actualizar este archivo, `Pruebas_Beta_Manual.md`, `CHANGESLOGS.md` y `checkpoint.md` en el mismo commit documental.
7. No marcar como cumplida una tarea por evidencia histórica no revalidada.
