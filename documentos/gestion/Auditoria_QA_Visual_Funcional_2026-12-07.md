# Auditoría QA visual y funcional — Manual

- **ID:** MAN-QA-VISUAL-FUNCIONAL-002
- **Estado:** ABIERTA — M1 CERRADO dentro de su alcance auditado (QA-VIS-055); M1 CERRADO (QA-VIS-055); M2 CERRADO (QA-VIS-070); M1 CERRADO (QA-VIS-055); M2 CERRADO (QA-VIS-070); M3 CERRADO (QA-VIS-072); M1 CERRADO (QA-VIS-055); M2 CERRADO (QA-VIS-070); M3 CERRADO (QA-VIS-072); M4 CERRADO (QA-VIS-073); M1 CERRADO (QA-VIS-055); M2 CERRADO (QA-VIS-070); M3 CERRADO (QA-VIS-072); M4 CERRADO (QA-VIS-073); M5 CERRADO (QA-VIS-074); M1 CERRADO (QA-VIS-055); M2 CERRADO (QA-VIS-070); M3 CERRADO (QA-VIS-072); M4 CERRADO (QA-VIS-073); M5 CERRADO (QA-VIS-074); M6 CERRADO (QA-VIS-075); M1 CERRADO (QA-VIS-055); M2 CERRADO (QA-VIS-070); M3 CERRADO (QA-VIS-072); M4 CERRADO (QA-VIS-073); M5 CERRADO (QA-VIS-074); M6 CERRADO (QA-VIS-075); M7 CERRADO (QA-VIS-076); M8 CERRADO (QA-VIS-077); M9 EN CURSO (Tareas_activas_47). La auditoría global continúa con los módulos restantes.
- **Inicio:** 2026-12-07.
- **Última actualización:** 2026-12-07 — QA-VIS-077.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Alcance:** auditoría manual del manual web frente al manual fuente consolidado en PDF y sus siete documentos DOCX.
- **Restricción:** no modificar HTML, CSS, JavaScript ni recursos productivos durante esta etapa.

## 1. Regla de vigencia

Este documento inicia una auditoría desde cero. Los informes anteriores fueron retirados por instrucción expresa del responsable y no constituyen evidencia vigente. No copiar hallazgos, estados, conteos, conclusiones ni prioridades anteriores sin verificarlos directamente contra el código y las fuentes actuales.

Los registros de tareas y checkpoints se conservan como historial de trabajo, pero sus referencias a auditorías anteriores no son evidencia técnica actual.

## 2. Fuentes de comparación

- PDF consolidado: `documentos/fuentes/Manual Borrador.pdf`.
- Siete DOCX: `Manual Borrador_parte I.docx` a `Manual Borrador_parte VII.docx`, dentro de `documentos/fuentes/`.
- Manual web actual: módulos, navegación, estilos, scripts y recursos presentes en la rama durante cada inspección.

Los siete DOCX representan partes de un mismo manual. No confundir los manuales complementarios de equipos con las siete partes del manual principal.

## 3. Criterios obligatorios

### 3.1 Identificación de elementos
- Distinguir iconos de fotografías, imágenes editoriales, diagramas e infografías.
- Check Engine y EPC deben tratarse como iconos de tablero y conservar la apariencia de la fuente.
- Lock y Unlock deben representarse como iconos independientes cuando así aparezcan en el contexto fuente.
- Distinguir el triángulo de nota importante del triángulo de advertencia: función, color, tamaño y ubicación.
- Mantener las infografías con su tamaño editorial actual y presentación coherente con las dimensiones de la Orden de Instalación y la Orden de Trabajo.
- Distinguir imágenes de referencia, formularios, Orden de Instalación y Orden de Trabajo; comparar contenido, proporción, escala, recorte y legibilidad.

### 3.2 Imágenes y recortes
- Calcular el tamaño adecuado de fotografías, diagramas e imágenes de referencia según su presentación visible en PDF/DOCX.
- No usar las dimensiones del raster extraído como sustituto del tamaño visible en el documento.
- Detectar imágenes cuyo marco de Word recorta parte del recurso original.
- Comprobar que la web conserve el recorte y contexto que realmente ve el lector en la fuente.
- Identificar imágenes desproporcionadas, estiradas, comprimidas, demasiado grandes o pequeñas.

### 3.3 Estructura y navegación
- Contrastar los temas y subtemas del panel lateral con los bloques reales de contenido.
- Verificar que cada subtema importante tenga representación y destino coherentes.
- Comprobar que los acordeones no agrupen indebidamente subtemas que el panel lateral presenta como secciones separadas.
- Revisar especialmente “Recepción y preparación para la instalación”: la jerarquía lateral debe coincidir con la estructura real del módulo.

### 3.4 Funcionamiento y animaciones
- Comprobar apertura automática de acordeones según el contexto de navegación, evitando clics innecesarios.
- Verificar enlaces profundos, navegación entre temas y sincronización del panel lateral.
- Confirmar que el panel lateral conserve una posición útil y estable en el tema consultado.
- Inspeccionar transiciones, animaciones, estados activos y comportamiento al desplazarse.
- Comprobar que no existan saltos, cierres inesperados, superposiciones ni contenido inaccesible.

### 3.5 Responsive
- Revisar móvil como prioridad y también escritorio.
- Comprobar proporciones, márgenes, alineación, legibilidad, desbordamiento horizontal y adaptación de tablas, formularios, órdenes e infografías.
- Registrar viewport, navegador y módulo de cada observación.

## 4. Procedimiento

1. Confirmar el commit inspeccionado.
2. Revisar la fuente de la sección cotejada.
3. Abrir el módulo web correspondiente y comparar secuencia, texto, elementos visuales y comportamiento.
4. Clasificar cada elemento como conforme, discrepancia confirmada o pendiente de evidencia.
5. Registrar ubicación exacta, evidencia fuente, evidencia web, impacto y corrección requerida.
6. No convertir hipótesis en hallazgos confirmados.
7. No modificar código ni recursos durante esta fase.
8. Mantener todos los hallazgos exclusivamente en este documento.

## 5. Registro de hallazgos

Los hallazgos vigentes se detallan a continuación. Mantener esta estructura para los siguientes registros:

### QA-VIS-XXX — [título breve]
- **Módulo/sección:**
- **Prioridad:** bloqueante / alta / media / baja.
- **Estado:** pendiente de evidencia / confirmado / conforme / resuelto en auditoría.
- **Fuente:** documento, parte, página/sección, figura o formulario.
- **Web:** archivo, selector/componente, ubicación o interacción.
- **Viewport/navegador:**
- **Evidencia observada:**
- **Impacto:**
- **Corrección requerida:**
- **Dependencias o dudas:**

## 6. Cobertura

| Área | Estado |
|---|---|
| Parte I | Pendiente |
| Parte II | Pendiente |
| Parte III | Pendiente |
| Parte IV | Pendiente |
| Parte V | Pendiente |
| Parte VI | Pendiente |
| Parte VII | Pendiente |
| Iconos y triángulos | Pendiente |
| Infografías, imágenes y recortes | Pendiente |
| Formularios y órdenes | Pendiente |
| Panel lateral y jerarquía | Pendiente |
| Acordeones y apertura contextual | Pendiente |
| Animaciones y navegación | Pendiente |
| Responsive móvil/escritorio | Pendiente |

## 7. Cierre

La auditoría solo podrá cerrarse cuando las siete partes hayan sido cotejadas y cada discrepancia esté registrada, resuelta o marcada explícitamente como pendiente con su motivo. La implementación posterior utilizará exclusivamente los hallazgos confirmados de este documento.

## 8. Aclaración obligatoria del responsable: portada, introducción, índice y glosario

Esta aclaración prevalece al evaluar la estructura editorial y evita registrar como defectos elementos que están dispuestos intencionalmente:

- La portada permanece como página inicial independiente en `index.html`.
- La introducción tiene dos accesos/representaciones complementarias: una síntesis y enlace en el panel lateral de la portada, y el contenido introductorio completo al comienzo de M1, inmediatamente después de la portada.
- La tabla de contenido del PDF no debe reproducirse como una página del manual web. En la web, la navegación se sustituye por el panel lateral, que debe mantener su propia jerarquía de módulos y subtemas.
- El panel lateral debe indicar y conservar la ubicación actual del usuario tanto al navegar mediante enlaces como al desplazarse manualmente por el contenido.
- El glosario se ubica al final de los módulos. Esa posición es correcta y no debe registrarse como omisión, desorden ni error de estructura.
- La auditoría debe distinguir la organización editorial del PDF de la navegación propia de la aplicación web. No exigir una copia literal de la tabla de contenido ni de la paginación del PDF.

## 9. Inspección estructural inicial: portada, introducción y M1

- `index.html` líneas 21–34: el contenido principal contiene la portada; no se reproduce una página de tabla de contenido del PDF.
- `index.html` líneas 12–19: el panel lateral contiene una síntesis de introducción, el enlace «Leer introducción» y el contenedor de navegación dinámica por módulos.
- `modulos/modulo1.html` líneas 19–34: M1 comienza con «1. Introducción» y el bloque «Propósito del manual», después de la portada independiente.
- `modulos/modulo1.html` líneas 315–345 y continuación: «1.4. Glosario de términos operativos» aparece como último acordeón/contenido de M1.
- `assets/js/navigation.js` construye el panel a partir de los encabezados y subtemas de los módulos (líneas 355–418). La estructura examinada es compatible con la navegación lateral solicitada.
- Resultado de esta comprobación de estructura: conforme preliminar; falta el cotejo visual directo con PDF/DOCX y la prueba de navegador en móvil/escritorio.

### QA-VIS-001 — El estado activo del panel lateral no sigue el desplazamiento manual

- **Módulo/sección:** navegación global; M1 como primer módulo inspeccionado.
- **Prioridad:** media.
- **Estado:** confirmado por inspección estática; prueba de navegador pendiente.
- **Fuente:** requisito de navegación indicado por el responsable y criterio 3.3 de esta auditoría.
- **Web:** `assets/js/navigation.js`, función `updateActiveLink()` líneas 175–179; eventos de actualización líneas 442–443.
- **Viewport/navegador:** inspección estática; no se ejecutó navegador en esta pasada.
- **Evidencia observada:** la función elimina el estado `aria-current` y solo lo asigna al enlace cuyo fragmento coincide con `location.hash`. Sus invocaciones globales están asociadas a `hashchange` y `popstate`; no se encontró un listener de desplazamiento ni un `IntersectionObserver` que sincronice la sección visible al hacer scroll manual.
- **Impacto:** al desplazarse por el contenido sin cambiar el hash, el panel puede conservar un enlace anterior o no señalar la sección visible.
- **Corrección requerida:** en la fase de implementación, sincronizar el enlace activo con la sección realmente visible, sin romper enlaces profundos, navegación por hash, apertura de acordeones ni comportamiento móvil. No implementar durante esta auditoría.
- **Dependencias o dudas:** comprobar en navegador la reproducción del estado y definir umbral/orden de prioridad cuando dos secciones estén simultáneamente visibles.


## 10. Cotejo de contenido — Módulo 1 / Parte I (2026-12-07)

**Fuentes cotejadas:** `documentos/fuentes/Manual Borrador.pdf`, páginas 5–8; `documentos/fuentes/Manual Borrador_parte I.docx`, párrafos 109–182. El PDF consolidado de `documentos/Manual Borrador.pdf` y el de `documentos/fuentes/Manual Borrador.pdf` comparten el mismo blob. Se verificó la fuente textual y el contexto de medios; no hay referencias a imágenes fuente en los párrafos DOCX 109–182 correspondientes a M1.

### Resultados conformes
- **Introducción, PDF p. 5:** el texto de `#m1-introduccion` en M1 conserva los cuatro párrafos de la introducción fuente, en el mismo orden y con el mismo sentido. Además, el panel lateral de la portada presenta una síntesis y el enlace «Leer introducción»; la introducción completa se mantiene al inicio de M1.
- **Presaberes, PDF p. 6:** se conservan los dos párrafos introductorios sobre el sistema de rastreo GPS y el contenido sobre el módulo receptor, antenas GNSS/GSM y plataforma de monitoreo.
- **Diferenciación de usos:** la distinción fuente entre navegación y rastreo/seguridad aparece en M1, dentro de 1.1.4. El contenido adicional «GPS vs. Rastreador» no sustituye ese bloque.
- **Ubicación del glosario:** «1.4. Glosario de términos operativos» está al final de M1, conforme a la instrucción editorial del responsable. No es una discrepancia aunque el DOCX ubique los términos antes de las partes posteriores del manual.
- **Medios fuente:** no se identificaron imágenes en los pasajes fuente de las páginas 5–8/párrafos 109–182. No se registra una omisión gráfica en esos pasajes. Los iconos de advertencia de la sección adicional de fundamentos eléctricos no se consideran sustitutos de figuras fuente de estas páginas.

### QA-VIS-002 — La sección de conocimientos para instalación condensa requisitos fuente
- **Módulo/sección:** M1, «1.3. Conocimientos y habilidades básicas para la instalación».
- **Prioridad:** media.
- **Estado:** confirmado.
- **Fuente:** Parte I DOCX, párrafos 140–163; PDF p. 7, «2. Conocimientos para la instalación de GPS».
- **Web:** `modulos/modulo1.html`, líneas 316–329.
- **Viewport/navegador:** cotejo textual estático; revisión visual responsive pendiente.
- **Evidencia observada:** el bloque web conserva siete competencias, pero condensa o cambia detalles fuente: (1) en fundamentos eléctricos no explicita el flujo de energía, las conexiones seguras ni la prevención de sobrecargas; (2) sustituye la capacidad de operar vehículos manuales y automáticos para pruebas de seguridad/movilidad por conocer precauciones para trabajar con esas transmisiones; (3) generaliza la lista fuente de alicates, desarmadores y pelacables y agrega el probador de línea como herramienta destacada; (4) omite la mención explícita de B+, ACC e ignición como puntos de conexión recomendados por fabricante; (5) cambia la competencia de identificar y resolver fallas durante/después de la instalación y comprobar que los sistemas originales sigan funcionando por reconocer cuándo detener el trabajo y solicitar apoyo. Los puntos de seguridad y comunicación conservan su intención general.
- **Impacto:** se reduce la precisión de los conocimientos y habilidades que la fuente exige al aspirante a técnico.
- **Corrección requerida:** recuperar los detalles fuente omitidos y mantener las aclaraciones preventivas como complemento, sin sustituir las competencias originales ni introducir procedimientos nuevos.
- **Dependencias o dudas:** confirmar que cualquier ampliación técnica respete las normas de seguridad y los procedimientos vigentes.

### QA-VIS-003 — El glosario resume definiciones y cambia un término fuente
- **Módulo/sección:** M1, «1.4. Glosario de términos operativos».
- **Prioridad:** media.
- **Estado:** confirmado.
- **Fuente:** Parte I DOCX, párrafos 166–182; PDF p. 8, «3. Términos y conceptos claves».
- **Web:** `modulos/modulo1.html`, líneas 334–359.
- **Viewport/navegador:** cotejo textual estático; tabla responsive pendiente.
- **Evidencia observada:** la tabla web conserva los conceptos principales, pero varias definiciones pierden datos operativos de la fuente: «Instalación nueva» omite la configuración del dispositivo; «Reinstalación» no menciona validar la vigencia de su configuración técnica; «Revisión preventiva» omite la firmeza de conexiones y los empalmes; «Bloqueo de motor» omite la referencia al relevador y a los circuitos de combustible/ignición; «Botón de pánico» no conserva que la alerta es silenciosa e inmediata y la envía el conductor; «Pruebas manuales» omite el uso del probador de línea y que se realizan antes y después; «Pruebas de plataforma» omite confirmar la ejecución de comandos (cortes/aperturas); «Orden de Trabajo» omite su función de autorización y el registro de materiales/estado final; «Datos de instalación» omite datos de contacto, ubicación, horario y tipo de servicio. Además, el término fuente «Ubicación (Pooling)» aparece como «Consulta de ubicación».
- **Impacto:** el glosario pierde precisión operativa y deja de conservar algunos términos y atributos definidos en la fuente.
- **Corrección requerida:** restituir los detalles y el término fuente que falten, manteniendo el glosario al final del módulo. Los conceptos adicionales (GNSS, trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID) pueden permanecer como entradas complementarias si no desplazan ni alteran los términos originales.
- **Dependencias o dudas:** ninguna para restituir la información textual; revisar después legibilidad y desplazamiento horizontal de la tabla.

### QA-VIS-004 — Diferencia terminológica en el cálculo de posición satelital
- **Módulo/sección:** M1, «1.1.2. Fundamentos de Funcionamiento».
- **Prioridad:** baja.
- **Estado:** confirmado; decisión técnica pendiente.
- **Fuente:** Parte I DOCX, párrafo 122; PDF p. 6, donde se utiliza «Triangulación» y se mencionan latitud, longitud y altitud.
- **Web:** `modulos/modulo1.html`, línea 48.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la web reemplaza el rótulo fuente «Triangulación» por «Trilateración y cálculo de posición», añade una explicación de por qué considera adecuado el segundo término y no explicita la altitud en esa frase.
- **Impacto:** existe una modificación terminológica y una diferencia de alcance respecto del texto fuente.
- **Corrección requerida:** mantener la discrepancia documentada y solicitar validación técnica antes de decidir la redacción final. No revertir ni consolidar la corrección terminológica por suposición; conservar la información fuente sobre las coordenadas.
- **Dependencias o dudas:** aprobación del responsable técnico sobre el término y la formulación que debe publicarse.

## 11. Estado de cobertura de M1
- **Estructura editorial:** conforme preliminar, incluyendo introducción, navegación y posición final del glosario.
- **Texto fuente páginas 5–8:** cotejado; hallazgos QA-VIS-002, QA-VIS-003 y QA-VIS-004 registrados.
- **Medios fuente en páginas 5–8:** no se identificaron imágenes fuente en los pasajes correspondientes.
- **Navegación dinámica:** QA-VIS-001 confirmado por inspección estática.
- **Inspección visual en navegador y responsive móvil/escritorio:** pendiente.
- **Cobertura de Parte I completa:** no cerrada; el resto de Parte I se cotejará con los módulos de destino (incluidos M2 y M5) según la secuencia del manual.

## 12. Próximo paso de auditoría
Continuar con el cotejo de M2 contra las secciones correspondientes de Parte I y las páginas del PDF, incluyendo modelos, funcionalidades, tablas, pines e imágenes. Mantener separados los hallazgos de M1 ya confirmados y las validaciones de navegador pendientes.

## 12. Cotejo de contenido — Módulo 2 / Parte I (2026-12-07)

**Fuentes cotejadas:** PDF consolidado, páginas 9–13; DOCX Parte I, párrafos 199–395 y tablas 1–5. La comparación textual se apoya en el extracto de fuente y en el contexto OOXML de imágenes. La inspección visual individual de las figuras y etiquetas permanece pendiente.

### Resultados conformes
- La introducción de Parte II y la clasificación de capacidades/telemetría (PDF p. 9; DOCX párrafos 199–208) se reflejan en la arquitectura de hardware de M2.
- El apartado de unidades descontinuadas conserva el criterio de reemplazo por modelo vigente y el reporte a Central de Monitoreo y a un superior (PDF p. 9; M2 líneas 97–103).
- Los modelos GV300W y GV310LAU se identifican correctamente. La web incluye la advertencia sobre la diferencia de rango de alimentación: texto fuente 8–36 V frente a etiquetas de variantes 8–32 V, y exige validar modelo/revisión exactos (M2 líneas 108–120). Esta discrepancia de la fuente está explicitada; no se registra como defecto web.
- La guía de conexión rápida y las asignaciones principales del conector GV300 se conservan en la lista de pines de M2, incluidos los pines 1–16, sus funciones y la indicación de aislar conductores no utilizados.
- Las tablas de colores GV58LAU y GV75W mantienen las asignaciones principales de la fuente.

### QA-VIS-005 — Se omiten precauciones específicas del modelo GV58LAU
- **Módulo/sección:** M2, «Modelo GV58LAU».
- **Prioridad:** alta.
- **Estado:** confirmado.
- **Fuente:** PDF p. 12, precaución del GV58LAU; DOCX Parte I, contexto de GV58LAU e imágenes 9–11.
- **Web:** `modulos/modulo2.html`, líneas 182–239.
- **Viewport/navegador:** cotejo textual estático; presentación responsive pendiente.
- **Evidencia observada:** la fuente indica expresamente que la unidad no cuenta con fusible aéreo y que, en las versiones sin conector, debe conectarse primero la terminal negativa del GPS. La web reemplaza esa advertencia por una indicación genérica de seguir la secuencia del fabricante y no establece una regla universal por color; no conserva la ausencia de fusible aéreo ni la condición específica de las versiones sin conector.
- **Impacto:** se pierde una precaución particular del modelo y una condición relevante para reconocer la protección del circuito.
- **Corrección requerida:** conservar la advertencia específica de ausencia de fusible aéreo y la condición de versión sin conector, redactándolas con el alcance exacto de la fuente y sin convertirlas en una regla universal para otras revisiones.
- **Dependencias o dudas:** validar el alcance de la secuencia de conexión con la ficha técnica/revisión del equipo antes de publicar la redacción final.

### QA-VIS-006 — La instrucción web para GV75W contradice el procedimiento de la fuente
- **Módulo/sección:** M2, «Modelo GV75W (Waterproof)».
- **Prioridad:** alta.
- **Estado:** confirmado; requiere decisión técnica del responsable.
- **Fuente:** PDF p. 13, precaución GV75W; DOCX Parte I, párrafos 391–395 y tabla 5.
- **Web:** `modulos/modulo2.html`, líneas 290–300.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la fuente indica cubrir los empalmes contra la humedad y describe una vulnerabilidad de contacto en el conector de fábrica; prescribe empalmar directamente los cables del arnés sin eliminar el conector. La web indica lo contrario como criterio general: no eliminar el conector ni realizar empalmes directos y suspender la instalación para consultar por un reemplazo.
- **Impacto:** existe una contradicción directa entre dos instrucciones operativas para el mismo modelo; el técnico recibiría indicaciones incompatibles.
- **Corrección requerida:** no cambiar el procedimiento durante esta auditoría. Solicitar decisión técnica documentada sobre la vigencia y alcance de la instrucción fuente y de la restricción web. No generalizar la decisión a otros modelos o revisiones.
- **Dependencias o dudas:** confirmación del fabricante o del responsable técnico sobre la vulnerabilidad, la revisión del conector y el método de conexión autorizado.

### QA-VIS-007 — Se añaden especificaciones del GV75W no acreditadas por la fuente cotejada
- **Módulo/sección:** M2, descripción del modelo GV75W.
- **Prioridad:** media.
- **Estado:** confirmado; validación OEM pendiente.
- **Fuente:** PDF p. 13 y DOCX Parte I, párrafos 391–394.
- **Web:** `modulos/modulo2.html`, líneas 254–257.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la fuente describe uso en motocicletas, cuatrimotos y vehículos expuestos a la intemperie, con resistencia a humedad, polvo y vibraciones. La web añade «maquinaria pesada» y una clasificación «IP67», que no aparecen en el pasaje fuente cotejado.
- **Impacto:** se publican usos y una clasificación de protección que pueden interpretarse como especificaciones confirmadas del equipo.
- **Corrección requerida:** verificar esos datos con documentación oficial del modelo y revisión exactos. Si no existe respaldo OEM, retirar únicamente las afirmaciones añadidas y conservar la descripción original.
- **Dependencias o dudas:** ficha técnica oficial GV75W y confirmación de variante.

### QA-VIS-008 — La descripción del pin de tierra GV300 pierde el punto de conexión indicado en la fuente
- **Módulo/sección:** M2, pines comunes de la serie GV300, pin 6.
- **Prioridad:** media.
- **Estado:** confirmado.
- **Fuente:** PDF p. 12 y DOCX Parte I, tabla 3: conexión directa al chasis o al borne negativo de la batería.
- **Web:** `modulos/modulo2.html`, líneas 137–145.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la fuente especifica el punto de conexión; la web resume la indicación como «se conecta a tierra del vehículo» sin conservar los dos puntos fuente.
- **Impacto:** se pierde precisión en la descripción de la conexión negativa.
- **Corrección requerida:** restituir la referencia al chasis o al borne negativo de la batería, manteniendo el alcance de la fuente y sin convertirlo en una asignación universal para todos los vehículos.
- **Dependencias o dudas:** verificar la redacción con el procedimiento de instalación aplicable.

### QA-VIS-009 — Se omite la diferencia entre versiones GV58LAU con y sin conector desmontable
- **Módulo/sección:** M2, «Modelo GV58LAU».
- **Prioridad:** media.
- **Estado:** confirmado.
- **Fuente:** PDF p. 12 y DOCX Parte I, párrafo 368.
- **Web:** `modulos/modulo2.html`, líneas 182–185.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la fuente diferencia las versiones iniciales sin conector desmontable de las versiones modernas con arnés directo. La web describe de forma general los cables integrados al chasis, sin conservar esa evolución entre versiones.
- **Impacto:** el lector puede asumir que todas las revisiones tienen la misma configuración física.
- **Corrección requerida:** recuperar la distinción por versión y mantener la instrucción de verificar el equipo exacto antes de intervenir.
- **Dependencias o dudas:** identificar las variantes documentadas en la ficha técnica correspondiente.

### Cobertura visual de M2 — pendiente
- DOCX Parte I identifica medios para unidades descontinuadas (image3), modelos en uso (image4/image5), GV300 (image6/image7/image8), GV58LAU (image9–image11) y GV75W (image12). M2 contiene figuras y etiquetas relacionadas, pero no se declara equivalencia visual confirmada hasta cotejar cada recurso fuente con la figura web en contexto.
- Pendiente comparar orden, recorte visible, proporción, nitidez, escala y ubicación de cada figura, además de tablas y etiquetas.
- El bloque 2.3 de periféricos y 2.4 de CAN/LIN requiere cotejo con las fuentes de sus respectivos contenidos; no se considera cubierto por las páginas 9–13 de Parte I.

## 13. Estado de cobertura de M2
- **Texto modelos/GV300/GV58LAU/GV75W:** cotejado parcialmente; QA-VIS-005 a QA-VIS-009 registrados.
- **Figuras, etiquetas, tablas y recortes:** pendientes de cotejo visual individual.
- **Periféricos y CAN/LIN:** pendiente localizar y cotejar sus fuentes correspondientes.
- **Pruebas responsive:** pendientes.

## 14. Próximo paso de auditoría
Continuar con el cotejo de M3 y las fuentes de recepción/identificación del vehículo, manteniendo abiertos los hallazgos de M2 que requieren validación OEM.

## 14. Cotejo de contenido y medios — Módulo 3 / Parte II (2026-12-07)

**Fuentes cotejadas:** PDF consolidado, páginas 20–35; DOCX Parte II, párrafos 154–245 y contexto de imágenes asociado a recepción/inspección. La comparación textual cubre preparación, formulario, recepción, identificación, área de trabajo, inspección visual, encendido, comunicación con el cliente y la sección inicial de consideraciones preinstalación.

### Resultados conformes
- **Preparación logística:** la lista web incluye el dispositivo GPS, arnés, OT, herramientas, consumibles, terminales de tierra, relé de cinco pines y pulsador SOS, en correspondencia con DOCX Parte II, párrafos 154–165. La web desglosa algunos consumibles adicionales.
- **Formulario y registro:** la web conserva el propósito de la orden, los datos del cliente/vehículo/equipo y la importancia de documentar el servicio (DOCX párrafos 170–179; PDF pp. 21–22). La comparación visual de todos los campos del formulario y de sus imágenes fuente queda pendiente.
- **Inspección visual interior/exterior:** se conservan las verificaciones principales de paneles, parabrisas, asientos, alfombras, herramientas, llanta de repuesto, carrocería, luces, retrovisores, insignias y neumáticos (PDF pp. 30–31).
- **Comunicación de resultados:** se conservan el informe de observaciones, la solicitud de contacto y la firma de conformidad del cliente (PDF p. 32).
- **Imágenes verificadas visualmente:** las fuentes DOCX Parte II image15, image16 e image17 coinciden visualmente con `m3_identificacion_vehiculo.webp`, `m3_aseguramiento_area_trabajo.webp` y `m3_protocolo_inspeccion_visual_interior.webp`, respectivamente. Se conserva el contenido integrado, orden de pasos y rótulos principales de estas tres figuras.
- **No desconectar la batería:** la advertencia general del PDF p. 32 se conserva en M3 y se amplía con condiciones de seguridad. No se registra como discrepancia.

### QA-VIS-010 — La secuencia de recepción cambia y duplica el acercamiento al cliente
- **Módulo/sección:** M3, recepción, aproximación inicial, identificación del vehículo y aseguramiento del área.
- **Prioridad:** media.
- **Estado:** confirmado.
- **Fuente:** DOCX Parte II, párrafos 182–245; PDF pp. 23–27. La secuencia fuente inicia con aproximación al cliente (p. 23), continúa con identidad del vehículo (p. 24), área de trabajo (p. 25), inspección visual (p. 26) y encendido (p. 27).
- **Web:** `modulos/modulo3.html`, líneas 155–229.
- **Viewport/navegador:** cotejo textual/estructural estático.
- **Evidencia observada:** la web presenta «Recepción del vehículo» con saludo inicial y disponibilidad/aseguramiento del área; después vuelve a presentar «Aproximación Inicial con el Cliente» y repite el saludo/presentación. Además, la confirmación de identidad aparece en 3.1.6.1, después de la inspección visual interior, mientras que en la fuente la identidad se confirma antes del aseguramiento del área y de la inspección.
- **Impacto:** el flujo web puede hacer que se repita la interacción con el cliente y que la inspección visual preceda a la verificación formal de identidad del vehículo.
- **Corrección requerida:** revisar el orden y eliminar la duplicación de saludo si no responde a una decisión editorial aprobada. Mantener el flujo operativo de identificación antes de la inspección, salvo validación expresa de un orden alternativo.
- **Dependencias o dudas:** confirmar con el responsable si la nueva secuencia fue una adaptación intencional o una desviación accidental.

### QA-VIS-011 — La fuente presenta dos secuencias distintas para el modo de ignición Smart Key
- **Módulo/sección:** M3, procedimiento de encendido.
- **Prioridad:** baja.
- **Estado:** diferencia confirmada; decisión técnica pendiente.
- **Fuente:** PDF p. 27. El texto indica una pulsación para el arranque Smart Key, mientras que el esquema de pasos describe dos pulsaciones para activar la ignición y comprobar los testigos.
- **Web:** `modulos/modulo3.html`, líneas 249–270.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la web evita fijar un número universal de pulsaciones y remite a la secuencia del fabricante, separando el modo de ignición del arranque. Esto difiere de las dos indicaciones no coincidentes que aparecen en la fuente.
- **Impacto:** la discrepancia original puede generar confusión; imponer un número fijo también puede resultar incorrecto para modelos distintos.
- **Corrección requerida:** mantener la instrucción específica del fabricante y solicitar validación técnica para cerrar la discrepancia documental. No sustituirla por un número universal sin confirmar los modelos.
- **Dependencias o dudas:** validar la secuencia por tipo de sistema Smart Key y fabricante.

### QA-VIS-012 — Diferencia técnica sobre el uso del probador de línea para estimar voltaje
- **Módulo/sección:** M3, verificación del voltaje en cabina.
- **Prioridad:** alta.
- **Estado:** confirmado; validación técnica pendiente.
- **Fuente:** PDF p. 34, que propone observar el brillo/intensidad del probador de línea como referencia aproximada del voltaje.
- **Web:** `modulos/modulo3.html`, líneas 297–300.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la web indica expresamente que no se determine el voltaje por el brillo del probador y prioriza la medición con multímetro configurado correctamente. Es una diferencia directa respecto del procedimiento fuente.
- **Impacto:** cambia el método de identificación del voltaje y puede afectar decisiones posteriores sobre selección de componentes. Además, las imágenes fuente 18 y 19 del DOCX Parte III muestran el uso del probador de línea y no aparecen referenciadas en M3.
- **Corrección requerida:** conservar el criterio web más restrictivo durante la auditoría y someter la diferencia a validación técnica documentada. No restituir el método basado en brillo sin aprobación y análisis de seguridad.
- **Dependencias o dudas:** confirmar el método de medición autorizado por las normas técnicas vigentes y la documentación del fabricante del vehículo.

### Cobertura visual pendiente de M3
- Se verificaron visualmente tres figuras fuente seleccionadas: identificación del vehículo (image15), aseguramiento del área (image16) e inspección visual interior (image17). Las tres coinciden con los recursos web indicados arriba.
- Pendiente cotejar las figuras fuente de aproximación al cliente, formulario/orden de trabajo, testigos del tablero, controles interiores/exteriores, baterías, voltaje y relé, incluyendo sus recortes, dimensiones relativas, rótulos, orden y contexto. Se confirma que la fotografía de baterías de la Parte III, imagen 14, no está en M3: la web presenta esquemas de serie/paralelo, pero no la fotografía de las baterías instaladas en el vehículo.
- El inventario de imágenes fuente contiene formatos no estándar (WMF/EMF/WDP) en otras secciones; no se aprueba su omisión ni sustitución sin inspección individual.

## 15. Estado de cobertura de M3
- **Texto de recepción/inspección:** cotejado; QA-VIS-010 a QA-VIS-012 registrados.
- **Imágenes fuente:** 3 coincidencias visuales confirmadas; el resto pendiente.
- **Formulario de OT y campos:** cotejo visual pendiente.
- **Consideraciones preinstalación:** cotejo textual parcial; páginas 32–35 incluidas en la revisión.
- **Responsive y navegación en navegador:** pendiente.

## 16. Próximo paso de auditoría
Continuar con M4 y sus fuentes correspondientes, sin cerrar los hallazgos de M3 que requieren validación técnica ni dar por completada la comparación visual de todos sus recursos.

### QA-VIS-013 — La fotografía fuente de baterías reales en serie/paralelo no está representada en M3

