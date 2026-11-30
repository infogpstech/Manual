# Plan de implementación P4 — Normalización visual y auditoría de imágenes

## Tarea
MAN-UX-005 — Normalizar presentación de imágenes técnicas en los diez módulos.

## Objetivo visual
Las imágenes técnicas deben acompañar el texto al que pertenecen, permitir lectura del texto alrededor y conservar suficiente detalle. Las imágenes horizontales no deben expandirse a todo el ancho del documento ni quedar reducidas a una franja baja.

## Reglas propuestas para mockup
- Mantener relación de aspecto original: `width:auto; height:auto; object-fit:contain`.
- Altura máxima global inicial a evaluar: 340 px en escritorio y 280 px en móvil; no deformar la imagen.
- Ancho automático limitado por el contenedor y un máximo relativo aproximado de 48% del ancho de lectura en escritorio.
- Figura alineada al lado del texto con margen de separación; el texto puede fluir alrededor sin superponerse.
- Imágenes consecutivas que forman una secuencia deben agruparse o alternar distribución, evitando una columna de flotantes sin contexto.
- En pantallas estrechas, las figuras pasan al flujo normal y ocupan el ancho disponible con altura máxima móvil suficiente.
- Excluir `.warning-icon` y otros iconos funcionales.
- No añadir leyendas inventadas ni alterar el contenido técnico.

## Fase A — Auditoría visual y mockup
1. Inventariar imágenes y módulos; distinguir figuras técnicas, advertencias, diagramas y secuencias.
2. Crear mockup HTML de inspección que cargue los archivos reales de los diez módulos y muestre cada imagen con su encabezado/contexto inmediato.
3. Presentar alternativas de composición: texto con imagen flotante, figura centrada para diagramas densos y secuencia agrupada para pasos.
4. Revisar módulo por módulo: posición, tamaño, orientación, contexto, duplicados y legibilidad.
5. Registrar incidencias en Auditoría.md antes de tocar estilos o contenido productivo.

## Fase B — Implementación
1. Respaldar CSS y HTML afectados antes de editar.
2. Normalizar reglas globales de imágenes con clases semánticas, sin afectar iconos ni videos.
3. Añadir tratamiento de secuencias consecutivas y modo de figura centrada cuando el contenido requiera ancho de lectura.
4. Aplicar distribución responsive: flujo de texto alrededor en escritorio; apilado ordenado en móvil.
5. Ajustar únicamente las ubicaciones que la auditoría identifique como descontextualizadas.

## Fase C — Verificación
- Comparar cada archivo con su respaldo y revisar alcance de cambios.
- Code Review: blocking / non-blocking / nitpicks.
- Validar proporción, altura, ancho, texto alrededor, secuencias y excepciones.
- Revisar diez módulos y todos los activos técnicos en el mockup.
- Prueba visual de escritorio y móvil; si no se ejecuta navegador real, dejar constancia y no declarar aceptación visual completa.
- Registrar resultados en Auditoría.md, CHANGESLOGS.md, Tareas_activas.md y checkpoint.

## Criterios de aceptación
1. Todas las imágenes técnicas mantienen proporción.
2. Altura máxima consistente, sin imágenes horizontales de ancho completo.
3. La altura mínima visual no vuelve ilegibles los detalles.
4. El texto rodea la imagen en escritorio cuando la composición lo permite.
5. Grupos de pasos mantienen secuencia y no se dispersan.
6. Móvil no presenta columnas flotantes estrechas ni desbordamientos.
7. Iconos de advertencia mantienen su tamaño original.
8. No se altera ni elimina contenido técnico.


## Resultado de implementación inicial — 2026-11-30
- Mockup creado: `documentos/gestion/mockups/auditoria_visual_imagenes.html`.
- Inventario confirmado: 79 figuras técnicas + 10 iconos warning; los 80 archivos de imagen referenciados existen en `assets/images/`.
- Reglas CSS añadidas al final de `assets/css/style.css`: max-height 340 px escritorio / 280 px móvil, ancho y alto automáticos, object-fit contain, max-width 56% para figura flotante en pantallas amplias; entre 851–1100 px las figuras se centran para evitar que el espacio de lectura reduzca demasiado su tamaño; en móvil se apilan.
- Nuevo `assets/js/image-layout.js`: figuras individuales flotan alternando izquierda/derecha; grupos de figuras consecutivas se agrupan y conservan secuencia. Se excluyen iconos warning porque no están dentro de `.img-container`.
- Los diez módulos cargan el nuevo script. No se modificaron textos ni archivos de imagen.
- Se inspeccionaron muestras reales de módulos 2, 3, 4 y 7; se identificaron rótulos embebidos en algunas imágenes del módulo 2 para revisión editorial separada.
- **Estado de aceptación:** implementación estática hecha; falta recorrer el mockup completo en navegador y verificar el resultado visual de cada imagen.


