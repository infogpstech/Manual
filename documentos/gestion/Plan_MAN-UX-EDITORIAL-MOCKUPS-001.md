# Plan MAN-UX-EDITORIAL-MOCKUPS-001 — patrón editorial M1–M12

## Objetivo
Definir y validar un patrón editorial compartido para los doce módulos, conservando la identidad visual, la información técnica, los recursos existentes y la navegación aprobada.

## Fases

1. **Prototipo:** crear documentos/gestion/mockups/Mockup_Editorial_M1-M12.html como página de muestra independiente. Reutilizar ../../../assets/css/style.css y ../../../assets/js/main.js; no cargar navegación.js ni incorporarlo al índice de producción.
2. **Componentes representativos:** portada de módulo, introducción, acordeón/panel, H2/H3, caja de advertencia, pasos con medio asociado, tabla responsiva, figura con pie, secuencia de imágenes y referencia cruzada.
3. **Recursos:** utilizar placeholders locales de demostración; no descargar ni enlazar imágenes externas. No simular diagramas eléctricos reales.
4. **Validación:** probar 390, 768 y 1366 px; revisar desbordamiento horizontal, legibilidad, foco, teclado, ARIA, contraste, reduced-motion y carga sin red externa.
5. **Comparación:** contrastar el prototipo con M1, M3, M8 y M12 por representar contenido introductorio, procedimientos, diagnóstico, tablas e imágenes.
6. **Integración gradual:** solo después de validar el patrón, aplicar ajustes reutilizables en módulos concretos; respaldar cada archivo y no alterar contenido técnico ni imágenes fuente.
7. **Cierre:** actualizar matriz, auditoría, checkpoint, Beta y ejecutar QA integral.

## Criterios de aceptación

- El prototipo es independiente y no altera la navegación ni las páginas publicadas.
- Reutiliza la paleta, tipografía, contenedores y componentes existentes.
- Una sola H1; jerarquía semántica sin saltos arbitrarios.
- Figuras con texto alternativo o descripción y pie; tablas con encabezados; callouts comprensibles sin depender del color.
- Imágenes técnicas completas, sin recortes; secuencias y tablas anchas con scroll accesible.
- Sin overflow horizontal de página a 390/768/1366 px, salvo contenedores internos deliberados.
- Teclado, foco visible, ARIA y reduced-motion conservados.
- Sin dependencias, imágenes ni fuentes externas.

## Fuera de alcance

- No reescribir contenido técnico ni cambiar su significado.
- No alterar colores de marca ni introducir efectos decorativos innecesarios.
- No hacer refactor global de style.css en esta fase.
- No integrar placeholders como imágenes finales ni sustituir diagramas sin procedencia verificable.


## Estado de prototipo
- Fase 1 completada: Mockup_Editorial_M1-M12.html creado en documentos/gestion/mockups/.
- Reutiliza CSS y JS existentes, no carga navegación lateral y permanece fuera de la navegación de producción.
- Incluye los componentes representativos y placeholders locales descritos en el plan.
- QA ampliado en accessibility-manual.cjs, navigation-manual.cjs y qa-html5-manual.yml. Pendiente ejecutar y revisar resultados antes de integrar patrones en módulos reales.


## Ajuste de QA
La primera prueba de autoavance expiró porque el panel inicial estaba abierto por markup y el escenario no confirmaba una activación manual explícita. La prueba ahora realiza cierre y reapertura del primer acordeón antes del scroll. No se modifica main.js; repetir las suites para validar el escenario corregido y el comportamiento.


## Cierre de validación — 2026-12-05
- Prototipo y suites ampliadas completados.
- Run visual 47488536686 SUCCESS: navegación 230/230, responsive 136/136 sin incidencias y axe 28 escaneos, 0 violaciones/0 críticas-serias.
- Run HTML5 47488083869 SUCCESS: 0 errores; JS y CSS sin errores.
- Comparación M1/M3/M8/M12 realizada. No se fuerza integración productiva donde ya existen patrones accesibles ni se agregan pies duplicados al alt.
- La tarea queda cerrada en alcance automatizado. La integración editorial específica de captions, si se requiere, se tratará como tarea independiente con revisión contextual.