- **Módulo/sección:** M3, verificación del sistema de baterías.
- **Prioridad:** media.
- **Estado:** omisión visual confirmada; decisión editorial pendiente.
- **Fuente:** DOCX Parte III, imagen 14 (fotografía de dos baterías instaladas en serie y dos en paralelo).
- **Web:** `modulos/modulo3.html`, líneas 282–294.
- **Viewport/navegador:** cotejo estático de recursos y referencias HTML.
- **Evidencia observada:** la fuente incluye una fotografía de instalación real con las etiquetas «Baterías en Serie» y «Baterías en Paralelo». M3 contiene un diagrama general y esquemas separados de conexión en serie y paralelo, pero no utiliza la fotografía original.
- **Impacto:** se conserva la explicación conceptual, pero se pierde el ejemplo fotográfico de instalación física.
- **Corrección requerida:** decidir si se incorpora la fotografía como complemento de los esquemas o si se aprueba formalmente su sustitución. No retirar los diagramas web.
- **Dependencias o dudas:** confirmar si el material fotográfico debe conservarse por trazabilidad editorial o si los esquemas se consideran reemplazo suficiente.


## 16. Cotejo de contenido y medios — Módulo 4 / Partes III–V (2026-12-07)

**Fuentes cotejadas:** DOCX Parte III, párrafos 108–236 y 136–161; DOCX Parte IV, párrafos 1–138 y 140–171; PDF de las secciones de micrófono/parlante, páginas 84–87. Se revisó el contenido web de arnés, conexiones, calibre de cables, recorrido, empalmes, terminales, calidad de instalación y periféricos.

### Resultados conformes
- **Calibres:** la web conserva la asignación fuente de cable café calibre 16 para conexiones del relé/circuito de corte y calibre 22 para extensiones del arnés, además de la prohibición de sustituir calibre 16 por 22 en el circuito de corte y de respetar el código de colores (DOCX Parte III, párrafos 227–236).
- **Puntos de conexión y recorrido:** se conservan los cuatro puntos de referencia (switch/Push Start, detrás del clúster, fusilera de cabina y posapié/estribo) y la planificación del recorrido (DOCX Parte III, párrafos 211–225).
- **Distribución del arnés:** se conserva el criterio de seguir el arnés original, sujetar con fajillas, evitar calor, humedad, bordes y partes móviles, y distribuir unidad, alimentación, relé y botón de pánico para que no queden concentrados ni visibles (DOCX Parte III, párrafos 208 y 222–225).
- **Empalmes y encintado:** la web conserva las técnicas Wester Short y tipo T, los criterios de derivación según calibre, los empalmes escalonados y las técnicas de encintado descritas en DOCX Parte IV, párrafos 21–67.
- **Terminales:** se conservan las recomendaciones de terminales hembra, anillo/horquilla, crimpado y conexión a chasis/batería de DOCX Parte IV, párrafos 68–138. El detalle de configuración de terminales y pines de relé se encuentra también en M7, por lo que no se marca como omisión de M4.
- **Medios cotejados visualmente:** cuatro imágenes de la fuente Parte III coinciden con los recursos web: image39 ↔ `m4_puntos_conexion_arnes.jpg`; image40 ↔ `m4_ruta_cableado_puerta_estribo.jpg`; image41 ↔ `m4_calibres_cableado_referencia.png`; image42 ↔ `m4_empalmes_escalonados.png`. Se conservan los rótulos de calibres 16/22 y el contenido de las fotografías de recorrido/empalmes.
- **Limpieza:** el apartado web conserva los criterios fuente de higiene durante la instalación, retiro de residuos y entrega del vehículo limpio (DOCX Parte III, párrafos 136–161).

### QA-VIS-014 — La prohibición general de soldadura contradice la fuente específica del micrófono
- **Módulo/sección:** M4, bloque global posterior a 4.5 «Periféricos adicionales» y servicio de micrófono.
- **Prioridad:** alta.
- **Estado:** confirmado; validación técnica pendiente.
- **Fuente:** PDF, páginas 84–86, «Servicio de Micrófono» y «Consideraciones de Instalación».
- **Web:** `modulos/modulo4.html`, líneas 490–491 y 512–549.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la fuente recomienda empalmar los conductores del micrófono mediante soldadura con estaño, aislar cada unión y, si no es posible soldar, utilizar un empalme tipo «cola de rata». La web no conserva esa instrucción específica y añade una advertencia global que afirma que debe evitarse la soldadura automotriz y priorizar empalmes Western Union o terminales remachables.
- **Impacto:** se presenta como prohibición general una modificación que contradice el método específico de la fuente para el micrófono. El rótulo «Norma Técnica» también atribuye carácter normativo a una recomendación sin identificar una norma externa.
- **Corrección requerida:** solicitar validación técnica del método aplicable al micrófono y del alcance de la recomendación general. No extender una prohibición a todos los periféricos ni restaurar la soldadura sin confirmar el procedimiento aprobado. Diferenciar expresamente el método autorizado para micrófono del método para los demás empalmes.
- **Dependencias o dudas:** aprobación técnica documentada y, si se invoca una norma externa, identificación de su referencia.

### QA-VIS-015 — Se omiten detalles fuente de conexión y ubicación del micrófono
- **Módulo/sección:** M4, «4.5. Periféricos adicionales — Micrófono».
- **Prioridad:** media.
- **Estado:** confirmado.
- **Fuente:** PDF pp. 84–86: cable rojo a pin 1 (MICP), cable dorado a pin 2 (AGND), aislamiento individual, y ejemplos de ubicación oculta (esquina superior izquierda del parabrisas o panel de la luz de cabina).
- **Web:** `modulos/modulo4.html`, líneas 490–491.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la web conserva la compatibilidad con GV300W/GV310LAU, la confidencialidad y la coordinación con Monitoreo, pero no incluye la asignación de los dos conductores del micrófono a sus pines ni los ejemplos fuente de ubicación discreta y protegida.
- **Impacto:** el contenido específico del periférico queda incompleto en M4, aunque las funciones generales de pines de micrófono aparecen en el módulo de modelos.
- **Corrección requerida:** recuperar los datos de conexión y ubicación de la fuente o enlazar de forma inequívoca al apartado donde estén desarrollados, evitando duplicar información sensible de ubicación más allá de lo necesario para el instalador.
- **Dependencias o dudas:** confirmar que los pines y colores se mantengan para las revisiones GV300W/GV310LAU contempladas.

### QA-VIS-016 — La afirmación «Norma Técnica» sobre Western Union no tiene respaldo identificado
- **Módulo/sección:** M4, advertencia global al final de la página.
- **Prioridad:** media.
- **Estado:** confirmado; referencia normativa pendiente.
- **Fuente:** DOCX Parte IV, párrafos 21–67, que describen Wester Short y empalmes tipo T; no se identifica una norma formal que obligue a priorizar Western Union.
- **Web:** `modulos/modulo4.html`, líneas 516–549.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la web rotula «Norma Técnica» una recomendación de priorizar empalmes Western Union con cinta de alta tensión o terminales remachables, mientras que las fuentes describen Wester Short, empalmes tipo T y métodos específicos según la derivación.
- **Impacto:** se puede interpretar como obligación normativa una recomendación que no cita documento, estándar ni autoridad técnica, y se mezclan nombres de técnicas diferentes.
- **Corrección requerida:** identificar la norma o fuente que respalda esa afirmación; si no existe, cambiar el rótulo por «Recomendación de instalación» y no sustituir los métodos concretos descritos en la fuente.
- **Dependencias o dudas:** referencia técnica que autorice el término «Norma Técnica» y el alcance del método recomendado.

### Cobertura visual pendiente de M4
- Se verificaron cuatro imágenes fuente de arnés, calibres, recorrido y empalmes escalonados. La correspondencia visual fue confirmada.
- Pendiente cotejar las imágenes de empalmes Wester Short, derivaciones tipo T, terminales, relés, motocicleta y demás periféricos, además de las imágenes de evidencia fotográfica.
- Pendiente validar la legibilidad de tablas/listas de comprobación, el orden de las figuras y la visualización en móvil/escritorio.
- La comparación de la sección de micrófono se limita al texto; la figura fuente y su ubicación web requieren revisión visual adicional.

## 17. Estado de cobertura de M4
- **Texto de arnés, calibres, recorrido, empalmes y terminales:** cotejado parcialmente y conforme en los puntos indicados.
- **Medios fuente:** cuatro coincidencias visuales confirmadas; el resto pendiente.
- **Micrófono:** QA-VIS-014/014 registrados; método y detalles de conexión requieren validación.
- **Rótulo «Norma Técnica»:** QA-VIS-016 registrado.
- **Pruebas, aceptación, periféricos adicionales y responsive:** cotejo pendiente de cierre.

## 18. Próximo paso de auditoría
Continuar con M5 y las fuentes que correspondan a las funciones/periféricos y pruebas de instalación; mantener abiertos QA-VIS-014 a QA-VIS-016 hasta recibir validación técnica.

## 18. Cotejo de contenido — Módulo 5 / Parte II y Parte III (2026-12-07)

**Fuentes cotejadas:** PDF pp. 14–20; DOCX Parte II, párrafos 1–165; y para prevención de cables/desmontaje, DOCX Parte III, párrafos 108–193. Se revisaron multímetro, probador de línea, desarmadores, cúter, pelacables, remachadora, otras herramientas, materiales, medidas de seguridad y prevención de cortocircuitos.

### Resultados conformes
- **Multímetro:** se conserva la medición de voltaje, resistencia y continuidad y se amplían las precauciones para medición de corriente en serie, evitando conectar el amperímetro directamente entre bornes de batería (PDF p. 14).
- **Probador de línea:** la descripción de probadores digitales e incandescentes, limitaciones para pulsos negativos y necesidad de confirmar mediciones críticas con multímetro corresponde a PDF p. 15. La web incorpora advertencias adicionales para CAN/LIN, airbags y salidas electrónicas.
- **Cúter, pelacables y remachadora:** se conserva la función, el uso correcto y las precauciones descritas en PDF pp. 17–19.
- **Materiales de instalación:** la lista web mantiene GPS, arnés, OT, herramientas, cinta/cinchos, terminales de tierra, relé de cinco pines y pulsador SOS, en correspondencia con PDF p. 20 y DOCX Parte II, párrafos 154–165.
- **No desconectar batería:** la advertencia se conserva y se repite en los apartados de prevención, de acuerdo con el criterio del manual fuente.

### QA-VIS-016 — Se añaden medidas de herramientas y compatibilidad de vehículo sin respaldo en el pasaje fuente
- **Módulo/sección:** M5, «5.1. Herramientas y Equipo de Medición — Desarmadores».
- **Prioridad:** media.
- **Estado:** confirmado; referencia técnica pendiente.
- **Fuente:** PDF p. 16 y DOCX Parte II, párrafos 1–34.
- **Web:** `modulos/modulo5.html`, línea 40.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la web añade puntas Torx y hexagonales, cubos de 5.5 mm (asociados a Ford Escape 2008–2012), 7 mm y 10 mm. El pasaje fuente solo identifica Phillips y planos, indica que las medidas varían según marca/modelo/año y describe el uso de herramientas plásticas.
- **Impacto:** se publican medidas y una compatibilidad de modelo/año como referencia concreta sin respaldo en la fuente cotejada.
- **Corrección requerida:** aportar una fuente técnica para las medidas y la referencia Ford Escape; si no existe, conservar la formulación general de la fuente y no presentar esas medidas como requisito.
- **Dependencias o dudas:** referencia de servicio específica por modelo/año.

### QA-VIS-017 — Contradicción interna sobre estimar voltaje mediante el brillo del probador de línea
- **Módulo/sección:** M5, «Probador de línea», en relación con M3 «Verificación del voltaje en cabina».
- **Prioridad:** alta.
- **Estado:** confirmado.
- **Fuente:** PDF p. 15 y p. 34; la fuente permite usar el brillo como referencia aproximada.
- **Web:** `modulos/modulo5.html`, líneas 93–100, frente a `modulos/modulo3.html`, línea 300.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** M5 indica que la lámpara incandescente puede ofrecer una referencia visual aproximada de tensión según su intensidad, mientras que M3 indica expresamente que no se determine el voltaje por el brillo del probador y prioriza el multímetro.
- **Impacto:** el manual web ofrece dos criterios distintos sobre el mismo método de comprobación.
- **Corrección requerida:** unificar el criterio técnico entre M3 y M5 y aclarar que la lectura visual no sustituye la medición con multímetro. Mantener las restricciones para circuitos electrónicos sensibles y no recomendar una prueba que no esté autorizada para el circuito concreto.
- **Dependencias o dudas:** validación del responsable técnico sobre el alcance permitido del probador incandescente.

### QA-VIS-018 — Se repiten bloques de contenido entre M4, M5 y M6
- **Módulo/sección:** M5, «5.4. Prevención de Cortocircuito y Manejo de Herramientas», en relación con M4 y M6.
- **Prioridad:** baja.
- **Estado:** confirmado.
- **Fuente:** DOCX Parte III, párrafos 108–131 (cables coaxiales/fibra óptica), 163–193 (desmontaje de paneles) y 136–161 (higiene/limpieza).
- **Web:** M4, «Identificación de cables especiales y circuitos sensibles»; M5, líneas 317–387; M6, «6.1 Herramientas de Desmontaje» y «6.2 Procedimiento General de Desmonte».
- **Viewport/navegador:** cotejo estructural/textual estático.
- **Evidencia observada:** M5 vuelve a desarrollar la identificación de coaxial/fibra óptica que ya aparece en M4 y añade un bloque completo de técnicas para desmontar plásticos que también tiene un módulo propio en M6. Los criterios de limpieza se desarrollan además en M4 y M6.
- **Impacto:** el lector puede encontrar instrucciones repetidas en distintos módulos, con riesgo de divergencias cuando se actualice una sola copia.
- **Corrección requerida:** definir un módulo canónico para el desarrollo completo de cada tema y dejar en los otros módulos una advertencia breve o referencia cruzada. No eliminar los recordatorios de seguridad necesarios.
- **Dependencias o dudas:** decisión editorial sobre ubicación canónica de identificación de cables, desmontaje y limpieza.

### Cobertura visual pendiente de M5
- Se identificaron recursos para puntas de desarmador, multímetro, probador de línea, cúter, pelacables, remachadora, ropa/EPP, prevención de cortocircuitos, cables especiales y desmontaje.
- No se completó el cotejo individual de las imágenes fuente de herramientas contra cada recurso web; se mantiene pendiente la revisión de exactitud, tipo de recurso (fotografía/ilustración/icono), recorte, proporción, orden y legibilidad.
- El rótulo `warning-icon` se utiliza como icono de advertencia y no debe confundirse con una figura didáctica del manual.

## 19. Estado de cobertura de M5
- **Texto de herramientas y seguridad:** cotejado parcialmente; QA-VIS-016/017/018 registrados.
- **Imágenes y diagramas:** inventariados; cotejo visual individual pendiente.
- **Responsive y Beta:** pendiente.

## 20. Próximo paso de auditoría
Continuar con M6 y cotejar desmontaje, prevención de daños, limpieza, retiro y desinstalación contra sus fuentes, manteniendo QA-VIS-018 abierto para decisión editorial.

## 20. Cotejo de contenido — Módulo 6 / Partes III y VII (2026-12-07)

**Fuentes cotejadas:** PDF pp. 100–108; DOCX Parte VII, apartados VIII «Desinstalación» y IX «Reactivación»; y PDF pp. 101–103 para checklist/requisitos posteriores a la instalación. Se revisaron desmontaje, reinstalación de paneles, limpieza, almacenamiento, desinstalación y reactivación.

### Resultados conformes
- **Reinstalación de paneles:** M6 conserva la revisión de tornillos, clips, grapas, pines, alineación, conectores y ausencia de piezas flojas o deformadas (PDF p. 100).
- **Higiene y limpieza:** el bloque de limpieza web conserva la retirada de residuos, herramientas, tornillos y materiales; la inspección de tablero, puertas, asientos, alfombras y consola; y la entrega del vehículo limpio (PDF pp. 100–101; DOCX Parte III, sección de higiene).
- **Desinstalación:** la web conserva la necesidad de identificar unidad/accesorios, consultar OT y registros, no intervenir conductores por color, restaurar circuitos, documentar IMEI/SIM y notificar al centro de monitoreo (PDF pp. 104–107).
- **Reactivación:** la web conserva la evaluación del estado/soporte del dispositivo, reprogramación por personal autorizado, reemplazo autorizado cuando corresponda, pruebas con monitoreo y actualización de OT (PDF p. 108).

### QA-VIS-019 — Se omite el método fuente de localización mediante el botón de pánico y su figura
- **Módulo/sección:** M6, «6.6. Desinstalación del dispositivo GPS — Preparación y localización».
- **Prioridad:** media.
- **Estado:** confirmado.
- **Fuente:** PDF p. 104, apartado «Métodos para localizar el dispositivo GPS»; DOCX Parte VII, sección VIII, párrafos de localización.
- **Web:** `modulos/modulo6.html`, líneas 177–184.
- **Viewport/navegador:** cotejo textual y de inventario de imágenes.
- **Evidencia observada:** la fuente explica como método recomendado identificar primero el botón de pánico y seguir cuidadosamente su cableado hasta el arnés principal del GPS; incluye una figura explicativa. La web menciona revisar OT/fotografías, consultar personal y localizar accesorios, pero no conserva ese método ni la figura.
- **Impacto:** se pierde un método de localización concreto que puede facilitar la búsqueda de una unidad oculta.
- **Corrección requerida:** incorporar el método de forma condicional («cuando exista botón de pánico instalado») y recuperar la figura fuente o una representación equivalente validada, manteniendo la advertencia de no seguir ni intervenir cables sin confirmar su función.
- **Dependencias o dudas:** verificar la correspondencia de la figura fuente con el texto y mantener la condición de que el botón exista.

### QA-VIS-020 — La reactivación omite el umbral temporal y las condiciones específicas de reemplazo con unidad REC
- **Módulo/sección:** M6, «6.7. Reactivación del servicio GPS».
- **Prioridad:** media.
- **Estado:** confirmado.
- **Fuente:** PDF p. 108, sección IX «Reactivación»; DOCX Parte VII, apartado IX.
- **Web:** `modulos/modulo6.html`, líneas 204–224.
- **Viewport/navegador:** cotejo textual estático.
- **Evidencia observada:** la fuente define la reactivación para servicios vencidos o suspendidos durante un mes o más; la web omite ese umbral. La fuente establece que una unidad descontinuada debe reemplazarse por una unidad REC (reprogramada y recuperada), y contempla una excepción autorizada para sustituir una unidad vigente por REC cuando no hay tiempo para reprogramar y existe disponibilidad. La web solo habla de reemplazo autorizado/compatibilidad y no conserva la condición REC ni esa excepción específica.
- **Impacto:** se pierde el alcance temporal del procedimiento y la regla operativa para decidir entre reprogramación y reemplazo.
- **Corrección requerida:** restituir el umbral de un mes o más y las condiciones de uso de unidad REC, incluyendo autorización, disponibilidad y compatibilidad. Mantener que el técnico no debe reprogramar por cuenta propia.
- **Dependencias o dudas:** confirmar la vigencia del término REC y el flujo de autorización actual con el área responsable.

### QA-VIS-021 — Se incorporan procedimientos de desmontaje sin correspondencia directa identificada en las fuentes cotejadas
- **Módulo/sección:** M6, «6.1. Herramientas de Desmontaje», «6.2. Procedimiento General de Desmonte», «6.3. Prevención de Daños Estéticos» y «6.5. Retiro y Almacenamiento de Piezas».
- **Prioridad:** baja.
- **Estado:** contenido adicional confirmado; aprobación/trazabilidad pendiente.
- **Fuente:** PDF pp. 100–103 describe reinstalación de paneles, checklist y requisitos de instalación en norma; en los pasajes cotejados no se encontró un procedimiento completo de desmontaje ni una sección independiente de almacenamiento.
- **Web:** `modulos/modulo6.html`, líneas 1–169.
- **Viewport/navegador:** cotejo textual/estructural estático.
- **Evidencia observada:** la web incorpora un procedimiento detallado de desmontaje con herramientas Trim Tools, liberación gradual de clips, protección con cinta de enmascarar y almacenamiento de piezas en bandejas/recipientes. Estos pasos no aparecen desarrollados con ese nivel de detalle en las fuentes cotejadas.
- **Impacto:** no se trata de una omisión, sino de contenido adicional que requiere identificar su origen y aprobación para asegurar que no contradiga procedimientos de fabricante.
- **Corrección requerida:** mantenerlo identificado como ampliación hasta que el responsable confirme su fuente técnica/operativa; añadir referencia documental si existe. No retirar contenido seguro por el solo hecho de no aparecer en el PDF.
- **Dependencias o dudas:** aprobación del responsable y, si corresponde, fuente de capacitación del fabricante.

### Cobertura visual pendiente de M6
- El PDF p. 104 incluye una figura del método de localización por botón de pánico que no aparece en el módulo web; QA-VIS-019 registra la omisión.
- Las imágenes de herramientas Trim Tools y cualquier figura de reinstalación/almacenamiento requieren cotejo visual con los recursos fuente disponibles.
- Pendiente revisión responsive de listas, advertencias y acordeones de desinstalación/reactivación.

## 21. Estado de cobertura de M6
- **Reinstalación y limpieza:** texto cotejado y conforme en los puntos indicados.
- **Desinstalación:** texto cotejado; QA-VIS-019 registrado.
- **Reactivación:** texto cotejado; QA-VIS-020 registrado.
- **Contenido adicional de desmontaje/almacenamiento:** QA-VIS-021 registrado para trazabilidad.
- **Figuras y responsive:** pendientes.

## 22. Próximo paso de auditoría
Continuar con M7 y cotejar relés, bloqueo, señales, configuraciones de vehículos y ejemplos documentados contra sus fuentes, manteniendo QA-VIS-019 a QA-VIS-021 abiertos.

## 23. Inspección estructural preliminar — Módulo 7 (2026-12-07)

**Alcance de esta pasada:** inventario estático del HTML y de los recursos referenciados en `modulos/modulo7.html`. Esta revisión no se declara como cotejo completo contra el PDF/DOCX ni como aprobación visual en navegador: los archivos fuente binarios no pudieron extraerse en texto mediante la conexión GitHub disponible en esta sesión. No se atribuyen omisiones ni diferencias de contenido a la fuente sin esa comparación.

### Estructura observada
- El módulo presenta cinco acordeones principales: configuración/conexión de relés; identificación avanzada de conductores y señales; identificación IGN; identificación START; métodos de apagado remoto.
- Dentro de los paneles se encuentran apartados de relés, corte de ignición, señales, caja de fusibles, Push Start, bomba de combustible, BCM, bloqueo de arranque y motocicletas.
- Se identifican fotografías, diagramas, iconos de bloqueo/desbloqueo, advertencias y reproductores de video. Los elementos de advertencia usan el recurso `warning_icon1.png` con la clase `warning-icon`; no deben clasificarse como figuras didácticas.
- Se identifican seis instancias de reproductor con cuatro identificadores de video distintos: `qtF-RcteLsk`, `gukqmK_ywoU`, `Cn7qpCiL9WU` e `IfSSr1jprfs`. La repetición de algunos videos corresponde a contextos diferentes y no se registra como duplicación defectuosa sin revisar la intención fuente.

### QA-VIS-022 — Repetición del mismo recurso compuesto de iconos Lock/Unlock
- **Módulo/sección:** M7, apartado 7.2.2, procedimiento de verificación de doble estado.
- **Prioridad:** baja; revisión visual/editorial.
- **Estado:** duplicación de referencia confirmada en HTML; pertinencia de la repetición pendiente.
- **Web:** `modulos/modulo7.html`; el mismo archivo `m7_bloqueo_seguros_iconos.png` aparece dos veces en el mismo bloque, con pies de figura equivalentes.
- **Evidencia observada:** ambas figuras referencian exactamente el mismo recurso compuesto, cuyo texto alternativo describe varios estados de cierre/apertura de seguros. En otras partes del módulo también existen recursos separados para los iconos de cierre y apertura (`m7_sleep_mode_locks.png` y `m7_sleep_mode_unlocks.png`).
- **Impacto:** posible repetición visual innecesaria y riesgo de confundir una lámina compuesta con los iconos individuales requeridos para representar Lock y Unlock.
- **Acción requerida:** comparar la figura con la fuente primaria y revisar su función en contexto. Mantener los iconos Lock/Unlock individuales donde corresponda. No retirar la figura compuesta ni cambiar el HTML durante la auditoría.
- **Dependencias:** cotejo del recurso fuente, su secuencia y su ubicación en PDF/DOCX.

### Verificaciones visuales aún pendientes
- Confirmar que el testigo Check Engine (`m7_testigo_motor.webp`) se presente como icono compacto y no como fotografía/figura ampliada. En el HTML se encuentra dentro de un contenedor genérico, sin una clase específica de escala de testigo; esto requiere medición en navegador antes de clasificarlo como defecto.
- Revisar las figuras de relés, arneses, Ford Territory, Push Start, bomba, BCM, bloqueo de arranque y motocicletas contra el recorte, proporción, secuencia y posición de las fuentes.
- Confirmar que los triángulos de advertencia y los avisos se mantengan como iconos junto a su texto, no como imágenes de ancho completo.
- Probar los seis reproductores, audio/video reales y enlaces alternativos en navegador.
- Verificar M7 en 360/390/768/1024/1366/1440 px; no se dispone de evidencia visual de navegador en esta pasada.

### Estado de cobertura de M7
- **Inventario HTML y recursos:** realizado parcialmente.
- **Cotejo textual PDF/DOCX:** pendiente.
- **Cotejo individual de imágenes y recortes:** pendiente.
- **Responsive, reproducción audiovisual y navegación:** pendiente.
- **Código y recursos productivos:** sin modificaciones.

## 24. Próximo paso
Completar el cotejo de M7 contra las secciones correspondientes del PDF consolidado y las partes Word, verificando especialmente los diagramas de relés, configuraciones particulares, señales, ejemplos de fusileras, iconos Lock/Unlock, Check Engine, triángulos y videos. Mantener QA-VIS-001 a QA-VIS-022 abiertos según sus dependencias y continuar con M8 solo después de completar esta comparación.


### QA estático complementario de M7 — integridad de referencias
- Se analizaron las referencias locales `src`/`href` de `modulos/modulo7.html` contra el árbol GitHub de la misma revisión.
- **Imágenes:** 53 elementos `img`; todas las rutas locales referenciadas existen en el repositorio.
- **Videos:** 6 elementos `iframe`; 4 IDs únicos de YouTube. Esta comprobación solo confirma el marcado y los destinos declarados, no la reproducción real.
- **Anclas internas:** no se detectaron destinos locales inexistentes.
- **IDs HTML:** no se detectaron IDs duplicados.
- **Recursos repetidos:** `moto_rele_pulso_negativo.webp`, `m7_rele_interfaz_senal_positiva.png`, `m7_bloqueo_seguros_iconos.png` y `m7_advertencia_circuito.png` aparecen dos veces cada uno. La repetición no se clasifica automáticamente como error; se debe validar el contexto y la secuencia de cada aparición contra la fuente. QA-VIS-022 se mantiene centrado en la figura compuesta Lock/Unlock.
- **CI:** no se encontraron ejecuciones de workflow asociadas al evento push para este commit documental.
- **Alcance:** inspección estática únicamente; no sustituye comparación con PDF/DOCX, navegador responsive ni prueba de reproducción.



## 25. Corrección obligatoria del control secuencial y cobertura por módulo (2026-12-07)

La revisión del historial de esta auditoría confirma que existen cotejos textuales registrados para M1–M6, en ese orden. Sin embargo, esos cotejos no equivalen al cierre integral de cada módulo: en todos permanecen verificaciones visuales, de medios, interacción o responsive. M7 solo tiene inventario estructural/estático y **no** tiene todavía cotejo completo contra el PDF y los DOCX. Por tanto, no se debe interpretar que M1–M6 quedaron aprobados ni que M7 puede darse por auditado.

### Regla de avance obligatoria

1. Retomar la cobertura pendiente desde **M1**, sin borrar ni repetir innecesariamente los cotejos textuales ya documentados. Completar primero las áreas pendientes de M1.
2. Cerrar la matriz de M1 con evidencia por sección/subsección y continuar con M2, M3 y sucesivamente, sin saltos.
3. Para cada módulo, recorrer desde el primer bloque visible hasta el último, incluidos glosario y contenido final. No basta con comprobar encabezados o una muestra de secciones.
4. Para cada bloque, contrastar el texto web con las secciones correspondientes del PDF consolidado y de los DOCX fuente aplicables. Registrar la referencia exacta de cada fuente; si una parte Word no corresponde al bloque, dejarlo explícito y justificarlo.
5. Cotejar individualmente imágenes, iconos, fotografías, diagramas, infografías, tablas, formularios, órdenes, pies, recortes, proporción, dimensiones visibles, ubicación y secuencia. Distinguir los iconos de las imágenes didácticas y mantener los criterios del apartado 3.
6. Revisar acordeones, enlaces, panel lateral, animaciones, estados y responsive móvil/escritorio dentro del mismo módulo. Registrar por separado lo que requiera prueba en navegador o Beta.
7. Un módulo solo puede marcarse **completo** cuando todos sus bloques estén clasificados como conformes, discrepancia confirmada o pendiente de evidencia con causa documentada. Un pendiente no puede ocultarse bajo un estado de conformidad general.
8. Solo después de cerrar el módulo actual se inicia el siguiente. Está prohibido adelantar inventarios o auditorías de módulos posteriores mientras queden secciones sin recorrer del módulo en curso, salvo una dependencia técnica imprescindible que se registre y no sustituya la secuencia principal.

### Matriz de secuencia y estado real

| Orden | Módulo | Evidencia ya registrada en esta auditoría | Estado de cierre | Siguiente acción secuencial |
|---:|---|---|---|---|
| 1 | M1 | Cotejo textual PDF pp. 5–8 / DOCX Parte I; QA-VIS-002 a 004 | **Abierto** | Completar inventario/cotejo visual y funcional de todo M1; confirmar que no haya otros bloques o medios sin revisar |
| 2 | M2 | Cotejo textual PDF pp. 9–13 / DOCX Parte I; QA-VIS-005 a 009 | **Abierto** | No avanzar hasta cerrar M1; después completar etiquetas, figuras, arneses, tablas y responsive de M2 |
| 3 | M3 | Cotejo textual PDF pp. 20–35 / DOCX Parte II; tres figuras cotejadas; QA-VIS-010 a 013 | **Abierto** | Completar figuras restantes, OT/formularios, secuencia e interacción y responsive cuando corresponda |
| 4 | M4 | Cotejo textual Partes III–V; cuatro figuras image39–42 cotejadas; QA-VIS-014 a 016 | **Abierto** | Completar el resto de figuras, periféricos, pruebas, aceptación y responsive |
| 5 | M5 | Cotejo textual PDF pp. 14–20 / DOCX Parte II, párrs. 1–165; QA-VIS-016 a 018 | **Abierto** | Cotejar individualmente herramientas, materiales, seguridad, figuras y responsive |
| 6 | M6 | Cotejo textual PDF pp. 100–108 / DOCX Parte VII; QA-VIS-019 a 021 | **Abierto** | Completar figuras, secuencias, acordeones, desinstalación/reactivación y responsive |
| 7 | M7 | Inventario HTML y verificación estática de rutas/IDs solamente; QA-VIS-022 | **No cotejado con fuentes** | Esperar cierre de M1–M6; luego realizar comparación completa PDF/DOCX, sin tomar el inventario como aprobación |
| 8–10 | M8–M10 | No hay cotejo dentro de esta auditoría vigente | **No iniciados** | Auditar consecutivamente tras cerrar M7 |

M11 y M12 se mantienen identificados como manuales complementarios independientes, conforme al alcance del registro maestro; no se deben confundir con las siete partes del manual principal ni utilizarlos para saltar M8–M10.

### Punto exacto de reanudación

**La próxima inspección es M1, desde su primera sección y recorriendo únicamente los elementos que aún no tengan evidencia completa.** Los hallazgos textuales QA-VIS-002 a QA-VIS-004 se conservan; no se vuelven a crear. La auditoría de M7 queda en estado preliminar y su cotejo con fuentes se pospone hasta completar los módulos anteriores. No modificar HTML, CSS, JavaScript ni recursos productivos durante esta fase.


### QA-VIS-023 — La sección 1.2 de M1 no tiene trazabilidad de fuente en el cotejo registrado
- **Módulo/sección:** M1, «1.2. Fundamentos de Electrónica Vehicular», subapartados 1.2.1 a 1.2.10.
- **Prioridad:** alta para cobertura de auditoría.
- **Estado:** pendiente de evidencia; no es una omisión de contenido confirmada.
- **Fuente:** el cotejo M1 vigente cita PDF pp. 5–8 y DOCX Parte I, párrafos 109–182. Ese rango se utilizó para introducción, presaberes, conocimientos y glosario; el informe no identifica páginas ni párrafos fuente para los diez subapartados de 1.2.
- **Web:** modulos/modulo1.html, bloque #m1_fundamentos_electronica, aproximadamente líneas 169–313.
- **Viewport/navegador:** inspección estructural del HTML; no se ejecutó navegador en esta pasada.
- **Evidencia observada:** el bloque contiene diez subapartados (magnitudes, señales, sistema eléctrico, batería, alternador, distribución/fusibles, relés, masa, tipos de alimentación y ubicación de componentes), dos tablas (control-table) y dos avisos que incluyen warning_icon.png. El cotejo textual registrado para M1 no aporta trazabilidad a páginas PDF/párrafos DOCX que cubran este bloque.
- **Impacto:** no se puede afirmar paridad ni detectar ampliaciones no documentadas de esta parte de M1 hasta identificar la fuente exacta. Tampoco se puede clasificar como contenido adicional sin verificar las siete partes y el PDF.
- **Corrección requerida:** localizar y registrar la correspondencia exacta de cada subapartado 1.2.1–1.2.10 con el PDF y el/los DOCX aplicables; comparar texto, tablas, advertencias e imágenes. Si algún contenido no aparece en las fuentes, mantenerlo provisionalmente y documentar su carácter complementario y aprobación; no eliminarlo ni reescribirlo durante la auditoría.
- **Dependencias o dudas:** disponer de extracción verificable de PDF/DOCX con páginas, párrafos, tablas y figuras; confirmar si el contenido proviene de una de las siete partes o de una ampliación aprobada.

