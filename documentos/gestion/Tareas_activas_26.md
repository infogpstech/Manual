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
- **Estado:** IMPLEMENTADO; QA de navegador, revisión técnica final y Pages pendientes.
- Auditoría: `documentos/gestion/Auditoria_MAN-UX-ST907-JC371-SOURCES-001.md`; plan: `documentos/gestion/Plan_implementacion_MAN-UX-MODULE-ST907-001.md`.
- Fuente primaria: `documentos/fuentes/GPS Tracker ST.docx`; PDF homónimo para cotejo visual/paginación. Evitar duplicar contenido entre ambos formatos.
- Crear módulo adicional para instalación de unidad secundaria de respaldo a bordo junto con la unidad principal.
- Requisito explícito del responsable: el ST-907 no debe instalarse cerca de la unidad GPS principal; debe contar con una fuente de alimentación constante, segura y alejada de la unidad GPS principal.
- Contrastar cada dato específico del ST-907 con la documentación del fabricante. Si el documento no respalda una ubicación, alimentación o conexión concreta, registrar la ambigüedad y no inventar pasos, pines, colores ni parámetros.
- Evitar repetir el procedimiento común de instalación principal; enlazar a la sección existente cuando corresponda.
- Aceptación: módulo autónomo, sin duplicación de pasos comunes, referencias verificables a fuente y revisión de imágenes/diagramas con hashes para evitar duplicados.
- Implementación inicial: `modulos/modulo11.html`; se incorporan alcance CrediQ, separación física, tabla de pines, prefijo R2 y validación exclusiva de ubicación. Referencias PDF originales en páginas 1–2.
- Navegación y QA ampliados a M11; commits de implementación y seguimiento registrados en `checkpoint.md`. No marcar completada hasta PASS de Chromium, navegación, axe y Pages.

## MAN-MODULE-JC371-DASHCAM-001 — módulo de instalación de Dashcam JC371
- **Estado:** FUENTE AUDITADA; redacción M12 pendiente de resolver discrepancia de ubicación.
- Auditoría: `documentos/gestion/Auditoria_MAN-UX-ST907-JC371-SOURCES-001.md`; plan: `documentos/gestion/Plan_implementacion_MAN-UX-MODULE-JC371-001.md`.
- Fuente primaria: `documentos/fuentes/Dashcam_JC371_Manual_v2.docx`; PDF homónimo para cotejo visual/paginación. Evitar duplicar contenido entre formatos.
- Crear módulo adicional de instalación de la cámara Dashcam JC371.
- Incluir únicamente especificaciones, conexiones, ubicaciones, pasos, advertencias y figuras respaldadas por la fuente. No extrapolar instrucciones entre modelos.
- Evitar repetir procedimientos generales del manual; referenciar secciones existentes.
- Aceptación: módulo verificable contra fuente, imágenes pertinentes sin duplicados y referencias trazables.

## MAN-IMG-SIZE-ALIGN-001 — normalizar dimensiones de cuatro infografías
- **Estado:** COMPLETADA. Actions run 47138604866: M3 390/1366, las cuatro infografías cargan y comparten límites del formulario; proporciones y archivos raster intactos. QA responsive 67/67 PASS.
- Igualar las dimensiones de presentación/archivo de las imágenes indicadas al tamaño de referencia `m1_inspeccion_de_vehiculo_5.png`, según se determine mediante inspección de metadatos y uso actual:
  - `m3_aseguramiento_area_trabajo.webp`
  - `m3_procedimiento_recepcion_vehiculo.webp`
  - `m3_protocolo_inspeccion_visual_interior.webp`
  - `m3_identificacion_vehiculo.webp`
- Preservar proporción, nitidez y contenido; no estirar ni recortar. Distinguir dimensiones nativas del archivo y dimensiones CSS renderizadas.

