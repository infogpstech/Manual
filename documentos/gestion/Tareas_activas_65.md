# Registro de tareas activas — continuación 65

## MAN-CORR-C05 — botón de pánico y figuras de periféricos M2

- **Fecha:** 2026-12-07.
- **Fase:** 3 — M2: modelos, pinout, periféricos e imágenes.
- **Prioridad:** media.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Base protegida:** main — NO MODIFICAR.
- **Estado:** COMPLETADA — 14 figuras originales incorporadas y QA responsive/accesibilidad M2 PASS.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-C05-INICIO-136.

### Hallazgos y acciones

**QA-VIS-057 / QA-VIS-061 — botón de pánico 2.3.1**
- La fuente muestra cuatro imágenes en orden: pulsador redondo, pulsador rectangular, empalme/cableado, ubicación instalada.
- La web dispone de los cuatro recursos: m2_boton_de_panico_1.png (rectangular), _2.png (redondo), _3.png (empalme), _4.png (instalado).
- El DOM actual está en orden _1, _3, _2, _4. Acción segura: reordenar a _2, _1, _3, _4, sin cambiar textos, rutas ni recursos.
- La asignación «Naranja en la mayoría de modelos» y la sección «Configuración de instalación estándar» siguen sujetas a las decisiones registradas en QA-VIS-061/064/069; esta tarea no modifica esos textos.

**QA-VIS-057 / 060 — antena y micrófono 2.3.2–2.3.3**
- Fuente p.9: figura del conector tipo F/antena y fotografía del conjunto de antena.
- Fuente pp.9–11: micrófono/cable, detalle rojo/dorado y pines MICP/AGND, arnés y dos ubicaciones.
- M2 no tiene referencias de imagen en esos bloques. No hay archivos individuales con esos sujetos en assets/images.

**QA-VIS-057 / 060 / 066 / 067 — parlante, buzzer y sensores 2.3.4–2.3.6**
- Fuente p.12: parlante; p.13: cableado y pines; p.14: ubicación del parlante y buzzer; p.15: conjunto sensor de temperatura y sensor de nivel.
- M2 no tiene referencias de imagen en esos bloques. No hay archivos individuales de estas figuras en assets/images.
- Se conservan las asignaciones/pinouts y las cautelas existentes; no se añaden instrucciones de instalación ni se alteran detalles técnicos en esta tarea.

### Extracción de figuras — método encontrado, ejecución pendiente
- El repositorio incluye scripts/extraer_medios_fuentes.py y el workflow Extraccion de fuentes del manual, que extrae medios DOCX/PDF, valida hashes y publica el artefacto docx-media-verified con contexto e inventario.
- El workflow se actualiza para ejecutarse también cuando cambia modulos/modulo2.html. Se usará el evento [parity-only] para omitir integradores productivos y generar únicamente los artefactos de extracción/paridad.
- No insertar páginas completas como figuras de contenido ni fabricar/recrear imágenes. La extracción debe mapear cada medio al contexto del DOCX, revisar dimensiones/hash y cotejarlo visualmente antes de incorporarlo.

### Alcance de implementación inmediata
- modulos/modulo2.html: respaldar y reordenar únicamente los cuatro img-container del botón de pánico a _2, _1, _3, _4.
- No modificar CSS, JavaScript, textos, pinouts ni otros módulos.
- La restitución de figuras individuales se ejecutará en una continuación de C05 cuando exista extracción verificable.

### Resultado de implementación parcial
- Respaldo exacto: modulos/modulo2.html SHA 47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde.
- Orden DOM actualizado de _1, _3, _2, _4 a _2, _1, _3, _4; cada recurso y alt permanecen asociados correctamente.
- Verificación estática: cuatro referencias únicas en orden fuente; no se modificaron textos, pinouts, colores, CSS, JavaScript ni otras secciones.
- No se declara cierre ni PASS responsive de figuras aún no incorporadas.

### Criterios de aceptación
1. Orden visual del botón de pánico coincide con fuente: redondo, rectangular, empalme, instalado.
2. Los cuatro recursos se conservan sin edición y con alt correcto.
3. Se inventarían todas las figuras ausentes de 2.3.2–2.3.6.
4. No se inventan imágenes ni se sustituyen por capturas completas de páginas.
5. No se modifica contenido técnico ni se altera la fuente DOCX/PDF.
6. Diff acotado, respaldo exacto, Code Review y verificación de referencias.

### Resultado de validación integrada — 2026-12-08
- QA visual run 47973710823, commit probado 58b72ce6670fe94b2eeb0a94651e1dbbe69063e7: producción M2 en 320, 360, 390, 430, 768, 850, 1024 y 1440 px; HTTP 200 en todos; cero overflow horizontal, cero imágenes rotas y cero alt ausentes.
- Cobertura M2: 36 imágenes cargadas; 5 secuencias dinámicas con 16 imágenes; seis galerías periféricas con 14 figuras originales verificadas.
- QA de accesibilidad/navegación run 47973710823: 230/230 controles PASS, cero fallos; navegación y teclado PASS.
- Orden botón de pánico confirmado: redondo (_2), rectangular (_1), empalme (_3), instalado (_4).
- El workflow visual global finalizó FAIL por incidencias ajenas a M2 (M1/M3–M7/M8–M11); el informe no contiene fallos etiquetados M2. M7 y otros módulos permanecen en tareas independientes.
- Cierre de C05: los criterios específicos de M2 quedan cumplidos; no se declara PASS global del manual ni se atribuye el fallo global a C05.

