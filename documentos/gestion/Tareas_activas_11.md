# MAN-UX109 — búsqueda global desde el panel lateral

- **Fase:** UX / navegación y descubrimiento de contenido.
- **Prioridad inicial:** P1.
- **Estado:** registrada; investigación, auditoría detallada y diseño de implementación pendientes.
- **Requisito inicial:** agregar una barra de búsqueda en la parte superior del panel lateral del manual.
- **Ubicación:** dentro de #manual-sidebar, antes de la introducción y de la tabla de contenido; disponible en la portada y en los diez módulos que reutilizan el panel lateral.
- **Requisitos derivados por verificar:** definir si la búsqueda cubre títulos/temas o también el texto completo; presentar resultados con módulo y sección de destino; permitir navegación al resultado; admitir teclado y tecnologías de asistencia; conservar el comportamiento responsive y el menú móvil; no bloquear la carga del índice ni la navegación actual.
- **Archivos candidatos:** index.html, modulos/modulo1.html–modulo10.html, assets/js/navigation.js, assets/css/style.css y scripts/workflow de QA de navegación.
- **Auditoría inicial:** la navegación genera dinámicamente el índice en #manual-toc a partir de los encabezados/acordeones de los módulos. El panel compartido usa #manual-sidebar; en móvil se presenta como drawer y en escritorio como columna sticky. En los archivos inspeccionados no se identificó un control de búsqueda existente. La búsqueda debe integrarse sin reemplazar ni alterar el generador de TOC, el manejo de foco, ARIA, Escape ni enlaces profundos.
- **Dependencias/riesgos:** carga asíncrona de los diez módulos; enlaces relativos distintos desde portada y desde módulos; contenido de M3 con subtemas; estados de acordeones; rendimiento en móvil; foco/ARIA del drawer; evitar que los resultados creen duplicados del TOC o de IDs.
- **Criterios de aceptación preliminares:** control visible en la parte superior del panel; búsqueda utilizable en móvil/escritorio; resultados pertinentes y navegables; navegación conserva apertura del acordeón y hash; estado vacío y limpieza de consulta accesibles; cero errores JS, overflow o regresiones de TOC/teclado; pruebas Chromium automatizadas.
- **Restricciones:** trabajar solo en redesign/manual-ux-2026-11-30; no modificar main; CSS centralizado; cambio mínimo; respaldo exacto de cada archivo antes de editar; comparar con respaldo; Code Review y pruebas; registrar checkpoint en cada commit.
- **Respaldo de auditoría:** blobs previos de los archivos normativos/gestión conservados en el historial Git; antes de implementación se respaldarán exactamente los archivos de código afectados.
- **Siguiente:** investigar patrones y soluciones de búsqueda para manuales estáticos, cerrar el alcance funcional (búsqueda por títulos frente a texto completo), completar auditoría de los diez módulos y preparar el plan por fase antes de modificar código.


### MAN-UX109 — auditoría estructural ampliada y diseño (2026-12-02)
- M1–M10 y portada inspeccionados: sidebars consistentes; #manual-toc generado dinámicamente; IDs tema-mN-i creados en runtime.
- Búsqueda propuesta: texto completo agrupado por acordeón, ocho resultados máximos, normalización de tildes, título/sección + fragmento y navegación al acordeón. Incluir bloques identificados fuera de acordeones.
- Integración sin editar diez HTML: inyección del formulario desde navigation.js antes del contenido actual del sidebar; CSS centralizado en style.css.
- Se detectó que el ciclo de foco del drawer no incluye inputs; deberá actualizarse al integrar el buscador.
- Investigación web externa no disponible en la sesión; limitación registrada sin inventar fuentes.
- Próximo: respaldo exacto de navigation.js, style.css y navigation-manual.cjs; implementar y ampliar QA Chromium.


### MAN-UX109 — implementación inicial (2026-12-02)
- Archivos de código modificados: assets/js/navigation.js, assets/css/style.css, scripts/qa/navigation-manual.cjs.
- Respaldo exacto previo (blobs): navigation.js 7b957f4602792be39a7fc58cb56101daa70f6ae3; style.css 9ebd45672f0674e2f9db372f644449d23376e031; navigation-manual.cjs 6a049aa5a5fc848fe73fd2d1a4e938e7c3729f5d.
- Búsqueda cliente de texto completo por acordeón; normalización de tildes; máximo ocho resultados; enlaces con hash; inclusión de bloques identificados fuera de acordeones.
- Sin cambios en index.html ni módulos productivos; la interfaz se inyecta desde navigation.js y usa CSS centralizado.
- QA ampliada en el harness; pendiente ejecución Chromium, comparación inversa y Code Review final.