## MAN-IMG-FORM-REPLACE-001 — unificar formulario de orden de trabajo
- **Estado:** COMPLETADA. Run 47138604866 confirma una única imagen WebP canónica cargada, enlace ampliado visible y seguro; el PNG histórico no tiene referencias M1–M10 y se conserva. El test se ajustó para no confundir image4, que es otro ejemplo.
- `m1_inspeccion_de_vehiculo_5.png` y `m3_formato_orden_trabajo_recepcion.webp` representan la misma imagen.
- Sustituir la referencia/archivo de M1 por `m3_formato_orden_trabajo_recepcion.webp`, conservando las dimensiones actuales de presentación del recurso que ocupa el lugar de `m1_inspeccion_de_vehiculo_5.png`.
- Mantener una sola fuente visual canónica; eliminar referencias duplicadas, no el archivo original hasta confirmar que no tiene otros consumidores. Actualizar alt si corresponde sin alterar el significado.

## MAN-IMG-HEIGHT-001 — igualar altura de dos imágenes
- **Estado:** COMPLETADA. Run 47138604866 verifica las tres imágenes a 120 px escritorio y 100 px móvil; no se agregó CSS redundante.
- Igualar la altura de:
  - `m3_giro_llave_y_testigos.webp`
  - `m1_inspeccion_de_vehiculo_7.png`
- Referencia: altura nativa/renderizada de `m3_pedal_freno_arranque.webp`, que debe medirse antes de cambiar.
- Preservar proporciones; ajustar dimensiones de presentación o el archivo solo si la auditoría determina que es necesario.

## MAN-REMOTE-ICON-COPY-001 — retirar frase redundante de lock/unlock
- **Estado:** COMPLETADA. Run 47138604866 confirma 0 apariciones del párrafo redundante en M3; M4/M7 conservan sus referencias operativas lock/unlock.
- Retirar exclusivamente la frase: «Referencia del control remoto: cierre de seguros Icono del botón de cierre de seguros (lock) y apertura de seguros Icono del botón de apertura de seguros (unlock).»
- No modificar las demás frases, instrucciones, iconos ni referencias donde aparezcan lock/unlock.
- Aceptación: búsqueda textual y diff que demuestren la eliminación de esa frase exacta y preservación de las demás menciones.

## MAN-IMG-PAIR-001 — alinear imágenes 21 y 22 en horizontal
- **Estado:** COMPLETADA. Run 47139830559: 67/67 PASS; aviso móvil visible, aria-describedby y región desplazable con 2 imágenes cargadas a 260px, fila única, scroll interno 812/308px y documento sin overflow. En escritorio el aviso queda oculto.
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



## MAN-IMG-HORIZONTAL-GROUPS-002 — normalizar alineación horizontal de imágenes en todos los módulos
- **Estado:** AUDITADA; implementación global y pruebas responsive en curso.
- En M7, alinear horizontalmente:
  - `m2_configuracion_del_relee_1.png`
  - `m2_configuracion_del_relee_2.png`
  - `m2_configuracion_del_relee_4.png`
  - `m2_configuracion_del_relee_5.png`
  - `m2_empalmes_1.png`
  - `m2_empalmes_2.png`
- Las imágenes de un mismo grupo/tema deben mostrarse lado a lado, no apiladas verticalmente por defecto.
- Únicas excepciones autorizadas para disposición vertical: infografías, órdenes de instalación y órdenes de trabajo. No convertir automáticamente imágenes de pasos independientes en galerías si el contexto no lo justifica.
- Auditar M1–M10, estilos compartidos y scripts de clasificación/layout para detectar otros grupos de imágenes que estén apilados y no cumplan esta regla.
- Mantener tamaño legible y proporción; en móvil, si no caben sin reducir, usar desplazamiento horizontal interno accesible, sin provocar overflow del documento.
- Aceptación: inventario de todas las imágenes y grupos; justificar excepciones verticales; pruebas visuales a 390px y escritorio; todas las imágenes cargan, sin overflow, sin cambios de contenido ni duplicación.
- Cada commit debe actualizar checkpoint y changelog. No modificar `main`.



### MAN-IMG-HORIZONTAL-GROUPS-002 — corrección de instrumentación QA
- 2026-12-03: el bloque productivo calculaba `imageSequences`, pero omitía esa propiedad del objeto `metrics` retornado. Las aserciones la consultaban y provocaban excepciones/FALSE FAIL en M1–M10, ambos viewports.
- Corrección: incluir `imageSequences` en el retorno de métricas productivas. Se mantienen intactos los criterios de aceptación; no se modifica el código visual. Pendiente repetir Chromium/Actions y revisar artefactos antes de cerrar.


