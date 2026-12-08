# Backlog ejecutable — auditoría visual QA-VIS-001–090

- **Fecha de elaboración:** 2026-12-07.
- **Tarea:** MAN-QA-CORRECTIVO-002.
- **Rama de trabajo:** `redesign/manual-ux-2026-11-30`.
- **Rama protegida:** `main` — NO MODIFICAR.
- **Fuente primaria:** `Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- **Documentos de apoyo:** `Matriz_backlog_correctivo_M1-M12.md`, `Lista_cambios_atomicos_MAN-QA-CORRECTIVO-001.md`, `Pruebas_Beta_Manual.md`.
- **Estado:** descomposición y planificación; no se modifican archivos productivos en esta tarea.

## 1. Reglas para ejecutar el backlog

1. Mantener intactos los documentos Word/PDF originales y usar su contenido como fuente de verdad.
2. No resumir ni sustituir procedimientos, pasos, imágenes, pines, colores, términos o restricciones fuente.
3. Toda discrepancia técnica queda bloqueada hasta obtener decisión escrita del responsable técnico o ficha OEM vigente y específica de la revisión del equipo.
4. Cada tarea de contenido se ejecuta con respaldo exacto, comparación fuente→web, diff acotado, revisión de código y comprobación visual focalizada.
5. No mezclar cambios de contenido con cambios globales CSS/JS; commits separados por lote.
6. Los elementos sin fuente directa no se eliminan ni se presentan como especificación confirmada: quedan pendientes de aprobación o trazabilidad.
7. Las pruebas Beta manuales no se marcan PASS por resultados CI.
8. Los IDs QA-VIS repetidos conservan sus alias: `QA-VIS-016-M4`, `QA-VIS-016-M5`; `QA-VIS-023-HALLAZGO/EXTRACCION/MATRIZ`; `QA-VIS-024-CONTENIDO/OBSERVACIONES`; `QA-VIS-031-CAPTURAS/METODOS`. No renumerar el histórico.

## 2. Tareas ejecutables por paquete

Cada paquete puede dividirse en commits atómicos por archivo. Los criterios de aceptación son obligatorios; «corregido» no equivale a «validado».

### Paquete A — Navegación, estructura y presentación compartida

**MAN-CORR-A01 — Sincronizar navegación activa con scroll**
- QA: 001.
- Archivo: `assets/js/navigation.js`.
- Acción: implementar seguimiento de la sección visible mediante mecanismo compatible con la navegación existente; conservar hash, popstate, enlaces profundos y estado `aria-current`.
- Aceptación: el enlace activo corresponde a la sección visible al desplazarse manualmente; cambiar hash/atrás/adelante sigue funcionando; no hay parpadeo ni selección incorrecta cuando dos secciones coinciden.

**MAN-CORR-A02 — Corregir sticky «Contenido» y offsets de encabezados**
- QA: 070, 071–080 y 087; hallazgos específicos de solapamiento registrados en auditoría y checkpoints M2–M12.
- Archivos: `assets/css/style.css`, `assets/js/navigation.js` solo si la causa confirmada lo exige; encabezados de módulos afectados únicamente si es imprescindible.
- Acción: identificar causa compartida real (posición, altura, z-index, scroll-margin/offset o breakpoint) y corregir sin crear reglas duplicadas por módulo.
- Aceptación: ningún encabezado queda tapado en 360, 390 y 768 px; escritorio 1366 px conserva el comportamiento; navegación por ancla y teclado no queda oculta.

**MAN-CORR-A03 — Recuperar legibilidad de tabla eléctrica M1 y condicionar hints al overflow real**
- QA: 033, 054.
- Archivos: `modulos/modulo1.html`, `assets/css/style.css`, `assets/js/main.js`.
- Acción: aplicar `table-scroll--wide` a la tabla de tres columnas; mostrar cada `.table-scroll-hint` solo si su wrapper anterior tiene `scrollWidth > clientWidth`; actualizar al cargar, redimensionar y abrir paneles. Reutilizar la regla existente de min-width 520 px; no imponerla al glosario.
- Aceptación: tabla eléctrica legible y desplazable en móvil; hint eléctrico aparece solo con overflow; hint del glosario oculto cuando no desborda; hints M8/M10/M11 condicionados al overflow real; sin overflow de página.

**MAN-CORR-A04 — Corregir alineación del propósito y economía editorial M1**
- QA: 029, 034.
- Archivos: `modulos/modulo1.html`, `assets/css/style.css`.
- Acción: cambiar `#m1-introduccion` a texto justificado (la excepción izquierda no fue aprobada); acortar 1.3 a «Conocimientos y habilidades básicas»; conservar la referencia a módulos concretos y retirar solo la segunda oración metatextual de 1.3; conservar título/introducción útil de 1.4 y retirar la frase final genérica.
- Aceptación: cuatro párrafos del propósito y siete competencias intactos; alineación justificada; referencias útiles conservadas; metatexto redundante retirado.

