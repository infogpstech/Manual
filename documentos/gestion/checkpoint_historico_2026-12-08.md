

> Registros trasladados desde checkpoint.md al superar el límite de 30 entradas recientes (2026-12-08).

## MAN-CP-MAN-CORR-A01-INICIO-117 (2026-12-07)
- **Tarea:** MAN-CORR-A01 — sincronizar el enlace activo del índice lateral con la sección visible al desplazarse manualmente.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua») para ejecutar la siguiente tarea registrada.
- **Auditoría completada:** `assets/js/navigation.js` SHA `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`, 456 líneas; función `updateActiveLink()` líneas 175–180 solo consulta `location.hash`; invocaciones en clic/TOC, `hashchange`, `popstate` y carga de TOC. No existe listener de scroll ni `IntersectionObserver`.
- **Estructura de TOC:** `loadTOC()` genera enlaces a acordeones con IDs dinámicos `tema-mN-X` (líneas 394–403); M3 agrega subenlaces a encabezados con `data-toc-label` (405–417). El índice contiene enlaces a los doce módulos; solo deben observarse enlaces cuyo pathname coincida con el módulo abierto.
- **Presentación existente:** `assets/css/style.css` línea 11 ya define `a[aria-current="location"]`; no hace falta cambiar CSS para el estado activo.
- **Riesgo identificado:** los IDs pueden repetirse entre módulos; filtrar por pathname actual evita activar el primer enlace de otro módulo. No modificar hash/history al desplazar manualmente.
- **A02 relacionado:** `assets/css/style.css` usa offset final `scroll-margin-top:3.5rem` más `scroll-padding-top:1rem`; mockup focalizado en Chromium/Playwright mostró targets debajo del sticky en 360/390/768 y botón oculto en 1366. La inspección integrada sigue pendiente por falta de red. Auditoría A02 corregida para reflejar el valor real.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint de inicio A01; aún no se modifica `navigation.js`.
- **Siguiente paso inmediato:** implementar sincronización con `IntersectionObserver` (con fallback de scroll pasivo si no está disponible), limitado a destinos del módulo actual, conservar la actualización por hash y evitar crear entradas de historial al hacer scroll.
- **HEAD anterior:** a27f40c9ad0e4caf6c048afbac77d097502175af. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).



## MAN-CP-MAN-CORR-A01-IMPLEMENTACION-118 (2026-12-07)
- **Tarea realizada:** MAN-CORR-A01 — se sincronizó el enlace activo del índice con los destinos visibles del módulo actual.
- **Archivo:** `assets/js/navigation.js`; SHA de respaldo exacto `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`.
- **Implementación:** `setActiveLink()`; `updateActiveLink()` filtrado por pathname + hash; `initializeScrollTracking()` con `IntersectionObserver`, banda de activación dinámica y fallback pasivo con `requestAnimationFrame`.
- **Code Review estático:** PASS. Se conservan hash/popstate, foco y apertura de acordeones; scroll manual no cambia URL/history; solo se observa el módulo actual, incluyendo subenlaces M3.
- **Mockup:** Playwright 1.57.0 / Chromium 144.0.7559.96. Scroll manual a dos acordeones y un subencabezado M3 en 390×844, 768×1024 y 1366×900: enlace correcto activo, otro módulo con ID coincidente inactivo, un solo aria-current y hash intacto. Fallback sin IO PASS en 390×844 y 1366×900. Capturas mockup móvil/escritorio revisadas.
- **Limitación:** el sitio completo no pudo cargarse por falta de resolución de red en el navegador local; integración visual real pendiente. No se declara validación integrada.
- **Siguiente tarea:** MAN-CORR-A03 — legibilidad y desplazamiento de la tabla eléctrica M1. A02 mantiene pendiente confirmación integrada del sitio completo.
- **HEAD anterior:** ae87770448ba6d7127ab31fefd625a38a301cd12. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).