## Code Review y comparación con respaldos
- Revisión estática favorable: sintaxis de image-layout.js y script del mockup validada; CSS con balance de llaves; diez páginas cargan el script; todos los contenedores de imágenes técnicos se encuentran dentro de .img-container.
- Comparación: CSS original conservado como prefijo y diez HTML modificados únicamente con la nueva referencia al script. Respaldos íntegros disponibles.
- Incidencia editorial no bloqueante: algunos archivos contienen rótulos embebidos («IMAGEN 3», «IMAGEN B1», «Imagen C1»). Revisar fuente antes de reemplazar o editar.
- Pendiente de aceptación: recorrer mockup y validar visualmente cada imagen en navegador real; ejecutar pruebas escritorio/móvil y revisar posición contextual.


## Ampliación del plan — Auditoría de correspondencia editorial por imagen

La revisión de MAN-UX-005 se amplía para validar no solo el aspecto visual, sino la fidelidad entre cada imagen, el texto que la explica y el documento fuente.

### Protocolo obligatorio por imagen
1. Registrar módulo, tema, posición actual, nombre de archivo y texto inmediatamente anterior y posterior.
2. Identificar qué representa visualmente la imagen (equipo, conector, herramienta, paso, esquema, advertencia o ejemplo).
3. Localizar en el manual fuente el apartado y paso equivalente. Comparar etiquetas, modelos, colores, pines, secuencias y cualquier dato técnico visible.
4. Clasificar: correcta; ubicación incorrecta; imagen no correspondiente; secuencia incompleta/desordenada; fuente insuficiente para verificar; o requiere revisión técnica.
5. Corregir solo con evidencia suficiente. Conservar respaldo y registrar antes/después.
6. Volver a comprobar que el flujo de lectura y la secuencia no se hayan alterado.

### Fases de auditoría
- Fase 1 — Sistemas GPS (módulo 2): inventario y cotejo de cada figura de equipos, conectores, pinout y botón de pánico. Detectar y corregir imágenes fuera de su apartado.
- Fase 2 — Preparación (módulo 3): cotejar formularios, recepción del vehículo, batería, herramientas y secuencias de inspección.
- Fase 3 — Instalación y seguridad (módulos 4 y 5): cotejar empalmes, terminales, materiales, herramientas, prevención de cortocircuitos y desmontaje.
- Fase 4 — Señales y relés (módulo 7): cotejar diagramas de relés, configuración estándar, variante Mitsubishi L200 y aplicaciones en motocicletas.
- Fase 5 — Módulos sin figuras técnicas (1, 6, 8, 9 y 10): confirmar que no haya imágenes omitidas, desplazadas o mal clasificadas.
- Fase 6 — Validación transversal: revisar 79 figuras, agrupaciones, dimensiones, lectura móvil y desktop; cerrar incidencias.

### Restricción de evidencia de fuente
documentos/fuentes/Manual Borrador.pdf está presente (13,957,866 bytes), pero el conector de GitHub devuelve contenido vacío al solicitarlo como base64 y no permite extraer su texto o páginas en esta sesión. manual_incompleto.pdf mide 1 byte y no es una fuente legible. Hasta que el PDF principal pueda inspeccionarse, las decisiones basadas en contenido se etiquetarán como verificación estructural/visual del HTML, no como cotejo confirmado con el PDF. No se inventarán correspondencias con la fuente.

### Resultado Fase 1 — Módulo 2 (revisión visual de las 13 figuras técnicas)
- Se revisaron las figuras de equipos descontinuados, modelos en uso, conector/pinout GV300, GV58LAU, GV75W y botón de pánico.
- Corrección 1: el conector GV300 de 16 pines (archivo m1_modelos_de_gps_y_sus_funciones_5.png) estaba junto al bloque GV75W; se reubicó al apartado GV300.
- Corrección 2: la fotografía del empalme del botón de pánico (m2_boton_de_panico_3.png) estaba agrupada con ejemplos de ubicación física; se movió junto a la explicación de cableado.
- Las figuras restantes mantienen una relación visual coherente con el texto inmediato, según inspección del HTML y de los archivos gráficos. Esto no sustituye la comparación con el PDF original, que continúa bloqueada por la lectura binaria.
- La revisión responsive y el cotejo literal de etiquetas/datos del PDF quedan pendientes.