**MAN-CORR-A05 — Clasificar iconos de avisos por consecuencia y corregir escala M2**
- QA: 032, 041, 044, 063; criterio semántico QA-VIS-036.
- Archivos: `modulos/modulo1.html`, `modulos/modulo2.html`, `assets/css/style.css`.
- Acción: M1 ubicación no universal pasa a rojo; Add-a-Fuse queda pendiente por QA-VIS-024 y no se recolorea. M2 avisos de rango GV300, secuencia GV58LAU y conector GV75W se mantienen rojos; añadir modifier responsive `warning-icon--m2` (34–80 px) para aproximar la escala fuente sin tocar el estilo global.
- Aceptación: color según consecuencia, escala M2 proporcional, Add-a-Fuse sin decisión asumida, otros módulos sin cambios.

**MAN-CORR-A06 — Revisar galerías, figura duplicada y videos M7**
- QA: 022, 076.
- Archivos: `modulos/modulo7.html`, `assets/css/style.css`, `assets/js/image-layout.js`.
- Acción: retirar segunda copia de m7_bloqueo_seguros_iconos.png y conservar una; preservar iconos Lock/Unlock individuales. Marcar secuencias compuestas solo por m7-source-figure como image-sequence--m7 y apilarlas en móvil/tablet con proporción intacta; mantener horizontal en escritorio. Añadir fallback YouTube al primer iframe Sleep Mode; conservar los seis iframes y sus IDs repetidos por contexto.
- Aceptación: sin figura redundante ni espacios excesivos en galerías móviles; imágenes sin recorte/deformación; seis fallbacks; reproducción real pendiente de validación externa.

### Paquete B — M1: fidelidad de contenido y fundamentos

**MAN-CORR-B01 — Restituir competencias de instalación M1**
- QA: 002.
- Archivo: `modulos/modulo1.html`, acordeón 1.3.
- Acción: recuperar desde PDF p.7/DOCX Parte I p.8 los siete títulos y detalles completos: V/A/Ω, flujo de energía y sobrecargas; operación de transmisiones manual/automática para pruebas; alicates/desarmadores/pelacables y multímetro; diagramas y puntos B+/ACC/Ignición; seguridad ECU/aislamiento; reporte inicial/OT/fotografías; diagnóstico y comprobación de sistemas originales. Mantener las aclaraciones web solo como complemento.
- Aceptación: siete competencias completas y en orden, sin omitir detalles fuente ni añadir procedimientos o especificaciones nuevas.

**MAN-CORR-B02 — Restituir glosario y terminología fuente M1**
- QA: 003.
- Archivo: `modulos/modulo1.html`, tabla 1.4.
- Acción: recuperar los atributos completos de las 14 definiciones fuente (montaje/configuración, periféricos y estado original, vigencia de configuración, actualización en plataforma, diagnóstico/señal, empalmes/firmeza, relay/combustible/ignición, cierre centralizado, alerta silenciosa inmediata, coordenadas/Pooling, probador antes/después, comandos, autorización/materiales/estado final OT y datos de contacto/ubicación/horario/tipo de servicio). Mantener siete entradas técnicas complementarias al final.
- Aceptación: 14 términos fuente completos y en orden; «Ubicación (Pooling)» exacto; complementos preservados; tabla responsive sin overflow de página.

**MAN-CORR-B03 — Resolver terminología GNSS (BLOQUEADA)**
- QA: 004, 049.
- Archivo: `modulos/modulo1.html`.
- Acción: no editar hasta recibir aprobación técnica. La fuente usa «Triangulación»; la web usa «Trilateración», término más preciso para el cálculo GNSS basado en distancias. Propuesta: mantener trilateración, mencionar el término de la fuente si se desea y explicitar latitud, longitud y altitud.
- Aceptación: decisión técnica escrita; HTML modificado solo después de aprobación. Siguiente tarea ejecutable: MAN-CORR-B04.

**MAN-CORR-B04 — Trazabilidad de ampliaciones eléctricas M1**
- QA: 023-HALLAZGO, 023-EXTRACCION, 023-MATRIZ, 024-CONTENIDO, 024-OBSERVACIONES, 026, 040, 050, 054.
- Archivo: `modulos/modulo1.html`, panel 1.2 y diez subsecciones.
- Acción: cotejar PDF y DOCX I–VII, clasificar cada afirmación como respaldada, parcial o ampliación sin fuente. Registrar por separado Ley de Ohm/P=V×I, 0–12V, PWM, Add-a-Fuse, batería, alternador, relés y ubicaciones. No modificar contenido hasta aprobación técnica.
- Aceptación: matriz por subsección con referencias exactas; no se presenta una ampliación como fuente directa; riesgos universales quedan bloqueados y visibles.