### Inventario estructural/visual de M1 — primera pasada de cobertura pendiente
- modulos/modulo1.html contiene cuatro acordeones principales: 1.1 Presaberes, 1.2 Fundamentos de Electrónica Vehicular, 1.3 Conocimientos y habilidades básicas y 1.4 Glosario.
- El apartado 1.2 incluye diez subsecciones, dos tablas y dos avisos con icono de advertencia. El glosario 1.4 incluye una tabla adicional. No se encontraron formularios ni reproductores en M1.
- Los dos recursos warning_icon.png se presentan con clase warning-icon dentro de avisos; se clasifican como iconos funcionales de advertencia, no como fotografías ni figuras didácticas. Su apariencia, escala y correspondencia exacta con la fuente quedan pendientes de cotejo visual.
- Las tablas utilizan contenedores table-scroll con indicación de desplazamiento horizontal. La estructura estática es observable, pero su legibilidad, foco, desplazamiento y ausencia de overflow deben probarse en móvil y escritorio.
- No se declara M1 cerrado: QA-VIS-002/003/004 siguen vigentes; QA-VIS-023 deja pendiente la trazabilidad de 1.2; responsive, escala de iconos y revisión visual completa de las tablas/avisos siguen pendientes.

### Continuidad M1 — punto de control
El cotejo no puede pasar a M2 hasta resolver la trazabilidad de 1.2.1–1.2.10 y completar la clasificación visual/funcional de todos los elementos de M1. La inspección estructural de esta pasada no sustituye el cotejo con las fuentes ni la prueba responsive.


### QA-VIS-023 — actualización con extracción verificable de las siete fuentes (2026-12-07)
**Artefacto de referencia:** run GitHub Actions 47842603679, artifact 16070121595 (fuentes-texto-trazabilidad.zip), SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19. Se verificaron en la rama los blobs fuente: PDF 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I 49f85292df0ae2eabe6e7ec538f9025ef462ce84; II ca4b40a7f713224b93b77fc8923445afa6a94cf0; III 3d1e74284d2afffedefe45fd91a540a8b7f69047; IV 8cd3a2a4a845585b8d93b209df58bc72fbb9642e; V 74d3f58116a5b4f46ab42037edec2c91a651e80c; VI 804fab4a4f43d580b198a750d0370ade2522cfed; VII a1804cb21d53d25f32bb5affb9dc0c79935a5c12. La fuente PDF coincide con el blob ya identificado en registros previos. La extracción se usa como ayuda de localización; cada decisión se basa en el texto fuente y no en el score automatizado de paridad.

**Correspondencias localizadas para el bloque web 1.2 (no equivalen a aprobación global):**
- **1.2.1 Magnitudes eléctricas:** PDF p. 7 enumera voltaje, corriente y resistencia como conocimientos previos; PDF pp. 32–33 y DOCX Parte III, párrs. 53–62, tratan 12/24 V y baterías en serie/paralelo. No se localizaron en el PDF ni en los siete DOCX principales las expresiones «Ley de Ohm» ni «P = V × I»; sí aparecen en manuales complementarios, que no son fuente de las siete partes y no se usan para validar este bloque.
- **1.2.2 Señales críticas:** PDF p. 7 menciona B+, ACC e ignición como puntos de conexión. DOCX Parte VI, párrs. 108–170, desarrolla alimentación constante y señal de ignición. En las siete partes principales no se localizaron coincidencias textuales para PWM ni para la clasificación explicativa de señales analógicas/digitales de la web.
- **1.2.3 Sistema eléctrico:** la fuente incluye contenidos distribuidos sobre alimentación, conexiones y circuitos, pero no se ha identificado un párrafo que corresponda de forma directa a la explicación web sobre recorrido completo de corriente y sentido convencional de electrones. Mantener como ampliación pendiente de justificación.
- **1.2.4 Batería:** PDF p. 33 y DOCX Parte III, párrs. 58–64, describen configuración de baterías en serie/paralelo; DOCX Parte VII, párrs. 1222–1230, aborda capacidad/estado de batería. La explicación web sobre almacenamiento químico, corriente de arranque y estabilización de tensión requiere trazabilidad específica.
- **1.2.5 Alternador:** DOCX Parte VII, párrs. 1266–1291, contiene diagnóstico del sistema de carga, alternador, regulador, correa y conexiones. No se localizó el término «alternador» en el texto extraído del PDF consolidado. La definición web de conversión de energía mecánica y rectificación no debe darse por equivalente sin registrar esta diferencia entre fuentes.
- **1.2.6 Fusibles/fusileras:** existen correspondencias en DOCX Parte III, párr. 217, y Parte VII, párrs. 825–877, sobre ubicación, protección, comprobación y tipos de fusibles. Se debe contrastar cada afirmación web, sin asumir que la coincidencia temática acredita todos los detalles.
- **1.2.7 Relés:** DOCX Parte III, párrs. 106–107 y 245–259, describe selección y terminales; Parte VII, párrs. 209–210 y otros bloques de diagnóstico, aborda configuraciones y funcionamiento. La explicación general de bobina/contactos requiere verificar su correspondencia literal y contexto.
- **1.2.8 Masa/retorno:** DOCX Parte VII, párrs. 159–163, incluye requisitos de conexión a tierra y rechazo de puntos de masa dudosos. El principio general de retorno eléctrico de la web requiere cotejo puntual adicional.
- **1.2.9 Alimentaciones/señales:** DOCX Parte VI, párrs. 108–170, respalda alimentación constante y señal de ignición; la clasificación y descripción web de ACC/BAT+/IGN debe verificarse frente a cada ubicación fuente y no generalizarse por colores.
- **1.2.10 Ubicación de componentes:** DOCX Parte III, párr. 217, y Parte VI, párrs. 126–137 y 162–170, aportan ubicaciones para fusilera, batería y arneses. La tabla web también enumera alternador, relés, puntos de masa y módulos electrónicos; la correspondencia de cada ubicación sigue pendiente.

**Conclusión provisional:** 1.2 no es una sección fuente de Parte I. Es una agrupación web de temas distribuidos entre varias partes, con algunos conceptos ampliados que no se localizaron en las siete fuentes principales. Se debe mantener la distinción entre (a) contenido respaldado por otra parte, (b) contenido ampliado sin correspondencia localizada y (c) diferencias entre PDF y DOCX. No se declara omisión ni aprobación final. El responsable deberá decidir posteriormente si la sección funciona como síntesis introductoria autorizada o si duplica desarrollos que deben permanecer en sus módulos canónicos.

**Pendiente para cerrar M1:** cotejar frase por frase los puntos anteriores, revisar las dos tablas y los dos iconos de advertencia contra las figuras/contextos fuente, y comprobar que el contenido no sustituya ni duplique procesos desarrollados en módulos posteriores. Mantener M2 bloqueado hasta cerrar este control y las pruebas visuales/responsive de M1.


### QA-VIS-024 — Se incorporan conceptos eléctricos específicos sin correspondencia directa localizada en las siete fuentes principales
- **Módulo/sección:** M1, «1.2.1. Magnitudes Eléctricas», «1.2.2. Señales Críticas» y «1.2.3. Cómo funciona el sistema eléctrico del vehículo».
- **Prioridad:** media.
- **Estado:** confirmado como contenido adicional sin fuente directa localizada; aprobación técnica pendiente.
- **Fuente:** PDF consolidado y DOCX Partes I–VII, verificados mediante el artefacto textual del run 47842603679 / artifact 16070121595.
- **Web:** modulos/modulo1.html, líneas aproximadas 174–248.
- **Viewport/navegador:** inspección estática de texto; no se ejecutó navegador.
- **Evidencia observada:** M1 presenta la fórmula de potencia P = V × I, la Ley de Ohm V = I × R, una clasificación de señales analógicas (0–12 V) y digitales (ON/OFF o 0/1), y una afirmación específica sobre señales PWM de luces modernas y su uso para reporte de ignición. También explica el sentido convencional de corriente y el movimiento de electrones. En la extracción completa del PDF y de las siete partes DOCX principales no se localizaron las expresiones «Ley de Ohm», «P = V × I», «PWM», ni la clasificación de señales analógicas/digitales o una explicación equivalente del sentido de electrones. Algunas ideas generales sobre voltaje/corriente/resistencia sí aparecen en PDF p. 7 y en contenidos de preinstalación, pero no acreditan esas fórmulas ni las afirmaciones específicas.
- **Impacto:** el lector recibe contenido didáctico técnico que no tiene trazabilidad directa en las fuentes principales; la afirmación 0–12 V y la prohibición sobre PWM requieren precisión y aprobación para evitar generalizaciones.
- **Corrección requerida:** aportar referencia técnica aprobada o registrar formalmente estos puntos como ampliación autorizada. No retirar ni modificar contenido durante la auditoría; no usar los manuales complementarios Dashcam/GPS Tracker ST como sustituto de las siete fuentes principales.
- **Dependencias o dudas:** aprobación del responsable técnico sobre exactitud, alcance y formulación de las afirmaciones; especialmente el rango analógico y la relación PWM/ignición.

### QA-VIS-025 — Diferencia entre PDF y DOCX sobre el sistema de carga y el alternador
- **Módulo/sección:** M1, «1.2.5. Sistema de carga y alternador».
- **Prioridad:** media.
- **Estado:** diferencia entre fuentes confirmada; prevalencia documental pendiente.
- **Fuente:** DOCX Parte VII, párrs. 1266–1291, «2.5.7. Diagnóstico del sistema de carga y del alternador». En el texto extraído del PDF consolidado de 115 páginas no se localizó el término «alternador» ni el desarrollo de diagnóstico del sistema de carga.
- **Web:** modulos/modulo1.html, líneas aproximadas 259–263.
- **Viewport/navegador:** inspección estática de texto; no se ejecutó navegador.
- **Evidencia observada:** el DOCX Parte VII desarrolla causas de falla del alternador, regulador, correa, conexiones, terminales, cableado y estrategias de carga inteligente; además describe medición de tensión y corriente de carga. El PDF consolidado no contiene ese bloque en su extracción textual. M1 web ofrece una explicación general del alternador y del sistema de carga, sin reproducir el procedimiento diagnóstico detallado.
- **Impacto:** el PDF y el DOCX no presentan el mismo alcance para este tema; no puede decidirse la paridad usando solo una de las dos fuentes.
- **Corrección requerida:** conservar el bloque web durante la auditoría y solicitar confirmación de cuál versión fuente prevalece o si el DOCX Parte VII constituye una ampliación aprobada. Registrar después el mapeo de contenido correspondiente; no completar ni eliminar por suposición.
- **Dependencias o dudas:** validación documental del responsable sobre la versión maestra y el alcance aprobado de Parte VII.



### Complemento de cobertura visual M1 — figuras, iconos y tablas (2026-12-07)
- **Fuente directa Parte I:** DOCX Parte I, párrs. 109–182, y PDF pp. 5–8 no contienen figuras didácticas asociadas a introducción, presaberes, conocimientos y glosario. El inventario de contexto de imágenes del DOCX ubica los recursos de Parte I en portada y en apartados posteriores de modelos GPS, no en los párrafos de M1 cotejados.
- **Recursos web M1:** el HTML contiene dos instancias de warning_icon.png, en los avisos de «Regla de fusibles» y «Importante: la ubicación no es universal». La imagen fue inspeccionada visualmente: es un triángulo amarillo con signo de exclamación negro; se clasifica como icono de advertencia, no como fotografía, diagrama ni figura didáctica. El CSS la limita a 34 × 34 px con object-fit: contain y sin reducción flex; el raster original es 1798 × 1963 px.
- **Tablas:** M1 contiene una tabla de ubicación de componentes en 1.2.10 y una tabla de glosario en 1.4 (además de la estructura tabular que forma parte de cada tabla). Ambas están dentro de .table-scroll; el CSS aplica overflow-x:auto y .control-table usa width:100%. No se aplica a estas tablas la clase .table-scroll--wide que establece min-width:520px.
- **Clasificación:** el icono se reconoce correctamente como señal de advertencia y no debe ampliarse como una figura editorial. No se identificó una imagen didáctica fuente omitida en los párrafos de Parte I que sustentan el cotejo M1 ya registrado.
- **Pendiente:** probar visualmente las dos tablas a 360/390/768/1366 px, confirmar legibilidad de encabezados/celdas, scroll horizontal y foco por teclado; comprobar el tamaño visible del icono en móvil/escritorio. La inspección CSS/HTML no sustituye la prueba en navegador. Las figuras de batería/voltaje de Parte III se revisarán en el módulo de preinstalación al que corresponda su contexto, no se trasladan a M1 por similitud temática.


### QA-VIS-026 — Cobertura didáctica de electrónica vehicular y sistemas modernos de encendido
- **Módulo/sección:** M1, «1.2. Fundamentos de Electrónica Vehicular», con atención a 1.2.1–1.2.10.
- **Prioridad:** media.
- **Estado:** requisito de auditoría registrado; evaluación técnica y cotejo de contenido pendientes. No es una omisión confirmada.
- **Fuente:** requisito expreso del responsable del proyecto (2026-12-07). Las siete partes DOCX y el PDF consolidado siguen siendo las fuentes de cotejo para el contenido migrado; los conceptos complementarios se evalúan como ampliación didáctica.
- **Web:** `modulos/modulo1.html`, panel `#m1_fundamentos_electronica`; diez subsecciones 1.2.1–1.2.10. En la inspección estática actual se localizan magnitudes eléctricas, señales críticas, conceptos de alternador/sistema de carga y otras nociones de electrónica vehicular; no se localizó una explicación explícita de los tipos modernos de encendido solicitados.
- **Viewport/navegador:** inspección estática del HTML; prueba visual en navegador móvil/escritorio pendiente.
- **Evidencia observada:** parte de los conceptos técnicos de 1.2 fue incorporada después de la migración y no aparece necesariamente en el PDF. Esa diferencia, por sí sola, no constituye defecto: el manual web puede conservar ampliaciones correctas que complementan la formación técnica básica no desarrollada extensamente en la fuente. No deben eliminarse ni marcarse como omisión únicamente por carecer de correspondencia literal en los documentos fuente.
- **Impacto:** una cobertura introductoria incompleta puede dificultar que el instalador comprenda las señales y arquitecturas eléctricas con las que interactúa durante una instalación GPS.
- **Requisito de evaluación:** verificar que la sección explique de forma breve y correcta: (1) corriente continua y corriente alterna y dónde se encuentran en el vehículo; (2) voltaje, corriente, resistencia, potencia y polaridad; (3) sistemas nominales de 12 V y 24 V, aclarando que no son valores universales de medición; (4) función básica de batería, alternador, regulación y distribución/protección eléctrica; y (5) diferencias funcionales entre encendido convencional por llave, botón con Smart Key, autorización por tarjeta electrónica y sistemas de autorización/arranque que no requieren pulsar un botón y se activan mediante una secuencia que incluye pisar el pedal de freno.
- **Alcance editorial de los encendidos:** investigar y describir brevemente el principio de autorización y activación de cada arquitectura; distinguir presencia de llave/tarjeta, detección de proximidad, botón de arranque y sistemas de arranque por pedal. No asumir que todos los vehículos con tarjeta o sin botón funcionan igual ni indicar procedimientos de conexión universales. Confirmar nombres comerciales/técnicos con fuentes fiables antes de incorporarlos al manual.
- **Corrección requerida:** en esta etapa, únicamente documentar y evaluar la cobertura; no modificar ahora HTML, CSS, JavaScript ni recursos para incorporar estos temas. Conservar las ampliaciones existentes técnicamente correctas. Si se detecta una inexactitud, registrarla por separado con evidencia y propuesta concreta.
- **Dependencias o dudas:** investigar fuentes técnicas fiables y fecha de consulta para las arquitecturas de encendido; cotejar por separado cada uno de los diez subapartados contra las fuentes principales; no usar manuales complementarios como sustitutos de las siete partes principales/PDF.


### QA-VIS-023 — matriz individual de cotejo de los diez subapartados 1.2 (pasada de trazabilidad)
La revisión de las fuentes de extracción del run 47842603679 / artifact 16070121595 se amplía con la correspondencia individual siguiente. Esta matriz resuelve la localización inicial de fuentes, pero no sustituye la validación técnica ni la revisión visual final.

| Subapartado web | Evidencia en PDF/DOCX principal | Resultado del cotejo |
|---|---|---|
| 1.2.1 Magnitudes eléctricas | PDF p. 7 enumera voltaje, corriente y resistencia; PDF pp. 32–33 y DOCX Parte III párrs. 53–62 desarrollan voltajes nominales, baterías en serie/paralelo y selección de relé según 12/24 V. | Correspondencia parcial. Ley de Ohm y P=V×I no se localizaron en las siete partes ni en el PDF; se mantienen como ampliación didáctica pendiente de validación técnica, no como omisión. |
| 1.2.2 Señales críticas | PDF p. 7 menciona B+, ACC e ignición. DOCX Parte VI párrs. 148–170 desarrolla señal de ignición independiente y su identificación; Parte III párrs. 204–206 recoge ignición, GND y alimentación positiva. | Correspondencia parcial. PWM y clasificación analógica/digital no tienen correspondencia directa localizada. La regla «Use siempre Add-a-Fuse» tampoco se localizó en las fuentes principales y requiere validación; no se acepta como instrucción universal por el solo hecho de aparecer en la web. |
| 1.2.3 Funcionamiento del sistema eléctrico | PDF p. 7 presenta nociones de voltaje, corriente, resistencia, batería, fusibles e ignición; el PDF p. 74 y DOCX Parte VI párrs. 2–5 distinguen AC/DC en un circuito concreto de motocicleta (CDI/bobina). | Ampliación conceptual. No se localizó un desarrollo fuente equivalente del recorrido completo de corriente ni del sentido convencional frente al movimiento de electrones. La mención AC/DC en la fuente tiene alcance específico de motocicletas y no debe generalizarse a todos los circuitos. |
| 1.2.4 Batería y almacenamiento | PDF p. 33 y DOCX Parte III párrs. 58–64 tratan configuración serie/paralelo; DOCX Parte VII párrs. 1222–1230 desarrolla capacidad, estado y deterioro de batería. | Correspondencia parcial. Almacenamiento químico, corriente de arranque, bornes y estabilización de tensión son ampliaciones explicativas; verificar que no se conviertan en una instrucción de desconectar batería, contraria al procedimiento vigente. |
| 1.2.5 Sistema de carga y alternador | DOCX Parte VII párrs. 1266–1291 desarrolla fallas, regulador, correa, conexiones, carga inteligente y mediciones. | Diferencia de versión confirmada: el texto extraído del PDF consolidado no contiene «alternador» ni ese desarrollo. El texto web es una síntesis introductoria; conservarlo mientras se resuelve la prevalencia documental QA-VIS-025. |
| 1.2.6 Distribución, fusibles y fusileras | DOCX Parte III párr. 217 describe la fusilera de cabina; DOCX Parte VII párrs. 825–840 trata sustitución, amperaje, tipos y códigos de color de fusibles. | Correspondencia parcial. La función de protección está respaldada temáticamente; verificar la precisión de la explicación y no extender la tabla de tipos/ubicaciones más allá de lo documentado. No se localizó una regla universal de uso de Add-a-Fuse. |
| 1.2.7 Relés y control de cargas | DOCX Parte III párrs. 241–249 describe el relé de cinco pines, bobina y contactos; DOCX Parte VII párrs. 843–865 describe funcionamiento anómalo y diagnóstico de relé. | Correspondencia temática sólida. La explicación general del principio electromagnético es una ampliación de fundamentos; debe mantenerse separada de la configuración de terminales y de los procedimientos específicos de los módulos posteriores. |
| 1.2.8 Masa o retorno eléctrico | DOCX Parte III párr. 205 identifica GND y su conexión a chasis o borne negativo; DOCX Parte VII párrs. 1072–1075 verifica firmeza, limpieza y calidad de tierra/retorno. | Correspondencia temática. La explicación de retorno por chasis y conductores dedicados amplía el fundamento; no debe sugerir que cualquier metal es una masa válida. |
| 1.2.9 Tipos de alimentación y señales | PDF p. 7 menciona B+, ACC e ignición; DOCX Parte III párrs. 204–206 identifica ignición, GND y positivo constante; DOCX Parte VI párrs. 148–170 detalla identificación de ignición y distingue ACC de IGN. | Correspondencia directa parcial. Las aclaraciones sobre BAT+/ACC/IGN y señales gestionadas por módulos son complementarias. Debe evitarse equiparar IGN con motor en marcha o asumir una señal discreta universal en vehículos modernos. |
| 1.2.10 Ubicación orientativa de componentes | DOCX Parte III párrs. 215–217 identifica switch/botón de encendido, detrás del clúster y fusilera de cabina; el PDF/DOCX incluye ubicaciones de baterías y componentes en contextos de preinstalación. | Correspondencia parcial. Las ubicaciones de alternador, relés, puntos de masa y módulos se presentan de forma orientativa y no todas tienen una ubicación exacta común a los documentos fuente. La advertencia web de variación por marca/modelo/año es pertinente y debe conservarse. |

**Resultado de esta pasada:** los diez subapartados ya tienen una ruta de trazabilidad individual y se separan los contenidos respaldados, las ampliaciones y la diferencia PDF/DOCX. No se declara aprobado el contenido completo: QA-VIS-024 mantiene pendientes de validación técnica los conceptos eléctricos añadidos; QA-VIS-025 mantiene pendiente la prevalencia documental del alternador; QA-VIS-026 registra los temas adicionales solicitados por el responsable para evaluar, sin implementarlos en esta etapa.

### QA-VIS-024 — observaciones técnicas focalizadas derivadas del cotejo
- **1.2.1:** «Corriente = flujo de electrones» es una simplificación que debe coordinarse con 1.2.3, donde se distingue el sentido convencional de corriente del movimiento de electrones. Revisar que no parezca una contradicción; aclarar que la corriente convencional se representa de positivo a negativo y que los electrones en conductores metálicos se desplazan en sentido contrario.
- **1.2.1:** «12 V (ligeros), 24 V (pesados)» debe leerse como referencia nominal habitual, no como regla sin excepciones ni como tensión exacta de medición. La propia fuente usa «generalmente» y señala que debe identificarse el sistema antes de seleccionar componentes.
- **1.2.2:** «Señales analógicas (0 V a 12 V)» no debe presentarse como rango universal de todas las señales analógicas vehiculares; el rango depende del sensor/circuito. La etiqueta debe tratarse como ejemplo orientativo y validarse técnicamente.
- **1.2.2:** «PWM (luces modernas). No usar para reporte de ignición» es una prohibición general sin trazabilidad directa en las fuentes principales. Mantener el aviso durante la auditoría, pero exigir precisión de alcance y fundamento técnico antes de aprobarlo como regla aplicable a todo vehículo.
- **1.2.2:** «Use siempre Add-a-Fuse» es una instrucción universal que no aparece en el cotejo de las fuentes principales. Requiere revisión frente al procedimiento de instalación, la arquitectura de fusilera y el criterio de selección de circuito; no convertirla en obligación general sin aprobación.
- **1.2.3/1.2.4/1.2.5:** la descripción del sistema de carga se limita a vehículos convencionales con motor de combustión y reconoce estrategias inteligentes; mantener ese alcance y no usar un valor único de carga como criterio universal.
- **1.2.6–1.2.10:** las explicaciones deben seguir siendo introductorias. Las ubicaciones son orientativas y las denominaciones BAT+/ACC/IGN describen funciones, no colores universales. No sustituir procedimientos de conexión ni reglas de seguridad de los módulos canónicos.
- **Restricción transversal:** no recomendar desconectar la batería; la explicación de baterías, voltajes o sistemas de carga no debe alterar esta instrucción del manual.



## 13. Cotejo textual detallado — M1, 1.3 y 1.4 (2026-12-07)

### 13.1 Conocimientos y habilidades básicas para la instalación
**Fuente:** PDF p. 7 y DOCX Parte I, párrs. 140–163.  
**Web:** `modulos/modulo1.html`, bloque «1.3. Conocimientos y habilidades básicas para la instalación».

La web mantiene siete competencias y su orden general, pero no conserva todos los matices de la fuente:

1. **Fundamentos de electricidad:** la fuente exige comprender voltaje, corriente y resistencia, el flujo de energía, conexiones seguras y prevención de sobrecargas. La web conserva las magnitudes y el comportamiento general de circuitos, pero no explicita conexiones seguras ni sobrecargas.
2. **Sistema eléctrico y mecánico:** la fuente pide reconocer batería, caja de fusibles y sistemas de arranque, además de saber operar transmisiones manuales y automáticas para pruebas de seguridad y movilidad. La web sustituye la competencia de operación por conocer precauciones para trabajar con ambas transmisiones. No es una equivalencia literal; recuperar el alcance fuente sin añadir una exigencia de conducción ajena al procedimiento operativo.
3. **Herramientas:** la fuente enumera alicates, desarmadores y pelacables, y destaca el multímetro para validar señales antes de empalmar. La web generaliza las herramientas manuales/de diagnóstico y añade el probador de línea y referencia a M5. Mantener los ejemplos fuente y el contenido adicional compatible.
4. **Diagramas:** la fuente nombra explícitamente B+, ACC e ignición como puntos recomendados por el fabricante. La web habla de diagramas y documentación técnica, pero no conserva esos tres ejemplos de forma expresa.
5. **Seguridad:** ambas versiones conservan la prevención de cortocircuitos y daños a módulos. La fuente destaca el aislamiento correcto de cada conexión; la web lo expresa como conexiones correctamente protegidas. Correspondencia conceptual, con detalle fuente que debe restituirse.
6. **Comunicación/documentación:** la fuente pide interacción profesional, reporte del estado inicial y documentación mediante órdenes de trabajo o fotografías. La web conserva interacción, OT y evidencias; correspondencia general conforme.
7. **Diagnóstico:** la fuente exige identificar y resolver fallas durante o después de la instalación y asegurar que los sistemas originales sigan operando. La web cambia parte de esa competencia por reconocer cuándo detener el trabajo y solicitar apoyo. La precaución adicional puede mantenerse como complemento, pero no sustituir la competencia fuente.

**Resultado:** cotejo textual completado para 1.3; QA-VIS-002 permanece confirmado y requiere recuperar los detalles fuente indicados en la fase de corrección. No se modificó el manual durante esta auditoría.

### 13.2 Glosario de términos operativos
**Fuente:** PDF p. 8 y DOCX Parte I, párrs. 166–182.  
**Web:** `modulos/modulo1.html`, tabla «1.4. Glosario de términos operativos».

- **Instalación nueva:** la web omite que el proceso incluye la configuración inicial del dispositivo.
- **Desinstalación:** conserva el retiro del equipo/periféricos y la restauración del sistema eléctrico; correspondencia general.
- **Reinstalación:** omite validar la vigencia de la configuración técnica del equipo.
- **Traspaso:** conserva retiro, traslado a otro vehículo y actualización de datos; correspondencia general.
- **Revisión por falla:** la fuente incluye equipo y calidad de señal; la web amplía a instalación y comunicación. Mantener los conceptos fuente y la ampliación si se define sin reemplazarlos.
- **Revisión preventiva:** la web incluye conexiones, cableado, batería de respaldo y funciones, pero omite la revisión de empalmes y la firmeza de conexiones expresamente citadas en la fuente.
- **Bloqueo de motor:** la fuente especifica el relevador y la interrupción de circuitos de combustible o ignición para detener el vehículo remotamente. La web lo resume como inmovilización mediante sistema de control validado; debe restituir la definición operativa fuente sin convertirla en instrucción de conexión universal.
- **Apertura de seguros:** conserva integración con cierre centralizado y comando remoto; correspondencia general.
- **Botón de pánico (SOS):** la fuente especifica alerta silenciosa e inmediata enviada por el conductor. La web conserva el envío al centro de monitoreo, pero omite «silenciosa e inmediata» y el rol del conductor.
- **Ubicación (Pooling):** la web cambia el término fuente por «Consulta de ubicación». Registrar la diferencia terminológica y conservar el término de la fuente junto con una aclaración comprensible, sujeto a revisión editorial.
- **Pruebas manuales:** la fuente menciona probador de línea y validación antes y después de la instalación. La web generaliza herramientas, señales y funcionamiento; faltan el instrumento y los dos momentos.
- **Pruebas de plataforma:** la fuente incluye recepción de ubicación, eventos y ejecución de comandos (cortes/aperturas). La web conserva ubicación/eventos/funciones habilitadas, pero no explicita la ejecución de comandos.
- **Orden de Trabajo (OT):** la fuente define el documento como autorización y registro de cliente, vehículo, materiales y estado final. La web enumera datos y trabajo efectuado, pero omite el carácter de autorización y el estado final.
- **Datos de instalación:** la web mantiene la información técnica/logística y compatibilidad, pero omite mencionar expresamente datos de contacto, ubicación, horario y tipo de servicio.

Las entradas adicionales GNSS, trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID no desplazan términos de la fuente y pueden conservarse como vocabulario complementario, sujeto a la validación terminológica/técnica ya registrada. La ubicación del glosario al final de M1 es correcta por instrucción del responsable y no constituye hallazgo.

**Resultado:** cotejo textual del glosario completado; QA-VIS-003 permanece confirmado y requiere restitución de los detalles fuente enumerados. No se alteró HTML ni contenido productivo.

### 13.3 Alcance de validaciones aún pendientes de M1
- Los cotejos textuales de introducción/presaberes (PDF pp. 5–6), 1.3 (PDF p. 7) y 1.4 (PDF p. 8) están realizados. Los detalles omitidos se mantienen como hallazgos para la fase de corrección.
- La trazabilidad de 1.2.1–1.2.10 está individualizada; siguen pendientes las validaciones técnicas de QA-VIS-024 y la decisión documental QA-VIS-025.
- No se ejecutó prueba visual real de navegador móvil/escritorio en esta sesión: las herramientas de navegador/automatización visual no están disponibles en la conexión activa. La inspección HTML/CSS no se presenta como aprobación visual. Mantener pendiente la evidencia en viewports 360/390/768/1366 px y revisión de teclado/foco/scroll de tablas e iconos.
- La consulta externa de fuentes técnicas no está disponible mediante las herramientas conectadas en esta sesión. No se inventan referencias ni se afirma una investigación externa realizada; las afirmaciones que requieren fuente técnica externa quedan pendientes de verificación documentada antes de implementar.


## 14. QA estructural estático de M1 — HTML, CSS y navegación (2026-12-07)

**Archivos inspeccionados:** `modulos/modulo1.html`, `assets/css/style.css`, `assets/js/main.js`, `assets/js/navigation.js`, `assets/images/warning_icon.png`, `assets/js/image-layout.js`.

**Resultados de inspección estática:**
- HTML M1: 14 identificadores; no se encontraron IDs duplicados.
- Enlaces internos: 3 destinos de fragmento analizados; todos resuelven a un ID existente.
- Tablas: 2 tablas en M1 (ubicación de componentes y glosario). Los bloques tabulares están contenidos en áreas con desplazamiento horizontal; `.table-scroll` limita el ancho al contenedor, usa `overflow-x:auto`, desplazamiento táctil y un estado `:focus-visible`.
- Iconos de advertencia: 2 referencias a `warning_icon.png`; CSS declara 34×34 px, `flex: 0 0 34px` y `object-fit:contain`. La clasificación como icono (no figura) se conserva.
- Responsive: la hoja central contiene reglas para breakpoints móviles y escritorio (incluye max-width 700/850 px y min-width 851 px), además de reducción de movimiento. La existencia de media queries no demuestra por sí sola la calidad visual del resultado.
- Scripts locales referenciados: `main.js`, `navigation.js` e `image-layout.js`; sus archivos existen en el árbol de la rama.
- No se encontraron destinos de fragmento internos rotos en el HTML de M1.

**Limitación:** no se pudo abrir la web en un navegador ni capturar vistas reales en esta conexión. Por ello no se validan renderizado, recortes, superposiciones, ancho real, interacción, apertura de acordeones ni foco/scroll por teclado. La revisión estática no se considera prueba visual.

**Estado:** QA estructural estático preliminar conforme en los puntos enumerados; prueba visual móvil/escritorio y comportamiento funcional en navegador pendientes. M1 no se cierra.


### QA-VIS-027 — cotejo de introducción y presaberes M1 (2026-12-07)
**Ámbito:** propósito del manual y bloque 1.1 «Presaberes» de `modulos/modulo1.html`.

**Fuentes cotejadas:** PDF consolidado, p. 5 (Introducción) y p. 6 (Presaberes); DOCX Parte I, párrs. 109–138. La extracción del artefacto de trazabilidad confirma que los párrs. 109–113 contienen el encabezado «INTRODUCCIÓN» y espacios sin texto; la introducción sustantiva está presente en la capa de texto del PDF. El texto del propósito web conserva los cuatro párrafos fuente, sin pérdida sustantiva detectada.

**Resultado de correspondencia:**
- 1.1.1 ¿Qué es el Sistema de Rastreo GPS?: conserva las dos ideas fuente (no es solo navegación; apoya telemetría, gestión de flotas, recuperación de activos y monitoreo).
- 1.1.2 Fundamentos de Funcionamiento: conserva sincronización temporal; cambia «triangulación» por «trilateración», precisión terminológica que se mantiene como corrección conceptual. Añade constelaciones GNSS y explicación extendida.
- 1.1.3 Componentes: conserva módulo receptor, antenas GNSS/GSM y plataforma; amplía la descripción funcional y las condiciones de ubicación de antena.
- 1.1.4 Diferenciación de usos: conserva navegación frente a rastreo/seguridad y los ejemplos de acciones remotas.
- No se identificaron figuras didácticas asociadas a estos párrafos en el inventario de imágenes de la Parte I; los dos recursos gráficos tempranos del DOCX están en portada/elementos preliminares, no son figuras técnicas de 1.1.

**Ampliaciones que requieren precisión técnica (no son omisiones de fuente):**
1. «Sin SIM o cobertura, el equipo no reporta» es una formulación absoluta: debe distinguirse entre transmisión inmediata, almacenamiento local y reenvío posterior, según el modelo/configuración del rastreador. No modificar sin evidencia específica del equipo tratado.
2. La frase que define LBS como «triangulación por antenas» no debe presentarse como método único de localización celular; el método depende de la red y del servicio (p. ej., identificación de celda o técnicas de estimación por varias estaciones). Mantener el concepto general hasta validar la terminología.
3. «Inmovilización o apagado remoto del vehículo de forma segura» puede interpretarse como una garantía universal. La acción real depende del dispositivo, del circuito y del procedimiento de instalación aplicable; evitar generalizar la seguridad del corte.
4. La mención «GNSS (GPS/GLONASS)» en la arquitectura de tres pilares es más estrecha que la lista de constelaciones presentada antes (GPS, GLONASS, Galileo y BeiDou). Revisar coherencia terminológica sin eliminar las constelaciones adicionales.

