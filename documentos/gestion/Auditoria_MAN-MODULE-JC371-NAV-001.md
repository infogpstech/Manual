# Auditoría de dependencias de navegación y QA — MAN-MODULE-JC371-001

- Fecha: 2026-12-03.
- Rama: redesign/manual-ux-2026-11-30.
- HEAD de referencia: 8095f01e62ce1b391361ea9f68b0085d5933f906.
- Objetivo: identificar dependencias para publicar M12 JC371 sin romper índice, búsqueda, paginación ni QA.

## Hallazgos

1. assets/js/navigation.js:
   - Línea 33: la paginación solo muestra «Siguiente» cuando currentModule < 11.
   - Línea 345: el índice lateral carga un arreglo fijo de 11 módulos.
   - El buscador y las rutas del TOC se construyen a partir de ese arreglo, por lo que M12 no aparecería ni sería buscable si solo se agrega el HTML.

2. scripts/qa/visual-manual.cjs:
   - Línea 80: el recorrido productivo termina en M11.
   - Línea 103: M11 espera dos iframes PDF con sus títulos y URLs. Esta aserción debe cambiar para verificar dos imágenes estáticas y cero visores/enlaces PDF.
   - Línea 196: el resumen de cobertura indica 22 páginas M1–M11.

3. scripts/qa/navigation-manual.cjs:
   - Verifica 11 grupos del TOC y recorre solo M1–M11.
   - Comprueba que M11 no tenga siguiente; al agregar M12 debe comprobar M11→M12 y M12 sin siguiente.

4. scripts/qa/accessibility-manual.cjs:
   - El arreglo de objetivos genera solo M1–M11; debe incluir M12 y conservar dos viewports.

5. README.txt:
   - Describe once módulos y rutas de navegación. Debe actualizarse a doce cuando M12 se integre y publique.

6. Pruebas_Beta_Manual.md:
   - Las listas actuales cubren M1–M11 y el checklist M11 todavía espera visores PDF; debe actualizarse para M12 y las dos figuras estáticas.

## Decisión
La creación de modulos/modulo12.html por sí sola es insuficiente. M12 debe publicarse en un único lote coherente con:
- navegación.js (paginación, TOC y búsqueda),
- pruebas visuales, navegación y accesibilidad,
- README y Beta,
- imágenes fuente y texto HTML,
- checkpoint, tareas y changelog.

## Reglas editoriales M12
- Usar el DOCX JC371 como fuente primaria y el PDF de 15 páginas para cotejar figuras/paginación.
- Integrar las imágenes en el paso correspondiente; no galería aislada.
- No duplicar procedimientos generales ya descritos en M1.
- No presentar la posición de montaje como definitiva mientras persista la contradicción parte inferior central vs parte superior central detrás del retrovisor.
- No instalar SOS ni relé de apagado remoto; OBD2 solo es opción en algunos modelos.