**MAN-CORR-B05 — Resolver cobertura del alternador PDF/DOCX (BLOQUEADA)**
- QA: 025, 043.
- Archivo: `modulos/modulo1.html`; fuentes PDF consolidado y DOCX Parte VII.
- Acción: no editar hasta decidir si DOCX VII prevalece para el tema alternador o si la web debe esperar a una actualización del PDF. DOCX VII ¶1266–1291 respalda la síntesis web; el PDF no contiene el tema.
- Aceptación: decisión escrita sobre fuente vigente y alcance de la síntesis; cambios solo después de aprobación. Siguiente tarea independiente: MAN-CORR-C04.

### Paquete C — M2: modelos, pinout, periféricos e imágenes

**MAN-CORR-C01 — GV58LAU: versiones y precauciones**
- QA: 005, 009, 058, 062.
- Archivo: `modulos/modulo2.html`.
- Acción: con validación por revisión, restituir ausencia de fusible aéreo, diferencia entre versiones con/sin conector y secuencia específica de conexión.
- Aceptación: la instrucción identifica variante exacta y no generaliza color/secuencia a todos los modelos.

**MAN-CORR-C02 — GV75W: método de conexión y especificaciones**
- QA: 006, 007, 062.
- Archivo: `modulos/modulo2.html`.
- Acción: resolver contradicción entre empalme directo descrito en fuente y prohibición web; verificar IP67 y uso en maquinaria pesada con ficha oficial de la variante.
- Aceptación: método y especificaciones aprobados por responsable/OEM; ninguna afirmación sin respaldo.

**MAN-CORR-C03 — GV300: pines, tierra y colores**
- QA: 008, 061, 062.
- Archivo: `modulos/modulo2.html`.
- Acción: conservar punto de conexión a chasis/borne negativo; validar color de pin 10 y omisión del pin 6 contra la tabla/diagrama exacto.
- Aceptación: pines, colores y puntos físicos coinciden con la fuente/revisión; ninguna inferencia.

**MAN-CORR-C04 — Reordenar y jerarquizar tablas/figuras M2**
- QA: 059, 068.
- Archivos: `modulos/modulo2.html`, `assets/css/style.css`.
- Acción: restaurar orden GV55/GV100 → GV300 → GMT100 → CalAmp mediante recortes CSS del PNG original; mover clasificación/capacidades antes de unidades descontinuadas, galería antes del protocolo y figuras de unidades actuales tras su encabezado. Conservar listas de pinout completas y diagramas como adaptación responsive; mantener acordeones web 2.1/2.2.
- Aceptación: jerarquía interna y orden fuente restaurados, recortes sin deformación, pinouts completos y scroll interno sin overflow.

**MAN-CORR-C05 — Botón de pánico y figuras de periféricos**
- QA: 057, 060, 061, 066, 067.
- Archivo: `modulos/modulo2.html`, recursos originales de `assets/images/`.
- Acción: ordenar botón de pánico como fuente (redondo, rectangular, empalme, instalado). Restituir figuras originales de antena, micrófono, parlante, buzzer, temperatura y nivel. Auditoría confirma que no existen archivos individuales equivalentes en assets/images; los PNG disponibles son páginas completas manual084–090. Extraer desde DOCX/PDF originales, verificar visualmente y hash antes de incorporar; no recrear ni sustituir por páginas completas.
- Aceptación: orden fuente restaurado; cada figura original junto a su texto, sin sustitución por iconos ni recreación; pinout y colores conservados; C05 no cierra mientras la extracción siga bloqueada.

**MAN-CORR-C06 — Antena, micrófono, parlante y sensores; revisar CAN/BCM**
- QA: 060, 065, 066, 067.
- Archivo: `modulos/modulo2.html`.
- Acción: restaurar detalles fuente de antena (GV310LAU/GV300W, 2G, conector tipo F y cuidado del cable); micrófono (MICP/AGND, conductores y aislamiento individual); parlante (rojo/negro alimentación, señales 9/10 y soldadura recomendada); sensor de temperatura (módulo adicional requerido y asociación). Ajustar confidencialidad del micrófono a fuente/norma sin añadir requisitos legales. Buzzer y sensor de nivel permanecen intactos por conformidad.
- Aceptación: cada detalle tiene párrafo fuente; 14 figuras/seis galerías intactas; no se inventan conexiones/calibración; CAN/LIN/BCM sin fuente directa queda bloqueado para aprobación.

**MAN-CORR-C07 — Bloque de configuración estándar sin fuente localizada**
- QA: 064, 069.
- Archivo: `modulos/modulo2.html`.
- Acción: localizar aprobación/fuente del bloque «Configuración de instalación estándar»; no eliminar ni reescribir antes de esa decisión.
- Aceptación: cada instrucción tiene fuente/aprobación documentada; si no aparece, queda retenida para decisión editorial explícita.

### Paquete D — M3–M5: recepción, medición, herramientas y cableado

**MAN-CORR-D01 — Ordenar recepción e identidad del vehículo**
- QA: 010.
- Archivo: `modulos/modulo3.html`.
- Acción: eliminar la duplicación del saludo solo si la revisión confirma que es repetición; ordenar identidad del vehículo antes de inspección conforme a la secuencia aprobada.
- Aceptación: un único acercamiento inicial y secuencia de recepción coherente; no se pierde ningún control fuente.

