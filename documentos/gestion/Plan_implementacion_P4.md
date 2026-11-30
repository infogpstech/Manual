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