**Clasificación:** cotejo fuente-web conforme en el contenido base; ampliaciones presentes que requieren validación de alcance. No se confirma omisión de contenido fuente ni necesidad de retirar ampliaciones. No se modificó HTML, CSS, JavaScript ni assets.

**Limitación de validación externa:** no hay herramienta de consulta web externa disponible en esta conexión. No se atribuyen estas observaciones a fuentes externas ni se declaran verificadas externamente; quedan como consultas técnicas pendientes con el responsable/fuentes de fabricante.


### QA-VIS-028 — tablas, advertencias y revisión estática funcional M1 (2026-12-07)
**Elementos:** tabla de ubicaciones 1.2.10, tabla de glosario 1.4, dos iconos `warning_icon.png`, `main.js`, `navigation.js`, `image-layout.js` y reglas CSS relacionadas.

**Cotejo de contenido y recursos:**
- La tabla de ubicaciones 1.2.10 es material explicativo complementario; no existe una tabla equivalente en PDF p.6 ni DOCX Parte I párrs.114–138. Las siete filas expresan ubicaciones habituales orientativas y se acompañan de una advertencia de variación por marca/modelo/año. No se marca como omisión ni como sustitución de una figura fuente.
- La tabla del glosario corresponde al bloque 1.4 cotejado en QA-VIS-003. Sus definiciones todavía requieren recuperar los detalles fuente listados allí; el hecho de que use scroll no altera ese resultado editorial.
- Los dos usos de `warning_icon.png` son iconos de advertencia (triángulo con exclamación), no figuras didácticas ni fotografías. CSS define 34×34 px y `object-fit:contain`; mantener la clasificación como icono.
- La advertencia de 1.2.10 sobre ubicaciones no universales es coherente con el carácter orientativo de la tabla. La regla «Use siempre Add-a-Fuse» permanece cuestionada en QA-VIS-024: no está respaldada por las fuentes principales y no debe convertirse en regla universal sin validación específica.

**Revisión estática de interacción/accesibilidad:**
- `main.js`: los cuatro botones de acordeón se inicializan con `aria-expanded` y `aria-controls`; el botón nativo conserva activación por teclado; los enlaces con fragmento abren el panel asociado. Existe comportamiento de apertura progresiva del siguiente acordeón al avanzar por el contenido; su efecto real de desplazamiento no puede aprobarse sin navegador.
- `navigation.js`: crea índice por módulo y enlaces a acordeones, carga índice de búsqueda de forma asíncrona, y gestiona apertura/cierre del panel móvil, Escape, foco inicial/restauración y ciclo de Tab. La consulta de búsqueda permanece deshabilitada hasta finalizar la carga del índice, comportamiento previsto por el código.
- `image-layout.js`: agrupa secuencias de imágenes y clasifica figuras individuales según proporción/contexto. M1 no contiene bloques `.img-container` en los pasajes revisados, por lo que no hay una transformación de figuras que verificar en este módulo.
- CSS: acordeones a ancho completo, foco visible, paneles con padding responsive, contenedores de tablas con desplazamiento horizontal y breakpoint de navegación móvil/escritorio. No se encontraron declaraciones duplicadas de los bloques principales de navegación en el rango inspeccionado.

**Limitación de prueba:** se comprobó que existe Chromium en el entorno, pero no fue posible cargar el sitio remoto en el navegador headless (la carga agotó el tiempo de espera); tampoco existe copia local del sitio en el entorno de ejecución. No se capturaron screenshots ni se probaron interacciones reales. Viewports 360/390/768/1366 px, scroll táctil, foco real y apertura progresiva siguen pendientes. No declarar PASS visual/funcional.

**Resultado:** cotejo de tablas/avisos y revisión estática de la lógica M1 documentados. M1 continúa abierto por diferencias editoriales QA-VIS-002/003, validaciones técnicas QA-VIS-024/025/026/027 y prueba visual/funcional real. No se modificó HTML/CSS/JS/assets.


### QA-VIS-029 — alineación del bloque «Propósito del manual» frente a norma editorial (2026-12-07)
- **Elemento:** `modulos/modulo1.html`, sección `#m1-introduccion`; regla `assets/css/style.css` identificada por comentario `MAN-UX-INTRO-IMG-001`.
- **Evidencia:** la regla `#m1-introduccion{text-align:left}` establece alineación izquierda para los cuatro párrafos del propósito. La regla global `.text-block` establece `text-align:justify`. `Normas_repositorio.md` indica que el texto del manual debe presentarse justificado.
- **Hallazgo:** excepción local de alineación izquierda que contradice el criterio editorial general vigente, salvo que exista una aprobación específica posterior que autorice esta excepción. La regla local prevalece en cascada sobre la regla general.
- **Impacto:** inconsistencia de presentación respecto del resto de bloques de texto y posible incumplimiento de la norma de justificación.
- **Acción registrada:** confirmar si la excepción fue aprobada expresamente. Si no existe aprobación, corregir en fase de implementación para que el bloque respete la justificación; no cambiar CSS durante esta auditoría.
- **Estado:** hallazgo registrado, no corregido. M1 continúa abierto.
 

### Aclaración de alcance obligatoria — auditoría exclusivamente visual y comparativa (2026-12-07)
**Instrucción del responsable del proyecto:** esta fase es únicamente una auditoría visual/documental del manual web frente a los documentos fuente PDF y Word. Su objetivo es comparar, identificar diferencias y registrar hallazgos; no ejecutar correcciones ni desarrollo.

**Actividades permitidas:** observar el manual web renderizado y cotejarlo apartado por apartado con el PDF y los DOCX; comprobar presencia, ausencia, orden, ubicación, proporción/tamaño relativo, alineación, legibilidad y correspondencia de textos, imágenes, iconos, tablas, diagramas y demás elementos; registrar cada diferencia en este único archivo de auditoría con ubicación web, referencia exacta de la fuente, descripción y clasificación del hallazgo.

**Actividades prohibidas durante esta fase:** modificar HTML, CSS, JavaScript, imágenes, recursos, componentes, estilos, estructura o contenido del manual; aplicar correcciones; implementar ampliaciones; refactorizar; crear mockups como sustituto de la comparación; alterar los documentos fuente. No se debe pasar a implementación aunque un defecto parezca sencillo.

**Criterio de evidencia:** una inspección de código o del DOM no equivale a una comparación visual. Los QA-VIS-028 y anteriores que describen inspección estática se conservan como notas auxiliares de contexto, pero no se considerarán evidencia de aprobación visual. No afirmar que se realizó una comparación visual de pantalla si no se dispone de renderizado real. Si el renderizado no está disponible, dejar el bloque pendiente de inspección visual, sin sustituirlo por revisión de código.

**Flujo de trabajo:** continuar con el siguiente bloque fuente-web, comparar visualmente, registrar hallazgos en esta auditoría única y seguir con el bloque siguiente. Al terminar el recorrido de módulos, entregar el inventario consolidado de hallazgos. La corrección de los hallazgos corresponde a una fase posterior y solo cuando el responsable autorice expresamente la implementación.


### QA-VIS-030 — inicio de cotejo visual M1, bloque de introducción (PDF pp. 5–8 / Word Parte I / web M1) — 2026-12-07

**Alcance del bloque:** propósito/introducción, presaberes 1.1, conocimientos y habilidades 1.3, glosario 1.4 y elementos visuales asociados en `modulos/modulo1.html`.

**Fuentes y correspondencia documental consultadas:**
- PDF consolidado: páginas 5–8; la p.5 contiene la introducción y las pp.6–8 desarrollan presaberes, conocimientos para instalación y términos clave.
- Word Parte I: los párrafos 109–182 corresponden a introducción, presaberes, conocimientos y glosario. El inventario de medios de Parte I sitúa las dos imágenes detectadas en los párrafos 1 y 3 (portada/elementos preliminares), no en el cuerpo de los párrafos 109–182.
- Web: `modulos/modulo1.html` presenta el propósito, acordeón 1.1, acordeón 1.3 y tabla de glosario 1.4. La correspondencia textual ya se registra en QA-VIS-027 y los cotejos previos de 1.3/1.4.

**Observación de medios:** en el inventario de medios Word de Parte I no se localizaron imágenes insertadas en los párrafos de contenido 109–182. Las dos imágenes de Parte I aparecen asociadas a los elementos preliminares/portada. En el HTML de M1 se observan dos recursos `warning_icon.png` dentro de cajas de advertencia; son iconos de advertencia añadidos a la presentación web, no fotografías ni figuras fuente identificadas en esos párrafos. Esta comprobación de inventario no acredita su tamaño, alineación ni aspecto visual renderizado.

**Estado de la comparación visual:** NO EJECUTADA / PENDIENTE. En esta conexión no se dispone de navegador o captura del manual web renderizado ni de render de las páginas PDF/Word que permita comparar lado a lado dimensiones, alineación, orden, márgenes, proporciones, legibilidad y ubicación. La lectura de HTML, extracción textual, inventario de assets y revisión estática no se consideran comparación visual. No se concluye que el diseño coincida ni que exista defecto visual confirmado.

**Hallazgo/pendiente registrado:** obtener vista renderizada del manual M1 y de las páginas fuente PDF 5–8 (y Word Parte I, párrafos 109–182) para efectuar comparación visual directa. Revisar específicamente el flujo de los bloques, las cajas de advertencia y los iconos, el formato de listas y la tabla del glosario. No asignar estado PASS visual hasta disponer de evidencia visual comparativa.

**Restricción aplicada:** no se modificó HTML, CSS, JavaScript, imágenes, contenido ni estructura del manual. No se ejecutó corrección alguna. El bloque queda documentalmente cotejado, pero visualmente pendiente. M1 no puede cerrarse ni habilita el inicio de M2 mientras este control visual y los demás pendientes permanezcan sin resolver.


## 11. Evidencia de renderizado real recuperada desde GitHub Actions — M1 (2026-12-07)

### QA-VIS-031 — capturas reales del manual web M1 disponibles; paridad con fuente aún pendiente

- **Alcance:** renderizado de `modulos/modulo1.html` en Chromium mediante Playwright, sin modificar el manual.
- **Ejecución:** workflow `QA visual responsive del manual`, run `47858867300`, commit capturado `77d4caf380e859a52d523e4957a4957d87caf1c9`, artefacto `qa-visual-manual-303` (ID `16077667877`). Informe asociado: `resultados-qa-visual/report.md` y `report.json`.
- **Cobertura M1:** ocho viewports de 320, 360, 390, 430, 768, 850, 1024 y 1440 px de ancho, altura de viewport 900 px. Las ocho respuestas fueron HTTP 200; el ancho del documento coincidió con el viewport; no se detectó desbordamiento horizontal; se cargaron dos imágenes; cero imágenes rotas; cero imágenes sin texto alternativo; cero errores JavaScript y cero errores de consola.
- **Inspección de capturas:** en móvil se observa la navegación compacta y el contenido de M1 en una columna; en escritorio se observa el panel lateral junto al área principal. Se distinguen el propósito, los bloques 1.1, 1.2, 1.3 y la tabla 1.4; los dos recursos gráficos del bloque son iconos triangulares de advertencia. En las capturas revisadas no se aprecia recorte lateral ni desbordamiento del contenido.
- **Vigencia del render:** la comparación Git entre el commit capturado y HEAD actual `892099d2a67d7de7374de204753bbcd9d5eb16c2` muestra únicamente cambios en documentación/gestión y eliminación de informes históricos; no se modificaron módulos, CSS, JavaScript ni assets productivos. Por tanto, las capturas representan el mismo contenido productivo que la rama actual para M1.
- **Alcance de la evidencia:** esta ejecución acredita el renderizado web y el comportamiento responsive automatizado de M1 en los anchos indicados. No acredita por sí sola paridad con el PDF/Word ni reemplaza la comparación de sus páginas renderizadas.
- **Evidencia fuente disponible:** el artefacto `fuentes-extraidas.zip` contiene el texto extraído del PDF y DOCX, medios extraídos de las siete partes y renders selectivos del PDF para páginas 41, 42, 67, 68, 72 y 73. No contiene renders de PDF pp.5–8 ni páginas renderizadas del Word Parte I para párrs.109–182. El inventario de medios de Parte I sigue indicando que las dos imágenes detectadas pertenecen a los párrafos preliminares 1 y 3, no al cuerpo de M1.
- **Estado:** evidencia visual web OBTENIDA; comparación visual lado a lado web vs PDF/Word PENDIENTE por ausencia de renders de las páginas fuente correspondientes. No declarar paridad ni PASS visual global de M1. Mantener M1 abierto y M2 bloqueado.
- **Siguiente comprobación:** aprovechar el render web recuperado como referencia estable; obtener/renderizar internamente las páginas fuente 5–8 del PDF y las páginas Word que contienen los párrafos 109–182, y completar el cotejo de márgenes, jerarquía, alineación, interlineado, espaciado, listas, tabla, iconos y ubicación. No modificar fuentes ni manual durante la auditoría.
- **Restricción aplicada:** no se modificó HTML, CSS, JavaScript, imágenes, contenido, estructura ni recursos productivos.

**Nota de actualización de QA-VIS-030:** queda superada la limitación anterior respecto a la ausencia de capturas web: ahora sí se dispone de render real M1 generado por CI. Sigue vigente únicamente la falta de renders fuente PDF/Word necesarios para el cotejo visual comparativo completo.


### QA-VIS-032 — el aviso «Importante» y la regla de fusibles usan el mismo icono de advertencia

- **Módulo/sección:** M1, bloque 1.2; aviso «REGLA DE FUSIBLES» y aviso «Importante: la ubicación no es universal».
- **Prioridad:** media.
- **Estado:** pendiente de clasificación visual; no confirmado como discrepancia de fuente.
- **Fuente:** PDF pp.7–8 y Word Parte I párrs.109–182. En los pasajes cotejados no se identificó una figura fuente que establezca un sistema de iconos para estos dos avisos.
- **Web:** `modulos/modulo1.html`, líneas 234–235 y 303–304; ambos bloques utilizan `warning-box` y el mismo recurso `../assets/images/warning_icon.png` mediante `warning-icon`.
- **Viewport/navegador:** capturas Chromium/Playwright del artefacto `qa-visual-manual-303`; revisión de escritorio 1440 px y móvil 390 px.
- **Evidencia observada:** el aviso rotulado «Importante: la ubicación no es universal» y el aviso «REGLA DE FUSIBLES» presentan el mismo triángulo amarillo de advertencia y el mismo tratamiento visual. El primero comunica una nota de carácter orientativo; el segundo se presenta como regla/advertencia.
- **Impacto:** la presentación actual no diferencia visualmente una nota importante de una advertencia, aunque el criterio editorial exige distinguir su función, color, tamaño y ubicación.
- **Corrección requerida:** antes de cualquier corrección, definir y documentar la clasificación semántica de ambos avisos y contrastarla con el sistema visual general del manual. No cambiar iconos ni estilos durante esta auditoría.
- **Dependencias o dudas:** las páginas fuente de M1 no muestran una figura equivalente; falta comprobar si existe una norma visual general aplicable a todas las partes y cotejarla con los triángulos de nota importante/advertencia del resto del manual. Mantener pendiente hasta completar ese contraste.

### QA-VIS-031 — ampliación de métodos para recuperar la fuente visual

- Se inspeccionó el artefacto de publicación GitHub Pages del HEAD actual (`github-pages-current-branch.zip`, run `47881529606`): contiene el sitio publicado, pero no incluye archivos PDF ni DOCX de fuente.
- Se inspeccionó `fuentes-extraidas.zip`: incluye texto extraído y medios DOCX; los únicos renders del PDF consolidado incluidos son páginas 41, 42, 67, 68, 72 y 73. No hay renders de páginas 5–8 ni páginas renderizadas del Word Parte I.
- Se buscó en la biblioteca de archivos por los nombres exactos `Manual Borrador.pdf` y `Manual Borrador_parte I.docx`; no se encontraron los originales. No se utilizaron presentaciones de capacitación ni documentos complementarios como sustitutos de las fuentes obligatorias.
- Resultado: se agotaron las alternativas de artefactos y biblioteca disponibles en esta conexión para recuperar los renders de M1. La comparación fuente-web permanece pendiente; el trabajo de cotejo textual y la revisión visual del lado web continúan con la evidencia disponible.


### QA-VIS-033 — tabla de ubicaciones eléctricas comprimida en móvil y aviso de desplazamiento sin desbordamiento

- **Módulo/sección:** M1, 1.2.10 «Ubicación orientativa de los componentes eléctricos».
- **Prioridad:** media.
- **Estado:** confirmado por capturas responsive y correspondencia HTML/CSS.
- **Fuente:** bloque web complementario; no existe tabla equivalente en PDF pp.5–8 ni en Word Parte I párrs.109–182. No registrar como omisión de la fuente.
- **Web:** `modulos/modulo1.html`, líneas 287–302; `assets/css/style.css`, reglas `.control-table`, `.table-scroll`, `.table-scroll--wide .control-table` y `.table-scroll-hint`.
- **Viewport/navegador:** Chromium/Playwright; capturas de M1 a 320 px y 390 px, además de las pruebas responsive del artefacto.
- **Evidencia observada:** en 320 px la tabla de tres columnas reduce demasiado el ancho de cada celda; palabras de encabezados y datos se parten en fragmentos muy cortos y las filas adquieren gran altura. A 390 px persiste el ajuste excesivo y la legibilidad se reduce. El texto «Desliza horizontalmente para consultar las columnas» aparece debajo, pero el reporte de M1 indica que el ancho del documento coincide con el viewport y no hay overflow horizontal. La tabla está dentro de `.table-scroll`, pero la regla que impone `min-width:520px` solo se aplica a `.table-scroll--wide .control-table`; el HTML no asigna la clase `table-scroll--wide` a este wrapper.
- **Impacto:** la tabla queda comprimida en vez de permitir una lectura cómoda mediante desplazamiento horizontal; el indicador invita a deslizar aunque el contenido no presenta el desbordamiento que activaría el scroll esperado.
- **Corrección requerida:** en la fase posterior autorizada, aplicar a esta tabla el tratamiento responsive de tabla ancha y mostrar la indicación de desplazamiento únicamente cuando exista overflow real. No cambiar HTML/CSS durante esta auditoría.
- **Dependencias o dudas:** revisar también la tabla del glosario en los mismos anchos para determinar si comparte el problema o si su estructura de dos columnas conserva legibilidad.


### Actualización de evidencia visual de QA-VIS-029 — alineación del propósito M1

Las capturas reales del artefacto `qa-visual-manual-303` permiten confirmar visualmente la diferencia ya identificada en CSS: los párrafos de «Propósito del manual» aparecen alineados a la izquierda, con margen derecho irregular, tanto en móvil (390 px) como en escritorio (1440 px). La norma editorial general requiere texto justificado. Se mantiene QA-VIS-029 como hallazgo confirmado, sin modificación del CSS.

### Revisión complementaria de la tabla del glosario M1 en móvil

Se revisaron las capturas de 320 y 390 px de la tabla 1.4. El contenido permanece dentro del viewport y no se observa recorte lateral; los términos de la primera columna y las definiciones se distribuyen en varias líneas debido al ancho disponible. No se eleva una discrepancia independiente en esta pasada, pero la legibilidad de la tabla queda incluida en la comparación pendiente de renders fuente y debe revisarse nuevamente si se modifica el tratamiento responsive de tablas.


### QA-VIS-034 — títulos extensos y metatexto editorial en M1

- **Módulo/sección:** M1, 1.3 «Conocimientos y habilidades básicas para la instalación» y 1.4 «Glosario de términos operativos».
- **Prioridad:** baja-media (revisión editorial).
- **Estado:** hallazgo confirmado para revisión de economía del lenguaje; no implica modificar durante auditoría.
- **Fuente:** Word Parte I, párrs.140–167; índice de Parte I, párrs.43–45. La fuente denomina el bloque «2. Conocimientos para la instalación de GPS», el subapartado «2.1. Conocimientos y Habilidades Básicas» y el glosario «3. Términos y conceptos claves».
- **Web:** `modulos/modulo1.html`, encabezado del acordeón línea 316, título del glosario línea 334; párrafos finales de 1.3 línea 330 y 1.4 línea 370.
- **Evidencia editorial:** el encabezado web «1.3. Conocimientos y habilidades básicas para la instalación» combina la idea del título fuente de sección y la del subapartado, y queda más extenso que ambos. Debe revisarse si «1.3. Conocimientos y habilidades básicas» conserva el significado sin repetir «para la instalación», ya implícito en el contexto del módulo. El título «1.4. Glosario de términos operativos» es más específico que «Términos y conceptos claves»; no se considera defecto por sí mismo, pero debe comprobarse que la especificación aporte valor y no duplique contexto.
- **Metatexto 1:** «Esta sección funciona como una guía de conocimientos previos y no sustituye los procedimientos específicos de cada etapa» (línea 330). Describe la función editorial de la sección y la estructura del manual, no una competencia técnica. La primera oración del mismo párrafo —que indica en qué módulos se desarrollan competencias— también es una referencia estructural; valorar si basta con una referencia breve y útil.
- **Metatexto 2:** «Los términos describen actividades generales. Los procedimientos específicos, las autorizaciones y las comprobaciones requeridas se desarrollan en los módulos correspondientes» (línea 370). Repite una aclaración general sobre distribución del contenido y remite a la estructura del manual sin definir un término del glosario. Revisar su necesidad editorial.
- **Referencias internas útiles que no se clasifican automáticamente como metatexto innecesario:** «Consultar el M5 para las características y precauciones de cada herramienta» (línea 324); referencia concreta que puede ayudar al técnico. Las referencias al módulo 4 para batería/relés también deben conservarse si orientan a un procedimiento específico.
- **Navegación revisada en HTML:** botón móvil «☰ Contenido», índice global accesible `manual-toc`, enlace «Volver al Índice Principal», acordeones 1.1–1.4 y enlaces «Volver al inicio del módulo». Los nombres visibles de las secciones 1.1, 1.3 y 1.4 son localizables y la numeración sigue un orden. La generación/destino real del índice global y la navegación entre módulos debe validarse con interacción en navegador en la siguiente pasada funcional; no declarar verificado solo por inspección del HTML.
- **Iconos en línea:** en el contenido revisado de M1 no se identificaron iconos funcionales Lock, Unlock, Check Engine ni EPC integrados en frases. Los triángulos `warning_icon.png` ya registrados en QA-VIS-032 son iconos de aviso en bloques independientes, no iconos funcionales en línea. El inventario de Lock/Unlock/Check Engine/EPC se debe realizar en los módulos donde aparecen.
- **Gráficos fuente M1:** en Word Parte I, los únicos medios identificados en el inventario de Parte I se asocian a los párrafos preliminares 1 y 3; no hay figura incrustada en los párrafos 109–182 del bloque cotejado. Por tanto, no se puede asignar para M1 una dimensión, relación de aspecto, posición o ajuste de texto fuente a una imagen didáctica inexistente en ese tramo. Los dos triángulos web no son sustitutos de figuras fuente.
- **Impacto:** el metatexto y los títulos extensos añaden palabras que no enseñan una operación ni un concepto, y pueden restar concisión a la jerarquía de lectura.
- **Recomendación para fase posterior:** valorar la reducción del título 1.3 y retirar/reformular únicamente las frases que describen la arquitectura editorial del manual, conservando las referencias internas concretas y toda advertencia técnica necesaria. No modificar el contenido durante la auditoría.

**Nota de alcance:** esta revisión corresponde al contenido editorial y a la navegación de M1. No cierra la comparación gráfica fuente-web pendiente ni habilita M2.


### Corrección de trazabilidad de fuentes — PDF y Word originales sí existen en el repositorio

La búsqueda adicional del árbol Git recursivo confirma que los documentos fuente están versionados en la rama de trabajo:
- PDF consolidado: `documentos/Manual Borrador.pdf` y copia en `documentos/fuentes/Manual Borrador.pdf`, blob `2fb4f9e24421a53108803d5e1a4c140c560a8def`, 13,957,866 bytes.
- Word Parte I: `documentos/fuentes/Manual Borrador_parte I.docx`, blob `49f85292df0ae2eabe6e7ec538f9025ef462ce84`, 2,213,477 bytes.

**Corrección de alcance respecto a QA-VIS-031:** la anotación anterior sobre que la búsqueda en la biblioteca no recuperó los originales se refería únicamente a la biblioteca personal; no significa que los originales no existan en el repositorio. Los originales están disponibles en GitHub. La limitación real que persiste es la obtención de sus bytes/renderizados en el entorno de inspección: el conector GitHub permite consultar texto, pero rechaza los PDF binarios como UTF-8 y la descarga directa del raw no quedó habilitada en esta sesión. El artefacto de extracción sí contiene texto e inventario de medios, pero no las páginas fuente renderizadas M1. Se continúa buscando un método automatizado/local que use los archivos ya versionados, sin pedir intervención al responsable y sin modificar el manual ni las fuentes.

No se debe volver a afirmar que los documentos fuente faltan del repositorio. Mantener pendiente únicamente el renderizado de PDF pp.5–8 y páginas Word que contienen Parte I párrs.109–182 para completar el cotejo visual lado a lado.


### QA-VIS-035 — criterio editorial obligatorio para rótulos de imágenes (2026-12-07)

**Requisito aclarado por el responsable:** no deben aparecer en el manual web títulos, subtítulos, encabezados o rótulos como «Imágenes para referencia visual», «Imagen para referencia visual» ni expresiones equivalentes. Todas las imágenes del repositorio ya cumplen la función de referencia visual; anunciar esa función no aporta información y ese rótulo debe retirarse en una fase de corrección posterior. No se debe interpretar como instrucción para retirar las imágenes ni los pies que identifiquen contenido técnico.

- **Tipo:** criterio editorial obligatorio / metatexto innecesario.
- **Alcance:** todos los módulos y apartados del manual web.
- **Tratamiento de auditoría:** localizar y registrar cada aparición con ubicación exacta y texto literal. No eliminarla durante esta fase.
- **Criterio de aceptación futuro:** no queda ningún encabezado o subtítulo que anuncie «referencia visual»; las imágenes técnicas y sus pies descriptivos útiles permanecen.

### Norma iconográfica registrada para auditorías siguientes (2026-12-07)

**Triángulos de nota importante y advertencia**
- Amarillo: nota importante que requiere atención del técnico/usuario, sin que ignorarla implique por sí misma daño al sistema eléctrico del vehículo.
- Rojo: advertencia cuya omisión o incumplimiento puede causar daños al sistema eléctrico del vehículo.
- Recurso amarillo verificado visualmente: `assets/images/warning_icon.png`.
- Segundo recurso de triángulo: `assets/images/warning_icon1.png`, asociado al tratamiento rojo conforme al criterio del responsable. La clasificación de cada bloque debe basarse en su consecuencia técnica, no en el color que actualmente tenga.
- QA-VIS-032 permanece como observación: M1 usa el mismo triángulo amarillo en «REGLA DE FUSIBLES» e «Importante: la ubicación no es universal». La regla recién aclarada permite distinguir su importancia; todavía debe evaluarse el contenido concreto de cada aviso y registrar el uso correcto o incorrecto, sin corregirlo ahora.

**Lock y Unlock**
- Se verificaron en el árbol de `assets/images` dos recursos distintos: `m7_sleep_mode_locks.png` (Lock) y `m7_sleep_mode_unlocks.png` (Unlock).
- Son iconos independientes; cada función debe utilizar su imagen específica. No reutilizar una sola imagen para ambas funciones ni sustituirlas por emoji/glifo genérico.
- En los módulos siguientes, registrar archivo exacto, significado, posición en frase, tamaño/proporción, alineación y comportamiento responsive. M1 en el tramo ya revisado no contiene estos iconos en línea.

**Límite de esta fase:** estos criterios se incorporan como normas para la auditoría y la corrección futura. No se ha modificado ningún módulo, imagen, estilo ni recurso productivo.


### QA-VIS-036 — inventario inicial de iconografía por semántica y Lock/Unlock (2026-12-07)

**Rótulos de imágenes — recorrido de los 12 módulos**
- Se inspeccionaron los archivos HTML de modulos/modulo1.html a modulos/modulo12.html buscando «referencia visual», los dos recursos de triángulo y los iconos independientes Lock/Unlock.
- No apareció el rótulo literal «Imágenes para referencia visual» en los módulos inspeccionados.
- Apariciones que requieren criterio editorial, no eliminación automática:
  - M4, línea 71: pie «Referencia visual de calibres citados en la fuente». Es un pie descriptivo que identifica el tema (calibres 16/22); conservar el dato técnico, valorar si puede quitarse únicamente la frase genérica «Referencia visual».
  - M7, línea 108: «Referencia visual específica del GV58LAU» introduce un grupo de fotografías asociado a una variante concreta. El identificador GV58LAU aporta contexto técnico; revisar el encabezado para evitar anunciar la función obvia de las imágenes, sin perder la especificidad de modelo.
  - M7, pies de figura de líneas 153, 185, 381, 534, 543, 616 y 643: describen qué componente, ubicación o comprobación muestra cada figura. No son automáticamente redundantes; conservar las descripciones técnicas necesarias.
  - M5, línea 95: «referencia visual aproximada de la tensión» forma parte de una explicación sobre la lámpara incandescente y no es un rótulo de galería; no clasificar como el metatexto prohibido.
- La búsqueda de código no sustituye una inspección visual completa de todos los módulos; registrar el resultado como recorrido estático preliminar.

**Triángulos — usos observados**
- warning_icon.png amarillo aparece en M1 líneas 235 y 304; M3 líneas 123 y 382. M3 línea 123 acompaña «IMPORTANTE» y línea 382 también acompaña «IMPORTANTE», usos coherentes preliminarmente con una nota que requiere atención.
- warning_icon1.png aparece en M2 líneas 108, 230 y 292; M3 línea 73; M4 líneas 128, 158, 501 y 513; M5 líneas 65, 264, 346 y 406; M6 línea 184; M7 línea 34; M8 líneas 162, 234 y 280; M9 líneas 54, 141 y 166. El recurso rojo se usa de forma extendida en bloques «PRECAUCIÓN», «ADVERTENCIA» y «NOTA DE SEGURIDAD CRÍTICA».
- La asignación semántica definitiva debe comprobarse leyendo cada bloque y determinando si ignorarlo puede dañar el sistema eléctrico del vehículo. La etiqueta «PRECAUCIÓN» por sí sola no determina el color. M2 alimentación 8–32/36 V, M2 secuencia de conexión y M2 conector dañado requieren valorar el riesgo descrito; M3 nota de transmisión manual y M4 intervención en circuitos críticos también deben conservar tratamiento de máxima advertencia cuando el incumplimiento pueda causar daño.
- QA-VIS-032 en M1: los dos bloques siguen usando amarillo. «REGLA DE FUSIBLES» y «Importante: la ubicación no es universal» deben clasificarse por consecuencia técnica; no concluir que necesitan el mismo nivel solo porque hoy comparten icono.
- No se sustituyó ningún icono.

**Lock/Unlock — correspondencia verificada en M7**
- M7 línea 239 usa assets/images/m7_sleep_mode_locks.png junto a «cierre remoto» (Lock).
- M7 línea 343 usa assets/images/m7_sleep_mode_unlocks.png junto a «botón de apertura de seguros» (Unlock).
- La correspondencia actual es independiente y semánticamente correcta en esos dos usos. Ambos recursos están integrados en línea y se deben revisar visualmente por tamaño, proporción, alineación y legibilidad móvil/escritorio en la pasada visual.
- M7 líneas 594 y 596 usan m7_bloqueo_seguros_iconos.png como figura compuesta de estados de cierre/apertura. Es una figura independiente; no sustituye los iconos inline Lock/Unlock.

**Estado:** inventario preliminar y clasificación pendiente. Sin cambios en HTML, CSS, JavaScript o imágenes. M1 continúa abierto; M2 permanece bloqueado hasta completar M1.

 
### QA-VIS-037 — prioridad general de comparación visual y procedimiento reproducible para M1 (2026-12-07)

**Prioridad:** la comparación visual directa de páginas fuente renderizadas (PDF/Word) contra el manual web pasa a ser la actividad principal de cada módulo. La inspección estática y la extracción de texto son apoyo, no sustitutos.

**Impedimento investigado y vía de resolución**
- Causa anterior: el conector GitHub devuelve texto UTF-8 para archivos fuente, pero rechaza PDF/DOCX binarios al intentar leerlos como texto; el flujo de extracción existente solo renderizaba PDF pp.41, 42, 67, 68, 72 y 73, no las pp.5–8 de M1.
- Solución aplicada: se añadió el flujo auxiliar de QA `.github/workflows/qa-source-visual-m1.yml` en la rama de trabajo. El flujo descarga el repositorio en GitHub Actions, instala LibreOffice y PyMuPDF, renderiza PDF pp.5–8 y convierte `Manual Borrador_parte I.docx` a PDF para identificar/renderizar páginas que contengan los párrafos Word 109–182. Publica el artefacto `qa-source-render-m1`.
- Reproducibilidad: el workflow se activa al modificar el workflow o las fuentes objetivo en la rama `redesign/manual-ux-2026-11-30`; también admite `workflow_dispatch`. Pasos internos: checkout de la rama, instalación `libreoffice`/ `poppler-utils`, `pip install pymupdf python-docx`, render PDF mediante PyMuPDF (2x), conversión DOCX con `libreoffice --headless --convert-to pdf`, búsqueda de páginas Word con texto de párrafos 109–182 y render de páginas coincidentes (1.8x).
- Artefacto esperado: carpeta `pdf/` con PNG y TXT de pp.5–8; carpeta `word/` con PNG y TXT de páginas Word que coinciden con los párrafos objetivo; `word-page-paragraph-map.txt` registra la relación página/párrafo.
- Estado al registrar: ejecución GitHub Actions #47890510692 en curso. No declarar todavía que las páginas Word/PDF se han renderizado ni que la comparación M1 está completada hasta descargar, inspeccionar y cotejar el artefacto.
- Para futuras sesiones: consultar el artefacto de esa ejecución o ejecutar el mismo workflow desde Actions; revisar primero `word-page-paragraph-map.txt`, después las imágenes fuente, y compararlas con capturas del HTML M1 en desktop y mobile. No reconstruir el proceso desde cero.

**Límite:** el workflow es herramienta auxiliar de auditoría, no modifica páginas, estilos, imágenes ni contenido del manual. M1 permanece abierto y M2 bloqueado hasta concluir el cotejo visual.


