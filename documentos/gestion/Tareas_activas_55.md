# Registro de tareas activas — continuación 55

## MAN-CORR-A03 — legibilidad de tabla eléctrica M1 y aviso de scroll condicionado a overflow

- **Fecha:** 2026-12-07.
- **Fase:** 1 — UX y diseño responsive.
- **Prioridad:** media.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Base protegida:** main — NO MODIFICAR.
- **Estado:** IMPLEMENTACIÓN Y PREVISUALIZACIÓN LOCAL COMPLETADAS; integración del sitio completo pendiente de red.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-A03-INICIO-119.

### Requisitos iniciales
- Evitar que la tabla eléctrica de tres columnas en M1 se comprima y fragmente el texto en móvil.
- Hacer que el contenedor tenga scroll horizontal interno real cuando el contenido exceda el ancho disponible.
- Mostrar «Desliza horizontalmente…» solo cuando el contenedor tenga overflow horizontal real.
- Mantener legible el glosario de dos columnas sin imponerle ancho mínimo innecesario.

### Requisitos derivados
- QA-VIS-033: wrapper eléctrico M1 no tiene .table-scroll--wide; CSS existente solo aplica min-width:520px a ese modificador.
- QA-VIS-054: el glosario comparte un hint que se muestra aunque no haya overflow.
- M8, M10 y M11 también contienen .table-scroll-hint; el cambio de visibilidad debe basarse en medición real, no en viewport.
- assets/js/main.js se carga en los doce módulos y es el punto común adecuado para medir hints.
- CSS existente .table-scroll ya implementa overflow-x:auto; no duplicar esta regla.

### Alcance
- modulos/modulo1.html: agregar .table-scroll--wide únicamente al wrapper de la tabla §1.2.10; conservar contenido y orden. Mantener el hint del glosario, pero ocultarlo cuando no haya overflow.
- assets/css/style.css: retirar el display por breakpoint y mostrar el hint mediante clase .is-visible.
- assets/js/main.js: medir scrollWidth > clientWidth; actualizar al cargar, redimensionar, cambiar estado de acordeones y cuando se active navegación por hash. Usar ResizeObserver cuando esté disponible y fallback de resize.
- No cambiar los contenidos ni anchos de otras tablas.

### Criterios de aceptación
1. Tabla eléctrica con ancho mínimo existente de 520 px y scroll interno real en 320/390 px.
2. Sin overflow horizontal del documento.
3. Hint eléctrico visible cuando hay overflow; oculto cuando no lo hay.
4. Hint del glosario oculto a 320/390 px si su tabla se ajusta al contenedor.
5. Hints de M8/M10/M11 reflejan overflow real tras la apertura de acordeones y al cambiar viewport.
6. No se alteran celdas, textos técnicos, orden ni atributos de accesibilidad de las regiones.
7. Respaldo exacto, diff acotado, Code Review y previsualización focalizada documentados.

### Resultado de implementación y previsualización
- Respaldos exactos creados antes de editar: modulo1.html SHA 3bc55e4f56c87630307653dba927d1b0a593c3c5; style.css SHA c43d771820e375175d7332d7499e9215747cc9bc; main.js SHA e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55.
- Cambios limitados: class table-scroll--wide en wrapper eléctrico M1; CSS de hints ocultos por defecto y visibles con is-visible; helper main.js que mide scrollWidth > clientWidth, usa ResizeObserver y MutationObserver fallback y actualiza al cargar, resize, navegación y apertura de acordeones.
- Code Review estático: PASS; contenido de tablas intacto, glosario sin min-width, los doce módulos conservan sus wrappers, no se modifica el flujo de scroll de página.
- Mockup Playwright 1.57.0 / Chromium 144.0.7559.96: 320/390/575/851 px con overflow eléctrico y hint visible; 576/700/768/915/1366 px sin overflow y hint oculto. Glosario sin overflow y hint oculto en todos los tamaños. Ancho de documento igual al viewport.
- Fallback sin ResizeObserver: MutationObserver detecta apertura de panel; hint pasa oculto→visible al abrir, visible→oculto al cambiar a 576 px y vuelve a visible a 390 px. Captura 390 px inspeccionada.
- Integración visual del sitio completo pendiente por falta de red en navegador local; no se declara validación integrada.

### Siguiente tarea
MAN-CORR-A04 — corregir alineación del propósito y economía editorial de títulos/metatexto en M1, previa auditoría independiente.