## MAN-DRAFT-INGEST-001 — incorporar el manual borrador completo sin duplicaciones
- **Estado:** EN EJECUCIÓN; fuentes localizadas, M8 ampliado con diagnóstico de descarga y revisión de cobertura en curso.
- **Fuentes canónicas localizadas en el repositorio:** `documentos/fuentes/Manual Borrador.pdf` y `Manual Borrador_parte I.docx` a `Manual Borrador_parte VII.docx`. Los siete DOCX son la fuente prioritaria de texto y contexto; el PDF se utiliza para cotejar paginación y elementos visuales. No volver a solicitar estos archivos al usuario.
- **Extracción verificable:** GitHub Actions run `47132772301` SUCCESS, commit de extracción `e510c262b85e269b15b4897d55941c81cd39acf3`. Artefactos vigentes: `fuentes-texto-trazabilidad` ID `15739955147` (TXT de las siete partes, PDF, `docx_image_context.tsv`, `inventario_medios_fuentes.tsv`, `web_assets_manifest.tsv` y `word_html_parity.tsv`) y `fuentes-extraidas` ID `15738585405` (medios originales y páginas PDF). Ambos con expiración registrada para 2026-12-08.
- **Paridad inicial:** `word_html_parity.tsv` contiene 1,650 bloques de las siete partes: 338 PROBABLEMENTE_PRESENTE, 77 EXACTO, 499 REVISAR_PARAFRASIS y 735 POSIBLE_OMISION. Estos estados son candidatos automáticos, no decisiones editoriales; cada posible omisión debe contrastarse con el módulo y el contexto para evitar duplicados o incorporar instrucciones no validadas.
- **Criterio técnico:** conservar DOCX como fuente primaria y PDF como cotejo; deduplicar medios por SHA-256 y similitud perceptual. No asumir que un candidato de baja similitud es una omisión real.
- **Testigos del tablero compactados:** desde `Manual Borrador_parte II.docx_media/image25.png` se genera `assets/images/m3_testigos_tablero_compacto.webp` (560×248), con los siete símbolos conservados y cada icono reducido a una escala legible. M3 sustituye la lámina original por esta versión compacta; la lista textual permanece. El recorte intermedio `check_engine_icon.webp` se retiró al adoptar la composición completa. Commits finales: `4ea9075e4526c013d906962ad38e29384a91d086` (primera versión asset), `1d5147113615f818aef96de33d9a2ea2c138965d` (corrección de etiquetas y espaciado del asset), `0a458e63a6b20f6065fea5851313d82deb073102` (M3), `c5c49bd1ec07db4d75c8f3416d5b9c0c7166ee86` (CSS), `cf1afb8997e5674b070bb3d0a5c116d82ecb18e6` (retirada del recorte intermedio).
- **Smart Key aclarado:** en el DOCX parte II, dos pulsaciones sin pedales colocan el sistema en modo ignición para revisar testigos; una pulsación con freno y embrague (si aplica) arranca el motor. Son estados distintos, no una contradicción. La parte V también describe dos pulsaciones sin pedales para una prueba específica de la línea de bomba; no confundirla con el arranque. M3 incorpora esta distinción con nota de confirmar el procedimiento del fabricante (commit `093683112011a86ce58c3d70e1d977a6c8febd66`).
- **Implementación previa:** commit M3 `9df446f4e71c3b7120344529110ef75a49db89a6` añade una lista textual accesible de los testigos y el criterio de registro sin diagnóstico. Revisar esa implementación frente a la fuente completa y conservarla solo si no duplica contenido.
- **Implementación adicional:** commit M8 `1d46bad5296bfcc0a906d956720c372f45cb90f8` añade 8.4 con análisis de consumo del GPS, batería interna, ejemplo de 0,58 mA, comparación de consumo parasitario, referencias de tensión de batería y revisión del alternador. Los ejemplos quedan expresamente identificados como orientativos y no como especificaciones universales; se incorporan advertencias de medición segura.
- **Implementación adicional M9:** commit `f2285c844a4df4ec9ea39bfef8bd2e5a7e4171a3` añade la relación preventiva de modelos con restricción de bloqueo remoto (Chevrolet, Ford, Mazda, Chery y Deepal), con evaluación individual por año/versión y alternativa de ubicación GPS si es compatible.
- **Implementación adicional M9:** commit `f2285c844a4df4ec9ea39bfef8bd2e5a7e4171a3` añade la relación preventiva de modelos con restricción de bloqueo remoto (Chevrolet, Ford, Mazda, Chery y Deepal), con evaluación individual por año/versión y alternativa de ubicación GPS si es compatible.
- **Implementación adicional M2:** commits `724bff5390e63b3dbc42245d7bee5795c65f7c71` y `e24531b682515ba3996d6e3a732e659cd0b19d8d` añaden confidencialidad/uso autorizado y criterios de ubicación y fijación del micrófono. Commit `a248fa9c87244dbc586abd3111e6aa03859156ac` añade referencias de pinout de parlante y buzzer condicionadas a verificación oficial. La recomendación de soldar señales de audio de la fuente entra en conflicto con el criterio de M4 y queda pendiente de validación.
- **Correcciones QA pendientes de validar:** run `47178128524` detectó agrupación semántica accidental en M3, conteo obsoleto de celdas de M8 y falso positivo `ERR_ABORTED` del PDF embebido en M11. Commits de corrección: `f7551af118218340d6d6696be0d488fc1606b2da`, `9b22cf4fb9ae487fed621bfac14ee0fe5c72f77a` y `aa57cf6a0144b4b8a02d4c55144af3c05754c3b0`. Repetir las suites y revisar los resultados; no marcar QA como PASS antes de ello.
- **Navegación validada:** run `47179260780`, 122/122 PASS para índice de 11 módulos, 67 enlaces, teclado, búsqueda, formulario y deep links M1–M11. Responsive y axe siguen pendientes en ese run.
- **Siguiente:** terminar la revisión humana de candidatos por parte/módulo, integrar únicamente diferencias confirmadas y ejecutar QA responsive/navegación/axe. Actualizar trazabilidad en cada commit. No modificar `main`.


