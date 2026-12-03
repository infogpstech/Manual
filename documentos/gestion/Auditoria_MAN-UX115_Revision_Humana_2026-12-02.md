# Auditoría humana de paridad documental — MAN-UX115

- Fecha: 2026-12-02.
- Repositorio: `infogpstech/Manual`.
- Rama auditada: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `ab3060440209e3b320ce9d172728fbef0d5bf27e`.
- Rama base protegida: `main` (sin modificaciones).
- Alcance: primera revisión contextual de las Partes III, VI y VII del comparador Word→HTML.
- Artefacto: GitHub Actions run `47031072302`, artifact `15683977547` (`fuentes-extraidas`).

## Estado Git verificado

La rama de trabajo existe y su HEAD actual es `ab3060440209e3b320ce9d172728fbef0d5bf27e`. El último commit corrige el total de coincidencias exactas de 59 a 79 en los registros de MAN-UX115.

La comparación de referencias indica que la rama de trabajo está 1,695 commits por delante y 4 por detrás de `main`, con historial divergente y punto común `da34f3ba9d74379eb037f2c60972ab6edcc26551`. No se ejecutará merge, rebase ni actualización de `main`: se mantiene el trabajo exclusivamente en la rama solicitada.

El endpoint de ejecuciones asociado al HEAD actual no devolvió ejecuciones `push`; el workflow relevante se consultó directamente por el run registrado en el checkpoint. Run `47031072302`: SUCCESS.

## Evidencia del comparador

Se descargó y examinó el artefacto `fuentes-extraidas`, que contiene los informes `word_html_parity.tsv` y `word_html_parity.md`, además de los textos extraídos y medios de las fuentes.

- 1,649 bloques comparados de siete DOCX.
- 79 exactos; 327 probablemente presentes; 464 para revisión de paráfrasis; 779 posibles omisiones heurísticas.
- Las etiquetas son señales de búsqueda, no veredictos editoriales ni técnicos.
- El artefacto agrupa 153 bloques de la Parte III, 121 de la Parte VI y 816 de la Parte VII.

| Fuente | Exactos | Probables | Paráfrasis por revisar | Posibles omisiones |
|---|---:|---:|---:|---:|
| Parte III | 20 | 36 | 40 | 57 |
| Parte VI | 0 | 15 | 37 | 69 |
| Parte VII | 24 | 127 | 220 | 445 |

## Parte III — inspección y consideraciones preinstalación

**Archivos contrastados:** fuente extraída `Manual Borrador_parte III.docx.txt`; `modulos/modulo3.html`, `modulos/modulo4.html` y secciones relacionadas de `modulos/modulo7.html`.

### Coincidencias confirmadas
- M3 ya contiene identificación del vehículo, inspección visual interior, pertenencias, registro fotográfico, preparación/arranque y verificación de voltaje de operación.
- M3 ya explica sistemas de baterías en serie/paralelo y selección de relé de 12 V/24 V.
- M4 ya incluye distribución, tendido y protección del arnés; M7 cubre identificación de señales y relés.
- El comparador clasifica varias coincidencias como probables/paráfrasis pese a que el contenido aparece desarrollado en el HTML. No debe tratarse cada bloque como omisión independiente.

### Hallazgos y riesgos
1. **Identificación por brillo del probador:** M3 conserva una indicación que sugiere inferir el voltaje por la intensidad luminosa del probador de línea. La intensidad no sustituye una medición de tensión ni permite determinar con fiabilidad el voltaje nominal. Requiere corrección editorial para indicar medición con instrumento adecuado y consulta de documentación del vehículo.
2. **Desconexión de batería:** el texto fuente contiene una recomendación general de no desconectar la batería durante la instalación y justifica mantener el sistema energizado. No se debe trasladar como regla universal: el procedimiento depende del fabricante, sistema intervenido y evaluación de riesgos. Requiere criterio OEM/seguridad antes de reescritura.
3. **Serie/paralelo:** revisar precisión terminológica para distinguir tensión del conjunto, capacidad nominal (Ah) y capacidad de suministro de corriente; evitar decir que la corriente «se suma» sin definir qué magnitud se describe.
4. **Inspección física:** la estructura principal ya existe; los bloques sobre tapizados, asientos, herramientas y componentes exteriores deben cotejarse contra los subtítulos y checklist actuales antes de clasificarlos como ausentes.

