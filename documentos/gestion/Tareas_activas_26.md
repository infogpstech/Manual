# Tareas activas — continuación 26

Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
Base protegida: main (NO MODIFICAR).  
Fecha de registro: 2026-12-03.

## MAN-EDITORIAL-GPS-COMMANDS-001 — retirar programación interna de GPS
- **Estado:** COMPLETADA. M1–M10 sin comandos AT/APN/servidor/frecuencia SMS; Actions run 47135012339: 115/115 navegación, 67/67 responsive, axe 22 escaneos/0 violaciones; Pages 47135007485 SUCCESS.
- Retirar del manual el bloque «Configuración vía SMS (ejemplos estándar)» que incluye APN, servidor/IP y frecuencia con comandos AT.
- Alcance editorial: localizar el bloque exacto y cualquier instrucción equivalente de programación interna/consulta de información del dispositivo GPS; retirar únicamente contenido de configuración específica de modelos que no sea un procedimiento general aplicable a los distintos equipos.
- No retirar procedimientos generales de instalación, conexión, pruebas o puesta en servicio que sí correspondan al manual.
- No reemplazarlo por comandos genéricos ni inventar instrucciones universales.
- Aceptación: búsqueda completa del manual, diff acotado, sin ejemplos de programación AT o consulta interna de equipos GPS fuera de un anexo autorizado.

## MAN-MODULE-ST907-BACKUP-001 — módulo de instalación de GPS de respaldo
- **Estado:** FUENTE AUDITADA; redacción M11 pendiente de revisión técnica.
- Auditoría: `documentos/gestion/Auditoria_MAN-UX-ST907-JC371-SOURCES-001.md`; plan: `documentos/gestion/Plan_implementacion_MAN-UX-MODULE-ST907-001.md`.
- Fuente primaria: `documentos/fuentes/GPS Tracker ST.docx`; PDF homónimo para cotejo visual/paginación. Evitar duplicar contenido entre ambos formatos.
- Crear módulo adicional para instalación de unidad secundaria de respaldo a bordo junto con la unidad principal.
- Requisito explícito del responsable: el ST-907 no debe instalarse cerca de la unidad GPS principal; debe contar con una fuente de alimentación constante, segura y alejada de la unidad GPS principal.
- Contrastar cada dato específico del ST-907 con la documentación del fabricante. Si el documento no respalda una ubicación, alimentación o conexión concreta, registrar la ambigüedad y no inventar pasos, pines, colores ni parámetros.
- Evitar repetir el procedimiento común de instalación principal; enlazar a la sección existente cuando corresponda.
- Aceptación: módulo autónomo, sin duplicación de pasos comunes, referencias verificables a fuente y revisión de imágenes/diagramas con hashes para evitar duplicados.

## MAN-MODULE-JC371-DASHCAM-001 — módulo de instalación de Dashcam JC371
- **Estado:** FUENTE AUDITADA; redacción M12 pendiente de resolver discrepancia de ubicación.
- Auditoría: `documentos/gestion/Auditoria_MAN-UX-ST907-JC371-SOURCES-001.md`; plan: `documentos/gestion/Plan_implementacion_MAN-UX-MODULE-JC371-001.md`.
- Fuente primaria: `documentos/fuentes/Dashcam_JC371_Manual_v2.docx`; PDF homónimo para cotejo visual/paginación. Evitar duplicar contenido entre formatos.
- Crear módulo adicional de instalación de la cámara Dashcam JC371.
- Incluir únicamente especificaciones, conexiones, ubicaciones, pasos, advertencias y figuras respaldadas por la fuente. No extrapolar instrucciones entre modelos.
- Evitar repetir procedimientos generales del manual; referenciar secciones existentes.
- Aceptación: módulo verificable contra fuente, imágenes pertinentes sin duplicados y referencias trazables.

## MAN-IMG-SIZE-ALIGN-001 — normalizar dimensiones de cuatro infografías
- **Estado:** IMPLEMENTADA; QA Chromium responsive pendiente. Se unifican los límites de las cuatro infografías con el formulario de referencia, sin modificar los archivos raster.
- Igualar las dimensiones de presentación/archivo de las imágenes indicadas al tamaño de referencia `m1_inspeccion_de_vehiculo_5.png`, según se determine mediante inspección de metadatos y uso actual:
  - `m3_aseguramiento_area_trabajo.webp`
  - `m3_procedimiento_recepcion_vehiculo.webp`
  - `m3_protocolo_inspeccion_visual_interior.webp`
  - `m3_identificacion_vehiculo.webp`
- Preservar proporción, nitidez y contenido; no estirar ni recortar. Distinguir dimensiones nativas del archivo y dimensiones CSS renderizadas.

