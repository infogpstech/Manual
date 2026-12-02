# MAN-UX-EDITORIAL-001 — auditoría editorial y mockup por módulo

- **Fase:** UX101.
- **Prioridad:** P1 (mejora editorial/visual; ejecutar en paralelo a los bloqueos OEM/P0 sin alterar procedimientos técnicos).
- **Estado:** requisitos registrados; auditoría piloto M3 completada estáticamente; mockup e implementación pendientes.
- **Requisitos iniciales:** auditar redundancias y títulos repetidos/dobles; detectar imágenes duplicadas o casi idénticas (incluidas diferencias de brillo) y conservar la versión correcta; evitar títulos demasiado detallados, genéricos o explicativos; colocar imágenes junto al paso que describen; evitar grupos titulados «Referencias visuales…»; ampliar formularios mediante excepciones a la altura normalizada; mantener infografías legibles y responsive; eliminar frases genéricas de referencia visual de títulos, subtítulos, texto y alt.
- **Requisitos derivados:** registrar módulo/sección/ID; mockup por cada M1–M10 en desktop y móvil; matriz imagen→paso textual; comparación visual antes de borrar duplicados; alt text objetivo; formularios sin distorsión ni overflow; pruebas DOM/rutas/IDs y comparación inversa.
- **Auditoría piloto M3:** 3.1.2 contiene m1_inspeccion_de_vehiculo_4.png y m1_inspeccion_de_vehiculo_5.png; 3.1.3 contiene m3_formato_orden_trabajo_recepcion.webp. No hay src de contenido repetido literalmente, pero los tres recursos son candidatos a cotejo semántico/visual. En 3.1.6 hay dos H3 genéricos de «Referencias visuales…» y dos galerías; reubicar cada imagen junto al paso pertinente tras validar contexto.
- **CSS:** altura editorial global 260px; clase .img-formato-orden-trabajo tiene max-width 760px, pero no una excepción efectiva a la altura. Se requiere excepción semántica específica para formularios.
- **Limitación:** no se pudieron inspeccionar los binarios de imagen por el conector GitHub; no decidir cuál tiene el brillo correcto ni eliminar referencias sin cotejo visual.
- **Plan:** documentos/gestion/Plan_implementacion_UX101.md.
- **Siguiente paso:** mockup M3 desktop/móvil y cotejo visual de formularios; después extender auditoría/mockups a M1–M10.
