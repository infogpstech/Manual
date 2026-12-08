# Registro de tareas activas — continuación 54

## MAN-CORR-A01 — sincronizar navegación activa con scroll

- **Fecha:** 2026-12-07.
- **Fase:** 1 — UX y diseño responsive.
- **Prioridad:** media.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Base protegida:** `main` — NO MODIFICAR.
- **Estado:** IMPLEMENTACIÓN JS Y PREVISUALIZACIÓN LOCAL COMPLETADAS; integración del sitio completo pendiente de red.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-A01-INICIO-117.

### Requisitos iniciales
- El enlace activo del índice lateral debe seguir la sección visible durante el desplazamiento manual.
- Mantener la navegación por hash, enlaces profundos, popstate, apertura de acordeones, foco y comportamiento móvil/escritorio.
- No cambiar el hash ni agregar entradas al historial por desplazamiento manual.

### Requisitos derivados de auditoría
- `updateActiveLink()` solo asigna `aria-current="location"` al enlace cuyo fragmento coincide con `location.hash`.
- No existe listener de scroll ni `IntersectionObserver`.
- El índice genera enlaces a los 12 módulos; en M3 existen además subenlaces a encabezados internos.
- Los acordeones reciben IDs dinámicos `tema-mN-X`.
- Los IDs de distintas páginas pueden repetirse; solo se observan enlaces cuyo pathname sea el de la página actual.
- CSS ya dispone de estilo visual para `a[aria-current="location"]`; no requiere cambio.

### Alcance
- Modificar únicamente `assets/js/navigation.js`.
- Observar destinos vinculados al módulo actual, incluyendo acordeones y subencabezados M3.
- Usar `IntersectionObserver` para mantener el enlace activo de forma eficiente; si no está disponible, usar listener pasivo de scroll con actualización limitada por `requestAnimationFrame`.
- Definir una zona de activación debajo del control sticky (offset efectivo aproximado 72 px).
- Conservar actualización inmediata al navegar por hash y al usar atrás/adelante.
- No cambiar la URL/hash al hacer scroll manual.

### Criterios de aceptación
1. Al desplazarse manualmente, el enlace resaltado cambia a la sección visible.
2. Solo un enlace tiene `aria-current="location"`.
3. No se activa un enlace de otro módulo con un ID coincidente.
4. Los subenlaces M3 se sincronizan correctamente.
5. Hash, popstate, apertura de acordeones y foco siguen funcionando.
6. No se generan entradas de historial durante el scroll.
7. Diff limitado, respaldo exacto, Code Review y previsualización focalizada documentados.
8. No declarar prueba visual integrada si el sitio completo no pudo renderizarse.

### Resultado de MAN-CORR-A01
- Respaldo exacto de `assets/js/navigation.js`: SHA `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`; no se versionó.
- Implementación: `setActiveLink()`, actualización de hash filtrada por pathname y `initializeScrollTracking()` con IntersectionObserver; fallback pasivo con requestAnimationFrame.
- Code Review estático: PASS; un solo enlace activo, path actual, acordeones dinámicos y subenlaces M3 cubiertos; no modifica hash/history en scroll.
- Mockup local: PASS en 390×844, 768×1024 y 1366×900; targets de dos acordeones y subencabezado M3 activan el enlace correcto; enlace de otro módulo con ID coincidente permanece inactivo; hash sin cambios.
- Fallback sin IntersectionObserver: PASS en 390×844 y 1366×900.
- Capturas del mockup 390×844 y 1366×900 inspeccionadas; el sitio completo no pudo cargarse por falta de red, por lo que la integración visual real queda pendiente.

### Estado de MAN-CORR-A02
- CSS implementado y mockup focalizado verificado en 360/390/768/1366.
- Inspección integrada del sitio completo pendiente por falta de red en el navegador local; mantener ese pendiente registrado sin bloquear esta tarea independiente.

### Siguiente tarea
Después de A01, continuar con MAN-CORR-A03 — legibilidad y desplazamiento de la tabla eléctrica M1.