**MAN-CORR-D02 — Smart Key por fabricante**
- QA: 011.
- Archivo: `modulos/modulo3.html`.
- Acción: mantener instrucción dependiente del fabricante; resolver la contradicción interna de la fuente mediante responsable técnico/OEM antes de fijar número de pulsaciones.
- Aceptación: no existe número universal inventado; se explicita consulta de procedimiento del fabricante si esa es la decisión autorizada.

**MAN-CORR-D03 — Método de comprobación de voltaje**
- QA: 012, 017.
- Archivos: `modulos/modulo3.html`, `modulos/modulo5.html`.
- Acción: obtener una única decisión técnica sobre alcance del probador de línea y multímetro; armonizar M3/M5 y verificar las imágenes fuente 18/19 de Parte III.
- Aceptación: no hay instrucciones contradictorias entre módulos; método y limitaciones se aprueban técnicamente antes de publicar.

**MAN-CORR-D04 — Fotografía fuente de baterías**
- QA: 013, 042.
- Archivo: `modulos/modulo3.html`, recurso original de baterías.
- Acción: decidir destino de la fotografía de baterías instaladas en serie/paralelo y su relación con los diagramas existentes; conservar la imagen fuente si se determina que aporta un ejemplo distinto.
- Aceptación: fotografía y esquemas tienen función diferenciada y ubicación junto al texto correspondiente; no declarar duplicado sin justificar.

**MAN-CORR-D05 — Herramientas y medidas no acreditadas**
- QA: 016-M5.
- Archivo: `modulos/modulo5.html`.
- Acción: rastrear Torx/hexagonales, cubos 5.5/7/10 mm y Ford Escape 2008–2012 a fuente técnica; confirmar o retirar del contenido publicado según decisión.
- Aceptación: cada medida/modelo publicado tiene referencia verificable; conservar la regla fuente de variación por marca/modelo/año.

**MAN-CORR-D06 — Asignación de imágenes M3/M4/M5**
- QA: 012, 016-M5, 042, 072–074.
- Archivos: `modulos/modulo3.html`, `modulos/modulo4.html`, `modulos/modulo5.html`, `assets/images/`.
- Acción: identificar destino correcto de imágenes de probador, herramientas, relé, coaxial/fibra y batería; conservar el contexto original y no duplicar figuras compartidas sin justificación.
- Aceptación: cada imagen tiene módulo, sección, pie/alt descriptivo y fuente identificados; proporción y orden se mantienen.

**MAN-CORR-D07 — Empalmes y referencias normativas**
- QA: 014, 016-M4.
- Archivo: `modulos/modulo4.html`.
- Acción: resolver la contradicción de soldadura del servicio de micrófono y la atribución «Norma Técnica» a Western Union; no añadir una norma no identificada.
- Aceptación: método de micrófono y técnicas de empalme coinciden con decisión técnica; cualquier norma citada incluye referencia comprobable.

### Paquete E — M4–M10: periféricos, desmontaje y casos especiales

**MAN-CORR-E01 — Completar micrófono**
- QA: 015, 065.
- Archivos: `modulos/modulo4.html` y/o `modulos/modulo2.html` según ubicación editorial aprobada.
- Acción: incorporar asignación rojo→MICP pin 1 y dorado→AGND pin 2, aislamiento y ejemplos fuente de ubicación discreta; respetar la norma de comunicación del servicio con titular/contratante.
- Aceptación: pinout y alcance de confidencialidad fieles; no añadir requisitos legales ni ampliar destinatarios.

**MAN-CORR-E02 — Revisar contenido repetido M4/M5/M6**
- QA: 018.
- Archivos: `modulos/modulo4.html`, `modulos/modulo5.html`, `modulos/modulo6.html`.
- Acción: clasificar cada bloque como repetición literal, referencia cruzada o contenido complementario. No retirar procedimientos completos solo por compartir tema.
- Aceptación: una fuente canónica para contenido realmente repetido; detalles exclusivos conservados; enlaces internos claros.

**MAN-CORR-E03 — Método de localización por botón de pánico**
- QA: 019, 078.
- Archivos: `modulos/modulo6.html`, `modulos/modulo9.html`, recursos fuente.
- Acción: restituir el método de seguir el cable desde el botón de pánico hasta el arnés GPS y su figura en la sección canónica; conservar detalles específicos de M9.
- Aceptación: pasos y figura coinciden con fuente; M6/M9 no se duplican ni pierden matices.

**MAN-CORR-E04 — Reactivación, plazo y unidad REC**
- QA: 020.
- Archivo: `modulos/modulo6.html`.
- Acción: restituir el umbral de un mes y las condiciones de reprogramación/reemplazo REC conforme a la fuente exacta.
- Aceptación: umbral y condición REC aparecen sin ambigüedad y coinciden con el procedimiento original.