**Decisión provisional:** no importar bloques en lote. Mantener como candidatos editoriales los detalles de inspección que realmente falten. Corregir los tres puntos técnicos solo tras verificar el criterio con documentación del fabricante o responsable técnico.

## Parte VI — relés, bloqueo y vehículos no aptos

**Archivos contrastados:** fuente extraída `Manual Borrador_parte VI.docx.txt`; `modulos/modulo7.html`, `modulos/modulo4.html` y contenido de periféricos en `modulos/modulo2.html`.

### Coincidencias confirmadas
- M7 contiene explicación de relé de cinco pines, terminales 30/85/86/87/87a y advertencia de no aplicar esquemas universales.
- La advertencia actual prohíbe intervenir frenos, dirección, airbags, sistemas de seguridad y alto voltaje; exige validar marca, modelo y año.
- M4 contiene el ensamble y distribución del arnés.

### Hallazgos y riesgos
1. La fuente incorpora una sección de vehículos no aptos, criterios de no improvisar y separación entre aptitud para instalar GPS y aptitud para bloqueo. El principio de no intervenir sin método validado es útil y coincide con la advertencia actual; puede consolidarse sin replicar listas no verificadas.
2. La fuente incluye una lista de marcas/modelos/versiones con restricción de bloqueo. No se encontró en esta revisión una ficha OEM adjunta que valide cada entrada. **No importar la lista ni convertirla en regla por marca** sin modelo, año, versión, mercado, fuente y aprobación técnica.
3. El contenido incluye métodos específicos sobre bobina de alta/CDI en motocicletas y cortes de circuitos. No se ampliarán instrucciones de inmovilización ni se publicarán asignaciones/puntos de corte como universales. Requieren procedimiento oficial validado por vehículo y revisión de seguridad.
4. Los valores de alimentación, fusibles, pines y configuración del relé deben mantenerse vinculados al modelo y al diagrama oficial; los bloques del comparador no constituyen fuente técnica suficiente.

**Decisión provisional:** conservar la advertencia ya presente y revisar si hace falta un criterio general «sin procedimiento comprobado, no aplicar bloqueo». Bloquear listas de modelos y métodos específicos hasta disponer de evidencia OEM y autorización.

## Parte VII — periféricos, micrófono y parlante

**Archivos contrastados:** fuente extraída `Manual Borrador_parte VII.docx.txt`; `modulos/modulo2.html`, `modulos/modulo4.html` y checklist final en `modulos/modulo10.html`.

### Coincidencias confirmadas
- M2 ya describe micrófono como periférico opcional, exige terminales dedicadas, diagrama oficial, arnés correspondiente y verificación de audio.
- M2 identifica pines 1/2 para micrófono y 9/10 para parlante en el contexto del conector GV300; también exige confirmar modelo/revisión exactos y ficha técnica.
- M4 contiene lineamientos generales de ensamble y protección del cableado. La checklist final verifica accesorios cuando aplique.

### Hallazgo crítico de privacidad
La fuente recomienda ocultar el micrófono, evitar que sea visible y no informar a terceros de su instalación, recorrido o ubicación. Aunque menciona solicitud del cliente, esto no demuestra por sí solo que las personas que pueden ser captadas hayan recibido aviso ni que exista consentimiento/base legal suficiente.

**Bloqueo editorial:** no incorporar instrucciones de ocultamiento destinadas a evitar que ocupantes conozcan la captación de audio, ni pautas de confidencialidad que oculten la existencia del micrófono a personas afectadas. Cualquier contenido futuro debe limitarse a instalaciones autorizadas, aviso/consentimiento conforme a la normativa aplicable, transparencia sobre funcionamiento y acceso a grabaciones, y controles de privacidad aprobados por la empresa. No se desarrollan métodos para facilitar escucha encubierta.