### Resultado Fase 2 — Módulo 3 (preparación y recepción)
- Se inspeccionaron las 19 figuras técnicas referenciadas y su contexto HTML. Se visualizaron los recursos accesibles; dos imágenes exteriores (archivos 21 y 22) no entregaron contenido en la respuesta base64 del conector, por lo que su integridad visual queda pendiente, sin presumir que estén dañadas.
- Hallazgo: m1_inspeccion_de_vehiculo_7.png muestra el diagrama de posiciones de ignición LOCK/ACC/IGN/START. Estaba después del comienzo de la sección de identificación del voltaje y de la explicación de baterías en serie, separada del procedimiento de encendido que la cita como Imagen C1.
- Corrección: se trasladó el diagrama inmediatamente antes del encabezado “III. Identificación del Voltaje de operación”, junto al cierre del procedimiento de encendido.
- Las imágenes de materiales/consumibles, terminales, formularios, baterías en serie/paralelo, relé, testigos, funciones eléctricas, inspección interior/exterior y comunicación con el cliente mantienen una relación temática plausible con sus secciones.
- Fuentes consultadas para contraste contextual: archivo de biblioteca “Modulo 1.pdf” (texto extraído, secciones de recepción, procedimiento de encendido y voltaje) y presentaciones del Módulo 1. El DOCX mencionado no aparece en el árbol Git del repositorio ni en el listado de archivos DOC/DOCX de la biblioteca accesible en esta sesión; el cotejo documental completo queda pendiente de localizar ese archivo.
- No se considera cerrada la revisión responsive ni la validación de los dos archivos de imagen que no pudieron visualizarse.

### Hallazgos preliminares — Fase 3 (módulos 4 y 5)
- Módulo 4: diagrama de relé para motocicleta estaba mal ubicado dentro de la explicación del empalme Wester Short. Se trasladó al módulo 7, sección “Relay para algunos modelos de motocicletas”, junto al texto que explica su configuración. Se dividió el bloque de texto para que el diagrama quede entre la descripción del caso y su funcionamiento.
- Módulo 5: la lámina de puntas de desarmador estaba desplazada debajo de la explicación del probador de línea. Se reubicó en el apartado “Desarmadores”.
- La fase 3 continúa: faltan cotejar visualmente el resto de figuras, confirmar secuencias y verificar contra el documento fuente.

- Hallazgo adicional módulo 4: m2_empalmes_2.png muestra el interruptor corta corriente de motocicleta y también estaba ubicado junto a la secuencia Wester Short. Se trasladó al módulo 7, junto al diagrama de relé para motocicletas. La imagen 3 de la misma serie no pudo visualizarse desde el conector y queda pendiente de identificación; no se reubicó por suposición.

## Auditoría complementaria — revisión estática y visual de fase 3 — 2026-11-30

### Resultados adicionales
- Inventario actualizado tras los traslados entre módulos: módulo 4 = 15 figuras técnicas + 1 warning; módulo 7 = 7 figuras técnicas. Total general = 79 figuras técnicas + 10 warnings.
- Se confirmó que las 89 etiquetas img de los módulos carecen de atributo alt. Las 79 figuras técnicas requieren descripciones alternativas específicas; los 10 iconos warning deben clasificarse como decorativos o informativos según su función y marcarse correctamente.
- Se detectó marcado inválido en módulo 5: la imagen de puntas de desarmador se insertó dentro de un h4 abierto para “Probador de línea”. Debe quedar como figura hermana del encabezado y asociada al apartado “Desarmadores”.
- Se detectó un bloque de imagen dentro de un párrafo en módulo 3 (Imagen C1); normalizar la estructura para no depender del autocierre del parser HTML.
- Se inspeccionaron visualmente 22 activos gráficos accesibles. Tres archivos grandes no pudieron recuperarse íntegros desde el conector: m2_empalmes_3.png, m2_empalmes_6.png y m2_configuracion_del_relee_4.png.
- Los 80 nombres de imagen únicos referenciados por los módulos existen en el árbol; no se detectaron rutas locales de imagen rotas.
- Los tres scripts JavaScript compilan en V8 y el CSS tiene balance de llaves correcto.

### Tareas pendientes de esta fase
1. Obtener una copia local íntegra del repositorio o los tres archivos binarios pendientes.
2. Terminar la inspección individual de las 79 figuras y su contexto; no inferir contenido por el nombre del archivo.
3. Cotejar las figuras con Manual Borrador.pdf cuando la fuente sea legible.
4. Corregir el marcado de módulo 5 y módulo 3 después de conservar el contenido exacto previo como respaldo.
5. Añadir textos alternativos descriptivos a las figuras técnicas y alt vacío a iconos puramente decorativos; confirmar cada descripción contra la imagen.
6. Ejecutar navegador real en escritorio y móvil, obtener capturas por módulo y revisar desbordamientos, legibilidad y secuencias.
7. Actualizar inventario, repetir Code Review y comparar contra respaldos antes de cerrar MAN-UX-005.

