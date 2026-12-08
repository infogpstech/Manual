# Registro de tareas activas — continuación 53

## MAN-CORR-A02 — corregir solapamiento sticky/encabezados en móvil y tablet

- **Fecha:** 2026-12-07.
- **Fase:** 1 — UX y diseño responsive.
- **Prioridad:** alta; defecto transversal documentado en QA-VIS-070–080 y QA-VIS-087.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Base protegida:** `main` — NO MODIFICAR.
- **Estado:** EN IMPLEMENTACIÓN.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-A02-INICIO-114.

### Requisitos iniciales
- Corregir la superposición del botón sticky «Contenido» con encabezados/targets de navegación en viewports 360, 390 y 768 px.
- Mantener el botón sticky y su comportamiento de apertura/cierre.
- Mantener navegación por hash, enlaces profundos, popstate, foco accesible y comportamiento de escritorio.
- No modificar contenido, módulos ni documentos Word/PDF fuente.

### Requisitos derivados de auditoría
- El botón móvil usa `.manual-nav-toggle { position:sticky; top:8px; }` en `assets/css/style.css`.
- `html` conserva `scroll-padding-top:1rem`; no existe margen suficiente para los destinos de navegación de los módulos.
- `assets/js/navigation.js` ejecuta `scrollIntoView({behavior, block:"start"})`; los acordeones reciben IDs dinámicos y los paneles/encabezados tienen IDs directos.
- QA-VIS-070–080 y QA-VIS-087 registran el solapamiento en móvil/tablet y ausencia del defecto en escritorio 1366 px.

### Alcance de implementación
- Modificar únicamente `assets/css/style.css`, mediante una regla responsive para los encabezados y destinos internos de `.manual-layout`.
- Reservar un margen superior equivalente a la altura del control sticky más separación visual (objetivo inicial: 4.5rem).
- No cambiar `navigation.js` salvo que la comparación posterior demuestre que CSS no cubre un destino real.
- No modificar `#contenido-manual` ni el índice principal/portada.

### Criterios de aceptación
1. Al navegar a un encabezado/accordion/panel por índice o hash, el destino queda completamente visible debajo del control sticky, sin intersección.
2. Se conserva la posición y visibilidad del control en móvil/tablet.
3. En 1366 px el comportamiento de escritorio no cambia.
4. No hay cambios en la lógica de apertura/cierre, foco, hashchange o popstate.
5. Diff limitado a la regla necesaria; Code Review sin bloqueos.
6. La inspección visual manual se registra por viewport; si no se dispone de navegador, no declarar PASS visual y mantener esa limitación explícita.

### Evidencia y resultado
- Auditoría de código: completada.
- Respaldo exacto: se crea antes de editar; no se versiona.
- Comparación de diff y Code Review: pendientes.
- Inspección visual en navegador: pendiente de disponibilidad.
- Pruebas automatizadas: no se ejecutarán conforme a la prioridad normativa de QA manual focalizado.

### Siguiente tarea
Tras cerrar MAN-CORR-A02, continuar con **MAN-CORR-A01 — sincronizar navegación activa con scroll** (solo después de auditar ese alcance y crear su checkpoint de inicio).