### Otros riesgos técnicos
1. La compatibilidad GV300W/GV310LAU y las asignaciones de pines/colores de micrófono y parlante necesitan ficha oficial de la variante y revisión exactas. No se deben copiar desde el DOCX por sí solo.
2. La fuente describe el parlante como comunicación del centro de control hacia la cabina; debe diferenciarse claramente de la captación de audio del micrófono. No afirmar audio bidireccional si el equipo solo permite una vía.
3. La ubicación/fijación del parlante puede revisarse por interferencia con piezas móviles, vibraciones, mantenimiento y seguridad, sin convertir «fuera de la vista» en objetivo de ocultamiento clandestino.

**Decisión provisional:** mantener el texto prudente actual de M2. Bloquear los párrafos de ocultamiento y secreto; pedir validación de privacidad/servicio y fichas OEM antes de cualquier ampliación.

## Limitaciones de investigación

La conexión disponible permitió consultar GitHub y el artefacto de Actions, pero no se dispuso en esta ejecución de una fuente web externa verificable ni de documentación OEM enlazada para validar los modelos, pinouts y procedimientos señalados. No se inventan fuentes ni se consideran confirmadas las afirmaciones no verificadas.

## Estado y próximos pasos

- Revisión contextual inicial realizada sobre las tres fuentes y sus módulos candidatos.
- No se modificó HTML, CSS, JavaScript ni procedimientos productivos en esta fase.
- MAN-UX115 permanece ABIERTA: quedan 868 bloques candidatos (97 Parte III, 106 Parte VI y 665 Parte VII) por clasificar por contexto, duplicidad, seguridad, vigencia, derechos y evidencia técnica.
- Prioridad inmediata: completar revisión de la Parte III; después revisar Parte VI excluyendo instrucciones de corte no verificadas; revisar Parte VII con bloqueo de privacidad; continuar luego con Partes I/II/IV/V.
- Antes de implementar: registrar el respaldo exacto del archivo afectado, verificar la fuente técnica y limitar el cambio a contenido aprobado.


## Implementación acotada — Parte III (2026-12-02)

- Archivo modificado: `modulos/modulo3.html`.
- Respaldo exacto: blob SHA `19502593825e9f8c19fb80f87420b222a3d66760`.
- Se corrigió la explicación de tensión y capacidad nominal en baterías serie/paralelo; se cambió «tacómetro» por indicador de voltaje del tablero cuando esté equipado; se aclaró que la toma de encendedor puede estar conmutada; se eliminó el uso del brillo del probador de línea para estimar tensión y se indicó medir con multímetro y consultar documentación del vehículo.
- Alcance: tres bloques de texto del apartado de identificación de voltaje. Sin cambios a procedimientos de desconexión de batería, pinouts, relés, cableado, estructura HTML, IDs, enlaces, CSS, JavaScript o imágenes.
- Diff revisado por sustitución exacta: cada texto anterior apareció una sola vez. Comparación completa y pruebas automatizadas pendientes.


## Revisión contextual detallada — Parte III (2026-12-02)

Se contrastaron los 97 bloques candidatos (57 POSIBLE_OMISION y 40 REVISAR_PARAFRASIS) por rangos de la fuente, sin interpretar el estado heurístico como ausencia:

| Bloques | Candidatos | Contraste actual | Decisión |
|---|---:|---|---|
| 1–28 | 9 | M3, secciones 3.1.5 y 3.1.8–3.1.10: inspección interior/exterior, tapizados, herramientas, llanta, comunicación y firma. | Cubierto; no duplicar. |
| 29–44 | 6 | M3, identificación de tensión y baterías, líneas 260–279. | Corregidos tres párrafos en commit `aaa5f078`. No incorporar la regla general de mantener siempre conectada la batería. |
| 46–66 | 17 | M7, sección 7.2.1, excluye coaxial, par trenzado, fibra y CAN de las pruebas no autorizadas. | Cobertura de seguridad existente; no copiar descripciones visuales de colores/conectores como identificación universal. |
| 68–86 | 0 | Los bloques están marcados como exactos; M6, sección 6.4, cubre higiene y limpieza. | Sin acción. |
| 88–110 | 20 | M6, secciones 6.1–6.5: herramientas plásticas, desmontaje gradual, conectores, prevención de daños y almacenamiento. | Cubierto en lo esencial. No importar la sugerencia de lubricante en aerosol ni uso de destornilladores metálicos para hacer palanca. |
| 112–141 | 25 | M4, sección 4.1 y siguientes: ensamble, tendido, protección y conexiones; M7 cubre identificación de señales. | No importar calibres, ubicaciones de corte ni recorridos como reglas generales sin ficha técnica/validación por vehículo. |
| 142–167 | 20 | M7, sección 7.1: funcionamiento y terminales de relé, advertencia técnica y límites de intervención. | No duplicar. No importar el esquema específico L200 2025 ni puentes de bobina sin diagrama OEM y revisión de la variante. |

