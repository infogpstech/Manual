# MAN-UX109 — plan de implementación de búsqueda lateral

- Rama exclusiva: redesign/manual-ux-2026-11-30. main permanece fuera de alcance.
- Objetivo: incorporar una barra de búsqueda en la parte superior del panel lateral compartido por portada y módulos M1–M10.

## Fase 1 — investigación y requisitos
1. Comparar patrones de búsqueda de manuales/documentación estática y búsqueda cliente sin backend.
2. Definir indexación, alcance (títulos/temas o texto completo), ranking, presentación y navegación a resultados.
3. Documentar fuentes, fecha y distinguir evidencia de hipótesis.

## Fase 2 — auditoría
1. Revisar los diez sidebars, index.html, navigation.js, style.css, carga dinámica del TOC y pruebas de navegación.
2. Identificar rutas relativas, acordeones, subtemas, ARIA, foco, Escape y límites de rendimiento.
3. Registrar archivo/líneas, dependencia, riesgo e impacto en Auditoría.md.

## Fase 3 — diseño y respaldo
1. Diseñar el control sobre #manual-toc, al inicio de #manual-sidebar.
2. Definir estados vacío, resultados, sin resultados, limpieza y navegación por teclado.
3. Respaldar blobs exactos de cada archivo de código a modificar y registrar checkpoint de inicio.

## Fase 4 — implementación controlada
1. Integrar búsqueda sin sustituir el TOC ni alterar el drawer.
2. Mantener CSS centralizado y estilos responsive.
3. Evitar duplicar contenido o IDs; cancelar/limitar trabajo asíncrono cuando la consulta cambie.

## Fase 5 — verificación
1. Pruebas unitarias/DOM para coincidencias, limpieza, ausencia de resultados y destinos.
2. Chromium en 360/390/768/1366 px; navegación por teclado, ARIA, foco, Escape, hash y acordeón.
3. Regresión de los 10 módulos, consola/red, overflow y rendimiento razonable.
4. Comparación inversa con respaldos y Code Review; corregir y repetir hasta aprobación.

## Criterio de cierre
No cerrar hasta cumplir los criterios de aceptación registrados en Tareas_activas_11.md, documentar limitaciones y actualizar changelog/checkpoint. Cada commit debe conservar un checkpoint equivalente.


## Resultado de auditoría estructural M1–M10 — 2026-12-02

- Los diez módulos comparten la misma estructura de sidebar y TOC. index.html usa la variante portal con introducción antes del índice.
- Los IDs de acordeón se generan en runtime por navigation.js: tema-mN-i. No se requieren cambios en los diez HTML para enlaces de resultados.
- Decisión técnica propuesta: índice de texto local completo por acordeón, con título de módulo/sección, fragmento de coincidencia y enlace al acordeón. Añadir también bloques introductorios con ID fuera de acordeones.
- Normalizar búsqueda eliminando diacríticos y usando minúsculas; exigir coincidencia de todos los términos y priorizar coincidencias en el título.
- Resultados dinámicos creados con textContent/DOM APIs, no HTML interpolado. Límite inicial de ocho resultados; estado de carga/sin resultados y limpieza.
- La carga de módulos ya se realiza en paralelo para el TOC; reutilizar los documentos DOMParser en vez de realizar una segunda ronda de fetch.
- Rutas: portada usa modulos/moduloN.html; páginas internas usan moduloN.html. La navegación de resultados debe cerrar el drawer en móvil, conservar hash, expandir el acordeón y mover el foco al destino.
- Limitación de investigación: no hay búsqueda web general disponible en esta sesión; no se inventan referencias externas. Se adopta una solución cliente sin backend alineada con el sitio estático.


## Implementación inicial — MAN-UX109 (2026-12-02)

- Se inyecta el formulario de búsqueda antes del contenido del sidebar desde navigation.js; no se modifican index.html ni los diez módulos.
- Índice cliente construido con los documentos DOMParser ya cargados para el TOC; búsqueda de texto completo por acordeón y bloques identificados fuera de acordeones.
- Normalización Unicode NFD y eliminación de diacríticos; todos los términos deben coincidir; prioridad a coincidencias en título; máximo ocho resultados.
- Resultados incluyen módulo, título de sección y fragmento; enlaces reutilizan IDs sintéticos tema-mN-i y rutas correctas para portada/módulos.
- Accesibilidad: label visible, input type=search, estado aria-live, resultados con enlaces nativos; input pasa a ser el primer foco del drawer y se incorpora al ciclo Tab/Shift+Tab. Escape limpia la consulta antes de cerrar el menú.
- CSS dedicado añadido al final de style.css, sin modificar reglas anteriores.
- QA Chromium ampliada para normalización de tildes, resultados/no resultados, foco, ciclo de teclado y navegación real desde portada a M2. Pendiente ejecutar Actions y corregir fallos.


## Ajuste tras primera ejecución Chromium — 2026-12-02

- Run 47012765030: fallo del job de navegación por un defecto de organización del test harness: se intentó crear una página nueva después de cerrar el navegador en finally. No fue un fallo de una aserción de la aplicación.
- Se mueve la prueba de navegación desde búsqueda dentro del ámbito de vida del navegador.
- Se añade cada título de módulo al índice para que una búsqueda por nombre del módulo también lo encuentre.
- El fragmento de resultado ahora se centra en torno a la primera coincidencia.
- Repetir la suite completa tras commit; el responsive y axe-core de la primera ejecución todavía estaban en curso al registrar esta corrección.


## Resultados automatizados iniciales — 2026-12-02

- Run 47013127136 SUCCESS: navegación 52/52 PASS; responsive 63 ejecuciones PASS; axe-core 22 escaneos con cero violaciones confirmadas; Pages build/deploy SUCCESS.
- La búsqueda con `microfono` encuentra tres secciones en M2/M4 sin exigir tilde; el deep link desde portada abre el acordeón de M2. Estado sin resultados, foco inicial, Tab/Shift+Tab y Escape aprobados.
- Screenshot desktop `index-1366.png` inspeccionado: buscador en la primera posición del panel, ancho correcto y sin afectar la portada.
- Se amplía QA con screenshot/medición focal del drawer móvil abierto y resultados para confirmar límites internos, visibilidad y ausencia de overflow; repetir workflow.


## Cierre MAN-UX109 — 2026-12-02

- Estado: **COMPLETADA**.
- Run final: 47013527856 SUCCESS.
- Navegación: 53/53 PASS; incluye búsqueda sin tildes, estado vacío, teclado/foco, resultados dentro del drawer y navegación desde portada a M2.
- Responsive: 63/63 PASS, 0 incidencias; screenshot móvil search-open-390.png inspeccionado: input y resultados caben en el drawer de 390 px, sin overflow.
- axe-core: 22 escaneos (11 páginas × 2 viewports), 0 violaciones confirmadas; estado REVIEW por incomplete existentes en M7 (iframes cross-origin) y M10 (tabla móvil), registrados bajo MAN-UX106.
- GitHub Pages build/deploy: SUCCESS.
- No quedan cambios de código pendientes para MAN-UX109.
- Próxima actividad: retomar MAN-UX106 para pruebas manuales de reproductores y lector de pantalla cuando exista entorno accesible de evaluación; no declarar conformidad integral hasta completar esas pruebas.