**MAN-CORR-E05 — Trazabilidad de desmontaje adicional**
- QA: 021.
- Archivo: `modulos/modulo6.html`.
- Acción: identificar origen y aprobación del contenido adicional; cotejarlo con procedimientos de fabricante sin asumir que su ausencia en una fuente equivale a error.
- Aceptación: cada procedimiento adicional está aprobado y no contradice al fabricante; de lo contrario, queda pendiente, no se elimina automáticamente.

**MAN-CORR-E06 — M9 §9.2 sin desarrollo localizado**
- QA: 078.
- Archivo: `modulos/modulo9.html`.
- Acción: buscar fuente directa de parabrisas térmicos/malla metálica; si no existe, solicitar instrucción editorial/técnica sobre conservar el encabezado o completar el contenido.
- Aceptación: no se inventa procedimiento; sección tiene fuente o decisión explícita documentada.

**MAN-CORR-E07 — M10: fabricantes, glosario y control documental**
- QA: 079.
- Archivo: `modulos/modulo10.html`.
- Acción: mantener alcance limitado hasta localizar fuente directa o recibir aprobación del contenido complementario.
- Aceptación: no atribuir contenido M7 u otra fuente contextual a M10; cada añadido queda identificado como aprobado.

### Paquete F — M11 y M12: diagramas, imágenes y orden

**MAN-CORR-F01 — Diagrama ST-907**
- QA: 080.
- Archivo: `modulos/modulo11.html` y recurso gráfico correspondiente.
- Acción: completar la etiqueta del pin 87a azul según diagrama fuente y retirar la secuencia literal `\\n` que aparece antes de la primera figura.
- Aceptación: etiqueta visible y correcta; no queda texto de escape literal; diagrama conserva pinout fuente.

**MAN-CORR-F02 — M12: jerarquía y tabla de operación**
- QA: 081.
- Archivo: `modulos/modulo12.html`.
- Acción: reubicar la tabla de operación en el apartado correcto, manteniendo la relación con accesorios y descripción funcional según la fuente.
- Aceptación: orden de secciones coincide con la fuente; no se pierde ni duplica contenido de tabla.

**MAN-CORR-F03 — M12: indicadores LED**
- QA: 082.
- Archivo: `modulos/modulo12.html`.
- Acción: corregir los colores/estados de LED para reflejar cada estado fuente, no representar todos en rojo.
- Aceptación: cada estado y color coinciden con la tabla fuente y son distinguibles en móvil.

**MAN-CORR-F04 — M12: numeración de instalación**
- QA: 083.
- Archivo: `modulos/modulo12.html`.
- Acción: corregir numeración duplicada en pasos 1–3 conservando el orden y la correspondencia de figuras.
- Aceptación: numeración secuencial, sin saltos ni duplicados.

**MAN-CORR-F05 — M12: composición de fotografías**
- QA: 084.
- Archivo: `modulos/modulo12.html`, CSS de galería solo si procede.
- Acción: restituir pares horizontales de imágenes en escritorio/tablet y adaptar a móvil sin recorte, deformación ni pérdida de contexto.
- Aceptación: proporción, orden, escala relativa y alineación fuente preservadas; móvil legible.

**MAN-CORR-F06 — M12: figura de comunicación celular**
- QA: 085.
- Archivo: `modulos/modulo12.html` y recurso original.
- Acción: resolver duplicación, pixelación/ampliación y pérdida de contexto; identificar si las figuras son partes diferentes de una composición antes de retirar cualquiera.
- Aceptación: composición fuente íntegra, nítida y no duplicada; alt descriptivo específico.

**MAN-CORR-F07 — M12: secuencia del encabezado 4.7**
- QA: 086.
- Archivo: `modulos/modulo12.html`.
- Acción: reubicar encabezado 4.7 según el orden fuente sin cambiar el contenido de sus pasos.
- Aceptación: jerarquía y secuencia coinciden con PDF/Word.

**MAN-CORR-F08 — M12: ubicación final de montaje JC371**
- QA: 090.
- Archivo: `modulos/modulo12.html`.
- Acción: resolver por escrito «parte inferior central» frente a «parte superior central detrás del retrovisor» mediante responsable técnico/OEM; solo después armonizar texto/figuras.
- Aceptación: una ubicación final respaldada por decisión; visibilidad de cámara 2 y ausencia de obstrucción verificadas en vehículo autorizado.

### Paquete G — Trazabilidad, recursos y pruebas

**MAN-CORR-G01 — Resolver privacidad del formulario image11**
- Referencia: `Plan_MAN-UX-RECEPTION-IMG-009-CIERRE-002.md`.
- Acción: verificar si los datos son ficticios o disponer de versión anonimizada aprobada; no redistribuir original con datos potencialmente identificables.
- Aceptación: decisión y recurso autorizado documentados antes de incorporar/publicar.

