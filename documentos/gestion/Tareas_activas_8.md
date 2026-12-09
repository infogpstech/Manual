# MAN-M3-IGNITION-FLOW-001 — rediseño visual del procedimiento de encendido

- Fecha de inicio: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida: `main` (NO MODIFICAR).
- Alcance: Módulo 3, sección 3.1.7 «Procedimiento de encendido y verificación inicial», en `modulos/modulo3.html` y `assets/css/style.css`.
- Requisito principal: representar el procedimiento como un flujo visual secuencial, comprensible de arriba hacia abajo, con etapas numeradas, conectores y asociación inmediata entre cada instrucción y sus imágenes.
- Requisito de medios: mantener proporciones originales; imágenes compuestas deben disponer de ancho suficiente y no compartir una celda reducida con fotografías individuales. La composición de giro de llave/testigos debe ocupar una fila amplia; Smart Key debe mostrarse como referencia independiente y legible.
- Responsive: flujo vertical en móvil y escritorio; imágenes dobles con separación y tamaño legible; sin desbordamiento horizontal.
- Conservación: no modificar botones, acordeones, panel lateral, texto técnico aprobado de Smart Key ni recursos originales.
- Verificación: revisar HTML/CSS, orden de pasos, referencias de imágenes, accesibilidad básica, reglas responsive y diff contra respaldos. La comparación visual renderizada debe declararse solo si existe captura/evidencia real.
- Implementación: flujo vertical numerado con conectores, medios asociados a cada etapa, comparativa automática/manual en dos columnas y composición llave/testigos en una fila amplia; Smart Key en figura independiente.
- QA estático PASS: cuatro pasos presentes y ordenados; 7 referencias gráficas originales conservadas una vez cada una; lista y figuras balanceadas; CSS con llaves balanceadas; reglas de medios acotadas al flujo; en móvil, las alternativas de transmisión se apilan para mantener legibilidad.
- Integridad PASS: tres acordeones y panel lateral preservados; el texto Smart Key y el diagrama de posiciones permanecen.
- QA de navegador/captura no ejecutado: no se dispone en esta sesión de una herramienta de renderizado verificable. No se declara PASS visual.
- Estado: IMPLEMENTACIÓN Y QA ESTÁTICO COMPLETADOS; pendiente únicamente inspección renderizada si se habilita un entorno de navegador.


## MAN-M3-IGNITION-FLOW-002 — altura uniforme de imágenes (2026-12-09)
- Solicitud: la imagen compuesta `m3_giro_llave_y_testigos.webp` debe tener la misma altura visible que las demás imágenes del diagrama de flujo.
- Ajuste: todas las imágenes dentro de `.m3-ignition-flow .procedure-step__media` reciben altura fija de 180 px, ancho automático, límite de ancho del contenedor y `object-fit:contain`. Así la imagen compuesta conserva su proporción y comparte altura con las demás, sin recortarse ni deformarse.
- El marco de la composición mantiene el ancho ampliado; Smart Key conserva su figura independiente.
- Estado: ajuste CSS aplicado; QA estático pendiente.


## MAN-M3-IGNITION-EDITORIAL-003 — corrección de secuencia y texto (2026-12-09)
- Alcance: corregir el contenido de 3.1.7 en `modulos/modulo3.html` a partir del cotejo con la página fuente 27.
- Paso 4: dejar separadas la instrucción de colocar la llave en ignición y la comprobación de los testigos; asociar aquí `m3_giro_llave_y_testigos.webp`.
- Paso 5: dedicarlo al arranque del motor con la llave en posición Start o mediante el botón de encendido.
- Smart Key/Push to Start: separar explicación e imagen en un apartado propio, fuera del contenedor del paso 5.
- Conservar el diagrama de posiciones de llave, la tabla, las imágenes originales, los controles y la presentación responsive. Verificar texto, estructura, referencias y diff.
- Estado inicial: auditoría y plan registrados; implementación en curso.


### Resultado MAN-M3-IGNITION-EDITORIAL-003 — 2026-12-09
- Paso 4 con dos instrucciones separadas y la imagen de llave/testigos; paso 5 dedicado al arranque del motor; Smart Key/Push to Start en apartado independiente con su imagen.
- Se retiró texto genérico y metatextual, se precisó la acción del pedal y se simplificó la nota posterior al arranque.
- Verificación estática de texto, orden, estructura y recursos: PASS. Captura de navegador pendiente.
- Estado: IMPLEMENTACIÓN Y QA ESTÁTICO COMPLETADOS; inspección renderizada pendiente.


## MAN-M3-IGNITION-IMAGES-004 — separar imágenes del paso 4 (2026-12-09)
- Sustituir `m3_giro_llave_y_testigos.webp` por `m3_giro_llave_y_testigos1.jpg` (llave) y `m3_giro_llave_y_testigos2.jpg` (odómetro).
- Ubicar cada imagen inmediatamente después del párrafo correspondiente: llave tras «Coloque la llave en posición de ignición»; odómetro tras la comprobación de testigos.
- Igualar altura visible a las demás imágenes del flujo: 180 px, ancho proporcional, sin recorte.
- Mantener Smart Key y los demás pasos sin cambios.
- Verificar orden, nombres, dimensiones originales, estilos responsive, diff y QA HTML/visual.
- Estado inicial: auditoría completada; implementación pendiente.


### Resultado MAN-M3-IGNITION-IMAGES-004 — 2026-12-09
- Implementado: imagen de llave inmediatamente después de la instrucción de posición de ignición; imagen del odómetro inmediatamente después de la comprobación de testigos.
- Ambas imágenes usan 180 px de alto, ancho proporcional y `object-fit:contain`; ancho máximo de figura 340 px.
- La composición antigua ya no se usa en el paso 4. Paso 5 y Smart Key sin cambios.
- QA estático PASS; QA visual responsive pendiente de la ejecución de GitHub Actions.

- Ajuste final de formato HTML: se restableció el salto de línea entre el cierre del paso 4 y el paso 5; no cambia contenido ni estilos.


## MAN-M3-TESTIGOS-WEBP-005 — restaurar imagen de testigos del tablero (2026-12-09)
- Solicitud: corregir `m3_testigos_tablero_compacto.webp`, que aparece en blanco en el manual web.
- Hallazgo: la ruta existe y el HTML la referencia correctamente; el blob vigente tenía una cabecera RIFF que declaraba un tamaño mayor que el contenido almacenado.
- Fuente recuperada: versión histórica del mismo archivo, localizada en el commit `4ea9075e4526c013d906962ad38e29384a91d086`.
- Acción: restaurar el recurso en la misma ruta y conservar HTML/CSS sin cambios.
- Respaldo del blob reemplazado: `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`.
- Estado: recurso restaurado; QA estático de referencia y cabecera PASS; captura renderizada pendiente.