**Resultado de triage:** los principales temas de la Parte III están representados en M3/M4/M6/M7. La revisión no justifica importar en bloque los 97 candidatos. Quedan como pendientes de evidencia las afirmaciones específicas de vehículo/dispositivo y las reglas de desconexión de batería. Las tres correcciones de tensión se implementaron en M3 con respaldo documentado.

## Parte VI — decisión de consolidación segura

El texto «Vehículos no aptos» aporta un criterio general útil: instalación de localización y bloqueo remoto son decisiones separadas; si no existe método documentado y validado para la configuración exacta, no improvisar un corte. M7 ya contiene una advertencia para no aplicar esquemas universales y detenerse ante circuitos críticos. Se propone añadir explícitamente la distinción entre aptitud para ubicación y aptitud para bloqueo, sin reproducir la lista de marcas/modelos ni los métodos de corte de CDI/bobina de alta. La lista y los diagramas específicos permanecen BLOQUEADOS por falta de evidencia OEM adjunta.

## Resultados de QA del commit `aaa5f078`

GitHub Actions run `47033029606` — SUCCESS:
- Navegación/teclado: **105/105 PASS**.
- Responsive Chromium: **63 ejecuciones, 0 incidencias**.
- axe-core: 22 combinaciones página/viewport, **0 violaciones**, 0 hallazgos críticos/bloqueantes.
- Estado de informe axe: REVIEW, no PASS completo, por elementos `incomplete`: iframes de vídeo en M7 (ambos viewports) y contraste en celdas de M10 a 390 px. Requieren revisión manual; no se atribuyen a la edición de M3.
- El informe de axe tiene un error de presentación en el total de escaneos (`[object Object]` repetido), aunque la tabla enumera 22 combinaciones. La cobertura se contabilizó desde `report.json`.

No se encontró un archivo/lista Beta independiente en el árbol actual del repositorio (472 rutas inspeccionadas); las pruebas automatizadas vigentes están definidas en `.github/workflows/qa-visual-manual.yml` y `scripts/qa/`. La ausencia de una lista Beta se registra como pendiente documental, no como prueba ejecutada.


## Implementación acotada — Parte VI (2026-12-02)

- Archivo: `modulos/modulo7.html`; respaldo exacto: blob SHA `869f4245a8d39b591108abcb9d1eeb5286cc3142`.
- Se amplió el bloque de advertencia técnica existente con: (1) separación entre aptitud para instalar ubicación GPS y aptitud para bloqueo remoto; (2) prohibición de improvisar cortes sin método documentado y validado para la variante exacta; (3) prohibición de activar una orden que interrumpa el motor con el vehículo en movimiento, limitando la inmovilización a condiciones seguras validadas con el vehículo detenido.
- No se importaron listas de marcas/modelos, métodos CDI/bobina de alta, diagramas ni asignaciones de terminales de la fuente DOCX.
- El cambio es texto dentro del bloque `.warning-box`; no altera IDs, enlaces, navegación, CSS, JavaScript ni imágenes. Pruebas automáticas pendientes.


## Corrección adicional de seguridad — procedimiento Sleep Mode de M7 (2026-12-02)

La revisión de la Parte VI detectó que M7 indicaba retirar/desconectar sensores de puerta, accionar el pestillo con un destornillador, bloquear dos veces con el control y esperar un intervalo fijo de 3–5 minutos. El procedimiento no estaba condicionado de forma suficiente al diseño del vehículo y podía provocar daños en el mecanismo, bloqueo de acceso/salida o mediciones no representativas.

