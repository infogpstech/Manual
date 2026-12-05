# Plan de implementación — MAN-SRC-011

## Objetivo
Completar una auditoría detallada, requisito por requisito, de las fuentes maestras PDF y DOCX (Partes I–VII) contra el manual web, sin omitir texto, tablas, formularios, imágenes, notas, secuencias ni elementos de navegación. Mantener bloqueadas las modificaciones de contenido mientras la auditoría inicial siga abierta, conforme a `NORMAS_DESARROLLO.md`.

## Estado de partida y evidencia
- Rama: `redesign/manual-ux-2026-11-30`.
- Artifact de extracción: `fuentes-extraidas`, run `46527226555`, artifact `15430556642`.
- SHA-256 del ZIP: `e859bcc48fc45cfbbc5549e73f953e3a7cef1b499806532390c9468009436325`.
- Blobs confirmados en HEAD: PDF `2fb4f9e24421a53108803d5e1a4c140c560a8def`; Parte VII `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`.
- Extracción: siete DOCX en texto y PDF de 115 páginas; Parte VII 926 líneas y 23 medios.

## Fase 1 — fijación de fuente y control de versiones
1. Comparar blobs de todas las fuentes con el HEAD de rama y registrar SHA.
2. Inventariar títulos, índices, paginación, número de párrafos, tablas, formularios y medios por cada DOCX.
3. Comparar estructura y contenido de cada DOCX con el PDF paginado.
4. Solicitar/registrar definición de la versión aprobada cuando haya diferencias; no elegir por inferencia.

## Fase 2 — auditoría completa de Parte VII
1. Cotejar líneas 1–56 de periféricos, incluyendo compatibilidad y requisitos de consentimiento/aviso de micrófono.
2. Desglosar cada requisito de instalación 57–141.
3. Cotejar todos los subapartados 8.1–8.9, líneas 142–366, y cada ítem de sus listas de comprobación.
4. Cotejar cada paso de desinstalación 1.1–1.11, líneas 367–464.
5. Cotejar cada paso de reactivación, líneas 465–481.
6. Cotejar cada falla/causa/diagnóstico/solución del bloque 482–661.
7. Revisar el bloque de batería 662–901: datos de modelo, cálculo, medición, reposo, comparación, prueba temporal, batería, consumo parasitario y alternador.
8. Validar por separado las tablas 903–924 y mapear 23 imágenes a su párrafo/tabla.
9. Registrar para cada hallazgo: archivo, líneas de extracción, página PDF cuando exista, contenido fuente, ubicación web, dependencia, impacto, prioridad y acción.

## Fase 3 — inspección visual de recursos
1. Crear inventario de los 23 medios extraídos.
2. Inspeccionar cada imagen individualmente y cotejar su relación con texto y tabla.
3. Revisar legibilidad, rótulos, unidades, correspondencia, recortes y resolución.
4. No escribir textos alternativos ni reemplazar imágenes hasta confirmar el contenido visual.

## Fase 4 — auditoría de Partes I–VI
1. Repetir el cotejo exhaustivo de cada capítulo y subcapítulo, sin saltar párrafos.
2. Revisar definiciones, pinouts, modelos, herramientas, formularios, recepción, inspección, preinstalación, desmontaje, arnés, empalmes, relés, señales, cortes, periféricos y casos especiales.
3. Comparar figuras, tablas y formularios con los recursos web, identificando pérdidas de contenido.
4. Validar todo dato eléctrico/automotriz crítico contra ficha OEM y aprobación interna; separar hallazgo de propuesta.

## Fase 5 — auditoría del sitio web y navegación
1. Comparar los diez módulos HTML con la matriz completa.
2. Revisar semántica, estructura, jerarquía, enlaces, anclas, botones, acordeones, accesibilidad, imágenes y texto.
3. Verificar enlaces internos y retorno al índice en navegador cuando el entorno esté disponible.
4. Ejecutar auditoría visual responsive y pruebas funcionales reales en móvil/escritorio; registrar límites si no hay navegador.

## Fase 6 — priorización y plan de corrección
1. Convertir cada hallazgo en tarea atómica verificable.
2. Priorizar seguridad/privacidad, exactitud técnica, contenido ausente, navegación, accesibilidad, redacción y presentación.
3. Identificar aprobaciones requeridas y bloquear cambios técnicos sensibles sin validación.
4. Crear planes de implementación por lote.

## Fase 7 — implementación (solo después de cerrar la auditoría inicial)
Por cada archivo: respaldo exacto, cambio mínimo, pruebas locales, comparación con respaldo, Code Review, corrección de bloqueos, changelog y checkpoint. No tocar fuentes originales. No marcar tareas completadas sin pruebas.

## Entregables y criterios de aceptación
- Matriz maestra con cada requisito de fuente y estado trazable.
- Inventario visual de tablas/figuras/formularios e imágenes.
- Lista de diferencias PDF/DOCX resueltas o pendientes de decisión.
- Registro de riesgos y validaciones OEM/privacidad.
- Auditoría web de diez módulos y pruebas documentadas.
- Solo después: lotes de corrección con respaldo, comparación, Code Review y pruebas.

## Regla de continuidad
Continuar automáticamente con el siguiente bloque verificable. No detenerse para pedir autorización entre reportes de avance. No modificar HTML durante la fase de auditoría.