### QA-VIS-038 — diagnóstico y corrección del flujo de render de fuentes M1 (2026-12-07)

- **Ejecución revisada:** GitHub Actions run 47890510692, job 146879157604, commit de ejecución `de8bc1cd8f79751bf6b75d5944cae7fddc7d8a40`.
- **Resultado real:** FAILURE; el checkout y la instalación de LibreOffice/Poppler/PyMuPDF finalizaron correctamente. La etapa de render falló antes de publicar el artefacto; `qa-source-render-m1` no existe (cero artefactos).
- **Causa confirmada en log:** `python-docx` intentó leer el paquete DOCX completo y lanzó `zipfile.BadZipFile: Bad CRC-32 for file 'word/media/image5.png'`. El fallo corresponde a un recurso gráfico embebido, no a la conversión PDF ni a la lectura del texto.
- **Corrección auxiliar ya presente en HEAD posterior:** commit `c63ba8b5e5bdbde0634d2d79164ba23f4cac00a6` modifica el workflow para leer únicamente `word/document.xml` con `zipfile` + `lxml.etree`, evitando recorrer/validar medios ajenos al texto. La inspección del diff confirma que esta corrección aún no fue ejecutada: el run fallido usó el commit anterior.
- **Siguiente ejecución:** se amplía el disparador push para incluir cambios en `documentos/gestion/checkpoint.md`; el commit documental de esta sesión permitirá ejecutar la versión corregida del workflow sin tocar fuentes ni contenido productivo.
- **Evidencia pendiente:** obtener un run posterior al commit `c63ba8b...`, confirmar artefacto `qa-source-render-m1`, inspeccionar `word-page-paragraph-map.txt` y PNG de PDF pp.5–8/Word Parte I, y cotejarlos lado a lado con las capturas web M1 (desktop y móvil). No se declara comparación visual completada.
- **Restricción respetada:** sin modificaciones a HTML, CSS, JavaScript, imágenes del manual ni documentos fuente; sin cambios en `main`. M1 abierto; M2 bloqueado.


### QA-VIS-039 — comparación visual renderizada PDF/Word ↔ M1 web (bloque introductorio, 2026-12-07)

**Evidencia fuente renderizada**
- PDF consolidado: `documentos/fuentes/Manual Borrador.pdf`, páginas físicas 5–8, renderizadas con PyMuPDF a 2×. Archivos: `pdf/pdf-pagina-005.png` a `pdf/pdf-pagina-008.png`; cada PNG mide 1224×1584 px.
- Word Parte I: `documentos/fuentes/Manual Borrador_parte I.docx`, páginas convertidas por LibreOffice 4/6/7/8/9; páginas 6–9 contienen respectivamente introducción, presaberes, conocimientos y glosario. Renders `word/parte-I-pagina-006.png` a `word/parte-I-pagina-009.png`, 1102×1426 px. Página Word 4 corresponde al índice y queda fuera del bloque de contenido; página 6 también contiene un párrafo preliminar 112 fuera del cuerpo objetivo.
- Mapa verificable: `word-page-paragraph-map.txt`, artefacto `qa-source-render-m1`, run 47893102337, job 146888333452, commit `f3a6920d2cc9158335c2fc83e543c557f7ac0ab9`, artifact 16091319603 (1,806,545 bytes; SHA-256 `51eb151d13f95cc2142e2d67251d44f91c37b290a204711dc0081a7c5959f833`). Run y publicación: SUCCESS.
- Manual web: artefacto `qa-visual-manual-303`, run 47858867300, capturas `production-module-m1-1440.png` (1440×9641 px, viewport 1440) y `production-module-m1-390.png` (390×22646 px, viewport 390). El commit capturado es 77d4caf380e859a52d523e4957a4957d87caf1c9; la comparación con HEAD f3a6920 confirma que no hubo cambios posteriores en módulos, CSS, JS ni assets productivos.

**Resultado visual del cotejo**
- PDF p.5 y Word Parte I p.6: aparecen los cuatro párrafos de introducción que también están en el bloque web «Propósito del manual». No se observa omisión de esos párrafos ni sustitución de imagen; las páginas fuente son solo texto. La web añade el subtítulo «Propósito del manual», el encabezado de módulo y controles de navegación, propios de la estructura web.
- PDF p.6 y Word Parte I p.7: el bloque de presaberes está presente en M1. Se observa la diferencia ya registrada en QA-VIS-004: la fuente escribe «Triangulación» y la web «Trilateración y cálculo de posición»; la web amplía sincronización y constelaciones GNSS. No se resuelve ni modifica durante esta auditoría.
- PDF p.7 y Word Parte I p.8: el contenido de conocimientos/habilidades está presente en M1 1.3. La fuente tiene siete competencias numeradas; la web conserva el bloque, con ampliaciones y un encabezado más extenso que combina título de sección/subsección. Se mantiene QA-VIS-002/034 para las diferencias de texto y economía del título.
- PDF p.8 y Word Parte I p.9: el glosario aparece al final de M1, ubicación editorial aprobada. La fuente contiene 14 términos en texto corrido; la web los presenta en tabla de dos columnas y añade siete entradas técnicas (GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID). La presentación en tabla es una adaptación web; las diferencias en definiciones y detalles fuente pendientes de restitución siguen identificadas en QA-VIS-003. No se retira contenido ni se aprueba equivalencia total.
- Las páginas PDF 5–8 y Word 6–9 no contienen figuras didácticas incrustadas en los bloques cotejados. Por tanto, no hay dimensiones, proporciones, pies ni ubicaciones de imágenes fuente que comparar en este tramo. Los triángulos de advertencia web son iconos funcionales en bloques independientes y no sustituyen fotografías/diagramas fuente.
- En escritorio 1440 px, la secuencia web mantiene introducción → presaberes → conocimientos → glosario. En móvil 390 px, el texto se envuelve dentro del ancho disponible y la navegación «Contenido» permanece visible; la captura completa no evidencia desplazamiento horizontal global. La tabla del glosario ocupa una proporción vertical considerable, pero conserva las dos columnas; la legibilidad fina y la tabla de ubicaciones se mantienen vinculadas a QA-VIS-033 y a la revisión responsive pendiente.
- La fuente Word y el PDF coinciden visualmente en el contenido de presaberes, competencias y glosario; el Word incluye páginas separadas por la conversión y no debe confundirse su paginación con la numeración física del PDF.

**Estado**
- QA-VIS-039: cotejo visual del bloque PDF pp.5–8 / Word Parte I párrs.109–182 / web M1 completado con evidencia renderizada. Esto no cierra M1: la sección web 1.2 «Fundamentos de Electrónica Vehicular» se nutre de otras páginas y partes DOCX y requiere renderizado/cotejo independiente.
- Próximo bloque: M1 1.2.1–1.2.10. Fuentes mapeadas: PDF pp.7 y 32–33; DOCX Parte III párrs.53–64, 106–107, 204–217 y 241–259; Parte VI párrs.108–170; Parte VII párrs.159–163, 209–210, 825–877, 1072–1075, 1222–1230 y 1266–1291. El PDF p.7 ya está en el artefacto M1; las demás páginas/fragmentos deben renderizarse.
- Sin cambios al contenido web, HTML/CSS/JS/assets ni fuentes. M1 abierto; M2 bloqueado.


### QA-VIS-040 — comparación visual de fuentes para M1 1.2 Fundamentos de Electrónica Vehicular (2026-12-07)

**Renders de fuentes y trazabilidad**
- PDF consolidado: páginas físicas 32–33, 1224×1584 px, artefacto `qa-source-render-m1-electrical/pdf/pdf-pagina-032.png` y `pdf-pagina-033.png`.
- DOCX Parte III: páginas Word 3, 4, 6, 12, 13, 16 y 17, correspondientes a rangos 53–64, 106–107, 204–217 y 241–259.
- DOCX Parte VI: páginas Word 5–8, correspondientes a párrafos 108–170.
- DOCX Parte VII: páginas Word 8, 9, 33, 34, 35, 37, 47, 50, 51, 56, 57 y 58, correspondientes a rangos 159–163, 209–210, 825–877, 1072–1075, 1222–1230 y 1266–1291.
- Run 47894752310, commit `5aa247dde0583414a8e7444a0aacf1baa24596ea`, ambos jobs SUCCESS. Artifact 16094590575 `qa-source-render-m1-electrical` (22,143,437 bytes; SHA-256 `4fc10783d9a6b6ce4709a3078c55235f0e5856242f3adbb9b87388d27de597d9`). Incluye PNG/TXT y mapas por documento. Conversión LibreOffice headless y render PyMuPDF; extracción de párrafos desde `word/document.xml` con zipfile/lxml.
- Web M1: capturas full-page del run 47858867300 a 1440 y 390 px, revisadas específicamente en `#m1_fundamentos_electronica` y tabla 1.2.10.

**Cotejo gráfico y clasificación contextual**
- PDF p.33 y DOCX Parte III p.4 muestran el mismo grupo de cuatro figuras de batería: dos diagramas de conexión en serie/paralelo y dos fotografías de baterías instaladas. Están dentro de «2. Verificación del Sistema de Baterías», en el bloque de consideraciones de preinstalación. No son figuras didácticas de la explicación general M1 1.2.4; corresponden al procedimiento/contexto de preinstalación y deben cotejarse en el módulo operativo correspondiente, no trasladarse a M1 por similitud temática. No se registra como omisión de imágenes en M1.
- PDF p.32 contiene texto de identificación de voltaje y recomendación de no desconectar batería, además de una fotografía de comunicación con el cliente en el bloque anterior. Esta fotografía no ilustra magnitudes eléctricas y no debe insertarse en M1.
- Parte III pp.6,12–13 y 16–17 muestran recursos de arneses, empalmes, puntos de conexión y relés en contextos de instalación; Parte VI pp.5–8 muestra fotografías de cableado, empalmes e identificación de alimentación/ignición; Parte VII pp.33–37 muestra fusibles y sus tipos, y pp.47,50–51,56–58 desarrolla diagnóstico de alimentación/sistema de carga/alternador. Son figuras y procedimientos de módulos operativos o de diagnóstico, no imágenes omitidas de los fundamentos introductorios M1 1.2.2/1.2.5/1.2.6/1.2.7/1.2.9. Mantener su cotejo en el módulo que desarrolla el procedimiento; no duplicarlas en M1.
- Las páginas Word Parte VII 8–9 contienen reglas de alimentación, tierra, empalmes, instalación, antenas, accesorios y relés; el texto es procedimental y no contiene una figura que deba trasladarse a la explicación general M1.
- En la captura web M1 1440, 1.2 es texto didáctico y un cuadro de aviso con triángulo amarillo; no contiene fotografías/diagramas de batería, arnés, fusibles o relés. El cuadro amarillo es un icono de aviso funcional, no un reemplazo de figura fuente. No se identifica una omisión gráfica de M1 en este bloque después de clasificar el contexto de las figuras fuente.

**Diferencias y presentación web**
- 1.2.1: el web incluye Ley de Ohm y P=V×I, que no aparecen en las fuentes principales localizadas; se mantienen como ampliación complementaria sujeta a QA-VIS-024, no como figura/texto fuente omitido.
- 1.2.2/1.2.9: el web desarrolla PWM y clasificación analógica/digital; no se localizaron equivalentes textuales directos en los rangos fuente. «Use siempre Add-a-Fuse» continúa cuestionado por QA-VIS-024; no aprobar como regla universal.
- 1.2.4: PDF p.33 y Parte III p.4 respaldan configuraciones de baterías en serie/paralelo, pero sus diagramas/fotografías están en el bloque de preinstalación; el web 1.2.4 es una explicación general y remite la tensión nominal al módulo de preinstalación. No duplicar imágenes.
- 1.2.5: Parte VII pp.56–58 contiene el desarrollo de diagnóstico de alternador/sistema de carga; el PDF consolidado no tiene un desarrollo equivalente, diferencia de versión ya registrada en QA-VIS-025. El bloque web M1 es introductorio y no sustituye el procedimiento diagnóstico.
- 1.2.6: Parte VII pp.33–37 muestra fotografías/diagramas de fusibles en el contexto de sustitución/diagnóstico. M1 remite el detalle de tipos y criterios a módulos posteriores; no se marca ausencia de estas figuras en M1.
- Responsive: la captura web a 390 px confirma que la tabla 1.2.10 de tres columnas queda excesivamente comprimida; encabezados y términos se parten en líneas muy estrechas. Se confirma visualmente QA-VIS-033. El aviso «Desliza horizontalmente» aparece; el contenido de la tabla sigue dentro del viewport, pero la legibilidad es insuficiente para una consulta cómoda.
- La tabla del glosario M1 a 390 px también ocupa una altura considerable y fuerza el ajuste de texto en columnas estrechas; no se aprecia recorte de filas, pero se conserva como observación responsive para revisar junto con QA-VIS-033. No se declara equivalencia de formato: la fuente presenta términos en lista y el web en tabla.

**Estado**
- QA-VIS-040: renderizado y clasificación visual de los fragmentos fuente mapeados para M1 1.2 completados. El bloque web no requiere trasladar las figuras procedimentales revisadas; las diferencias de contenido y validaciones técnicas permanecen en QA-VIS-024/025.
- M1 continúa abierto por legibilidad responsive de tablas, validaciones de contenido, clasificación final de avisos y pruebas de navegación/interacción. M2 sigue bloqueado. Sin cambios productivos ni modificaciones a los documentos fuente.


### QA-VIS-041 — clasificación contextual de avisos triangulares M1 (2026-12-07)
- **Sección:** M1 1.2, fundamentos eléctricos y tabla 1.2.10.
- **Evidencia web:** modulos/modulo1.html, líneas 235–243 y 302–305 en el HEAD inspeccionado. Ambos bloques utilizan ../assets/images/warning_icon.png, triángulo amarillo.
- **Aviso A:** «REGLA DE FUSIBLES» indica «Micro2, Mini y JCASE son estándares modernos. Use siempre Add-a-Fuse». Se mantiene como contenido técnico cuestionado por QA-VIS-024; no se aprueba su universalidad ni se define aún el color final porque la validez del procedimiento y su consecuencia requieren validación técnica. El icono amarillo no debe interpretarse como aprobación del texto.
- **Aviso B:** «Importante: la ubicación no es universal» señala variación por marca/modelo/año/versión y exige confirmar el diagrama antes de conectar o modificar circuitos. El título corresponde a una nota importante; la instrucción final previene una intervención incorrecta con posible daño eléctrico. Se requiere decisión contextual entre triángulo amarillo y rojo según el criterio normativo; no cambiar el recurso en auditoría.
- **Clasificación:** pendiente de decisión final. La palabra «Importante» no basta para decidir color; aplicar el criterio por consecuencia técnica. Los dos bloques deben evaluarse por separado.
- **Presentación:** el render web M1 1440/390 ya inspeccionado confirma los avisos como iconos funcionales junto al texto, no como fotografías o figuras didácticas. No se modificó HTML/CSS/assets.
- **Relación:** QA-VIS-032 y QA-VIS-024. Próximo: cerrar clasificación semántica con evidencia técnica y revisar posición/tamaño responsive en navegador; conservar M1 abierto.


### QA-VIS-042 — cotejo gráfico de las figuras de baterías y su ubicación editorial (2026-12-07)
- **Módulo/sección:** M1 1.2.4 frente a la sección de preinstalación de Parte III; destino operativo por confirmar en M3.
- **Prioridad:** media.
- **Estado:** cotejo visual de fuentes completado; clasificación contextual conforme; validación de destino web pendiente dentro de la auditoría de M3.
- **Fuentes:** PDF consolidado p.33 y DOCX Parte III p.4, sección «2. Verificación del Sistema de Baterías».
- **Renders inspeccionados:** qa-source-render-m1-electrical/pdf/pdf-pagina-033.png (1224×1584 px) y qa-source-render-m1-electrical/word/Manual_Borrador_parte_III/pagina-004.png (1024×1448 px). Artefacto 16094590575, run 47894752310, SHA-256 4fc10783d9a6b6ce4709a3078c55235f0e5856242f3adbb9b87388d27de597d9.
- **Evidencia visual:** ambos documentos fuente presentan la misma composición: dos diagramas en la franja superior (serie a la izquierda y paralelo a la derecha), seguidos por dos fotografías de instalaciones reales en la franja inferior, con rótulos «Baterías en Serie» y «Baterías en Paralelo». Las proporciones de los diagramas son distintas por la geometría de cada conexión; las fotografías son horizontales, con esquinas redondeadas y rótulos superpuestos en la parte inferior. El orden y la agrupación son consistentes entre PDF y Word. En Word el bloque inicia después del texto de preinstalación que continúa de la página anterior; el PDF presenta la sección como página 33.
- **Contraste con M1 web:** el apartado 1.2.4 de M1 es una explicación general de función, bornes, terminales y ubicación de batería; no desarrolla el procedimiento de verificación de baterías de 12/24 V ni la conexión en serie/paralelo. Las cuatro figuras pertenecen al apartado operativo de preinstalación «Verificación del Sistema de Baterías», no son imágenes omitidas de la explicación introductoria M1. QA-VIS-040 ya las había clasificado en ese contexto; esta inspección confirma visualmente la correspondencia PDF↔Word.
- **Impacto/corrección requerida:** no duplicar las cuatro figuras en M1 por similitud temática. Verificar en M3 el destino, secuencia, tamaño, recorte, proporción y pies de estas mismas figuras antes de aprobar la paridad de preinstalación.
- **Limitaciones:** no se ejecutó una nueva captura de navegador en esta continuación; se conserva como evidencia web la captura M1 1440/390 del run 47858867300, inspeccionada y documentada en QA-VIS-040. La comprobación de M3 sigue pendiente.

### QA-VIS-043 — alcance visual del contenido de alternador entre PDF, Word y M1 (2026-12-07)
- **Módulo/sección:** M1 1.2.5 «Sistema de carga y alternador».
- **Prioridad:** media.
- **Estado:** diferencia de versiones fuente confirmada; prevalencia documental pendiente.
- **Fuente PDF:** página 32 incluye identificación del voltaje operativo y la advertencia de mantener el sistema energizado durante la instalación; la página 33 inicia «Verificación del Sistema de Baterías». No contiene el desarrollo «Diagnóstico del sistema de carga y del alternador» en el tramo visual revisado.
- **Fuente Word:** Parte VII, página 56, sección «2.5.7. Diagnóstico del sistema de carga y del alternador». El render presenta texto, lista de causas (alternador, regulador, correa, conexiones, terminales, cableado/fusibles, carga inteligente y batería) y el encabezado «Medición de la tensión de carga» al final. La página pertenece al bloque de diagnóstico, no a la explicación introductoria de M1.
- **Evidencia web:** modulos/modulo1.html, líneas 259–262, ofrece una descripción introductoria del funcionamiento del alternador y del sistema de carga, reconoce estrategias inteligentes y remite el diagnóstico detallado al módulo correspondiente. No se observó que el texto de M1 pretenda sustituir el procedimiento de Parte VII.
- **Resultado:** la redacción introductoria de M1 tiene correspondencia temática con el desarrollo Word, pero el PDF consolidado no muestra el mismo bloque. No puede declararse omisión web ni decidir qué versión fuente prevalece sin confirmación documental. Mantener QA-VIS-025 abierto; cotejar la sección de diagnóstico en su módulo de destino.
- **Corrección requerida:** no agregar, retirar ni trasladar el procedimiento de diagnóstico a M1. Registrar la discrepancia de versiones y verificar el módulo que contiene el procedimiento completo. No modificar fuentes.

### QA-VIS-044 — clasificación contextual de los dos triángulos de M1 (2026-12-07)
- **Módulo/sección:** M1 1.2, avisos en líneas 234–244 y 303–306 de modulos/modulo1.html.
- **Prioridad:** media.
- **Estado:** clasificación parcial; el primer aviso requiere validación técnica.
- **Criterio normativo aplicado:** amarillo para una nota que requiere atención sin que omitirla implique por sí mismo daño al sistema eléctrico; rojo cuando omitir la advertencia o incumplirla puede ocasionar daño al sistema eléctrico.
- **Aviso «Importante: la ubicación no es universal» (líneas 303–306):** el texto ordena confirmar la función del circuito en el diagrama antes de conectar o modificarlo. Si se omite esta comprobación, puede intervenirse un circuito equivocado y causar daño eléctrico. Conforme al criterio, su función es de advertencia roja, no de nota amarilla. En el HTML actual usa warning_icon.png (amarillo). Registrar discrepancia de iconografía para la fase de corrección; no cambiar el recurso durante auditoría.
- **Aviso «REGLA DE FUSIBLES» (líneas 234–244):** «Use siempre Add-a-Fuse» es una instrucción universal no respaldada por las fuentes principales localizadas. El texto no describe qué daño resultaría de omitir la indicación y tampoco delimita las condiciones en que el accesorio es apropiado. No asignar color por su título o por la palabra «regla»: mantener clasificación pendiente de validación técnica y revisión del contenido bajo QA-VIS-024. No aprobar la recomendación universal ni sustituir el icono durante esta fase.
- **Presentación visual:** ambos recursos son iconos funcionales compactos de 34×34 CSS px, no fotografías ni figuras didácticas. La captura web existente a 1440/390 muestra el mismo icono amarillo en ambos bloques; no se obtuvo nueva captura en esta continuación.
- **Corrección requerida:** en fase autorizada, cambiar el aviso de ubicación al recurso rojo warning_icon1.png; decidir el tratamiento del aviso Add-a-Fuse solo después de validar el contenido técnico y su consecuencia. No implementar ahora.


### QA-VIS-045 — prueba automatizada de navegación, acordeones y teclado M1 (2026-12-07)
- **Módulo/sección:** navegación general y M1, enlaces profundos, acordeones y controles de retorno.
- **Prioridad:** media.
- **Estado:** pruebas automatizadas ejecutadas con PASS; cobertura manual restante abierta.
- **Evidencia:** GitHub Actions run 47858867300, commit de prueba 77d4caf380e859a52d523e4957a4957d87caf1c9; artefacto 16076068382, qa-navigation-manual-303.zip. El informe report.md indica PASS, 230/230 comprobaciones.
- **Pruebas M1 verificadas:** deep link a M1 responde HTTP 200 y conserva hash; el enlace profundo expande el acordeón; marca la ubicación activa; el módulo ofrece retorno al índice; Enter abre el acordeón; Espacio lo cierra; retorno al índice funciona; no hay excepciones JavaScript en los escenarios M1. También se verificó apertura automática del siguiente acordeón al llegar al final del panel, sin cascada, sin abrir por clic, sin avance al desplazarse hacia arriba y con conservación de foco/hash.
- **Pruebas globales relevantes:** generación del índice de 12 módulos y 90 enlaces, enlaces profundos M1–M12, retorno al índice, menú móvil, foco/teclado, Escape y reduced-motion. El resultado general fue 230/230 PASS.
- **Límite:** el artefacto no acredita la prueba manual de apertura/cierre de los cuatro acordeones de M1 ni que el panel lateral siga el contenido al desplazarse manualmente. QA-VIS-001 permanece abierto; tampoco reemplaza la inspección visual responsive de los paneles.
- **Conclusión:** se acredita la navegación automatizada y los controles de teclado ensayados; no declarar M1 cerrado ni dar por verificada la sincronización de scroll manual.



### Actualización de evidencia — QA-VIS-033, tabla 1.2.10 en móvil (2026-12-07)
- Se descargó el artefacto qa-visual-manual-303 (ID 16077667877; run 47858867300; SHA-256 ZIP 0ff8c5cc76b70197696fa9caf73f37dd6cb2cab82a7a6e2bd79bd440fc388894) y se inspeccionó la captura Chromium production-module-m1-390.png (390×22646 px), incluyendo un recorte de la tabla 1.2.10.
- Medición de Playwright a 320 px: wrapper 238 px, tabla 238 px, 7 filas y 3 columnas; no existe overflow/scroll horizontal interno. A 390 px: wrapper 308 px, tabla 308 px, 7 filas y 3 columnas; tampoco existe overflow/scroll horizontal interno. El glosario de 21 filas y 2 columnas también ocupa el ancho del wrapper sin scroll.
- La inspección visual confirma que la tabla 1.2.10 parte encabezados y términos en fragmentos cortos («Com-po-nente», «Bate-ría», etc.) y aumenta notablemente la altura de filas. El aviso «Desliza horizontalmente» aparece aunque el contenedor no tiene contenido desplazable. Esto confirma el problema de legibilidad y el aviso engañoso ya registrado en QA-VIS-033.
- En M1, los ocho viewports (320/360/390/430/768/850/1024/1440) responden HTTP 200, sin overflow horizontal del documento, imágenes rotas, alt ausente ni errores JS. Los dos iconos warning miden 34×34 px en todos los viewports.
- **Conclusión:** QA-VIS-033 se mantiene confirmado; la ausencia de overflow global no equivale a una tabla legible. La corrección queda reservada para la fase autorizada.

### QA-VIS-046 — señales del QA responsive transversal, pendientes de cotejo visual con fuentes (2026-12-07)
- **Alcance:** reporte automatizado de producción M1–M12; esta entrada registra señales de CI, no sustituye la comparación visual PDF/Word↔web ni declara defectos confirmados en módulos que aún no se han auditado.
- **Evidencia:** run 47858867300, job 146767196119 (chromium-responsive), commit de prueba 77d4caf380e859a52d523e4957a4957d87caf1c9; artifact 16077667877 qa-visual-manual-303.zip. Playwright/Chromium, 149 ejecuciones, resultado FAIL con 34 incidencias. Sin errores de consola; las 96 ejecuciones productivas M1–M12 responden HTTP 200, no reportan overflow global, imágenes rotas ni alt ausente en la métrica general.
- **M4:** dos imágenes de clase figure-block-horizontal miden 127 y 161 px de alto en viewport 390; el script exige 260 px. Se repite en los ocho viewports. No clasificar como defecto hasta cotejar dimensiones visibles, recorte y proporción con Word/PDF; la altura fija de 260 px del script es una expectativa automatizada, no evidencia de tamaño fuente.
- **M7 — grupos de imágenes:** el script reporta desalineación vertical por diferencias de 11 px entre imágenes en dos grupos; los contenedores sí tienen role=region, tabindex=0, overflow-x:auto, indicación de desplazamiento visible en móvil y todas las imágenes listadas cargan. Algunos recursos se renderizan con dimensiones grandes y scrollWidth superior al contenedor. Determinar mediante cotejo fuente si el orden, alineación, escala y desplazamiento son correctos; no asumir que el grupo está apilado solo por la diferencia de 11 px.
- **M7 — alturas:** el script señala 39 imágenes que no miden 260 px en cada viewport. Las métricas incluyen imágenes con proporciones muy diferentes y object-fit:contain; la regla uniforme de 260 px no puede aprobarse sin comparación con el tamaño editorial de las fuentes. Pendiente de cotejo por sección.
- **M11 — imágenes ST-907:** el test esperaba exactamente dos figuras source-image-figure con src que incluya st907_; el HTML actual contiene tres figuras (dispositivo interno, diagrama de arnés y orden de trabajo), y la captura Chromium M11-390 muestra las tres cargadas y con pies. La incidencia es, como mínimo, una discrepancia entre la expectativa del script y el contenido web actual; revisar contra el documento fuente complementario antes de determinar si sobra o falta alguna figura. No eliminar ninguna.
- **M7 — videos:** el test esperaba cuatro iframes pero encontró seis; aparecen dos IDs repetidos (qtF-RcteLsk e IfSSr1jprfs) con títulos/contextos distintos. El script también reporta diferencia de título/host respecto a su lista esperada. Revisar secuencia, duplicación intencional, título y correspondencia con las fuentes antes de corregir. No retirar ni reordenar videos durante auditoría.
- **Conclusión:** 34 incidencias no equivalen a 34 defectos confirmados. M4/M7/M11 requieren comparación visual directa con sus fuentes y revisión del criterio automatizado. Esta continuación no altera su prioridad ni inicia la auditoría de esos módulos antes del cierre secuencial de M1.


### QA-VIS-047 — accesibilidad automatizada M1 en móvil y escritorio (2026-12-07)
- **Módulo/sección:** M1 completo, axe-core.
- **Prioridad:** verificación de conformidad automatizada.
- **Estado:** PASS en los dos viewports probados; revisión manual global de accesibilidad sigue abierta.
- **Evidencia:** GitHub Actions run 47858867300, job 146767195828 (Chromium · axe-core WCAG), commit de prueba 77d4caf380e859a52d523e4957a4957d87caf1c9; artefacto 16077167032 qa-accessibility-manual-303.zip.
- **Cobertura M1:** Chromium + axe-core en 390 px y 1366 px; HTTP 200 en ambos; cero violaciones axe-core, cero críticas, cero serias, cero moderadas, cero menores y cero nodos incomplete.
- **Resultado:** la comprobación automatizada de accesibilidad de M1 no detectó violaciones en esos dos tamaños. Esto no acredita lector de pantalla, contraste perceptual en todos los estados, navegación manual completa ni calidad semántica del contenido.
- **Conclusión:** M1 obtiene PASS en axe-core para 390/1366 px. No cerrar M1 por este resultado aislado; mantener QA-VIS-001, responsive de tabla y validaciones de contenido por separado.


### QA-VIS-048 — cotejo visual de competencias y glosario M1 (PDF pp.7–8 / Word Parte I pp.8–9 / web M1) (2026-12-07)
- **Secciones:** M1 1.3 «Conocimientos y habilidades básicas para la instalación» y 1.4 «Glosario de términos operativos».
- **Estado:** comparación visual fuente-web realizada con renders de PDF, Word y capturas Chromium; hallazgos de contenido QA-VIS-002/003 confirmados visualmente. Legibilidad de tabla móvil incluida en QA-VIS-033 y seguimiento de glosario pendiente de cierre final.
- **Fuentes visuales:** qa-source-render-m1.zip: pdf/pdf-pagina-007.png (1224×1584), pdf/pdf-pagina-008.png (1224×1584), word/parte-I-pagina-008.png (1102×1426) y word/parte-I-pagina-009.png (1102×1426). Capturas web Chromium del artefacto qa-visual-manual-m1.zip: production-module-m1-390.png (390 px) y production-module-m1-1440.png (1440 px). Captura móvil también disponible en qa-visual-manual-303.zip.
- **1.3 — estructura y orden:** PDF p.7 y Word p.8 muestran el título «2.1. Conocimientos y Habilidades Básicas» y siete competencias numeradas en una sola columna, cada una con un encabezado en negrita seguido de su descripción. La web también conserva siete bloques numerados en el mismo orden general, dentro de la sección 1.3 expandible; en escritorio se leen como lista compacta y en móvil se mantienen en una columna. No se observó pérdida de una competencia completa ni cambio de orden en la presentación. La web incorpora un párrafo introductorio y un cierre editorial que no forman parte de la lista numerada fuente. Los detalles de contenido condensados y sustituidos están descritos individualmente en QA-VIS-002; la inspección visual confirma que no son solo diferencias de estilo.
- **1.3 — presentación:** el documento fuente utiliza una página con densidad alta y encabezados compactos; la web separa la lista de la introducción y el texto de cierre, con mayor espaciado entre bloques y un encabezado de sección propio. La adaptación conserva lectura vertical sin imágenes ni diagramas fuente en estas páginas. No se identifica una figura omitida en este tramo.
- **1.4 — estructura y orden:** PDF p.8 y Word p.9 presentan doce términos numerados en un único flujo de texto, cada entrada con el término en negrita seguido de su definición; el glosario web se presenta como tabla de dos columnas, con entradas adicionales (GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID) además de los términos operativos originales. Los términos originales aparecen en la tabla, pero las definiciones resumidas y el cambio «Ubicación (Pooling)» → «Consulta de ubicación» se mantienen como hallazgos de contenido QA-VIS-003. No se observó una figura fuente omitida.
- **1.4 — presentación responsive:** en escritorio 1440 px la tabla web se mantiene en dos columnas, con una columna estrecha para los términos y una columna amplia para las definiciones. En móvil 390 px ocupa el ancho disponible y aumenta mucho la altura total; algunas etiquetas y términos de la primera columna se parten en varias líneas. No se observó recorte lateral, pero la lectura se vuelve larga y densa. No se confirmó scroll horizontal interno ni se detectó mensaje de desplazamiento en esta tabla; mantener la observación como evaluación de legibilidad, no como fallo de overflow.
- **Diferencia editorial:** el glosario fuente es una lista numerada de doce definiciones, mientras que la web utiliza tabla y añade términos complementarios. La conversión a tabla cambia la estructura visual, pero no constituye por sí misma una omisión; los cambios de términos/definiciones se registran en QA-VIS-003. Mantener los conceptos complementarios siempre que no desplacen ni sustituyan los doce términos fuente.
- **Acción recomendada:** en fase posterior, restituir las definiciones completas y el término fuente según QA-VIS-003; evaluar la legibilidad de la primera columna a 320–430 px sin perder el orden ni los términos añadidos. No cambiar contenido, HTML o CSS durante auditoría.
- **Límite:** esta entrada compara 1.3 y 1.4; no cierra QA-VIS-002/003 ni la verificación funcional manual de M1.


