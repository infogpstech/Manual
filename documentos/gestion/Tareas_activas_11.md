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