Se sustituyó el bloque por un procedimiento prudente:
- No retirar ni desconectar sensores ni forzar el pestillo para simular el cierre.
- Si una puerta debe permanecer abierta, utilizar únicamente el modo de servicio/procedimiento de diagnóstico del fabricante; si no existe, detenerse y escalar.
- Accionar el cierre remoto solo si lo exige el procedimiento OEM, confirmando que no haya personas dentro y que el técnico conserve una salida segura.
- Respetar el tiempo de reposo del fabricante; no usar 3–5 minutos como regla universal.
- Verificar el estado de reposo con el método específico y no asumir qué módulos quedan energizados.

Respaldo exacto de M7 previo: `9e6491d303dc98e2e80ad0079f0327fe2fd66a90`. Cambio limitado al procedimiento y párrafo explicativo; QA pendiente.


## Implementación de privacidad — Parte VII (2026-12-02)

- Archivo: `modulos/modulo2.html`; respaldo exacto: blob SHA `e7a45ecd639fc13c6a1eb9ee2d6b1ded6a0f95aa`.
- Se añadió al apartado «Servicio de micrófono» una regla para confirmar autorización y cumplir requisitos de información, consentimiento o base legal aplicables a las personas captadas, conforme a normativa vigente y procedimiento interno. Se aclara que la solicitud del cliente por sí sola no sustituye dichos requisitos; se prohíbe la captación encubierta y se limita el acceso al audio a usuarios autorizados.
- No se importan las instrucciones de ocultamiento/confidencialidad del DOCX ni se agregan pinouts, compatibilidades o instrucciones de instalación del parlante sin ficha OEM.
- Cambio de un párrafo en el texto del apartado; sin cambios de estructura, IDs, enlaces, CSS, JS o imágenes. QA pendiente.


## Implementación segura de parlante — Parte VII (2026-12-02)

- Archivo: `modulos/modulo2.html`; respaldo exacto previo: blob SHA `14cfb9d59ec27d2fe8bbc65faa2a7b275f9ce3a9`.
- Se incorpora el apartado 2.3.4 «Servicio de parlante» con alcance funcional general, compatibilidad por modelo/revisión, consulta obligatoria de ficha/diagrama oficial, prohibición de inferir pinouts por color, protección de cableado, fijación sin interferir con sistemas de seguridad/piezas móviles y prueba autorizada.
- No se agregan asignaciones de pines, colores, calibres, ubicaciones ni modelos específicos que no estén respaldados por ficha OEM.
- Se mantiene el requisito de privacidad para micrófono de 2.3.3. No se importa la recomendación de ocultar el micrófono ni de mantener su existencia en secreto.
- Cambio de un bloque HTML autónomo. QA pendiente.


## Triage inicial de Partes I, II, IV y V (2026-12-02)

El comparador contiene 559 bloques en estas cuatro fuentes; 375 quedan marcados como posibles omisiones o paráfrasis para revisión. La siguiente clasificación es una orientación por sección y módulo, no un cierre de los 375 bloques:

| Fuente | Bloques | Exactos | Probables | Paráfrasis | Posibles omisiones | Candidatos |
|---|---:|---:|---:|---:|---:|---:|
| Parte I | 207 | 11 | 67 | 56 | 73 | 129 |
| Parte II | 130 | 4 | 50 | 48 | 28 | 76 |
| Parte IV | 97 | 20 | 19 | 32 | 26 | 58 |
| Parte V | 125 | 0 | 13 | 31 | 81 | 112 |

### Parte I
- La estructura fuente recorre fundamentos GPS, modelos, herramientas, protocolo de trabajo, recepción, preinstalación, arnés, empalmes y señales.
- La arquitectura actual distribuye esos temas entre M1/M2 (fundamentos y modelos), M3 (protocolo/recepción/preinstalación), M4 (arnés/empalmes), M5 (herramientas), M6 (desmontaje) y M7 (señales/relés). Las etiquetas candidatas no representan por sí solas faltantes.
- Dedicatorias, agradecimientos, direcciones de sucursales y paginación del DOCX no deben convertirse en instrucciones técnicas del manual web sin una decisión editorial específica.
- La sección de «ocultamiento y aseguramiento» requiere distinguir protección antimanipulación de ocultamiento para seguimiento no autorizado; no ampliar instrucciones de ocultamiento sin revisar el aviso/consentimiento del servicio.