### MAN-UX109 — corrección del harness Chromium (2026-12-02)
- Primera ejecución run 47012765030: el job de navegación falló al crear la página adicional porque el test nuevo se insertó después del bloque finally que cerraba Chromium.
- El fallo es del orden del harness, no una falla funcional del buscador; las pruebas previas del job llegaron a la sección final sin reportar una aserción fallida.
- Se mueve la prueba de navegación desde búsqueda al interior del ciclo de vida del navegador.
- Refinamiento de búsqueda: se indexan también títulos de módulo y el fragmento se centra alrededor de la primera coincidencia.
- Se repetirá el workflow completo; no se cierra MAN-UX109 hasta obtener PASS.


### MAN-UX109 — QA Chromium y revisión visual (2026-12-02)
- Run 47013127136 SUCCESS sobre commit e75b2e0bada08a85b56fc9041a2f6643424142a6.
- Navegación/búsqueda/teclado: 52/52 PASS; incluye normalización sin tildes, sin resultados, foco inicial, ciclo Tab/Shift+Tab, Escape y salto desde portada a M2 con acordeón expandido.
- Responsive: 63/63 PASS; index y M1–M10 a 390/1366 px, 0 overflow, 0 imágenes rotas, 0 alt ausentes, 0 errores JS y 0 fallos de recursos locales.
- axe-core: 22/22 escaneos, 0 violaciones confirmadas; permanecen los incomplete previos de iframes cross-origin M7 y contraste de tabla M10 móvil, ya triageados en MAN-UX106.
- Pages build/deploy SUCCESS.
- Captura escritorio index-1366 inspeccionada: buscador visible en la parte superior del sidebar, sin alterar la portada.
- Se añade una comprobación/captura focal del drawer móvil abierto con resultados para inspeccionar ajuste visual y desbordamiento dentro del panel; repetición pendiente.


### MAN-UX109 — CIERRE (2026-12-02)
- **Estado:** COMPLETADA.
- **Resultado:** barra de búsqueda integrada en la parte superior del panel lateral de portada y módulos M1–M10, sin modificar los diez HTML ni la portada.
- **Funcionalidad:** búsqueda local de texto completo en contenido de módulos, títulos y secciones; ignora tildes/mayúsculas; exige todos los términos; prioriza coincidencias de título; máximo ocho resultados; muestra módulo, sección y fragmento; enlaces a acordeón/hash de destino.
- **Accesibilidad/teclado:** label visible, input search, región de resultados, estado aria-live, foco inicial del drawer, ciclo Tab/Shift+Tab que incluye input y enlaces, Escape limpia consulta antes de cerrar.
- **Pruebas finales:** run 47013527856 SUCCESS; navegación 53/53 PASS; responsive 63/63 PASS; axe-core 22 escaneos, 0 violaciones confirmadas; Pages build/deploy SUCCESS.
- **Verificación móvil:** screenshot search-open-390.png revisado; input y resultados visibles dentro del drawer, tres resultados, ancho del buscador/resultados dentro del panel, sin overflow de página ni del panel.
- **Búsqueda ejemplo:** “microfono” devuelve tres resultados (M2/M4) sin necesidad de tilde. Desde portada el resultado abre M2 y expande el acordeón destino.
- **Artefactos:** navegación 15675523022; accesibilidad 15675503328; responsive 15675392633.
- **Archivos de producto:** assets/js/navigation.js y assets/css/style.css. QA: scripts/qa/navigation-manual.cjs.
- **Respaldos previos:** navigation.js 7b957f4602792be39a7fc58cb56101daa70f6ae3; style.css 9ebd45672f0674e2f9db372f644449d23376e031; navigation-manual.cjs 6a049aa5a5fc848fe73fd2d1a4e938e7c3729f5d.
- **Límites:** búsqueda no indexa el interior de reproductores externos cross-origin; axe-core mantiene estado REVIEW por incomplete heredados de M7/M10, no por violaciones nuevas. MAN-UX106 sigue abierta para revisión manual de reproductores/lector de pantalla.