### Restricción de aceptación
La revisión estática favorable no equivale a aceptación visual. La tarea permanece en curso hasta completar la inspección de las 79 figuras, la verificación responsive en navegador y el cotejo de fuente disponible.

## Resultado de inspección ampliada por módulos — 2026-11-30
- Módulo 3: 17/19 figuras inspeccionadas; dos imágenes exteriores no recuperables desde el conector.
- Módulo 4: 10/15 figuras inspeccionadas; cinco archivos de terminales/empalmes no recuperables.
- Módulo 5: 25/25 figuras técnicas inspeccionadas. Se detectó posible descontextualización de m2_prevencion_de_corto_circuito_4.png (tablero con testigos en una sección de uso de destornillador); no mover hasta cotejar fuente.
- Módulo 7: 6/7 figuras inspeccionadas; el diagrama grande de la variante L200 no se pudo recuperar.
- Módulo 2: 13/13 figuras según checkpoint previo.
- Total acumulado: 71/79 figuras técnicas inspeccionadas; ocho pendientes por respuesta binaria vacía.

### Correcciones puntuales
- módulo 5: imagen de puntas de desarmador reubicada como figura independiente entre el texto de Desarmadores y el encabezado Probador de línea; alt descriptivo añadido.
- módulo 3: figura Imagen C1 separada del párrafo; alt descriptivo añadido.
- Respaldo por historial Git: blobs anteriores c3ab62424332dba2f2ef5c27b9b1c97ee44aa20e (módulo 5) y 6ac15680cdbde80e52c724e8462148353f04775a (módulo 3).

### Validación posterior
- JavaScript: 3/3 compilaciones correctas.
- CSS: balance de llaves correcto.
- Imágenes: 89 etiquetas; 87 aún sin alt; cero referencias de imagen rotas.
- El navegador real no se pudo ejecutar debido a la ausencia de copia local del repositorio y fallo DNS al intentar clonar GitHub. No se generaron capturas ni se aprueba responsive.

## Fase complementaria — texto alternativo de imágenes
1. Añadir descripciones específicas a las 71 figuras verificadas visualmente, describiendo el contenido observable sin inferir datos no visibles.
2. Marcar los 10 iconos warning como decorativos con alt vacío, dado que el texto adyacente comunica el mensaje.
3. Mantener pendientes las ocho figuras que no pudieron recuperarse; no inventar descripciones a partir del nombre del archivo.
4. Confirmar que cada cambio se limite a atributos alt y que las rutas y el orden no varíen.
5. Repetir inventario de 89 etiquetas, conteo de alt, rutas y Code Review.

## Resultado de fase de texto alternativo — 2026-11-30
- 71 figuras técnicas verificadas visualmente recibieron alt descriptivo específico.
- 10 iconos warning recibieron alt vacío por ser decorativos y contar con texto adyacente.
- Ocho figuras permanecen sin alt por falta de inspección visual: dos del módulo 3, cinco del módulo 4 y una del módulo 7.
- Siete módulos actualizados; módulos 6, 8 y 10 no contienen imágenes.
- Comparación contra blobs previos: tras retirar los atributos alt de ambas versiones, el contenido restante de cada HTML es idéntico.
- Resultado estático: 89 etiquetas img; 71 descriptivas, 10 vacías, 8 pendientes; JavaScript 3/3 compilado; CSS balanceado; cero rutas de imagen rotas.
- No equivale a validación responsive; navegador real y capturas siguen pendientes.

## Cotejo con fuentes auxiliares y respaldo — 2026-11-30
- Se revisaron el PDF “Modulo 1.pdf” y dos presentaciones de recepción/preinstalación. La revisión confirmó correspondencias de imágenes y secuencia en los apartados de testigos, funciones eléctricas, baterías y voltaje.
- La página de inspección exterior confirma el tema de las imágenes de carrocería, pero no la correspondencia binaria exacta de los dos archivos pendientes.
- No se resolvió la ubicación de m2_prevencion_de_corto_circuito_4.png; sigue pendiente cotejarla con el manual maestro.
- Se crearon siete respaldos exactos en respaldo_MAN-UX-006 y se compararon contra los blobs previos: 7/7 exactos.
- El PDF maestro “Manual Borrador.pdf” y las fuentes de los módulos 4, 5 y 7 siguen pendientes de cotejo.