### Parte II
- Se centra en herramientas y repite bloques de protocolo/recepción. M3 y M5 ya cubren la estructura principal de recepción y equipamiento.
- No importar consejos de palanca, cuchillas o desmontaje que puedan dañar cableado, airbags o acabados; conservar herramientas y procedimientos compatibles con el fabricante.

### Parte IV
- Contiene empalmes, encintado, terminales, relés y señales. M4/M7 ya desarrollan estos temas.
- No agregar calibres, colores, pines, puentes o métodos de corte sin documentación OEM de la variante exacta. Los candidatos de paráfrasis deben cotejarse antes de duplicar.

### Parte V
- La fuente se concentra en ignición, Smart Key, bomba de combustible, bloqueo de arranque y motocicletas.
- M7 ya contiene procedimientos y advertencias de estos temas. Los bloques que proponen cortar o puntear conductores, identificar circuitos por respuesta del motor o intervenir CDI/bobina permanecen BLOQUEADOS hasta validación OEM y aprobación técnica.
- **MAN-UX-SAFETY-011 continúa como bloqueo P0**: el procedimiento «Prueba de confirmación de Ignición» en M7 que indica cortar un cable sospechoso e intentar arrancar no se modifica ni se sustituye sin diagrama OEM y autorización técnica. La auditoría anterior prohíbe expresamente editarlo en esta fase.

## Parte VII — cobertura restante y límites

- M4 cubre pruebas manuales, reinstalación de paneles, inspección visual e higiene final.
- M6 contiene desinstalación documentada y reactivación del servicio (6.7).
- M8 contiene diagnóstico y reclamos, incluida la descarga de batería como reclamo que requiere evaluación; no se agregan mediciones de corriente o consumo parasitario genéricas.
- M10 contiene definiciones operativas y datos de orden de trabajo.
- El texto fuente incluye procedimientos detallados de consumo parasitario y configuraciones por modelo. Se mantienen bloqueados hasta contar con procedimientos de servicio, instrumentos y límites OEM/experto.
- M2 ya contiene 2.3.3 micrófono con salvaguardas de privacidad y 2.3.4 parlante con verificación por ficha técnica; no se importan ubicaciones ocultas, secreto del micrófono, colores ni pinouts no verificados.

## Code Review y QA final del commit `551c8ba9`

- M2: conteos HTML equilibrados (p 33/33, div 48/48, li 28/28, h3 8/8); 0 IDs duplicados.
- M7: conteos HTML equilibrados (p 27/27, div 35/35, li 41/41, h3 9/9); 0 IDs duplicados.
- Revisión visual de capturas productivas M2 y M7 a 390 y 1366 px: contenido nuevo visible y legible; sin desbordamiento horizontal observado.
- Run `47034575309`: SUCCESS; responsive Chromium **63 ejecuciones, 0 incidencias**; navegación/teclado **105/105**; axe-core **0 violaciones, 0 hallazgos críticos/bloqueantes**. Estado del informe axe: REVIEW por un iframe de vídeo M7 en ambos viewports y contraste incompleto M10 a 390 px.
- Pages build/deploy run `47034572851`: SUCCESS.
- La prueba responsive cubre 40 mockups, 3 comprobaciones M5 y 20 páginas productivas M1–M10; no sustituye revisión manual de todos los contenidos ni pruebas reales en vehículos.

## Estado del repositorio y documentación de pruebas

- HEAD: `551c8ba92ead77d288aeb2eb44d595c6c4945b34`.
- Comparación con `main`: 1,702 commits ahead y 4 behind; historial divergente, merge-base `da34f3ba9d74379eb037f2c60972ab6edcc26551`. No se hará merge/rebase ni se modificará `main`.
- La API de GitHub informa `protected=false` para `main`, pese a que el proyecto la identifica como rama protegida. Se respeta la instrucción del usuario de no tocarla; se recomienda al administrador activar protección real.
- No se localizó una lista Beta independiente entre las 147 entradas de `documentos/gestion/`; la cobertura automatizada disponible se encuentra en `.github/workflows/qa-visual-manual.yml`.
- No se dispuso de fichas OEM enlazadas ni fuente externa verificable para pines, compatibilidades, calibres o cortes. No se inventaron referencias.