**MAN-CORR-G02 — Reconciliar grupos de imágenes**
- Referencia: `Plan_MAN-IMG-GROUPS-AUDIT-003.md`, QA-VIS-035–042, 057–070 y 081–085.
- Acción: marcar por grupo si ya existe cotejo visual completo; identificar únicamente los grupos que carecen de evidencia o conservan defectos. No repetir inventarios o renders completos sin necesidad.
- Aceptación: matriz de grupos con fuente, archivo, dimensiones, posición, ajuste de texto, viewport y estado; faltantes concretos asignados a paquetes B–F.

**MAN-CORR-G03 — Reconciliar UX013 y accesibilidad**
- Referencias: `Plan_MAN-UX-TEST-086.md`, `Plan_MAN-UX-TEST-087.md`, `Plan_MAN-UX-A11Y-105.md`, QA-VIS-045/047.
- Acción: separar PASS automatizado de pruebas manuales pendientes: teclado, lector de pantalla, nodos axe incomplete y navegación real.
- Aceptación: cada prueba tiene entorno, pasos, resultado y evidencia; no se infiere aceptación manual desde Nu HTML Checker o CI.

**MAN-CORR-G04 — Recursos OEM pendientes M10 y MAN-UX-EDT-141**
- Referencias: `IMAGENES_FALTANTES_MODULOS.md`, `IMAGENES_PENDIENTES_EXTRAER.md`, tarea MAN-UX-EDT-141.
- Acción: verificar existencia, procedencia, licencia/permiso y módulo destino; no inventar ni recrear imágenes OEM.
- Aceptación: recurso original trazable y autorizado o pendiente explícito con causa.

**MAN-CORR-G05 — Mantener pruebas Beta por módulo**
- Referencia: `Pruebas_Beta_Manual.md`.
- Acción: completar pruebas de ampliación manual, teclado, lector de pantalla, video, navegación real y aceptación física donde aplique.
- Aceptación: registro por dispositivo/navegador/viewport, pasos, resultado, evidencia y responsable; limitaciones declaradas.

## 3. Trazabilidad individual de los 90 identificadores QA-VIS

Cada identificador queda asignado explícitamente. Los registros de proceso/evidencia/cierre no generan una corrección ficticia; su tratamiento se indica en la segunda columna.