### QA-VIS-049 — cotejo visual de presaberes y fundamentos GNSS M1 (PDF p.6 / Word Parte I p.7 / web M1) (2026-12-07)
- **Secciones:** M1 1.1.1–1.1.4, con foco en 1.1.2 «Fundamentos de Funcionamiento».
- **Estado:** comparación visual realizada; diferencia terminológica y ampliación web registradas, validación técnica pendiente en QA-VIS-004.
- **Fuentes visuales:** qa-source-render-m1.zip: pdf/pdf-pagina-006.png (1224×1584) y word/parte-I-pagina-007.png (1102×1426). Capturas Chromium web: production-module-m1-390.png (390 px) y production-module-m1-1440.png (1440 px), artefacto qa-visual-manual-m1.zip.
- **Estructura fuente:** PDF p.6 y Word p.7 presentan «I - PRESABERES» y cuatro apartados en secuencia: qué es el sistema de rastreo GPS, fundamentos de funcionamiento, componentes del sistema en el vehículo y diferenciación de usos. En 1.1.2 la fuente muestra dos viñetas compactas: «Triangulación» (con latitud, longitud y altitud) y «Sincronización de Tiempo». No se observan diagramas ni iconos en esta página.
- **Estructura web:** la sección M1 1.1 conserva los cuatro apartados principales y su orden. El apartado 1.1.2 cambia el rótulo a «Trilateración y cálculo de posición», añade explicación del tiempo de llegada de señales y coordenadas, y añade un tercer bloque «Constelaciones GNSS» con ejemplos de sistemas. La expansión textual y los detalles añadidos se presentan en viñetas; no hay figura gráfica equivalente ni imagen fuente omitida en el tramo.
- **Diferencia visual y de contenido:** la fuente utiliza dos viñetas cortas en un flujo de texto compacto; la web desarrolla el tema con mayor extensión, subviñetas y énfasis tipográfico. La web no explicita altitud en la frase de coordenadas revisada, mientras la fuente menciona latitud, longitud y altitud. La discrepancia terminológica y de alcance ya está registrada en QA-VIS-004; esta comparación confirma visualmente el cambio, no lo valida técnicamente.
- **Responsive:** la captura 390 px mantiene los bloques en una sola columna; el texto adicional alarga la sección y requiere más desplazamiento, sin evidencia de recorte lateral en el tramo inspeccionado. En 1440 px el bloque mantiene la jerarquía de títulos y viñetas y aprovecha el ancho de lectura del contenido.
- **Acción recomendada:** mantener QA-VIS-004 abierto para validación técnica de término y formulación; comprobar que se conserva la información de altitud y que la ampliación no contradice la fuente. No retirar conceptos complementarios ni cambiar contenido durante la auditoría.
- **Límite:** la captura visual confirma estructura y diferencias, pero no resuelve la exactitud técnica de «trilateración» ni la política de prevalencia de términos.


### QA-VIS-050 — cotejo visual de M1 1.2.1–1.2.10 con fuentes disponibles (2026-12-07)
- **Estado:** cotejo visual documental realizado con renders PNG fuente y captura real de Chromium M1 móvil 390 px; se revisó también la captura de escritorio M1 1440 px ya disponible. No se modificaron HTML, CSS, JS, imágenes ni documentos fuente.
- **Evidencia web:** artefacto `qa-visual-manual-m1.zip`, archivo `production-module-m1-390.png` (390×22646) y `production-module-m1-1440.png` (1440 px). La captura móvil se inspeccionó por tramos completos, desde 1.2.1 hasta el aviso posterior a la tabla 1.2.10. La vista móvil mantiene el flujo vertical, pero el texto se fragmenta con frecuencia por el ancho de lectura; la tabla final muestra particiones de palabras en celdas y filas muy altas.
- **Fuentes visuales:** artefacto `qa-source-render-m1-electrical.zip`: PDF pp.32–33; Word Parte III pp.3, 4, 6, 12, 13, 16 y 17; Parte VI pp.5–8; Parte VII pp.8, 9, 33–35, 37, 47, 50, 51 y 56–58. Se inspeccionaron los PNG de página, no solo el texto extraído.
- **1.2.1 Magnitudes eléctricas y 1.2.2 Señales críticas:** en las páginas fuente examinadas no se encontró una sección general con esta misma organización didáctica (voltaje, corriente, potencia, Ley de Ohm y clasificación BAT+/IGN/analógicas/digitales/PWM). Las páginas fuente de conexión y diagnóstico usan algunas de estas nociones en instrucciones operativas, pero no son un equivalente visual directo. Clasificar como **síntesis/ampliación editorial web**, no como omisión de figuras ni como reproducción literal esperada.
- **1.2.3 Funcionamiento del sistema eléctrico:** la explicación web del circuito, retorno, masa y sentido convencional de corriente funciona como introducción conceptual. Las fuentes muestran procedimientos aplicados y esquemas de conexiones, pero no una página fuente equivalente con la misma exposición general. No se identifica una figura fuente que deba insertarse aquí por similitud temática.
- **1.2.4 Batería y almacenamiento:** PDF p.33 y Word Parte III p.4 contienen dos diagramas de conexión serie/paralelo y dos fotografías reales de baterías, en ese orden. Son material visual de «Verificación del Sistema de Baterías» dentro de preinstalación; no constituyen ilustraciones de la explicación general de almacenamiento de M1. La clasificación previa QA-VIS-042 se mantiene: no duplicar en M1; verificar la paridad en el módulo de destino (M3). La web M1 1.2.4 es texto conceptual sin esas cuatro figuras.
- **1.2.5 Sistema de carga y alternador:** Word Parte VII pp.56–57 contiene el desarrollo visual/procedimental de «Diagnóstico del sistema de carga y del alternador», con medición de tensión y corriente y advertencias. La web M1 ofrece una introducción y remite el diagnóstico al módulo correspondiente. El PDF consolidado pp.32–33 no incluye ese desarrollo; se mantiene QA-VIS-025 por diferencia de versión y validación del módulo destino (QA-VIS-043). No trasladar el procedimiento diagnóstico completo a M1 por coincidencia de tema.
- **1.2.6 Distribución, fusibles y fusileras:** Word Parte VII pp.33–35 contiene secuencia ilustrada de identificación/prueba/sustitución de fusibles, fotografías de tipos y tabla de colores/amperajes. Word Parte III pp.12–13 muestra el arnés, distribución de conexiones y ubicación operativa de la fusilera de cabina. La web M1 presenta una explicación conceptual general y remite tipos/criterios de conexión a módulos de instalación/herramientas. No se observó en M1 una figura fuente omitida que corresponda inequívocamente a esta explicación; las figuras de diagnóstico/preinstalación conservan su contexto. La frase universal «Use siempre Add-a-Fuse» permanece como QA-VIS-024 sin validación técnica y no se resuelve por este cotejo visual.
- **1.2.7 Relés y control de cargas:** Word Parte III pp.16–17 muestra relé de cinco pines, terminales 30/87/87a/85/86, configuración y diagrama de corte de ignición. Es material procedimental de configuración de bloqueo, no una figura general de principio de funcionamiento del relé. La web M1 1.2.7 resume el principio electromecánico y remite numeración/configuración al módulo 4; no se considera omisión visual de los diagramas fuente en M1. Confirmar paridad en el módulo de destino.
- **1.2.8 Masa o retorno eléctrico:** Word Parte III p.12 identifica GND/chasis/borne negativo en el diagrama de conexiones; pp.12–13 sitúan el cableado y puntos de conexión en el vehículo. Son ejemplos de conexión de arnés, no una lámina general de puntos de masa ni un inventario universal. La explicación M1 añade la precaución de verificar continuidad y no asumir que cualquier metal es masa válida. No se identifica figura fuente omitida en este apartado.
- **1.2.9 Tipos de alimentación y señales habituales:** Word Parte III pp.12–13 contiene señales de bloqueo, apertura, pánico, ignición, GND y +12 V en un arnés real, además de ubicaciones de conexión; Parte VI pp.5–8 y Parte VII pp.47–51/56–58 desarrollan verificaciones de alimentación y pruebas de diagnóstico. La web organiza BAT+, ACC, IGN y señales de control como panorama conceptual. Las fuentes son procedimientos dependientes del equipo/vehículo, no una tabla universal equivalente; no trasladar sus diagramas a M1 sin respetar el contexto. La diferencia de alcance debe permanecer explícita.
- **1.2.10 Ubicación orientativa de componentes:** la fuente Parte III p.13 presenta una fotografía anotada de cuatro zonas de conexión (switch/Push Start, detrás del odómetro, fusilera de cabina y posa pie/estribo) para un procedimiento de arnés; no es un mapa universal de ubicación de batería, alternador, fusileras, relés, masas y módulos. La tabla web de siete componentes es una síntesis orientativa propia, seguida por un aviso de variabilidad. No hay equivalencia uno a uno ni debe declararse omitida la fotografía de arnés en esta tabla; la fotografía debe cotejarse en el módulo de instalación al que pertenece.
- **Hallazgo visual responsive confirmado:** en la captura M1 390 px, la tabla 1.2.10 presenta palabras divididas dentro de celdas («Com-po-nente», «Bate-ría» y otras), columnas muy estrechas y filas excesivamente altas. El texto «Desliza horizontalmente para consultar las columnas» aparece, pero la captura y medición ya registradas en QA-VIS-033 no muestran scroll interno real. Se mantiene QA-VIS-033 como defecto de legibilidad responsive confirmado; no se reabre ni se duplica el identificador. La tabla en escritorio se distribuye en tres columnas y resulta más legible.
- **Conclusión del cotejo:** 1.2.1–1.2.10 constituye una introducción conceptual ampliada en la web que reutiliza conocimientos presentes de forma dispersa en procedimientos fuente. Las figuras y secuencias de batería, fusibles, relés, arnés y diagnóstico pertenecen a contextos de instalación/preinstalación/diagnóstico concretos; no se deben clasificar como ausencias de M1 por semejanza temática. Los destinos específicos requieren sus propias comparaciones visuales al auditar los módulos correspondientes.
- **Pendientes:** QA-VIS-024 (Add-a-Fuse), QA-VIS-025 (prevalencia/versionado y destino de diagnóstico), QA-VIS-033 (corrección responsive en fase autorizada), QA-VIS-034 y Beta manual permanecen abiertos. QA-VIS-050 no cierra M1 ni autoriza cambios productivos.


### QA-VIS-051 — cotejo visual de la introducción general de M1 (2026-12-07)
- **Estado:** comparación visual observacional completada. Se contrastó PDF p.5, Word Parte I p.6 y captura web Chromium M1 de 390 px y 1440 px. No se modificó ningún archivo productivo.
- **Contenido:** los cuatro párrafos de la introducción web conservan el contenido y la secuencia de la introducción fuente. El encabezado web «Propósito del manual» funciona como subtítulo editorial adicional; no sustituye el título fuente «INTRODUCCIÓN» ni se observa pérdida de párrafos en el tramo comparado.
- **Presentación fuente:** PDF p.5 y Word Parte I p.6 presentan el título «INTRODUCCIÓN» y cuatro párrafos en columna de lectura, con separación entre párrafos. No se observan imágenes o diagramas en esta página fuente.
- **Presentación web escritorio (1440 px):** el título «1. Introducción» y subtítulo «Propósito del manual» aparecen antes de los cuatro párrafos, dentro del contenedor principal. Se conserva el orden; el ancho de lectura es mayor que el bloque fuente y se aprecian cortes de palabra con guion al final de varias líneas.
- **Presentación web móvil (390 px):** la introducción ocupa una columna estrecha y requiere desplazamiento vertical considerable. Se observan numerosas divisiones de palabras con guion en mitad del término al final de línea (por ejemplo, «procedi-mientos», «bue-nas», «insta-laciones», «profe-sionalmente»), patrón no presente de esa forma en los renders fuente comparados. Esto reduce la continuidad de lectura y genera una apariencia visual fragmentada. No se observó pérdida de párrafos ni recorte de contenido en el tramo.
- **Clasificación:** hallazgo de legibilidad/maquetación responsive y tipográfica; no es discrepancia de contenido. No se prescribe ni ejecuta una solución durante esta fase.
- **Alcance:** la evidencia permite confirmar el patrón en los viewports 390 y 1440 px; no determina por sí sola la regla CSS o el mecanismo exacto que produce los cortes. La comprobación de otros anchos y la corrección quedan pendientes para fases autorizadas.
- **Resultado:** QA-VIS-051 queda registrado. La introducción conserva el contenido fuente, pero su presentación web fragmenta palabras; no cierra M1.


#### Ampliación de evidencia QA-VIS-051 — revisión de anchos adicionales
- Se inspeccionaron los recortes superiores de las capturas completas de M1 en 320, 360, 390, 430, 768 y 1024 px, además de la referencia 1440 px. El patrón de cortes con guion se observa en todos los anchos revisados; en 320/360 px la densidad de divisiones y el estrechamiento de la columna hacen más evidente la lectura fragmentada. En 768/1024/1440 px también hay divisiones de términos en los finales de línea, aunque la lectura general dispone de mayor ancho.
- QA-VIS-051 queda sustentado en siete viewports (320/360/390/430/768/1024/1440). Las capturas son evidencia visual estática; no se infiere la causa CSS ni se ejecuta modificación.


### QA-VIS-052 — incorporación del HTML de referencia visual de la fuente original (2026-12-07)
- **Fuente localizada:** `documentos/fuentes/manual/manual.html` en la rama de trabajo (no está en `documentos/manual/`; el directorio real es `documentos/fuentes/manual/`). Archivo de 920,066 bytes, 115 páginas HTML `page1-div`–`page115-div`, con texto posicionado mediante coordenadas absolutas y 115 imágenes de página `manual001.png`–`manual115.png`.
- **Verificación de estructura:** cada página HTML tiene su propia imagen PNG de fondo y capas de texto posicionadas. La extracción permite identificar con precisión la página original, texto, coordenadas, imagen y secuencia. Varias páginas (p. ej. 5–8) tienen PNG casi en blanco y texto como capa HTML; otras (p. ej. 9–10) sí contienen fotografías/figuras en el PNG. Por tanto, el cotejo debe considerar conjuntamente la imagen de página y el texto HTML, no interpretar una imagen de fondo en blanco como página vacía.
- **Prueba visual directa:** se descargaron/visualizaron en memoria los PNG manual001, manual005–manual010. manual001 contiene portada con fotografías de vehículos y logotipo; manual009 contiene cuatro rastreadores GPS con rótulos; manual010 contiene fotografías de modelos GPS. Las páginas 5–8 muestran texto en capa HTML aunque el PNG sea prácticamente blanco.
- **Mapeo inicial de páginas:** PDF/HTML p.5 «INTRODUCCIÓN» (cuatro párrafos); p.6 «I - PRESABERES», 1.1 y 1.2 fundamentos (Triangulación y Sincronización de Tiempo); p.7 «2. Conocimientos para la instalación de GPS»; p.8 «3. Términos y conceptos claves»; p.9 inicia «II - MODELOS DE GPS Y SUS FUNCIONES». Este mapeo corrige cualquier ambigüedad de numeración entre página impresa y archivo PNG.
- **Uso autorizado en auditoría:** esta fuente se incorpora como referencia visual/estructural de contenido, orden, ubicación, tamaño y secuencia de imágenes de la versión convertida del PDF. Se comparará con el manual web actual; no se copiará su HTML/CSS, no se sustituirá el diseño web y no se migrará el manual actual a ese formato.
- **Herramienta alternativa ante bloqueo:** cuando el render PDF/Word no esté disponible o falle, consultar `manual.html` con GitHub fetch_file y extraer los PNG correspondientes con `encoding=base64`, visualizándolos directamente. Para páginas donde el PNG no contiene texto, inspeccionar el HTML de la página `pageN-div` y sus elementos `p` posicionados. Se evita depender de una sola herramienta de renderizado.
- **Alcance de QA-VIS-052:** es un registro de fuente y método, no un defecto del manual web. La auditoría M1 continúa y los hallazgos anteriores permanecen abiertos. No se modificó ningún archivo productivo ni fuente original.