## MAN-IMG-FORM-REPLACE-001 — unificar formulario de orden de trabajo
- **Estado:** IMPLEMENTADA; ajuste de aserción QA aplicado; repetir Chromium. Run 47137406802 detectó que el test incluía el ejemplo distinto image4 por compartir clase CSS; producción mantiene una única fuente WebP canónica. M3 §3.1.2 usa una sola presentación WebP canónica con enlace ampliado; se retira la segunda presentación duplicada. PNG antiguo conservado sin referencias M1–M10.
- `m1_inspeccion_de_vehiculo_5.png` y `m3_formato_orden_trabajo_recepcion.webp` representan la misma imagen.
- Sustituir la referencia/archivo de M1 por `m3_formato_orden_trabajo_recepcion.webp`, conservando las dimensiones actuales de presentación del recurso que ocupa el lugar de `m1_inspeccion_de_vehiculo_5.png`.
- Mantener una sola fuente visual canónica; eliminar referencias duplicadas, no el archivo original hasta confirmar que no tiene otros consumidores. Actualizar alt si corresponde sin alterar el significado.

## MAN-IMG-HEIGHT-001 — igualar altura de dos imágenes
- **Estado:** PRUEBA AUTOMATIZADA AÑADIDA; Chromium pendiente. Se exige altura exacta 120 px escritorio y 100 px móvil para las tres imágenes; no se agrega CSS redundante.
- Igualar la altura de:
  - `m3_giro_llave_y_testigos.webp`
  - `m1_inspeccion_de_vehiculo_7.png`
- Referencia: altura nativa/renderizada de `m3_pedal_freno_arranque.webp`, que debe medirse antes de cambiar.
- Preservar proporciones; ajustar dimensiones de presentación o el archivo solo si la auditoría determina que es necesario.

## MAN-REMOTE-ICON-COPY-001 — retirar frase redundante de lock/unlock
- **Estado:** IMPLEMENTADA; QA Chromium pendiente. Se elimina únicamente el párrafo redundante en M3 §3.1.7; iconos y menciones operativas de M4/M7 permanecen.
- Retirar exclusivamente la frase: «Referencia del control remoto: cierre de seguros Icono del botón de cierre de seguros (lock) y apertura de seguros Icono del botón de apertura de seguros (unlock).»
- No modificar las demás frases, instrucciones, iconos ni referencias donde aparezcan lock/unlock.
- Aceptación: búsqueda textual y diff que demuestren la eliminación de esa frase exacta y preservación de las demás menciones.

## MAN-IMG-PAIR-001 — alinear imágenes 21 y 22 en horizontal
- **Estado:** IMPLEMENTADA; QA Chromium pendiente. M3 §3.1.8.1 envuelve ambas imágenes en una región horizontal accesible con scroll interno móvil; altura de 260 px preservada.
- Mostrar `m1_inspeccion_de_vehiculo_21.png` y `m1_inspeccion_de_vehiculo_22.png` una al lado de la otra.
- No reducir el tamaño actual de las imágenes. Mantener sus dimensiones actuales; si el contenedor no permite el ancho, ajustar solo el layout/contenedor o permitir desplazamiento horizontal accesible en móvil, sin escalar las imágenes hacia abajo.
- Aceptación: comparación visual y medidas a 390 px y escritorio, sin overflow de página ni pérdida de legibilidad.

## Orden y dependencias
1. Finalizar la tarea activa MAN-UX-SOURCE-EXTRACT-TRIGGER-001: corregir el integrador de seguridad/encendido que actualmente bloquea Actions; conseguir extracción y artefactos verificables.
2. Con los artefactos, revisar DOCX/PDF de ST-907 y JC371, extraer textos e imágenes una sola vez por hash, crear auditoría de fuente y planes separados para cada módulo.
3. Ejecutar la auditoría global de texto GPS y localizar las imágenes/leyendas existentes; respaldar los archivos afectados.
4. Auditar dimensiones, consumidores y layout de imágenes; implementar cada corrección de forma independiente y probar.
5. Code Review, Chromium responsive, navegación/teclado, axe y Pages según workflows disponibles; actualizar checkpoint/changelog en cada commit.

## Restricciones generales
- No modificar `main`.
- No incluir comandos AT, APN, servidor/IP, frecuencias ni consultas internas como procedimiento general.
- No duplicar contenido entre DOCX/PDF ni dentro de módulos ya existentes.
- No inventar especificaciones OEM ni instrucciones de alimentación/conexión para el ST-907 o JC371.
- No eliminar assets mientras existan referencias o consumidores.
- Cada commit debe incluir checkpoint actualizado y registro de cambios.