### Siguiente tarea
MAN-CORR-C06 — completar fidelidad de contenido de antena, micrófono, parlante y sensores; auditar afirmaciones CAN/BCM sin fuente directa.


### Mapeo de medios originales confirmado
- **DOCX Parte I:** image8.png — conector principal GV300 de 16 pines, párrafo 281.
- **DOCX Parte VI:** image20.jpeg (antena), image21.png (conector GPS), image22.png (micrófono), image23.png (conductores rojo/dorado), image25.png (tabla MICP/AGND).
- **DOCX Parte VII:** image1.png e image2.png (ubicaciones de micrófono), image4.jpg (parlante), image5.png (cableado), image7.png (ubicación), image8.png (buzzer), image9.jpeg (temperatura), image10.jpeg (nivel de combustible).
- El medio image24 de Parte VI es duplicado del image8 de Parte I; se incorporó una sola copia. El recurso image6 de Parte VII no aparece entre medios únicos verificados y no se duplicará sin evidencia de diferencia.
- **Método:** script scripts/integrar_perifericos_m2.py verifica hash Git de los DOCX, SHA-256 de cada medio, dimensiones y formato; integra HTML/CSS y actualiza checkpoint/manifiesto en el mismo commit.
- El workflow ejecuta este integrador solo con el marcador [m2-peripherals-media-only] y mantiene [parity-only] para omitir los demás integradores productivos.


### Revisión previa de integrador
- Se contrastó el cierre de cada bloque 2.3.2–2.3.6 con la indentación real del HTML y se ajustó el localizador de inserción para no invadir el siguiente apartado.
- La hoja de estilos confirma que existen las variables --border, --surface y --muted utilizadas por la galería.
- El workflow compila el integrador con py_compile antes de ejecutarlo. La primera ejecución con el localizador anterior puede fallar; el commit de corrección vuelve a disparar el workflow con el script corregido.


### Ajustes posteriores a primera ejecución
- El primer intento llegó a la integración y falló por un espacio en blanco extra al final de CHANGESLOGS.md; no se generó commit ni se publicó ningún asset.
- Se corrigió la escritura del changelog para conservar una sola nueva línea final.
- Se ajustó el orden de las figuras de micrófono para seguir la secuencia fuente: micrófono, conductores, conector de 16 pines, tabla MICP/AGND y ubicaciones.


### Resultado de incorporación de figuras originales
- Se extrajeron y verificaron 14 medios originales desde DOCX Parte I, Parte VI y Parte VII; cada archivo conserva bytes fuente y SHA-256 registrado en Manifest_medios_MAN-CORR-C05.tsv.
- Se integraron en 2.3.2–2.3.6: antena y conector; micrófono, conductores, tabla MICP/AGND y dos ubicaciones; parlante, cableado y ubicación; buzzer; sensor de temperatura y sensor de nivel.
- El conector principal de 16 pines duplicado entre Partes I/VI se incorporó una sola vez. No se alteraron los documentos fuente.
- El botón de pánico conserva el orden corregido redondo → rectangular → empalme → instalado.
- CSS usa galerías responsive de dos columnas cuando hay ancho suficiente y una columna en móvil; imágenes con proporción original, sin recorte.
- Verificación automatizada de hashes, dimensiones, referencias HTML y colisiones: PASS. Prueba de render integrado pendiente.


### Estado tras la integración automatizada
- Workflow de extracción 47971849430: SUCCESS. El integrador ejecutó extracción, validación de hashes, inserción HTML/CSS, manifiesto y commit automático.
- Commit de implementación: 42c8df0f606bd3361d59c279a7de3c5b55d7352b.
- 14 archivos fuente añadidos, 6 galerías y 14 figuras referenciadas exactamente una vez.
- No se altera contenido técnico ni documentos DOCX/PDF.
- Falta QA visual integrado a 390/768/1366 px, verificación de la posición respecto al sticky y revisión de accesibilidad; C05 permanece abierta hasta completar estas pruebas.


### Cobertura de QA por cambios de recursos
- Se amplió el disparador de QA visual y HTML5 para incluir assets/images/**. Las modificaciones de imágenes ahora ejecutan las pruebas junto con los cambios de HTML/CSS.


### Ajuste de lint para validar APIs del navegador
- El run HTML5/ESLint detectó ResizeObserver como no definido en main.js. Es una API nativa del navegador y el código la utiliza correctamente.
- Se añadió ResizeObserver como global readonly en scripts/qa/eslint-manual.config.cjs. No se modifica JavaScript de producción.
- El workflow HTML5 se vuelve a ejecutar por el cambio del archivo de configuración.


### Resultado QA visual 315 — análisis de incidencias
- M2 en producción: viewports 320, 360, 390, 430, 768, 850, 1024 y 1440 px; en los ocho: HTTP 200, sin overflow, cero imágenes rotas y cero alt ausentes.
- Las únicas 8 incidencias etiquetadas M2 proceden de una aserción obsoleta que exigía iconos 34×34. Los recursos son 34×37 y el modifier M2 escala su ancho con clamp(34px,8vw,80px), conservando la proporción original 34:37.
- Se actualizó visual-manual.cjs para validar el tamaño responsive y la proporción 34:37, en vez de exigir 34×34.
- Las demás incidencias del informe corresponden a M4, M7 y M11 y no a las nuevas galerías M2; se registran para sus tareas específicas.
- Pendiente: repetir QA con la aserción corregida y confirmar que M2 queda sin incidencias.