### QA-VIS-053 — diferencia de estructura/jerarquía entre HTML fuente convertido y manual web M1 (2026-12-07)
- **Fuente directa:** `documentos/fuentes/manual/manual.html`, páginas 5–8 (115 páginas; texto HTML posicionado y PNG de página asociados). Se inspeccionaron las capas de texto y coordenadas absolutas de cada página; p.6–8 no contienen figuras fotográficas incrustadas en el PNG, sino principalmente texto, por lo que no se registra ausencia de imágenes en esos apartados.
- **Página 6 fuente:** presenta «I - PRESABERES» y cuatro apartados numerados 1.1 «¿Qué es el Sistema de Rastreo GPS?», 1.2 «Fundamentos de Funcionamiento», 1.3 «Componentes del Sistema en el Vehículo» y 1.4 «Diferenciación de Usos». La web organiza los mismos ejes como 1.1.1–1.1.4. Hay correspondencia temática y orden general, pero cambia la jerarquía/numeración.
- **Página 7 fuente:** presenta «2. Conocimientos para la instalación de GPS» y «2.1. Conocimientos y Habilidades Básicas», con siete competencias numeradas (fundamentos de electricidad; familiaridad con sistema eléctrico y mecánico; herramientas de diagnóstico y corte; interpretación de diagramas; seguridad y prevención; comunicación/documentación; diagnóstico/resolución). En la web estas competencias aparecen bajo 1.3. La coincidencia de siete competencias ya observada en QA-VIS-048 se confirma, pero la jerarquía/numeración de origen es 2.1, no 1.3.
- **Página 8 fuente:** inicia «3. Términos y conceptos claves» con una lista numerada. La web presenta el glosario bajo 1.4 en tabla de dos columnas. La conversión de lista a tabla ya está registrada en QA-VIS-048/QA-VIS-003; la nueva fuente confirma además diferencia de numeración/jerarquía (3 frente a 1.4).
- **Relación con 1.2 web:** las diez subsecciones de fundamentos eléctricos 1.2.1–1.2.10 no aparecen como bloque autónomo en páginas 6–8 de esta fuente HTML. La página 7 incluye una competencia breve sobre fundamentos de electricidad y componentes del vehículo; no es equivalente visual ni de alcance al desarrollo extenso 1.2.1–1.2.10. Mantener QA-VIS-050 como ampliación conceptual web y no como omisión de imágenes.
- **Advertencia de control de fuentes:** esta estructura HTML convertida debe cotejarse con el PDF «Manual Borrador.pdf» y los Word vigentes antes de decidir cuál numeración/jerarquía debe prevalecer. El hallazgo registra una diferencia observable entre la fuente HTML y la web, no determina cuál versión es normativa ni autoriza renumerar.
- **Imágenes:** páginas 5–8 no muestran imágenes de contenido; sus PNG son casi blancos y el texto se dibuja como capa HTML. Por ello no se registra omisión visual de imágenes en presaberes, competencias o glosario de estas páginas. Página 9 (inicio de Parte II) sí muestra cuatro dispositivos GPS con sus rótulos; ese material corresponde al módulo siguiente y se cotejará cuando corresponda.
- **Resultado:** QA-VIS-053 queda abierto como discrepancia de estructura/jerarquía entre el HTML convertido y la web. No modificar código, contenido, imágenes ni documentos fuente durante auditoría.
- **Control cruzado PDF/Word (2026-12-07):** se consultaron ambas rutas existentes del PDF consolidado (`documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf`); ambas devuelven el mismo blob SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`, por lo que no representan dos versiones distintas. QA-VIS-049 ya documenta el render PDF p.6 y Word Parte I p.7 y confirma los cuatro temas y su secuencia, pero no consigna explícitamente la numeración de cada apartado. Por ello, la jerarquía 1.1–1.4 del HTML convertido frente a 1.1.1–1.1.4 web sigue siendo una diferencia observada sin prevalencia determinada; no se eleva a discrepancia confirmada entre versiones PDF/Word ni se renumera.


### QA-VIS-054 — cotejo complementario de M1 1.2.8–1.2.10 y límites de la fuente HTML (2026-12-07)
- **Alcance y método:** inspección estática dirigida de `modulos/modulo1.html`, `assets/css/style.css` y de las capas HTML de `documentos/fuentes/manual/manual.html`, páginas 5–9. Se reutiliza la evidencia visual de navegador ya registrada en QA-VIS-033/050; no se generó una captura nueva ni se declara una nueva aprobación visual renderizada.
- **Correspondencia fuente:** la página 5 contiene la introducción; la 6, presaberes 1.1–1.4; la 7, siete competencias bajo 2.1; y la 8, el glosario del capítulo 3. La página 9 inicia la Parte II y muestra cuatro dispositivos GPS. Las subsecciones web 1.2.8 (masa/retorno), 1.2.9 (BAT+/ACC/IGN y señales) y 1.2.10 (ubicación orientativa) no tienen un bloque equivalente ni figuras dedicadas en las páginas 5–8. Se clasifican como ampliaciones editoriales web; no se declara omisión de imágenes ni se trasladan las figuras de la Parte II.
- **Composición web observada en el código:** 1.2.8 y 1.2.9 se presentan como texto y lista; 1.2.10 como tabla de tres columnas, seguida de un aviso contextual. La tabla está dentro de `.table-scroll` y el texto anuncia desplazamiento horizontal. QA-VIS-033 ya documenta con evidencia de captura que en 320/390 px no existe scroll interno funcional y la tabla se comprime; este registro no duplica el defecto ni lo da por corregido.
- **Iconografía de aviso:** M1 mantiene dos iconos `warning_icon.png` de 34×34 px: uno junto a «Use siempre Add-a-Fuse» (QA-VIS-024, clasificación técnica aún abierta) y otro junto a «Importante: la ubicación no es universal» (QA-VIS-044, clasificación roja requerida por la consecuencia técnica). No se cambia ningún recurso durante la auditoría.
- **Límite y resultado:** el cotejo de estructura y contenido fuente queda ampliado para 1.2.8–1.2.10. La inspección de marcado/CSS no sustituye la revisión renderizada ni la prueba manual del scroll. M1 permanece abierto; M2 continúa bloqueado por la secuencia vigente. Sin modificaciones a HTML, CSS, JavaScript, assets ni fuentes.


### QA-VIS-055 — cierre de auditoría visual del Módulo 1 (2026-12-07)
- **Estado:** AUDITORÍA VISUAL M1 CERRADA. El cierre corresponde exclusivamente al cotejo visual y documental del módulo; no cierra ni resuelve las incidencias individuales.
- **Cobertura comparada:** introducción (PDF p.5 / Word Parte I p.6 / web; QA-VIS-039 y 051); presaberes (PDF p.6 / Word p.7 / web; QA-VIS-049); competencias (PDF p.7 / Word p.8 / web; QA-VIS-048); glosario (PDF p.8 / Word p.9 / web; QA-VIS-048); fundamentos 1.2.1–1.2.10 (renders PDF y páginas Word de las partes III, VI y VII; QA-VIS-040/042/043/050/054); y estructura/orden de referencia HTML convertida, páginas 5–9 (QA-VIS-052/053/054).
- **Medios:** páginas fuente 5–8 no contienen figuras didácticas de contenido en los pasajes cotejados. Los dos `warning_icon.png` de M1 son iconos funcionales, no imágenes didácticas omitidas. Las cuatro imágenes de GPS de la página fuente 9 pertenecen al inicio de M2 y no a M1.
- **Responsive y presentación:** quedan registrados los hallazgos QA-VIS-029 (alineación del propósito), QA-VIS-033 (tabla 1.2.10 comprimida), QA-VIS-034 (títulos/metatexto) y QA-VIS-051 (fragmentación de palabras). No impiden el cierre de la auditoría.
- **Diferencias de contenido/técnicas:** QA-VIS-001/002/003/004/024/025/032/041/044 y otras observaciones mantienen su estado individual. Su corrección, validación técnica o Beta se gestiona en fases independientes; no es condición para cerrar el cotejo visual de M1.
- **Criterio aplicado por instrucción expresa del responsable:** la auditoría registra hallazgos; no los corrige. Un módulo se cierra cuando las secciones y medios dentro de su alcance fueron comparados y los hallazgos quedaron documentados, aunque existan incidencias pendientes.
- **Resultado:** cobertura visual M1 completada con las evidencias registradas. Se autoriza continuar inmediatamente con la auditoría visual de M2. Sin cambios en HTML, CSS, JavaScript, imágenes ni fuentes.


### QA-VIS-056 — cotejo visual inicial de M2: páginas fuente 9–13 (2026-12-07)
- **Alcance:** comparación de `documentos/fuentes/manual/manual.html` páginas 9–13 con `modulos/modulo2.html` y recursos gráficos. Se inspeccionaron visualmente los PNG fuente `manual009.png`–`manual013.png`, además de los recursos web `m1_modelos_de_gps_y_sus_funciones_1` a `_6`, `_8` y `_11`. Las páginas fuente 11–13 quedaron disponibles en el HEAD `bbe1fedf71931579b3339e8eaee5991a3f925834`; se revisaron sus imágenes y capas de texto.
- **Página 9 — unidades descontinuadas:** la fuente presenta cuatro dispositivos en una composición: GV55–100, GV300/GV300N/GV300L, GMT100 y CalAmp. La web los divide en dos recursos. El primer recurso agrupa GV55W, GV300 y CalAmp; el segundo muestra GMT100. Se observa una variación del orden relativo: CalAmp aparece antes que GMT100 en la secuencia web, mientras la fuente los presenta al revés. Se registra como diferencia de agrupación/orden, sin corregir.
- **Página 10 — unidades vigentes:** la fuente muestra GV300W, GV310LAU, GV58LAU y GV75W; los recursos web `_3` y `_4` muestran los mismos cuatro equipos y mantienen su orden general. La fuente incluye además dos vistas inferiores de etiquetas GV300; en web se observan las unidades completas con etiquetas, pero no se identificó una reproducción separada con el mismo acercamiento. Se registra como diferencia de nivel de detalle/crop para verificar contra Word.
- **Página 11 — pines GV300:** la fuente muestra fotografías del conector numeradas como imágenes 1 y 2, y la infografía de pines como imagen 3. Los recursos web `_5` y `_6` contienen respectivamente los conectores 1–8/9–16 y el esquema de pines, con rótulos equivalentes. La página fuente también presenta la tabla de funciones/pines; su correspondencia textual queda asociada a las diferencias ya registradas en QA-VIS-008 y al cotejo detallado pendiente de esta tabla.
- **Página 12 — GV58LAU:** la fuente muestra la tabla de pines por color, la imagen B1 del equipo y su arnés, y un aviso triangular amarillo. El recurso web `_8` presenta la unidad y la tabla B1 de colores, con correspondencia visual de los elementos principales. La web añade dos fotografías de arnés/portafusible; no aparecen como elementos independientes en la página HTML convertida revisada, por lo que su procedencia debe contrastarse con los DOCX de otras partes antes de clasificarlas como adicionales o reubicadas. QA-VIS-005/009 registran diferencias de contenido/versiones.
- **Página 13 — GV75W:** la fuente muestra tabla de colores/funciones, identificación de conductores y unidad GV75W, además de aviso triangular amarillo. El recurso web `_11` muestra la identificación de conductores y el equipo, con correspondencia visual de los elementos principales. QA-VIS-006/007 registran diferencias textuales/técnicas; no se corrigen durante la auditoría.
- **Iconografía:** los avisos triangulares de páginas 12–13 son amarillos en la fuente y los avisos equivalentes web usan `warning_icon1.png`; no se detecta discrepancia de color en este bloque.
- **Límite visual:** no se dispone de captura Chromium renderizada de M2. Por ello, esta comparación no certifica todavía la posición final de cada figura respecto del texto, escala CSS, márgenes, relación de aspecto tras render, ni comportamiento responsive. El cotejo de recursos y secuencia DOM no sustituye la captura de página.
- **Resultado:** comparación de medios y composición fuente inicial registrada; M2 permanece en curso. Próximo: completar el cotejo de las tablas de pines y las secciones 2.3 de periféricos/sensores, y obtener evidencia renderizada móvil/escritorio. Sin cambios productivos.


### QA-VIS-057 — omisión de figuras de periféricos y orden de imágenes del botón de pánico en M2 (2026-12-07)
- **Alcance:** cotejo visual de las imágenes fuente `manual055.png`, `manual056.png` y `manual084.png`–`manual090.png` (HTML convertido; páginas impresas 55–56 y 9–15) contra los recursos y referencias de imagen de `modulos/modulo2.html`.
- **Botón de pánico 2.3.1:** las páginas fuente 55–56 contienen cuatro vistas relevantes: pulsador redondo con cable, pulsador rectangular rojo, empalme/cableado y pulsador instalado discretamente en panel. M2 dispone de cuatro imágenes correspondientes (`m2_boton_de_panico_1.png`–`_4.png`), por lo que no se observa ausencia de los cuatro sujetos. Sin embargo, el orden visual fuente es pulsador redondo, pulsador rectangular, empalme y ubicación instalada; el orden DOM web es `_1` rectangular, `_3` empalme, `_2` redondo, `_4` instalado. Se registra diferencia de secuencia de los tres primeros recursos. Las dos fotografías superiores de terminales en p.55 pertenecen a la sección anterior de terminales y no se contabilizan como imágenes del botón.
- **Antena externa 2.3.2:** la página fuente 84 muestra el conector de antena en el GPS y el cable/conjunto de antena. No existe una referencia de imagen de antena en el HTML de M2.
- **Micrófono 2.3.3:** fuente p.84 presenta el micrófono y cable; p.85 muestra el detalle de conductores rojo/dorado, asignación a pines y conector; p.86 contiene dos fotografías de ubicaciones recomendadas en el vehículo. M2 no referencia imágenes para el bloque de micrófono ni para «Ubicación y fijación».
- **Parlante 2.3.4:** fuente p.87 presenta el accesorio y un aviso; p.88 muestra el cableado, asignación de conductores/pines y advertencia; p.89 incluye un diagrama de ubicación en cabina. M2 no referencia imágenes para el bloque de parlante.
- **Buzzer 2.3.5:** fuente p.89 presenta el buzzer; p.90 muestra su cableado/conexiones. M2 no referencia imágenes para el bloque de buzzer.
- **Sensores 2.3.6:** fuente p.90 incluye imágenes de sensor de temperatura y sensor de nivel de combustible. M2 no referencia imágenes para los dos bloques de sensores.
- **Resultado visual:** se confirman omisiones de recursos gráficos en las secciones 2.3.2–2.3.6, y diferencia de orden en 2.3.1. La fuente contiene imágenes explicativas, fotografías de instalación y diagramas de conexión; no son iconos decorativos. Registrar cada recurso en su sección correspondiente para la fase posterior de incorporación, sin implementarlo durante la auditoría.
- **Límite:** no hay captura Chromium renderizada de M2; este hallazgo se basa en inspección visual directa de los PNG fuente y de los recursos web, más la secuencia de referencias del HTML. No se afirma cómo se ven actualmente los espacios o la disposición responsive en la página desplegada.
- **Estado:** M2 continúa abierto; QA-VIS-057 queda registrado. Sin modificaciones a HTML, CSS, JavaScript, imágenes ni documentos fuente.


### QA-VIS-058 — ampliación del cotejo visual de recursos GV300/GV58 y su ubicación (2026-12-07)
- **Etiquetas GV300:** revisión visual directa de `m2_etiqueta_gv300w_redacted.webp` y `m2_etiqueta_gv300lau.webp` confirma que las dos vistas de etiquetas observadas en la parte inferior de la fuente `manual010.png` sí están reproducidas en recursos web independientes y referenciadas en M2. La sospecha provisional de omisión anotada en QA-VIS-056 queda descartada; queda pendiente únicamente cotejar su ubicación/escala en render M2.
- **Arnés GV300:** `m2_arnes_gv300_conexiones_fuente.png` coincide visualmente con el esquema del arnés mostrado en `manual040.png` (HTML fuente p.40, sección «Ensamble del Arnés Eléctrico»). En M2 se inserta dentro del bloque de modelos/pines GV300. Se registra diferencia de ubicación contextual respecto de la posición original en la sección de ensamble; no se califica por sí sola como omisión ni se mueve durante auditoría.
- **Arnés GV58LAU:** `m2_arnes_gv58lau_conector_fuente.jpeg` corresponde visualmente a la fotografía de arnés/conector de GV58 incluida en la fuente de ensamble de arnés (p.40). También se coloca en el bloque de modelo GV58LAU de M2, distinto del contexto original.
- **Portafusible GV58:** `m2_arnes_gv58lau_fusible_fuente.png` muestra un arnés con portafusible en línea marcado 5A. No se identificó una imagen idéntica en las páginas fuente revisadas (p.12, p.40 y p.45). En M2 aparece junto a la descripción/precaución del GV58LAU, mientras la fuente de modelo indica que la unidad no cuenta con fusible aéreo. La imagen podría representar un accesorio/arnés externo, pero el contexto visual no lo aclara y puede generar una lectura contradictoria. Se registra como diferencia de contexto/procedencia pendiente, sin emitir conclusión técnica.
- **Corrección de trazabilidad:** la nota provisional de QA-VIS-056 sobre posible ausencia de las dos vistas inferiores de etiquetas GV300 queda sustituida por esta comprobación; ambas vistas existen como archivos separados y están referenciadas en el HTML M2.
- **Límite:** no hay captura Chromium renderizada M2; no se certifican márgenes, proporción renderizada, ubicación exacta en pantalla ni responsive. Sin cambios a código, imágenes o fuentes.


### QA-VIS-059 — diferencias de jerarquía y representación de tablas en M2 2.1–2.2 (2026-12-07)
- **Fuente:** HTML convertido, páginas 9–13 (PNG `manual009.png`–`manual013.png` y capas de texto). **Web:** `modulos/modulo2.html` y recursos gráficos asociados.
- **Página 9 / introducción y capacidades:** la fuente presenta un párrafo introductorio sobre selección/conocimiento del hardware, seguido por «1. Clasificación y Capacidades» con cuatro viñetas y «1.1 Unidades Descontinuadas y Reemplazo Técnico»/«1.2 Protocolo ante Unidades Obsoletas». La web separa una introducción conceptual de dos párrafos en el acordeón 2.1 y distribuye la clasificación/modelos dentro del acordeón 2.2; las cuatro áreas de capacidad reaparecen como cuatro grupos de lista ampliados. Se registra cambio de jerarquía y expansión editorial, no pérdida automática de los cuatro temas.
- **Página 10 / unidades vigentes:** la fuente organiza «2. Unidades actualmente en uso», «2.1 Funcionalidades» y «Serie GV300W y GV300Lau». La web usa los subtítulos «Unidades en uso», «Funcionalidades» y «Serie GV300» dentro de 2.2, y separa las vistas de modelos/etiquetas en recursos independientes. La correspondencia temática y de equipos se registró en QA-VIS-056/058.
- **Páginas 11–13 / tablas de pines:** la fuente utiliza tablas para el mapa de 16 pines GV300, los pines de uso común, el código de colores GV58LAU y los cuatro conductores GV75W. El HTML web no contiene tablas HTML en M2; presenta diagramas/recursos de referencia y listas de elementos. Se verificó que la lista web incluye los pines 1–16 GV300 y que las listas de pines comunes/modelos están separadas por sección. Se registra cambio de representación (tabla → lista/diagrama) y jerarquía visual, sin afirmar omisión de los 16 pines.
- **Límite:** la comparación de estructura se basa en los PNG fuente inspeccionados, capas HTML y marcado/recursos web. No hay captura Chromium renderizada de M2; no se concluye sobre densidad final, espaciado, legibilidad en pantalla ni responsive.
- **Estado:** M2 continúa abierto. Hallazgo registrado para considerar en la auditoría y fase posterior, sin corregir ni alterar contenido.


### QA-VIS-060 — cotejo de contenido y elementos gráficos de periféricos M2 (2026-12-07)
- **Fuente:** HTML convertido `documentos/fuentes/manual/manual.html`, páginas impresas 9–15 (archivos de página `manual084.png`–`manual090.png`, identificadores HTML page84–page90); se contrastó el texto y las figuras visuales de cada página con `modulos/modulo2.html`.
- **2.3.2 Antena externa, fuente p.9/page84:** la fuente especifica conector tipo F roscado, ajuste sin forzar, antena fuera de vista, no ocultar antena y GPS juntos, no cortar/modificar/extender el cable y fijación firme. M2 conserva discreción, separación de ubicación y no modificación del cable, pero no especifica el conector tipo F ni su procedimiento de enroscado. Diferencia textual puntual.
- **2.3.3 Micrófono, fuente pp.9–11/page84–86:** la fuente identifica compatibilidad GV300W/GV310LAU; cable rojo del micrófono a pin 1 (MICP) y cable dorado a pin 2 (AGND), correspondiente al gris con línea negra; recomienda soldadura con estaño y permite cola de rata cuando no sea posible soldar; exige aislamiento individual; propone dos ubicaciones concretas (esquina superior izquierda del parabrisas y panel central de luz de cabina) y ocultamiento firme. M2 conserva compatibilidad, aislamiento, criterios generales y las dos ubicaciones, pero omite la asignación explícita rojo/dorado a pines 1/2. Su instrucción de no determinar conexiones por color ni aplicar pinout genérico no reproduce la asignación específica de la fuente y puede contradecirla si se interpreta como sustitución de esa referencia. M2 también suaviza la recomendación explícita de soldadura y no deja expresamente la cola de rata como alternativa condicionada a imposibilidad de soldar.
- **Servicio/confidencialidad del micrófono, fuente p.12/page87:** la fuente indica que se instala a solicitud del cliente y que las comunicaciones sobre el servicio se tratan únicamente con el titular del contrato, sin revelar detalles a terceros. M2 conserva confidencialidad y coordinación con el titular, pero añade «representante formalmente autorizado», categoría no identificada en el pasaje fuente cotejado. Registrar como ampliación editorial a verificar contra las instrucciones internas vigentes; no inferir validez o invalidez legal.
- **2.3.4 Parlante, fuente pp.12–14/page87–89:** la fuente indica compatibilidad GV300W/GV310LAU, alimentación roja positiva y negra GND, preferencia por derivar alimentación desde el arnés GPS, señales blanca→pin 9 morado y azul→pin 10 morado/línea negra, recomendación de soldar señales previamente cuando se instala fuera de empresa, y fijación al bastidor/tubo metálico del tablero detrás de paneles plásticos. M2 conserva los colores/pines de audio, colores de alimentación y ubicación/fijación general; no reproduce claramente la preferencia de alimentar desde el arnés GPS ni la recomendación específica de llevar previamente soldadas las señales. Diferencia de detalle.
- **2.3.5 Buzzer, fuente pp.14–15/page89–90:** la fuente muestra el buzzer como figura y especifica negro a GND, rojo a salida programable, referencia habitual pin 7/cable café. M2 conserva esa referencia textual y su condicionamiento a ficha técnica; falta la figura fuente.
- **2.3.6 Sensores, fuente p.15/page90–91:** la fuente presenta sensor de temperatura y sensor de nivel de combustible en figuras; especifica que el sensor de temperatura requiere módulo adicional y que ambos deben configurarse/asociarse al GPS para transmitir datos. M2 menciona que la integración puede requerir interfaz/módulo, pero formula la necesidad como posibilidad, no como requisito de la fuente; sí conserva asociación/configuración en plataforma. Para combustible, M2 conserva la compatibilidad GV300W/GV310LAU y la variabilidad del método.
- **Contenido de CAN/BCM dentro de sensor de combustible:** M2 añade al final de 2.3.6 explicaciones «CAN BUS: par trenzado (H/L). Nunca pinchar con lámpara de prueba» y «BCM...». La búsqueda literal en el HTML fuente no localizó «CAN BUS», «CAN-BUS» ni la explicación de BCM en el pasaje de sensores. La fuente contiene referencias separadas a redes multiplexadas/CAN en page15 y a BCM en page69, en contextos diferentes; no respalda la formulación ni su ubicación como explicación del sensor de combustible. Registrar como contenido añadido/reubicado pendiente de trazabilidad, sin validar aquí su exactitud técnica.
- **Figuras y marcadores:** inspección visual directa de `manual084.png`–`manual090.png`: p.9 contiene equipo/conector de antena y fotografía de micrófono; p.10 contiene detalle de conductores rojo/dorado, tabla MICP/AGND/pines y arnés; p.11 contiene dos fotografías de ubicación del micrófono; p.12 contiene fotografía del parlante; p.13 contiene esquema de cableado de parlante; p.14 contiene diagrama de ubicación del parlante y fotografía del buzzer; p.15 contiene fotografías de sensor de temperatura y sensor de combustible. En M2 no hay referencias de imagen en los bloques 2.3.2–2.3.6. Los triángulos amarillos con exclamación visibles en las páginas 9, 10, 12, 13 y 14 tampoco tienen correspondencia referenciada en esos bloques; su función exacta (nota importante/advertencia) queda por clasificar conforme al contexto fuente, no se equiparan automáticamente a un icono de riesgo eléctrico.
- **Resultado:** QA-VIS-057 queda ampliado con evidencia visual de las siete páginas y QA-VIS-060 registra las diferencias textuales concretas, la asignación de micrófono omitida, detalles de antena/parlante, el grado de obligatoriedad del módulo de temperatura y contenido CAN/BCM sin trazabilidad directa en la sección de sensores.
- **Límite:** inspección estática del HTML fuente y web, más visualización directa de los PNG de página fuente. No se dispone de captura Chromium del M2; no se certifica escala, posición web, recorte CSS ni adaptación responsive.
- **Estado:** M2 sigue en auditoría. No se modificaron HTML, CSS, JS, recursos ni fuentes.


### QA-VIS-061 — cotejo textual de botón de pánico M2 2.3.1 (2026-12-07)
- **Fuente:** HTML convertido, páginas impresas 55–56 (manual055.png y manual056.png), sección 5.5 «Botón de Pánico»; se revisó también la continuación de p.57 para confirmar el cuarto lugar sugerido.
- **Web:** `modulos/modulo2.html`, sección 2.3.1 «Botón de pánico».
- **Coincidencias:** se conservan el pulso negativo momentáneo, ausencia general de polaridad propia del pulsador, conexión de una terminal a la entrada negativa de pánico y la otra a negativo constante, recomendación de ocultarlo pero mantenerlo accesible, y cuatro ubicaciones (debajo del volante, detrás de tapa/panel, base del asiento y consola central/apoyabrazos).
- **Diferencias:** la fuente aclara que la conexión básica normalmente no presenta complicaciones salvo que el pulsador esté dañado; M2 omite esta condición. La fuente describe que el cable negro suele conectarse a negativo constante; M2 lo conserva. M2 añade «Naranja en la mayoría de modelos» para la entrada de pánico, dato no expresado en la sección fuente 5.5; el color debe rastrearse a la tabla/diagrama del modelo y no asumirse universal por esta sección.
- **Condensación:** M2 acorta la descripción de las ubicaciones 2–4; se mantienen los cuatro lugares, pero se reducen detalles de accesibilidad/ocultamiento que sí aparecen en la fuente.
- **Imágenes:** QA-VIS-057 ya registra que los cuatro sujetos fotográficos del botón existen en web, pero los tres primeros están en orden DOM distinto al orden de la secuencia fuente (pulsador redondo, pulsador rectangular, empalme, ubicación instalada). Este hallazgo no modifica ese registro.
- **Estado:** discrepancias de texto y orden ya documentadas; no se modificó M2.


### QA-VIS-062 — diferencias técnicas de modelos y pines M2 2.2 (2026-12-07)
- **Fuente:** HTML convertido, páginas impresas 10–13 (page10–page13; secciones 2.1–2.5, tablas de pines y precauciones GV58/GV75W). **Web:** `modulos/modulo2.html`, secciones «Serie GV300», «Identificación de etiquetas», «Modelo GV58LAU» y «Modelo GV75W».
- **GV300 pin 10:** la fuente p.11 identifica pin 10 como morado con línea blanca; la tabla/lista web de pines comunes lo describe como morado con línea negra. Diferencia de color confirmada. No corregir ni inferir cuál variante debe prevalecer durante auditoría.
- **GV300 pin 6:** la fuente p.12 especifica conexión directa al chasis o al borne negativo de batería; M2 solo indica tierra del vehículo. La web omite los dos puntos de conexión concretos de la fuente.
- **GV300 tabla/guía:** la fuente p.11 incorpora una «Guía de Conexión Rápida», las imágenes 1–3 y advierte que no todas las funciones se usan; las entradas/salidas pueden requerir configuración de plataforma/comandos. M2 conserva la explicación general de pines programables y aislamiento, pero no mantiene la guía con ese título ni reproduce toda la relación de tabla como tabla (diferencia de jerarquía/representación ya vinculada con QA-VIS-059).
- **GV58LAU:** la fuente p.12 diferencia versiones iniciales sin conector desmontable de versiones modernas con arnés directo; M2 describe el arnés integrado, pero no conserva la evolución física. La fuente incluye la precaución «no cuenta con fusible aéreo» y, para versiones sin conector, conectar primero la terminal negativa antes de cualquier otra. M2 no reproduce explícitamente ambas condiciones; añade que no existe regla universal de conectar primero un conductor por color, redacción que no conserva la instrucción condicional específica de la fuente. El recurso web con portafusible ya está registrado como ambigüedad en QA-VIS-058.
- **GV75W:** la fuente p.13 indica cubrir correctamente todos los empalmes contra corrosión por humedad y señala realizar empalmes directos a los cables del arnés para garantizar continuidad eléctrica sin eliminar el conector de fábrica. M2 indica no realizar empalmes directos como solución general y suspender/consultar si el conector tiene holgura, daño o falso contacto. Las instrucciones difieren y pueden ser contradictorias; queda pendiente validación del responsable técnico/fuente OEM. No reinterpretar ni resolver en esta auditoría.
- **GV75W ampliaciones:** la fuente p.13 menciona motocicletas, cuatrimotos y vehículos con partes expuestas a intemperie; M2 añade «maquinaria pesada» e IP67. IP67 y maquinaria pesada ya aparecen como contenido no respaldado en el pasaje cotejado en QA-VIS-007; se mantiene la trazabilidad y no se duplica como hallazgo nuevo.
- **Estado:** QA-VIS-062 registra diferencias puntuales confirmadas. Sin cambios de código ni recursos.


### QA-VIS-063 — escala y uso del triángulo amarillo en avisos de M2 (2026-12-07)
- **Fuente visual:** páginas impresas 12–13 (manual012.png y manual013.png). En ambas páginas el triángulo amarillo con exclamación se presenta como marcador visual de una precaución junto a un bloque horizontal de aviso; en p.12 acompaña la precaución del GV58LAU y en p.13 la precaución del GV75W.
- **Web:** `modulos/modulo2.html`, avisos de GV300, GV58LAU y GV75W; `assets/css/style.css`, regla global `.warning-icon` (width/height 34px, flex-basis 34px, object-fit contain).
- **Evidencia:** el recurso web usa el mismo archivo `warning_icon1.png`, pero el CSS limita el marcador a 34×34 CSS px. En las imágenes fuente, el triángulo ocupa visualmente aproximadamente 75–80 px de ancho sobre una página de 918 px; el marcador web queda fijado a 34 px con independencia del ancho de contenido. Se registra diferencia de escala declarada y de tratamiento del aviso (la web integra el triángulo en un recuadro gris con borde lateral, la fuente lo coloca junto a un marco horizontal sin el mismo tratamiento).
- **Clasificación semántica:** el triángulo fuente es amarillo con exclamación. No debe confundirse con iconos de riesgo eléctrico rojos ni asignársele una categoría técnica distinta sin verificar el texto que acompaña cada aviso. La fuente p.12 y p.13 lo vincula a precauciones concretas de GV58/GV75W.
- **Alcance:** inspección directa de PNG fuente y lectura de regla CSS/HTML. No se dispone de captura Chromium, por lo que no se afirma la dimensión física final en pantalla ni su comportamiento responsive.
- **Estado:** diferencia estática de tamaño CSS y composición registrada; sin cambios de estilo o recursos.


### QA-VIS-064 — bloque «Configuración de instalación estándar» sin correspondencia localizada en fuente convertida (2026-12-07)
- **Web:** `modulos/modulo2.html`, bloque inmediatamente posterior a 2.3.1 «Botón de pánico» y anterior a 2.3.2 «Antena GPS externa».
- **Contenido web:** medir ubicación antes de cortar cables; separar conductores no utilizados y cortarlos en ángulo diagonal para evitar contactos accidentales; conservar longitud de reserva para futuras expansiones o mantenimiento.
- **Fuente consultada:** búsqueda en todo el HTML convertido `documentos/fuentes/manual/manual.html` de expresiones y variantes «tomar medidas precisas», «antes de cortar», «cortados en ángulo», «ángulo diagonal», «cables no utilizados», «longitud de reserva», «reserva de cable», «futuras expansiones» y «contactos accidentales». No se localizaron coincidencias.
- **Resultado:** el bloque no tiene una correspondencia textual identificada en el HTML fuente consultado y aparece como apartado independiente entre botón de pánico y antena. Se registra como contenido añadido sin trazabilidad localizada, no como error técnico confirmado. Pendiente cotejo del DOCX fuente correspondiente para descartar una redacción alternativa no reproducida en el HTML convertido.
- **Estado:** pendiente de evidencia Word; no eliminar ni reescribir durante auditoría.


### QA-VIS-065 — cotejo de micrófono y parlante M2 2.3.3–2.3.4 (2026-12-07)
- **Fuente:** HTML convertido, páginas impresas 9–14 (manual084.png–manual089.png), apartados «Servicio de Micrófono» y «Parlante». **Web:** `modulos/modulo2.html`, secciones 2.3.3 y 2.3.4.
- **Micrófono — conexiones omitidas:** la fuente p.10 especifica cable rojo del micrófono al pin 1 (MICP) y cable dorado al pin 2 (AGND), correspondiente al cable gris con línea negra del arnés. La web indica identificar terminales mediante diagrama oficial y no inferir por color, pero no conserva la asignación fuente como referencia específica para GV300W/GV310LAU.
- **Micrófono — preparación:** fuente p.10–11 recomienda soldadura con estaño y, si no es posible, empalme tipo «cola de rata», con aislamiento individual completo. La web menciona ambos métodos, pero condiciona su uso a procedimiento/estándar aprobado y no mantiene la recomendación fuente como instrucción directa. Se registra diferencia de formulación, no se determina aquí qué estándar debe prevalecer.
- **Micrófono — ubicación:** la fuente p.11 recomienda esquina superior izquierda del parabrisas o panel central de la luz de cabina; exige que no quede visible, que permanezca oculto y firmemente sujeto. La web conserva las dos ubicaciones, pero formula el criterio como ubicación protegida y captación adecuada, sin reproducir con la misma claridad el requisito «NO debe quedar visible a simple vista».
- **Micrófono — condiciones del servicio:** fuente p.12 indica que es funcionalidad adicional instalada únicamente a solicitud del cliente, exige discreción y confidencialidad, y limita la comunicación al titular del contrato, sin revelar instalación/ubicación a terceros. La web añade «representante formalmente autorizado», «personal autorizado» y referencia a «normativa aplicable», y formula la autorización de forma más amplia que la fuente. La norma editorial vigente exige coordinar exclusivamente con el titular del contrato o persona contratante indicada y no añadir requisitos/interpretaciones legales no presentes. Registrar como diferencia de alcance y terminología; no reinterpretar ni corregir durante auditoría.
- **Parlante — conexiones:** fuente pp.12–13 identifica rojo a positivo, negro a GND, blanco a pin 9 (morado) y azul a pin 10 (morado con línea negra). La web conserva estas cuatro referencias y las limita correctamente como asignación específica que debe confirmarse para el modelo/revisión.
- **Parlante — ubicación:** fuente pp.13–14 recomienda detrás de paneles plásticos, sujeto al bastidor/tubo metálico fijo del tablero, con propagación de sonido, sin interferir con piezas móviles ni acceso a diagnóstico/mantenimiento. La web conserva los criterios principales y añade precauciones de interferencia con airbags, dirección y pedales; estas ampliaciones se registran como añadidas, no como omisión.
- **Imágenes:** la fuente de estos apartados contiene figuras/recursos gráficos asociados a antena, micrófono, parlante y sus conexiones. La ausencia de referencias a esas figuras en el HTML de M2 ya está registrada en QA-VIS-057/060; no duplicar hallazgos de inventario aquí.
- **Estado:** discrepancias y preservación de contenido documentadas. Sin cambios productivos. La comparación se realizó con el HTML convertido y sus PNG de página; no se declara cotejo del DOCX original.


### QA-VIS-066 — figuras fuente de parlante, buzzer y sensores M2 (2026-12-07)
- **Fuente visual:** páginas impresas 14–15 (manual089.png y manual090.png), inspeccionadas directamente.
- **Página 14:** ilustración didáctica de ubicación del parlante detrás del tablero y fotografía del buzzer/zumbador.
- **Página 15:** fotografía del conjunto de sensor de temperatura (módulo/cableado y sonda) y fotografía del sensor de nivel de combustible tipo sonda.
- **Web:** `modulos/modulo2.html`, secciones 2.3.4–2.3.6. La inspección de los bloques HTML no encontró etiquetas de imagen ni referencias a recursos que reproduzcan estas cuatro figuras.
- **Resultado:** el texto está presente, pero faltan las figuras fuente de ubicación del parlante, buzzer, conjunto de temperatura y sensor de nivel. QA-VIS-057/060 ya registraban ausencia gráfica general; este registro precisa la identificación y función de cada figura, sin duplicar su inventario.
- **Criterio:** distinguir la ilustración didáctica de ubicación de las fotografías de componentes; no tratarlas como iconos ni sustituirlas por iconografía genérica.
- **Estado:** ausencia visual confirmada por comparación directa de PNG fuente y HTML web estático. No se modificaron imágenes.


### QA-VIS-067 — cotejo de buzzer y sensores M2 2.3.5–2.3.6 (2026-12-07)
- **Fuente:** HTML convertido, página impresa 15 (manual090.png), apartados «Buzzer o zumbador», «Sensor de temperatura» y «Sensores de nivel de combustible». **Web:** `modulos/modulo2.html`, secciones 2.3.5 y 2.3.6.
- **Buzzer:** la fuente especifica cable negro a negativo/GND y cable rojo a salida programable, habitualmente pin 7, cable café. M2 conserva ambos conductores, la salida programable y la referencia pin 7/café, pero la presenta como referencia condicionada a confirmación de diagrama, polaridad, configuración y capacidad eléctrica de la unidad/revisión. No se detecta omisión del pinout fuente; se registra la ampliación cautelar.
- **Sensor de temperatura:** la fuente indica medición/registro de temperatura y que la integración requiere módulo adicional además del sensor; el módulo y sensor deben configurarse y asociarse al GPS. M2 conserva la función, contempla interfaz/módulo adicional y exige compatibilidad/configuración/asociación en plataforma. La fuente deja la conexión según programación del GPS y no aporta pinout en este pasaje; M2 tampoco inventa una asignación de pines.
- **Sensor de nivel de combustible:** la fuente indica capacidad de integración en GV300W y GV310LAU, uso poco frecuente y variación según sensor, instalación y calibración. M2 conserva modelos, baja frecuencia y ausencia de procedimiento universal, y amplía la consulta a documentación del sensor/vehículo. No se detecta omisión sustantiva en el texto cotejado.
- **Figuras:** las fotografías del buzzer, conjunto sensor de temperatura y sensor de nivel están identificadas como ausentes de los bloques web en QA-VIS-066; no duplicar el registro gráfico.
- **Estado:** cotejo textual completado para estos apartados. La comparación se basa en HTML convertido y PNG de la fuente; no se declara cotejo DOCX original ni validación funcional del hardware. Sin cambios productivos.


### QA-VIS-068 — secuencia de figuras de modelos GPS M2 2.1 (2026-12-07)
- **Fuente visual:** páginas impresas 9–10 (manual009.png y manual010.png). **Web:** `modulos/modulo2.html`, bloque de identificación/introducción de modelos y recursos `m1_modelos_de_gps_y_sus_funciones_1.png` a `_4.png`.
- **Página 9 fuente:** secuencia de izquierda a derecha: GV55/GV100, GV300/GV300N/GV300L, GMT100 y CalAmp.
- **Web:** la primera figura compuesta muestra GV55/GV100, GV300 y CalAmp; la segunda figura muestra GMT100. Por tanto, CalAmp aparece antes de GMT100 en el orden visual web, invirtiendo el orden de los dos últimos grupos respecto de la fuente.
- **Página 10 fuente:** muestra GV300W, GV310LAU, GV58LAU y GV75W. La web conserva los cuatro modelos en dos recursos: `_3.png` (GV300W, GV310LAU, GV58LAU) y `_4.png` (GV75W). La correspondencia de modelos y la agrupación general se conservan.
- **Resultado:** se confirma inversión de orden CalAmp/GMT100 en p.9; no se detecta omisión de los cuatro modelos presentados en p.10. No se valora aquí el tamaño renderizado/responsive porque no se obtuvo captura Chromium.
- **Estado:** diferencia de secuencia registrada; no se reordenaron imágenes ni se modificó HTML.


### QA-VIS-069 — verificación DOCX de «Configuración de instalación estándar» M2 (2026-12-07)
- Fuente: artefacto fuentes-texto-trazabilidad del run 47842603679, extracción textual de las siete partes DOCX; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19.
- No se localizaron las instrucciones específicas del bloque web sobre medir antes de cortar, cortar en diagonal los conductores no utilizados ni conservar longitud de reserva en las siete extracciones.
- Coincidencia parcial delimitada: Parte IV, párrafo 155, recomienda elegir cuidadosamente la ubicación del botón de pánico antes de cortar o ajustar el cable. El contexto es exclusivamente el cable del pulsador y no respalda las instrucciones generales del bloque M2.
- Clasificación: contenido añadido sin trazabilidad localizada en PDF/HTML convertido ni en las siete extracciones DOCX. No es una demostración de error técnico. Mantener el contenido intacto durante auditoría.
- Límite: verificación textual; no se inspeccionó el render visual de la página DOCX del párrafo 155. No se declara comparación visual renderizada M2.
- Estado: QA-VIS-064 complementado. M2 continúa en auditoría por falta de inspección renderizada móvil/escritorio; los hallazgos no corregidos no bloquean por sí mismos el cierre.


### QA-VIS-070 — inspección visual renderizada completa de M2 (2026-12-07)
- **Módulo/secciones:** M2, 2.1–2.4. **Web:** modulos/modulo2.html. **Fuente visual PDF:** documentos/fuentes/manual/manual.html, conversión HTML del PDF consolidado. **Fuente Word:** Manual Borrador_parte I.docx, párrafos 199–395.
- **Renders HTML/PDF:** 15 páginas, 918×1188 px, fondos cargados: índices 9–13, 55–57 y 84–90. Los índices 9–13 corresponden a modelos/pines; 55–57 a botón de pánico; 84–90 a antena, micrófono, parlante, buzzer y sensores. En este último grupo la numeración impresa vuelve a 9–15.
- **Renders Word:** Parte I, páginas 10–15, 1102×1426 px, correspondientes a párrafos 199–285 de M2 2.2. También se renderizaron páginas 4 (índice) y 16–17 (contexto posterior), no usadas como contenido M2. Mapa: artefacto qa-source-render-m2-word, run 47936007594, ID 16111492718, SHA-256 7d69d53b6188fc4ce9fb08e245c7d6a4945586aec7daef0e778e5f03510f6a84.
- **Capturas web:** viewports 390×844, 768×1024 y 1366×900; cuatro acordeones expandidos. En los tres tamaños: 21 imágenes cargadas, 0 rotas, 0 sin alt, 0 overflow horizontal, 0 errores JS y 0 errores de consola. Ancho documental igual al viewport.
- **Hallazgo responsive nuevo:** el botón sticky «Contenido» se superpone al encabezado 2.3.6 al desplazarlo al inicio del viewport en móvil/tablet. Móvil 390 px: botón x=12–152/y=8–56; encabezado x=41–349/y=16–64. Tablet 768 px: botón x=12–152/y=8–56; encabezado x=49–719/y=16–40. En escritorio 1366 px el botón no se muestra y no hay solapamiento.
- **Modelos/pines:** se revalidan inversión de orden CalAmp/GMT100 (QA-VIS-068) y representación de tablas fuente p.11–13 mediante diagramas/listas web (QA-VIS-059).
- **Botón de pánico:** fuente pp.55–57 confirma las cuatro imágenes de botón/cableado/ubicaciones; la web contiene cuatro recursos, pero conserva orden DOM 1–3–2–4, diferencia ya delimitada en QA-VIS-061.
- **Periféricos:** fuente HTML índices 84–90 muestra antena, micrófono/conexiones/ubicaciones, parlante/cableado, buzzer y sensores. Los bloques web 2.3.2–2.3.6 no referencian las figuras fuente inventariadas en QA-VIS-057/060/066. Es ausencia de referencias, no fallo de carga: las 21 imágenes referenciadas sí cargan.
- **Sección 2.4 CAN/LIN:** no se localizó sección fuente equivalente de CAN/LIN/BCM. La fuente contiene menciones aisladas de CAN como precaución (entre ellas p.15 y p.17) y BCM en otro contexto (p.69); no se localizó explicación específica de LIN. Se registra como ampliación web sin correspondencia directa identificada.
- **Lectura móvil:** texto justificado con división silábica automática y espacios interpalabra variables en líneas cortas. No causa overflow; queda como observación editorial.
- **Evidencia:** workflow run 47936007594; artefacto web qa-visual-render-m2-6, ID 16112901093, SHA-256 b6ea22f2a0f6e6485bb699a22c8eb6e645f7756ed009159613704b49e46ccfed. Artefacto Word indicado arriba. Ambos jobs completados.
- **Alcance/límite:** se cotejó fuente HTML/PDF en páginas relevantes y Word Parte I en páginas 10–15 identificadas por el plan. Para botón de pánico y periféricos se utilizó el render de manual.html; no se afirma render Word independiente de esas páginas.
- **Estado:** inspección visual M2 CERRADA. Hallazgos QA-VIS-057/059/061/063/065/066/068/070 permanecen para fase posterior autorizada. No se modificaron HTML/CSS/JS, contenido ni recursos productivos.


### QA-VIS-071 — M3, inspección visual renderizada y revalidación de hallazgos (2026-12-07)
- **Fuentes renderizadas:** HTML/PDF páginas 20–35 (16 páginas, 918×1188 px); Word Parte II páginas 6–15 (10 páginas, 1102×1426 px), correspondientes a párrafos 155–259. **Web:** modulos/modulo3.html.
- **Ejecución:** workflow run 47937089125, ambos jobs completados. Artefacto web ID 16111408977, SHA-256 bcd047a033bfba4dae30569e7733071d1d2855d9ef2528695ab0b99923b9f5c5. Artefacto Word ID 16112502131, SHA-256 159541c9bc6ddbe3c2aa2724d7784dbbcfbd70e8dce6f6440e4162277642dda6.
- **Métricas web:** cuatro viewports (360×800, 390×844, 768×1024, 1366×900); un acordeón principal expandido; 38 imágenes cargadas, 0 rotas, 0 alt ausentes, 3 alt vacíos correspondientes a iconos decorativos de advertencia, 0 overflow horizontal, 0 errores JavaScript y 0 errores de consola.
- **Responsive:** el control sticky «Contenido» se superpone al encabezado 3.1.6.1 en 360, 390 y 768 px; no se muestra ni se solapa en 1366 px. Las tarjetas de pasos de procedimiento conservan dos columnas en móvil; la columna de texto queda excesivamente estrecha y, cuando el paso no tiene imagen (Smart Key), se reserva igualmente una columna de medios vacía. El resultado son líneas muy cortas, división silábica y tarjetas innecesariamente altas, especialmente a 360 px.
- **Galerías horizontales:** los grupos de imágenes de materiales, inspección y voltaje se desplazan horizontalmente y muestran indicación para deslizar; no generan overflow del documento. En móvil solo se ve parte de la imagen hasta desplazar el contenedor, comportamiento que debe conservar una indicación clara.
- **Orden del procedimiento:** la fuente PDF pp.23–32 sitúa aproximación/saludo, identificación, aseguramiento del área, inspección interior/exterior y reporte al cliente antes del bloque de baterías/voltaje de pp.33–34. La web antepone aseguramiento del área al saludo, mueve la identificación después de la inspección visual y coloca baterías/voltaje/selección de relé antes de inspección interior/exterior y reporte. Se confirma la diferencia de secuencia de QA-VIS-010; el saludo repetido en infografía y texto también aparece en la fuente, por lo que no se atribuye como duplicación exclusiva de la web.
- **Smart Key (QA-VIS-011):** Word Parte II p.13 indica una pulsación en el texto, mientras el esquema muestra una secuencia distinta; la web evita fijar un número universal y remite a las indicaciones del fabricante. Diferencia confirmada, pendiente de validación técnica, no corregir por inferencia.
- **Voltaje (QA-VIS-012):** PDF p.34 recomienda interpretar el brillo del probador de línea; la web desaconseja inferir voltaje por brillo y remite al multímetro. Las dos fotos del probador de línea de la fuente no están en M3 web; la web muestra tablero, toma de encendedor y accesorio 12/24 V. Se registra como diferencia de seguridad/técnica que requiere aprobación del responsable/fabricante.
- **Baterías (QA-VIS-013):** se cierra la afirmación de ausencia de fotografías. M3 sí referencia m1_inspeccion_de_vehiculo_8.png, una imagen compuesta que contiene las dos fotografías reales (serie y paralelo), además de los dos diagramas separados. La imagen compuesta puede requerir desplazamiento horizontal en móvil.
- **Baterías (QA-VIS-042):** el material está presente, pero cambia el orden: la fuente PDF p.33 y Word Parte III p.4 presentan primero los diagramas (serie y paralelo) y después las fotografías; la web presenta primero la imagen compuesta de fotografías y luego los diagramas, además en orden paralelo/serie. Mantener la diferencia para decisión editorial; no registrar como ausencia de imágenes.
- **Herramientas (PDF p.20):** las imágenes web m1_inspeccion_de_vehiculo_1–3 cubren cinta aislante, fajillas, cinta doble cara, terminales y pegamento. La fuente también muestra llave de ráchet, juego de llaves métricas, palanca saca-seguro y relé, sin una imagen equivalente identificada en M3. Como esos elementos pueden pertenecer al módulo de herramientas/relés, dejar pendiente la verificación cruzada con M4/M5 antes de clasificar como omisión definitiva.
- **Límite de módulo:** PDF p.35 introduce selección de relé y tipos de cable; la web M3 incluye un texto de selección de relé, mientras el detalle de tipos de cable corresponde a la transición hacia el módulo eléctrico siguiente. No ampliar el alcance de M3 sin cotejar M4.
- **Estado:** M3 continúa EN CURSO. Se completó el render y la comparación inicial, pero quedan pendientes la revisión de secuencia, la validación técnica Smart Key/voltaje y la asignación cruzada de imágenes de herramientas/relé. No se modificó código, contenido ni recursos productivos.


### QA-VIS-072 — verificación cruzada de medios M3/M4/M5 y cierre visual M3 (2026-12-07)
- **Herramientas de fuente PDF p.20:** la web M3 muestra cinta aislante, fajillas, cinta doble cara, terminales y pegamento mediante m1_inspeccion_de_vehiculo_1–3. Las imágenes de llave de ráchet, juego de llaves métricas y palanca saca-seguro están representadas en M5 mediante m1_herramientas_necesarias_3.png. No son una omisión global; se documenta que la representación está distribuida entre M3 y M5.
- **Cable coaxial/fibra óptica de fuente PDF p.35:** está representado en M5 mediante m5_cable_coaxial_fibra_optica.webp. No se considera una omisión global.
- **Relé general 12/24 V:** la fuente p.20 y p.35 muestra un relé automotriz general. No se encontró una imagen equivalente en M3/M4/M5. M4 contiene moto_rele_pulso_negativo.webp, que representa un circuito de corte por pulso negativo para motocicleta, no el relé general de 12/24 V. Mantener esta figura como posible omisión pendiente de decidir en M4.
- **Cierre M3:** todas las secciones y medios del alcance PDF pp.20–35, Word Parte II párrs.155–259 y manual web M3 cuentan con evidencia renderizada y comparación. M3 queda CERRADO en la fase observacional; QA-VIS-010/011/012 y QA-VIS-042 permanecen documentados para decisión editorial/técnica. QA-VIS-013 se cierra porque la fotografía compuesta de baterías sí está presente. No se modificó código ni contenido productivo.


### QA-VIS-073 — M4, inspección visual renderizada y cierre observacional (2026-12-07)
- **Fuentes renderizadas:** HTML/PDF índices 10–12, 35–50 y 84–90 (26 páginas, 918×1188 px); Word Parte III párrs.194–236 (páginas 11–15) y Parte IV párrs.21–138 (páginas 1–9), 14 páginas Word de 1102×1426 px. **Web:** modulos/modulo4.html.
- **Ejecución:** workflow run 47938971258, ambos jobs completados. Artefacto web ID 16112996856, SHA-256 ac0c7ac883d41cb19ad25010f69c97d49ad98f0c96d476d544f50e2ef0054cab. Artefacto Word ID 16113161667, SHA-256 9464d7a3688fd0e7ff8704b1bbe52e2558fa81c157d9dca63588db0e4ee08e33.
- **Métricas web:** cuatro viewports (360×800, 390×844, 768×1024, 1366×900); cinco acordeones expandidos; 24 imágenes cargadas, 0 rotas, 0 alt ausentes, 4 alt vacíos correspondientes a iconos decorativos de advertencia, 0 overflow horizontal, 0 errores JavaScript y 0 errores de consola.
- **Responsive:** el control sticky «Contenido» se superpone al encabezado «Distribución, tendido y protección del cableado» en 360, 390 y 768 px; no se muestra ni se solapa en 1366 px. La lectura móvil presenta justificación, división silábica y espacios interpalabra variables; no produce overflow.
- **Arnés y cableado:** el texto y las figuras web de calibres 16/22 AWG, puntos de conexión, tendido, empalmes, encintado y terminales tienen correspondencia con las páginas PDF/Word renderizadas. La referencia de calibre 16 para circuito de relé/corte y calibre 22 para extensión del arnés se mantiene; el contenido web añade advertencias de compatibilidad y protección.
- **Periféricos (QA-VIS-015):** la sección web 4.5 es textual y no referencia imágenes. La fuente PDF índices 84–90 contiene imágenes y detalles de conexión/ubicación para micrófono y parlante, además de buzzer y sensores. En web, el micrófono se limita a privacidad/compatibilidad y no incluye pinout rojo MICP/pin 1 y dorado AGND/pin 2 ni ubicaciones bajo parasol/panel de luces; el parlante no incluye el detalle de pines 9/10 ni ubicación detrás del tablero. Buzzer, sensor de temperatura y nivel de combustible tampoco tienen sus figuras fuente. Se confirma la brecha de contenido y medios.
- **Soldadura (QA-VIS-014):** PDF p.85 recomienda soldadura con estaño para los cables del micrófono y contempla empalme tipo cola de rata si no es posible; la web presenta una advertencia general para evitar soldadura en automotriz. Contradicción confirmada; requiere decisión técnica, no corregir por inferencia.
- **Western Union (QA-VIS-016):** la web denomina «Norma Técnica» al empalme Western Union sin identificar norma, organismo ni referencia verificable. Word Parte IV y PDF muestran el método como técnica de empalme, no una referencia normativa formal. Se mantiene como afirmación normativa no sustentada.
- **Relé general 12/24 V:** M4 incorpora moto_rele_pulso_negativo.webp para el circuito específico de motocicleta; no equivale al relé automotriz general de fuente p.20/p.35, que sigue sin imagen equivalente identificada (QA-VIS-072).
- **Estado:** M4 queda CERRADO en la fase observacional. QA-VIS-014/015/016 y la brecha del relé permanecen registrados para validación/corrección posterior. No se modificó HTML/CSS/JS, contenido ni recursos productivos.


### QA-VIS-074 — M5, inspección visual renderizada y cierre observacional (2026-12-07)
- **Fuentes renderizadas:** HTML/PDF índices 14–20 (7 páginas, 918×1188 px); Word Parte II párrs.1–151 (páginas 1–5, 1102×1426 px). **Web:** modulos/modulo5.html.
- **Ejecución:** workflow run 47939912950, ambos jobs completados. Artefacto web ID 16113247664, SHA-256 86f6828fcb92343dae1758138e9c8124dcb4ebabbe7c3cf85c29627f2166c0e0. Artefacto Word ID 16113971132, SHA-256 8a03b5a2237c58bbc5c9f639a5833fb97e0049b47d329e3298483b0814a5db91.
- **Métricas web:** cuatro viewports (360×800, 390×844, 768×1024, 1366×900); cuatro acordeones expandidos; 33 imágenes cargadas, 0 rotas, 0 alt ausentes, 5 alt vacíos correspondientes a iconos decorativos de advertencia, 0 overflow horizontal, 0 errores JavaScript y 0 errores de consola.
- **Responsive:** el control sticky «Contenido» se superpone al encabezado «Multímetro digital» en 360, 390 y 768 px; no se muestra ni se solapa en 1366 px. En el desplazamiento intermedio también puede cubrir parte del texto. La lectura móvil presenta justificación, división silábica y espacios interpalabra variables, sin overflow.
- **Herramientas (QA-VIS-016):** M5 web agrega medidas Torx T20/T25/T30, hexagonales 4/5 y sockets 5.5/7/10 mm, además de la referencia Ford Escape 2008–2012. PDF pp.16–20 y Word Parte II párrs.1–151 no respaldan esas medidas ni ese modelo; la fuente indica que el tipo/tamaño depende de marca, modelo y año. Se clasifica como detalle añadido sin trazabilidad fuente, no como especificación validada.
- **Probador de línea (QA-VIS-017):** M5 indica que la intensidad de una lámpara incandescente puede servir como referencia visual aproximada, con limitaciones y confirmación por multímetro; coincide con PDF p.15. Contradice la formulación más restrictiva de M3, que desaconseja inferir voltaje por brillo. Mantener discrepancia intermodular para decisión técnica.
- **Duplicaciones (QA-VIS-018):** se descarta duplicación sustantiva. M4 explica identificación y protección de cables coaxiales/fibra; M5 desarrolla su estructura y precauciones al usar herramientas. M5 describe uso seguro de herramientas y preparación; M6 desarrolla el procedimiento real de desmontaje/reinstalación. Son contenidos complementarios con distinto propósito.
- **Relé general 12/24 V:** PDF p.20 incluye su fotografía; M5 lo menciona en la lista de materiales, pero no referencia imagen equivalente. No se localizó en M3/M4/M5 una figura general del relé (QA-VIS-072); M4 solo incluye un esquema de relé para motocicleta.
- **Estado:** M5 queda CERRADO en fase observacional. QA-VIS-016/017 y la brecha de la figura del relé quedan documentados para decisión/corrección posterior. No se modificó HTML/CSS/JS, contenido ni recursos productivos.


### QA-VIS-075 — M6, inspección visual renderizada y cierre observacional (2026-12-07)
- Fuentes: HTML/PDF índices 100–108 (9 páginas); Word Parte VII párrs.555–721, páginas principales 22–28. Página Word 14 se capturó por coincidencia repetida del párrafo 635; el bloque continuo relevante es pp.22–28. Web: modulos/modulo6.html.
- Workflow 47940841920, ambos jobs completados. Web artefacto 16113868693, SHA-256 1c91b97d7d0319498ac0da9054a42889acf63bcb50bdb38fbfb5983fa0b2445d. Word artefacto 16113781932, SHA-256 14f6f197fa53e3f4aded0d5f2c5d4f306de8472a64c9a9084d057a2f0fd86795.
- Web: 4 viewports, 7 acordeones, 2 imágenes cargadas, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow y 0 errores JS/consola.
- Sticky «Contenido» se superpone con «Preparación y localización» en 360/390/768 px y puede cubrir texto al desplazarse; no se solapa en 1366 px.
- QA-VIS-019 confirmado: PDF índice104 p.29 y Word Parte VII p.22 incluyen método/figura para localizar el botón de pánico y seguir su cable hasta el arnés GPS; web no explica el método ni incluye la figura.
- QA-VIS-020 confirmado: PDF índice108 p.33 y Word Parte VII p.27 establecen un mes o más y reemplazo por unidad REC cuando la unidad está descontinuada; web omite el umbral y la condición REC.
- QA-VIS-021 se cierra como falso positivo: PDF índices100–103 (pp.25–28) sí respaldan desmontaje/reinstalación de paneles, control de clips/tornillos, limpieza y almacenamiento de piezas.
- M6 CERRADO en fase observacional; no se modificó código ni contenido productivo.


### QA-VIS-076 — M7, inspección visual renderizada y cierre observacional (2026-12-07)
- **Fuentes renderizadas:** HTML/PDF índices 35, 40–50, 60, 63–72, 80–83, 94–98 y 115 (33 páginas); Word Parte III párrs.242–270 (págs.16–18), Parte IV párrs.1–300 (págs.1–15), Parte V párrs.37–255 (págs.3–15) y Parte VI párrs.1–174 (págs.1–8), 39 páginas Word. **Web:** modulos/modulo7.html.
- **Ejecución:** workflow run 47941852757, ambos jobs completados. Web artefacto 16113249254, SHA-256 4539762545b83e907d1aca0033ec9ee60aeae70c266d893e3431ecb2039fd5bb. Word artefacto 16114323798, SHA-256 4f84168603bc43dd20ec1fa77acee343b808e339b9ca1ae13db9ed110be69a17.
- **Métricas web:** cuatro viewports (360×800, 390×844, 768×1024, 1366×900); cinco acordeones expandidos; 53 imágenes cargadas, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow horizontal, 0 errores JavaScript/consola y 0 solicitudes fallidas. Seis iframes de video, cuatro IDs únicos; no hay elementos video nativos.
- **Videos:** los seis iframes aparecen como rectángulos negros en las capturas automatizadas; hay enlaces alternativos para abrir YouTube. La reproducción real no queda validada por la captura, aunque no se detectaron solicitudes fallidas.
- **Responsive:** el control sticky «Contenido» se superpone con «Configuración básica para corte de ignición» en 360, 390 y 768 px; no en 1366 px. Las galerías horizontales con imágenes de proporciones muy distintas dejan espacios verticales excesivos en móvil, especialmente en secuencias de Ford Territory y bloqueo de arranque. Texto justificado/partido, sin overflow.
- **Trazabilidad:** las fuentes PDF/Word renderizadas respaldan relé de cinco pines, configuración Mitsubishi L200 GL 2025, ejemplo Ford Escape 2013–2019, Ford Territory 2025, bomba de combustible, BCM, bloqueo de arranque, inmovilización en motocicletas y señales de encendido/seguros. Las advertencias web indican que ejemplos/modelos no deben generalizarse.
- **Cierre de brecha de relé (QA-VIS-072):** M7 incluye m7_rele_carcasa_sellada.png y m7_reles_prolink_12v_24v.png, figuras de relé automotriz general 12/24 V. Se cierra la brecha de medio que no se había encontrado en M3/M4/M5.
- **Estado:** M7 queda CERRADO en fase observacional. La disponibilidad/reproducción de videos y los defectos de galería/sticky quedan registrados para corrección o verificación posterior. No se modificó código productivo.


### QA-VIS-077 — M8, inspección visual renderizada y cierre observacional (2026-12-07)
- **Fuentes renderizadas:** HTML/PDF índices 109–115 (7 páginas, 918×1188 px), capítulo fuente X «Revisión por falla». No se identificó un DOCX separado que contenga M8; no se atribuye el contenido a una fuente Word inexistente. **Web:** modulos/modulo8.html.
- **Ejecución:** primer workflow 47943113409 falló únicamente porque el selector de encabezado del script apuntaba a un h2 inexistente; se corrigió a «8.1.1. Diagnóstico inicial». Reejecución 47943304746 completada. Artefacto 16115617635, SHA-256 514988e50e75fccfbf49d2ce07013c39cb550139dc26de1c45297c89593d5b5a.
- **Métricas web:** cuatro viewports (360×800, 390×844, 768×1024, 1366×900); cuatro acordeones expandidos; tres tablas; 3 imágenes cargadas, 0 rotas, 0 alt ausentes, 3 alt vacíos correspondientes a iconos decorativos de advertencia, 0 overflow horizontal, 0 errores JavaScript y 0 errores de consola.
- **Tablas:** la tabla principal de fallas tiene 520 px y se desplaza horizontalmente en móvil; el aviso «Desliza horizontalmente para ver todas las columnas» es visible. Las otras dos tablas se ajustan al ancho. No se genera overflow del documento.
- **Responsive:** el control sticky «Contenido» se superpone con «8.1.1. Diagnóstico inicial» en 360, 390 y 768 px; no en 1366 px. El texto móvil presenta justificación y división silábica marcada, sin desbordamiento.
- **Trazabilidad:** el contenido M8 coincide con el capítulo fuente X, PDF índices109–115: diagnóstico inicial, unidad sin ubicación, pérdida de datos/alimentación, retrasos, fallas comunes, vehículo que no arranca tras bloqueo, movimiento con vehículo apagado, botón de pánico, periféricos, restauración de circuito y diagnóstico externo.
- **Seguridad:** la web refuerza límites de triage coherentes con la fuente: no modificar circuitos antes de identificar la causa, no puentear, no desconectar batería como alternativa, no usar pinouts genéricos, no hacer continuidad en circuito energizado, no aumentar amperaje de fusible y escalar si persiste la falla. La referencia a M7 §7.5 se presenta como orientación, no asignación universal.
- **Estado:** M8 queda CERRADO en fase observacional. No se modificó contenido productivo.

### QA-VIS-078 — M9, inspección visual renderizada y cotejo de casos especiales (2026-12-07)
- **Fuentes renderizadas:** HTML/PDF índices 100–108 (9 páginas, 918×1188 px) como contexto documental; Word Parte VI párrs.23–75, páginas 1–4; Word Parte VII párrs.555–721, páginas 14 y 22–28. **Web:** modulos/modulo9.html.
- **Ejecución:** workflow run 47943983075; jobs render-m9 y render-m9-word completados. Artefacto web 16114372972, SHA-256 59ad863d2f36a16ad3581dc92bdf8fdd61a969d183bc4e6421729555cf5d40f3. Artefacto Word 16116056979, SHA-256 c90f361c7db155ea5e214e0ff015e7c366eb8aa1e122d3741c1fc34e73363dc6.
- **Métricas web:** cuatro viewports 360×800, 390×844, 768×1024 y 1366×900; cinco acordeones expandidos; 3 imágenes cargadas, 0 rotas, 0 alt ausentes (3 alt vacíos corresponden a iconos decorativos); 0 overflow horizontal, 0 errores JavaScript/consola y 0 solicitudes fallidas.
- **Responsive:** sticky «Contenido» se superpone al encabezado «Evaluación previa» en 360, 390 y 768 px; no aparece en 1366 px. La sección 9.3 es muy extensa (panel de 9.086 px a 360 px); el render completo permite verificar que no genera overflow horizontal.
- **9.1 Casos especiales:** Word Parte VI respalda la precaución con vehículos eléctricos, motocross 2T, vehículos de alta gama, sistemas de encendido avanzados y evaluación separada de ubicación GPS y bloqueo. La web desarrolla además híbridos, Push Start/Smart Key y vehículos comerciales/refrigerados; no se encontró contradicción directa en los fragmentos fuente cotejados.
- **9.2 Experiencia de campo:** hallazgo confirmado. El acordeón contiene únicamente «Caso 1: Interferencia por parabrisas térmicos (malla metálica)» y un enlace de retorno. No incluye explicación, síntomas, evaluación, recomendaciones ni cierre. No se encontró desarrollo de este caso en Word Parte VI párrs.23–75 ni Parte VII párrs.555–721. Registrar como sección incompleta y sin trazabilidad en las fuentes Word consultadas; no inventar el procedimiento.
- **9.3 Modelos restringidos:** la lista web coincide sustancialmente con Word Parte VI párrs.23–75 y páginas 2–4: Chevrolet Tahoe/Silverado/Suburban; Ford Ranger con botón/diésel (Platinum, Lobo, Wildtrak), Expedition diésel, Everest y series F diésel; Mazda CX-9/CX-90; Chery Tiggo 9 Hybrid; Deepal S05. La web conserva la advertencia de validar año, versión, motorización y configuración. No convertir la lista en prohibición universal sin esa evaluación.
- **9.4 Desinstalación:** coincide con Word Parte VII páginas 22–26 en identificación de componentes, restauración de circuitos, pruebas, registro, fotografías y notificación. M6 §6.6 ya ofrece una versión general del mismo proceso; M9 §9.4 lo desarrolla con más detalle y pasos explícitos. Se registra como solapamiento/complementariedad, no como duplicación literal que deba eliminarse automáticamente.
- **Localización por botón de pánico:** Word Parte VII p.22–23 incluye método explícito: identificar el botón y seguir el recorrido de su cable hasta el arnés principal GPS, con figura. M9 solo dice que el cableado «puede ayudar a ubicar» el arnés, sin instruir seguir su recorrido ni mostrar la figura. Omisión parcial confirmada.
- **9.5 Reactivación:** Word Parte VII p.27–28 respalda umbral de servicio vencido/suspendido durante un mes o más, reprogramación por personal autorizado y reemplazo de unidad descontinuada por unidad REC (reprogramada y recuperada). M9 refleja esos criterios con más detalle. M6 §6.7 es un resumen general y no contiene el umbral de un mes ni el criterio REC; no es duplicación sustantiva completa.
- **Fuentes no localizadas:** no se encontró en los Word consultados un desarrollo de parabrisas térmicos/malla metálica. La evidencia PDF/HTML 100–108 corresponde al contexto M6 «Desinstalación y reactivación», no se atribuye como fuente de 9.2.
- **Estado:** M9 queda CERRADO en fase observacional. Hallazgos abiertos para decisión posterior: 9.2 incompleto/no trazado; completar el método del botón de pánico y figura; revisar solapamiento editorial M6/M9 sin borrar el detalle específico. No se modificó contenido productivo.



### QA-VIS-079 — M10, render visual y revisión de trazabilidad (2026-12-07)
- **Fuentes contextuales renderizadas:** HTML/PDF índices 66–73 y 94–98 (13 páginas, 918×1188 px). **Web:** modulos/modulo10.html. No se identificó Word fuente específico para fabricantes, glosario o control documental.
- **Ejecución:** workflow run 47945151004, job render-m10 completado. Artefacto web/contextual 16114089500, SHA-256 69522a2e7f3aabc748fd3f2f9ef3c0dc86ead98189583f7004d837f64f519144.
- **Métricas web:** cuatro viewports 360×800, 390×844, 768×1024 y 1366×900; cinco acordeones expandidos; 0 imágenes (M10 no contiene etiquetas img); 0 rotas, 0 overflow horizontal, 0 errores JavaScript/consola y 0 solicitudes fallidas.
- **Responsive:** sticky «Contenido» se superpone al encabezado 10. Fabricantes en 360/390/768 px; no aparece en 1366 px. El texto justificado se parte con guiones en columnas estrechas, especialmente en 360 px. El glosario 10.4 es extenso (panel 4466 px en 360; 4044 px en 390), pero no genera overflow. No se detectaron imágenes que auditar en este módulo.
- **Trazabilidad:** los índices 66–73 y 94–98 corresponden a contenido técnico de relés, corte de ignición/BCM, motocicletas, documentación y monitoreo (bloques M7), no constituyen fuente directa de los apartados 10.1–10.5. No se atribuyen como respaldo de fabricantes, glosario o control documental.
- **10.1–10.3:** las indicaciones VAG, Toyota/Lexus y BMW/Mini están redactadas como precauciones generales y remiten a documentación oficial/modelo específico. No se encontraron fuentes de fabricante que permitan validar ejemplos concretos, diagramas o particularidades; no generalizar.
- **10.4–10.5:** glosario y control documental se encuentran presentes en web, pero no hay una fuente DOCX/PDF específica identificada para cotejar definiciones, lista completa de términos ni reglas de versión. Mantener como contenido sin trazabilidad documental confirmada, no como omisión de contenido fuente.
- **Estado:** M10 queda CERRADO en fase observacional con alcance limitado por ausencia de fuente directa. No se modificó contenido productivo.


### QA-VIS-080 — M11, ST-907: comparación visual y documental completa (2026-12-07)
- **Fuentes:** GPS Tracker ST.pdf (2 páginas renderizadas a 918×1188 px) y GPS Tracker ST.docx (3 páginas generadas por LibreOffice; página 2 completamente en blanco y páginas 1/3 con contenido). **Web:** modulos/modulo11.html, cuatro viewports 360×800, 390×844, 768×1024 y 1366×900.
- **Ejecución:** workflow 47945668846 completado con éxito; job render-m11. Artefacto 16116104021, SHA-256 91026bdfda8f54b2bcf1bed03733af82ff76abb54b24368303391958a79edf63. Se inspeccionaron capturas, textos extraídos y páginas renderizadas del PDF/Word.
- **Métricas web:** tres acordeones expandidos en cada viewport; 3 imágenes cargadas, 0 rotas, 0 alt ausentes, 0 overflow horizontal, 0 errores JavaScript, 0 errores de consola y 0 solicitudes fallidas.
- **Responsive:** sticky «Contenido» se superpone al encabezado 11 en 360/390/768 px; no aparece en 1366 px. Texto justificado con partición frecuente de palabras en 360 px. No hay desbordamiento horizontal.
- **11.1 alcance y separación:** coincide el alcance limitado a vehículos financiados por CrediQ y el uso complementario con GV58LAU/GV310LAU. Se conserva la recomendación fuente de independencia, alimentación +12 V y GND desde puntos distintos y ubicación oculta/física diferente. La web aclara que la fuente no cuantifica distancia mínima, evitando inventar un valor.
- **Fotografía del equipo:** fuente y web muestran el dispositivo ST-907; la web utiliza una vista interna más amplia/orientada de forma diferente. No se registra como imagen ausente. Mantener la relación con el mismo equipo y revisar el recorte/orientación si se realiza una etapa de mejora visual.
- **11.2 pinout:** tabla web coincide con fuente: pin 86 rojo, +12 V constante; pin 85 negro, GND; pin 30 verde y 87a azul, no se utilizan. No se detecta discrepancia textual ni de asignación.
- **Diagrama del arnés:** la fuente PDF presenta la nota «No se utiliza» con los dos conductores, pin 30 verde y pin 87a azul. En el diagrama mostrado por la web solo se alcanza a leer la referencia al pin 30 verde; la referencia al pin 87a azul no aparece en el recuadro inferior. La tabla sí incluye correctamente el pin 87a. Registrar discrepancia de rotulación en el recurso gráfico, no de la tabla ni del pinout textual. La página 1 del Word renderizado también muestra la etiqueta inferior recortada; el PDF conserva la versión legible completa.
- **11.3 orden de trabajo:** fuente y web coinciden en anteponer R2 al IMEI y al número SIM y registrar en Número de serie 1/2 según corresponda. La imagen de orden de trabajo está presente y corresponde visualmente.
- **Pruebas con monitoreo:** fuente indica «solo ubicación»; la web conserva la restricción y advierte no asumir bloqueo, apertura u otras funciones. Coincidencia.
- **Defecto HTML confirmado:** aparece literalmente el texto «\\n» entre el párrafo de 11.1 y la primera figura, visible en escritorio y móvil. Corresponde a una secuencia escapada insertada en el HTML, no a una separación visual intencional.
- **Word fuente:** el render de DOCX produce una página 2 totalmente en blanco entre el pinout y la orden de trabajo; el PDF final no contiene esa página vacía. Registrar como artefacto de paginación del Word, no como contenido ausente en el manual web.
- **Estado:** M11 CERRADO en fase observacional. Hallazgos abiertos para una etapa posterior de corrección: quitar «\\n» literal; completar en el diagrama web la nota del pin 87a azul; corregir sticky de navegación y revisar legibilidad móvil. No se modificó código, contenido ni recursos productivos.

### QA-VIS-081 — M12, ubicación de la información de operación y jerarquía de secciones (2026-12-07)
- **Fuentes:** Dashcam_JC371_Manual_v2.pdf, pp.2–6; Dashcam_JC371_Manual_v2.docx renderizado, pp.3–7. **Web:** `modulos/modulo12.html`.
- La tabla de parámetros de operación (tensión de funcionamiento, temperaturas, protección ESD, subtensión/sobretensión y polaridad) corresponde a «03 / Información de operación» en PDF p.5 y Word p.6. En la web está dentro del acordeón «2.1 Accesorios», después de la lista de accesorios y su figura; no queda agrupada bajo un bloque de contenido propio de la sección 03.
- Los rótulos «01 / Descripción General», «02 / Componentes», «03 / Información de operación» y «04 / Instalación» aparecen consecutivamente antes del primer acordeón 1.1. En las fuentes, cada encabezado precede directamente a su bloque correspondiente. La presentación web anticipa los rótulos y separa visualmente algunos encabezados de su contenido.
- La diferencia afecta la ubicación y jerarquía, no la presencia de la tabla de parámetros: sus valores están presentes en la web. No se propone reubicar ni corregir durante esta fase.

### QA-VIS-082 — M12, correspondencia cromática de los indicadores LED (2026-12-07)
- **Fuentes:** PDF p.3; Word renderizado p.4. **Web:** acordeón «1.1 Descripción de funcionalidades», tabla «1.2 Indicación de luces LED».
- La fuente diferencia los indicadores rojo, verde, azul y blanco y representa cada estado con círculos del color correspondiente (en blanco, círculos negros). En la tabla web, las secuencias de círculos se representan con el emoji rojo 🔴 para los cuatro grupos, incluidos Verde, Azul y Blanco.
- La etiqueta textual de cada color se conserva, pero la codificación visual no corresponde al color del indicador descrito. Registrar como discrepancia de iconografía/color, sin sustituir símbolos en auditoría.

### QA-VIS-083 — M12, numeración duplicada en los pasos de instalación (2026-12-07)
- **Fuentes:** PDF p.8; Word renderizado p.9. **Web:** acordeón «4.4 Instalación», `modulos/modulo12.html`.
- Los párrafos web muestran «①①Paso 1», «②②Paso 2» y «③③④④Paso 3». En las páginas fuente, los párrafos aparecen como «Paso 1», «Paso 2» y «Paso 3»; los números circulares se encuentran en las fotografías para identificar visualmente los puntos, no duplicados en el texto.
- La duplicación es visible en la captura web de escritorio y en las capturas móviles. Los pasos 4–7 no presentan la misma duplicación textual. Registrar como duplicación de marcadores dentro del texto.

### QA-VIS-084 — M12, disposición y escala relativa de fotografías de instalación (2026-12-07)
- **Fuentes:** PDF p.8 / Word p.9 para los pasos 1 y 3; páginas siguientes para los pasos 4–7. **Web:** acordeón «4.4 Instalación».
- En PDF p.8, las dos fotografías del paso 1 y las dos imágenes del paso 3 aparecen en pares, lado a lado. En web, cada recurso se presenta como figura independiente a ancho completo y en secuencia vertical, también en escritorio y tablet; no se conserva la composición horizontal de la fuente.
- Recursos del paso 1: `dashcam_8c09147b56c4be58.webp` (811×542 px) y `dashcam_a34194db3bca250a.webp` (1055×663 px). A 1366 px de viewport cada uno se presenta a 760 px de ancho; a 768 px, a 670 px. Recursos del paso 3: `dashcam_39b8e7bb66776d66.webp` (805×501 px) y `dashcam_5ae87e54cd3ea729.webp` (908×532 px), con el mismo ancho de presentación. Las dimensiones físicas individuales de las figuras en la página fuente no están disponibles en la evidencia exportada; no se estiman.
- En móvil la disposición vertical evita desbordamiento y es una adaptación legible, pero la diferencia de composición también se mantiene en escritorio/tablet, donde la fuente muestra pares horizontales. Registrar como diferencia de posición, alineación y escala relativa; no agrupar ni reordenar durante esta fase.

### QA-VIS-085 — M12, duplicación y pérdida de contexto en la figura de comunicación celular (2026-12-07)
- **Fuentes:** PDF p.12; Word renderizado p.13. **Web:** acordeón «3. Verificación de la comunicación celular».
- La fuente muestra una figura compuesta: vista del equipo con las referencias de indicadores y una vista de la aplicación móvil dentro del marco del teléfono. En web se referencia dos veces consecutivas el mismo archivo `dashcam_3e069ce2677dd5c8.webp` (340×262 px), que contiene la captura de video, además del recurso `dashcam_fae3a425bd805255.webp` (855×566 px) para la vista del equipo. La captura de video queda duplicada y separada del contexto del teléfono.
- El recurso de 340×262 px se amplía a 760×586 px en escritorio y 670×516 px en tablet, y la captura se observa pixelada. El tamaño y la ubicación de la captura dentro del teléfono fuente son menores; las dimensiones exactas de esa subfigura no están disponibles.
- El párrafo web contiene antes de la explicación la cadena visible repetida «XC4000-07405Live VideoG4 Jing Gang Ao Gao Su…». Los atributos alt de las tres figuras repiten esa misma cadena y no describen de forma diferenciada los elementos gráficos. La fuente no contiene esa cadena como texto de procedimiento.
- Registrar duplicación, ampliación con pérdida de nitidez, separación del conjunto gráfico y texto/alt no descriptivo. No sustituir ni retirar figuras durante la auditoría.

### QA-VIS-086 — M12, encabezado 4.7 fuera de secuencia (2026-12-07)
- **Fuentes:** PDF p.12; Word renderizado p.13. **Web:** `modulos/modulo12.html`.
- En la fuente, «4.7 Pruebas de funcionamiento» aparece después de «4.6 Instalación de accesorios». En el HTML, el encabezado `<h3>4.7 Pruebas de funcionamiento</h3>` está colocado inmediatamente después del acordeón «4.2 Preparación de la instalación» y antes de «4.3 Diagrama», «Descripción de la instalación» y «4.4 Instalación». Los cuatro acordeones de verificación aparecen más adelante, después de «4.6 Instalación de accesorios».
- El contenido de las cuatro verificaciones está presente, pero el encabezado 4.7 queda visualmente anticipado y separado de su bloque. Registrar como desplazamiento de encabezado/orden de lectura.

### QA-VIS-087 — M12, superposición del control de navegación en móvil y tablet (2026-12-07)
- **Evidencia:** Chromium/Playwright, captura focalizada del encabezado y mediciones DOM en 360×800, 390×844, 768×1024 y 1366×900.
- En 360 px, el control «Contenido» ocupa x=12–139, y=8–56; el encabezado «12. Dashcam JC371» ocupa x=28–332, y=16–44. En 390 px, el control conserva x=12–139, y=8–56 y el encabezado ocupa x=28–362, y=16–44. En 768 px, el control ocupa x=12–139, y=8–56 y el encabezado x=29–739, y=16–46. Se confirma intersección geométrica en los tres viewports.
- En escritorio 1366 px, el control no se superpone al encabezado. No se detectó overflow horizontal en ninguno de los cuatro tamaños.
- Registrar como defecto responsive de navegación/encabezado. No se modifica CSS durante auditoría.

### QA-VIS-088 — M12, cierre de comparación visual y métricas de render (2026-12-07)
- **Fuentes:** Dashcam_JC371_Manual_v2.pdf (15 páginas) y Dashcam_JC371_Manual_v2.docx (16 páginas al convertir con LibreOffice). **Web:** `modulos/modulo12.html`.
- Se inspeccionaron visualmente las 15 páginas PDF, las 16 páginas del render Word y las capturas web completas a 360, 390, 768 y 1366 px. La página 2 del Word contiene únicamente la frase final de la introducción; no es una página vacía ni contenido omitido por la web.
- En cada viewport se expandieron los 19 acordeones. Se registraron 29 referencias de imagen y 28 archivos WebP únicos; 0 imágenes rotas, 0 atributos alt ausentes, 0 alt vacíos, 0 errores JavaScript, 0 errores de consola, 0 solicitudes fallidas y 0 overflow horizontal.
- La evidencia automatizada confirma carga y proporción responsive de las imágenes; no equivale a una prueba manual de ampliación con el usuario ni a aceptación Beta en dispositivos físicos. Los hallazgos QA-VIS-081–087 permanecen abiertos para una fase posterior.
- Workflow run `47946450268`, job `147073078125`, artifact `16116716375`, SHA-256 `8cf1462c565f5428f786b152caf6ab5869191cb1670870ce635a00a93c400f46`. Las capturas de este primer artefacto se generaron desde M12, aunque sus nombres llevan erróneamente el prefijo `m11-`; se corrigió el auxiliar para que las siguientes capturas se identifiquen como M12.
- **Estado:** M12 queda CERRADO en fase observacional. No se modificó el HTML, CSS, contenido ni recursos productivos. La corrección de los hallazgos queda fuera de esta tarea y requiere autorización expresa.

### Adenda QA-VIS-088 — reejecución con nombres de captura corregidos (2026-12-07)
- Se corrigieron únicamente los dos prefijos de captura en `scripts/qa/visual-m12.cjs`, de `m11-` a `m12-`. El respaldo exacto previo se conservó fuera del repositorio y el diff mostró solo dos sustituciones de prefijo.
- `node --check` finalizó sin errores. El workflow posterior completó instalación, conversión PDF/Word, servidor local, render M12 y publicación de evidencia.
- **Resultado:** run `47948110709`, job `147078795375`, SUCCESS; «Capturas web M12: 4», «Fallos detectados: 0». Artifact `16116703377`, `qa-visual-render-m12-dashcam-2`, SHA-256 `43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1`.
- La lógica de captura no cambió; la inspección visual completa se conserva en el artefacto anterior 16116716375.

### QA-VIS-089 — colisiones de identificadores en la auditoría única (2026-12-07)
- Se detectaron identificadores reutilizados para encabezados distintos: QA-VIS-016 (M4 Western Union / M5 medidas de herramientas); QA-VIS-023 (hallazgo de trazabilidad / extracción / matriz); QA-VIS-024 (contenido eléctrico añadido / observaciones técnicas); QA-VIS-031 (capturas web / métodos para recuperar fuentes visuales).
- No se eliminan ni reescriben registros históricos. Alias de desambiguación para referencias futuras: `QA-VIS-016-M4`, `QA-VIS-016-M5`; `QA-VIS-023-HALLAZGO`, `QA-VIS-023-EXTRACCION`, `QA-VIS-023-MATRIZ`; `QA-VIS-024-CONTENIDO`, `QA-VIS-024-OBSERVACIONES`; `QA-VIS-031-CAPTURAS`, `QA-VIS-031-METODOS`.
- Continuar IDs nuevos desde QA-VIS-090 y verificar unicidad antes de agregarlos. La colisión es documental y no altera el estado técnico de los hallazgos.

### QA-VIS-090 — M12, contradicción de ubicación de montaje entre descripción y paso 6 (2026-12-07)
- **Fuentes:** Dashcam_JC371_Manual_v2.pdf p.7 y p.9; Word renderizado p.8 y p.10. **Web:** `modulos/modulo12.html`, acordeón «4.4 Instalación».
- PDF p.7 / Word p.8: el párrafo bajo «4.4 Instalación» recomienda instalar la unidad en la parte **inferior central** del parabrisas; en la misma página, el diagrama marca la «Zona de instalación recomendada» en la parte **superior central**, junto al retrovisor.
- PDF p.9 / Word p.10: el paso 6 recomienda explícitamente la parte **superior central, detrás del retrovisor**, y agrega que la cámara 2 no debe quedar bloqueada por el retrovisor de cabina.
- El HTML conserva ambas indicaciones: «parte inferior central» antes de la figura `dashcam_554ef4ce0cbce7b7.webp` y «parte superior central, detrás del retrovisor» en el paso 6, con la figura `dashcam_9c5d15ec16c5277e.webp`.
- La diferencia nace en los propios documentos fuente y se reproduce en la web; no es una omisión de migración. No elegir una ubicación por inferencia ni convertir una de las dos en regla definitiva.
- **Clasificación:** contradicción técnica de ubicación; prioridad P1. Requiere decisión del responsable técnico y, si corresponde, validación OEM antes de cambiar el procedimiento. La ubicación final queda pendiente.
