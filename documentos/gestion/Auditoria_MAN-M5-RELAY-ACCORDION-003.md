# Auditoría — MAN-M5-RELAY-ACCORDION-003

Fecha: 2026-12-11  
Rama: `redesign/manual-ux-2026-11-30`  
Alcance: reorganización de la sección de relés del módulo 5.

## Solicitud
Convertir el contenido actualmente titulado «5.1.7. Configuración y conexión de relés» en una sección independiente «5.2. Configuración del relé», con su propio botón acordeón y una entrada visible en el panel lateral.

## Estado auditado
- `modulos/modulo5.html`: el contenido de relés comienza en el encabezado `h2#m5-relay-config`, dentro del panel del acordeón principal 5.1.
- El bloque de relés continúa hasta el cierre del panel 5.1, inmediatamente antes del acordeón «5.3. Uso de Terminales Remachables».
- El bloque de relés incluye advertencias, texto, listas, diagramas e imágenes; debe trasladarse como unidad sin eliminar ni reescribir contenido.
- `assets/js/main.js`: inicializa todos los elementos `.accordion` presentes en el documento, vincula cada botón con el panel hermano inmediato y admite acordeones anidados.
- `assets/js/navigation.js`: genera el índice lateral recorriendo todos los botones `.accordion` de cada módulo. Asigna enlaces de índice a cada uno; la navegación por hash abre el panel objetivo y sus paneles contenedores.
- `assets/css/style.css`: contiene estilos generales para botones y paneles acordeón; no requiere cambios para esta estructura.

## Hallazgos
1. La sección 5.1.7 no tiene un control acordeón independiente; forma parte del panel 5.1.
2. El generador del panel lateral ya incorpora automáticamente cualquier acordeón adicional, por lo que no se requiere modificar JavaScript.
3. El acordeón 5.3 existente está inmediatamente después del contenido de relés. El nuevo acordeón 5.2 debe cerrarse antes de ese botón para mantener la jerarquía y el orden actuales.
4. El contenido de relés contiene material heterogéneo (texto, advertencias, diagramas y secuencias de imágenes); debe preservarse íntegramente.

## Riesgos y dependencias
- Riesgo de estructura HTML inválida si el nuevo panel no se cierra antes del acordeón 5.3.
- Riesgo de pérdida de contenido si el bloque se corta antes o después del límite correcto.
- Dependencias: comportamiento de acordeones en `assets/js/main.js` y generación del índice en `assets/js/navigation.js`.

## Tarea ejecutable
- Cambiar el encabezado a «5.2. Configuración del relé».
- Insertar un botón `.accordion` inmediatamente antes del encabezado, con ID estable y texto visible solicitado.
- Envolver el contenido completo de relés en un panel independiente con ID estable, manteniéndolo dentro del panel 5.1.
- Cerrar el nuevo panel inmediatamente antes del acordeón 5.3.
- No modificar el contenido técnico, imágenes, estilos ni JavaScript.
- Crear respaldo íntegro antes de implementar; comparar el archivo final con el respaldo y validar estructura, IDs, secuencia de acordeones y presencia del enlace lateral generado por la lógica existente.

## Estado de la auditoría
Auditoría estática completada. No se han modificado archivos productivos.

## Implementación y verificación
- `modulos/modulo5.html`: se sustituyó el encabezado interno 5.1.7 por el botón acordeón «5.2. Configuración del relé» y se creó el panel `#m5-relay-config`.
- El panel nuevo quedó anidado dentro de 5.1 y se cerró antes del acordeón 5.3. No se modificaron los textos técnicos ni las referencias de imágenes del bloque.
- El panel lateral se alimenta automáticamente desde los botones `.accordion`; la nueva sección queda incluida sin cambios en `navigation.js`. La navegación por hash abre el acordeón objetivo y sus contenedores.
- Comparación contra el respaldo: se conservaron las 16 referencias de imágenes de la sección de relés y el contenido original del bloque; la diferencia corresponde al nuevo botón y al contenedor acordeón.
- Verificación estática: botón y panel presentes; ID del panel único; secuencia 5.1 → 5.2 → 5.3; tres botones acordeón en M5; scripts existentes compatibles.
- No se modificaron `assets/js/main.js`, `assets/js/navigation.js` ni `assets/css/style.css`.
- Validación visual en navegador no ejecutada en esta sesión.
- Code review estático: sin hallazgos blocking; el cambio se limita al marcado de la sección y conserva la jerarquía de acordeones.
- El respaldo temporal se eliminó después de completar la comparación, conforme a la norma de limpieza.

Estado: implementación y revisión estática completadas; QA visual pendiente.

## Corrección de jerarquía — MAN-M5-ACCORDION-HIERARCHY-004
La revisión del resultado anterior confirmó que el panel 5.2 se había insertado dentro del panel 5.1. Se corrigió moviendo el cierre de 5.1 antes del botón 5.2 y retirando el cierre redundante que quedaba después del panel de relés.

### Validaciones
- Orden de botones acordeón detectado: 5.1, 5.2 y 5.3.
- El panel de 5.1 cierra antes del botón de 5.2.
- El panel de 5.2 comienza después de su botón y cierra antes del botón 5.3.
- Los subtítulos internos de 5.1 permanecen como encabezados y no se convierten en controles acordeón.
- `navigation.js` sigue recorriendo los botones `.accordion` y expandiendo paneles contenedores; `main.js` inicializa esos botones.
- No se modificaron scripts ni estilos.
- La inspección visual del navegador sigue pendiente.

Estado: corrección de jerarquía aplicada y validación estática completada.