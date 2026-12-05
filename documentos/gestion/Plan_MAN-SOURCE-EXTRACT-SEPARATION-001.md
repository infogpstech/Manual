# Plan de implementación — MAN-SOURCE-EXTRACT-SEPARATION-001

- Fecha: 2026-12-03.
- Repositorio: infogpstech/Manual.
- Rama: redesign/manual-ux-2026-11-30.
- Base protegida: main (NO MODIFICAR).
- Auditoría: documentos/gestion/Auditoria_MAN-SOURCE-EXTRACT-SEPARATION-001.md.

## Objetivo

Separar correctamente el texto y las imágenes al procesar PDF y Word. Ninguna página completa debe convertirse en imagen del manual. Las imágenes se conservan como elementos independientes y se colocan junto al contenido exacto que explican. El texto integrado en diagramas, iconos y señalizaciones permanece dentro de esas imágenes.

## Fase 0 — Auditoría y registro
- [x] Leer las normas vigentes y README.txt.
- [x] Verificar rama, HEAD, main y ejecuciones recientes.
- [x] Auditar workflow, extractores PDF/DOCX, mapa de imágenes e integradores ST-907/Dashcam.
- [x] Registrar hallazgos, riesgos y requisitos verificables.
- [x] Crear este plan y registrar checkpoint de inicio.

## Fase 1 — Extracción PDF sin páginas completas
- [ ] Respaldar workflow y extractores antes de editarlos.
- [ ] Eliminar el render automático de todas las páginas en extraccion-fuentes.yml.
- [ ] Eliminar el fallback que exporta una página completa en ambos extractores.
- [ ] Clasificar objetos PDF por tamaño y rectángulo de colocación; excluir imágenes que sean escaneos de página completa.
- [ ] Añadir OCR para páginas sin capa textual, guardando el resultado como texto y metadatos de confianza.
- [ ] Detectar dibujos vectoriales/figuras por región. Solo exportar recortes individuales verificables; si no se pueden segmentar con seguridad, registrar revisión manual sin crear imagen de página.
- [ ] Mantener inventario por página, objeto, hash, dimensiones, región y estado de extracción.
- [ ] Crear fixtures de PDF con texto nativo, imagen incrustada, diagrama vectorial y página escaneada.

## Fase 2 — Extracción Word con orden y contexto
- [ ] Respaldar workflow, mapa DOCX e integradores que se modifiquen.
- [ ] Recorrer el XML del cuerpo DOCX preservando el orden intercalado de párrafos, tablas e imágenes.
- [ ] Extraer texto, listas y tablas como contenido estructurado; medios binarios por separado.
- [ ] Registrar cada imagen con su párrafo/tabla, texto anterior, texto asociado, texto siguiente, orden de aparición y alt/título original.
- [ ] Auditar imágenes en tablas, encabezados, pies y formas; documentar los límites de los formatos que no puedan procesarse.
- [ ] Validar que la extracción textual no incluya páginas renderizadas ni bloques de imagen como sustitutos del texto.

## Fase 3 — Integradores y presentación
- [ ] Respaldar integradores y módulos afectados.
- [ ] Rehacer M11 ST-907 desde texto DOCX y medios originales separados; retirar las páginas completas actuales.
- [ ] Revisar M12 JC371 para conservar cada imagen junto al párrafo o tabla que la origina, usando alt descriptivo del recurso y sin notas de procedencia.
- [ ] Retirar expresiones editoriales sobre páginas PDF, manuales fuente, extracción o migración en el contenido visible.
- [ ] Revisar los integradores M3/M5/M7 para asegurar que los cambios de extracción no alteren sus medios ya integrados.
- [ ] No cambiar contenido técnico ni instrucciones operativas ajenas a esta tarea.

## Fase 4 — Revisión de ubicación visual
- [ ] Generar una matriz de imagen → fuente → párrafo/tabla → sección HTML → elemento anterior/siguiente.
- [ ] Comparar orden y ubicación con la disposición del documento fuente, sin reproducir páginas completas.
- [ ] Inspeccionar cada figura en 360, 390, 768 y 1366 px; comprobar proporción, nitidez, pie y lectura.
- [ ] Verificar que los textos de diagramas/señalizaciones permanezcan legibles dentro de la imagen.

## Fase 5 — Code Review y pruebas
- [ ] Ejecutar py_compile y pruebas unitarias/fixtures de extracción.
- [ ] Verificar cero archivos pagina_completa, cero filas PDF_PAGE_FALLBACK y cero imágenes con dimensiones equivalentes a la página completa.
- [ ] Verificar texto PDF/OCR presente y medios independientes con hash y contexto.
- [ ] Verificar orden DOCX intercalado entre párrafos/tablas/figuras.
- [ ] Revisar HTML generado: sin notas de procedencia, sin alt genérico y con figuras junto a su contexto.
- [ ] Ejecutar workflow Actions, QA visual, responsive, navegación, teclado, axe y Pages.
- [ ] Corregir bloqueos y repetir Code Review/pruebas hasta PASS.

## Fase 6 — Cierre y continuidad
- [ ] Actualizar auditoría con resultados reales, Tareas_activas, Beta, CHANGESLOGS y checkpoint.
- [ ] Eliminar respaldos y artefactos temporales del repositorio; conservarlos fuera del árbol versionado.
- [ ] Crear commit con checkpoint incluido y verificar el HEAD remoto.
- [ ] Continuar con la siguiente tarea prioritaria sin alterar main.

## Criterios de aceptación

1. Ninguna página completa se publica como imagen.
2. Texto PDF/Word aparece como texto estructurado y seleccionable.
3. Diagramas, iconos y señalizaciones permanecen como imágenes independientes, con su texto gráfico intacto.
4. Cada figura conserva su posición contextual y orden.
5. No aparecen referencias editoriales a manuales fuente, páginas extraídas o procesos de migración.
6. No hay pérdida de tablas, listas, imágenes ni regresiones en M1–M12.
7. Todas las pruebas automatizadas y Code Review quedan PASS; las verificaciones Beta quedan registradas sin simular su ejecución.


## Estado de ejecución — 2026-12-03

- [x] Respaldo previo de workflow/extractores mediante blobs no referenciados y SHA registrados.
- [x] Eliminado el render automático de páginas PDF y el fallback de página completa en ambos extractores.
- [x] OCR spa+eng en memoria; inventario de texto nativo/OCR y confianza.
- [x] DOCX recorrido en orden XML; párrafos, tablas y medios separados con contexto.
- [x] M11/M12 actualizados sin páginas completas ni notas de procedencia; M3/M5/M7 reejecutados y revisados.
- [x] ZIP completo verificado: cero directorios de páginas renderizadas, cero pagina_completa y cero PDF_PAGE_FALLBACK.
- [x] Self-test, py_compile y workflows de extracción PASS.
- [x] QA responsive: 71/71 PASS; cero overflow, imágenes rotas o alt ausentes. Navegación/teclado PASS; Pages PASS.
- [ ] Axe-core: pendiente de finalizar instalación de Chromium y publicar informe.
- [ ] Beta manual en dispositivos físicos: pendiente; no se simula.

La revisión visual de M3/M5/M7/M11/M12 confirmó imágenes junto al contenido y en orden; M11/M12 inspeccionados en móvil 390 px y escritorio 1366 px. Las limitaciones de listas numeradas, encabezados/pies, formas flotantes y tablas anidadas quedan registradas para futuras ampliaciones del extractor.