## MAN-WORD-MIGRATION-002 — terminar migración de los siete documentos Word
- **Estado:** EN EJECUCIÓN — plan por fases registrado en `documentos/gestion/Plan_migracion_completa_Word_y_auditoria_imagenes.md`.
- Fuentes: `documentos/fuentes/Manual Borrador_parte I.docx` a `parte VII.docx`; el PDF consolidado se usa para cotejo, con prioridad del Word en discrepancias.
- Comparar párrafos, listas, tablas, advertencias y pies de figura contra M1–M11; integrar solo omisiones confirmadas, sin duplicar ni universalizar instrucciones específicas.
- El auditor `scripts/auditar_paridad_word_html.py` ya incluye M11 (commit `36864d746c0c92c87d3dc56e6bd29514a7acfb45`); falta ejecutar extracción/paridad y revisar los candidatos.
- Recuperar/verificar los artefactos de extracción y trazabilidad antes de cerrar la matriz; ampliar el auditor Word→HTML para incluir M11.
- Registrar decisiones, referencias a parte/sección/página, exclusiones y QA en checkpoint/changelog.

## MAN-IMG-GROUPS-AUDIT-003 — revisión visual integral de grupos de imágenes
- **Estado:** EN EJECUCIÓN — corrección inicial M3 aplicada; QA visual pendiente.
- Revisar M1–M11 en móvil (390 px y 768 px) y escritorio; verificar orden, alineación, nitidez, proporción, leyendas, alt, anchuras y overflow.
- Corregir scroll horizontal accidental causado por contenedores que ocupan más ancho que la pantalla; conservar scroll interno solo en grupos intencionales y accesibles.
- En M3, alinear visualmente los testigos de tablero y EPC en un grupo compacto; la cuadrícula debe poder reducirse sin generar overflow del documento.
- Preparar mockups de composición para grupos ambiguos y comparar capturas antes/después.
- Commit M3: `60508e6404a8f1fff529f1fde833f19d87be9b87`; CSS: `6f8d690e72730cecb51a053bfe5b1ddce5856c5d`. Pendiente validar responsive/visual.