| Identificador exacto | Tarea o tratamiento |
|---|---|
| QA-VIS-001 | MAN-CORR-A01 |
| QA-VIS-002 | MAN-CORR-B01 |
| QA-VIS-003 | MAN-CORR-B02 |
| QA-VIS-004 | MAN-CORR-B03 |
| QA-VIS-005 | MAN-CORR-C01 |
| QA-VIS-006 | MAN-CORR-C02 |
| QA-VIS-007 | MAN-CORR-C02 |
| QA-VIS-008 | MAN-CORR-C03 |
| QA-VIS-009 | MAN-CORR-C01 |
| QA-VIS-010 | MAN-CORR-D01 |
| QA-VIS-011 | MAN-CORR-D02 |
| QA-VIS-012 | MAN-CORR-D03 |
| QA-VIS-013 | MAN-CORR-D04 |
| QA-VIS-014 | MAN-CORR-D07 / MAN-CORR-E01 |
| QA-VIS-015 | MAN-CORR-E01 |
| QA-VIS-016-M4 | MAN-CORR-D07; MAN-CORR-E01 |
| QA-VIS-016-M5 | MAN-CORR-D05; MAN-CORR-D06 |
| QA-VIS-017 | MAN-CORR-D03 |
| QA-VIS-018 | MAN-CORR-E02 |
| QA-VIS-019 | MAN-CORR-E03 |
| QA-VIS-020 | MAN-CORR-E04 |
| QA-VIS-021 | MAN-CORR-E05 |
| QA-VIS-022 | MAN-CORR-A06 |
| QA-VIS-023-HALLAZGO / QA-VIS-023-EXTRACCION / QA-VIS-023-MATRIZ | MAN-CORR-B04; conservar las tres entradas y su evidencia |
| QA-VIS-024-CONTENIDO / QA-VIS-024-OBSERVACIONES | MAN-CORR-B04; conservar ambas entradas |
| QA-VIS-025 | MAN-CORR-B05 |
| QA-VIS-026 | MAN-CORR-B04 |
| QA-VIS-027 | Evidencia de cotejo M1; no defecto de código autónomo |
| QA-VIS-028 | Evidencia de cotejo M1; usar hallazgos concretos |
| QA-VIS-029 | MAN-CORR-A04 |
| QA-VIS-030 | Evidencia comparativa M1; no defecto autónomo |
| QA-VIS-031-CAPTURAS / QA-VIS-031-METODOS | Evidencia de captura y método; conservar ambos registros |
| QA-VIS-032 | MAN-CORR-A05 |
| QA-VIS-033 | MAN-CORR-A03 |
| QA-VIS-034 | MAN-CORR-A04 |
| QA-VIS-035 | Criterio editorial de imágenes; aplicar paquetes A/C/F |
| QA-VIS-036 | Criterio iconográfico; aplicar MAN-CORR-A05/A06 |
| QA-VIS-037 | Procedimiento de auditoría; no defecto productivo |
| QA-VIS-038 | Procedimiento de render; no defecto productivo |
| QA-VIS-039 | Evidencia comparativa M1; alimenta B01–B03 |
| QA-VIS-040 | MAN-CORR-B04 |
| QA-VIS-041 | MAN-CORR-A05 |
| QA-VIS-042 | MAN-CORR-D04 |
| QA-VIS-043 | MAN-CORR-B05 |
| QA-VIS-044 | MAN-CORR-A05 |
| QA-VIS-045 | MAN-CORR-G03/G05; automatización PASS, manual pendiente |
| QA-VIS-046 | Revisar solo incidencias concretas responsive ya mapeadas |
| QA-VIS-047 | MAN-CORR-G03/G05; axe manual pendiente |
| QA-VIS-048 | Evidencia M1 de MAN-CORR-B01/B02 |
| QA-VIS-049 | MAN-CORR-B03 |
| QA-VIS-050 | Evidencia M1 de MAN-CORR-B04 |
| QA-VIS-051 | Evidencia M1; no defecto autónomo |
| QA-VIS-052 | Procedimiento de incorporar HTML fuente; evidencia |
| QA-VIS-053 | Evidencia de estructura; usar defectos concretos M1 |
| QA-VIS-054 | MAN-CORR-A03/B04 |
| QA-VIS-055 | Cierre observacional M1; no tarea correctiva |
| QA-VIS-056 | Cotejo M2; usar paquetes C |
| QA-VIS-057 | MAN-CORR-C05 |
| QA-VIS-058 | MAN-CORR-C01/C03 |
| QA-VIS-059 | MAN-CORR-C04 |
| QA-VIS-060 | MAN-CORR-C05/C06 |
| QA-VIS-061 | MAN-CORR-C03/C05 |
| QA-VIS-062 | MAN-CORR-C01/C02/C03 |
| QA-VIS-063 | MAN-CORR-A05 |
| QA-VIS-064 | MAN-CORR-C07 |
| QA-VIS-065 | MAN-CORR-C06/E01 |
| QA-VIS-066 | MAN-CORR-C05/C06 |
| QA-VIS-067 | MAN-CORR-C06 |
| QA-VIS-068 | MAN-CORR-C04 |
| QA-VIS-069 | MAN-CORR-C07 |
| QA-VIS-070 | Evidencia visual M2 y MAN-CORR-A02; cierre observacional |
| QA-VIS-071 | Evidencia M3; usar MAN-CORR-D01–D06 |
| QA-VIS-072 | MAN-CORR-D06 |
| QA-VIS-073 | Evidencia M4; MAN-CORR-D07/E01 |
| QA-VIS-074 | Evidencia M5; MAN-CORR-D03/D05/D06 |
| QA-VIS-075 | Evidencia M6; MAN-CORR-E02–E05 |
| QA-VIS-076 | MAN-CORR-A02/A06 y G05 |
| QA-VIS-077 | Cierre observacional M8; regresión solamente si cambio compartido |
| QA-VIS-078 | MAN-CORR-E03/E06 y MAN-CORR-A02 |
| QA-VIS-079 | MAN-CORR-E07/G04 |
| QA-VIS-080 | MAN-CORR-F01/A02 |
| QA-VIS-081 | MAN-CORR-F02 |
| QA-VIS-082 | MAN-CORR-F03 |
| QA-VIS-083 | MAN-CORR-F04 |
| QA-VIS-084 | MAN-CORR-F05 |
| QA-VIS-085 | MAN-CORR-F06 |
| QA-VIS-086 | MAN-CORR-F07 |
| QA-VIS-087 | MAN-CORR-A02 |
| QA-VIS-088 | Cierre observacional M12; no defecto correctivo autónomo |
| QA-VIS-089 | Regla de trazabilidad/alias; no reenumerar registros |
| QA-VIS-090 | MAN-CORR-F08 |

## 4. Exclusiones explícitas y estados que no deben confundirse

- QA-VIS-013 queda como discrepancia de destino/decisión editorial según la evidencia de la foto compuesta y su cierre posterior; no declarar una imagen ausente si ya se confirmó su presencia en composición. La acción D04 conserva la decisión editorial pendiente.
- QA-VIS-021 es contenido adicional sin fuente localizada, no omisión confirmada.
- QA-VIS-023/024 tienen múltiples encabezados históricos; aplicar alias y conservar todas las entradas.
- QA-VIS-027–028, 030–031, 035–040, 045–055 y 056–088 contienen procedimientos, evidencia o cierres de auditoría. No crear defectos de código artificiales a partir de registros de proceso.
- QA-VIS-064/069 y QA-VIS-078 permanecen condicionados por ausencia de fuente directa.
- QA-VIS-077/079 tienen limitaciones de trazabilidad; no completar contenido sin fuente/aprobación.
- MAN-UX-SAFETY-011, MAN-UX-IGN-SAFE-012, MAN-ELECTRICAL-CONTENT-102, MAN-UX-EDITORIAL-MOCKUPS-001, MAN-UX-GLOBAL-IMG-009, MAN-IMG-GROUP-ORDER-004 y MAN-UX-IMG-FLOW-003 se consideran cerradas según sus registros; no reabrir ni repetir su trabajo.

## 5. Criterio general de cierre

Un paquete se cierra solo cuando:
- todos sus hallazgos están corregidos, aprobados o explícitamente bloqueados por dependencia;
- cada archivo modificado tiene respaldo exacto y diff revisado;
- el contenido coincide con fuente o decisión aprobada;
- Code Review no presenta bloqueos;
- la inspección visual focalizada confirma móvil y escritorio;
- las pruebas manuales requeridas tienen evidencia;
- changelog y checkpoint identifican la tarea terminada y la siguiente.



## 6. Continuidad MAN-CORR-C06/C07 — 2026-12-08
- QA-VIS-064/069 quedan asociados a MAN-CORR-C07: el cotejo de fuentes se completó, pero las tres instrucciones del bloque estándar no tienen respaldo íntegro. Conservar el contenido hasta aprobación; no reabrir IDs ni duplicar hallazgos.
- MAN-CORR-C06 incorpora una corrección puntual del pie de temperatura y QA Chromium focalizado M2 en ocho anchos. No confundir el FAIL global de 99 incidencias con fallos M2; revisar el job focalizado y la evidencia de cada viewport.
- C07 permanece bloqueada para cambios productivos por dependencia de aprobación técnica. Continuar con la siguiente tarea independiente no bloqueada.


## 7. Continuidad MAN-CORR-C08 — 2026-12-08
- QA-VIS-070: solapamiento sticky del botón «Contenido» con encabezado 2.3.6 asignado a MAN-CORR-C08.
- Causa: el h3 2.3.6 carecía de ID y no recibía el scroll-margin-top del breakpoint móvil.
- Implementación acotada: ID único, offset 4.5rem y prueba geométrica en seis anchos ≤850 px. No cambiar offsets globales ni navegación de otros módulos.
- C06 queda cerrada con QA M2 focalizado PASS; C07 continúa bloqueada por aprobación técnica.


## 8. MAN-CORR-C09 — offset sticky común
- QA-VIS-070 (M2) corregido y verificado por MAN-CORR-C08.
- QA-VIS-071 (M3), QA-VIS-073 (M4), QA-VIS-076 (M7), QA-VIS-077 (M8), QA-VIS-078 (M9) y QA-VIS-080 (M11) comparten un patrón probable: el selector móvil de scroll-margin-top no cubre encabezados h2/h3/h4 sin ID.
- Auditoría de HTML confirma encabezados sin ID en los seis módulos; implementar regla responsive común solo dentro de main y verificar geometría en 390/768 px antes de cerrar los hallazgos.


### Implementación C09
- Selector compartido implementado; el offset móvil cubre h2/h3/h4 sin ID.
- QA geométrico por encabezado en M3/M4/M7/M8/M9/M11 pendiente; no cerrar hallazgos hasta PASS.


### QA C09 — diagnóstico
- Primera ejecución: 284/284 encabezados con separación ≥31 px; dos avisos externos compute-pressure de YouTube en M7 provocaron FAIL del job.
- El script registra esos avisos por separado y conserva el resto de errores como bloqueantes. Repetir QA antes de cerrar los hallazgos.


## 9. MAN-CORR-C10 — M11 ST-907
- QA-VIS-080: completar rótulo de pin 87a como cable azul (PDF fuente p.1) y corregir literal `\n`.
- La afirmación de «no se utiliza» para pin 87a no está respaldada por la fuente revisada; requiere ficha OEM/aprobación.
- QA Chromium/HTML5 posterior pendiente.


### C09 — cobertura h1
- Render M11 confirmó solapamiento del h1 con el botón sticky; se amplía causa común a títulos principales y encabezados internos.
- QA M1–M12 en 390/768 px pendiente.


### Cierre MAN-CORR-C09
- Offset sticky h1–h4 implementado globalmente en móvil/tablet.
- QA M1–M12: 24 páginas, 448 encabezados, gap mínimo 31 px, cero incidencias. Hallazgos sticky cerrados en su alcance.
- Diferencias de tarjetas, orden y espaciado quedan separadas y no se consideran resueltas por C09.

### Cierre parcial MAN-CORR-C10
- Diagrama M11 identifica pin 87a azul en alt/caption; literal `\n` eliminado; QA visual PASS.
- Uso/no uso de pin87a pendiente de ficha OEM/aprobación (BLK-006).


## MAN-CORR-C11 — M12 QA-VIS-081–086
- Estructura 01–06 y tabla parámetros corregidas.
- LED por color, numeración de pasos, pares de imágenes, figura celular duplicada y encabezado 4.7 corregidos.
- QA 390/768/1366 pendiente; QA-VIS-090 (contradicción de ubicación) y BLK-006 no se modifican.
