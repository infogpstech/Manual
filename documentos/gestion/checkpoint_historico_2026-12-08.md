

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

> Registro trasladado desde checkpoint.md al superar el límite de 30 entradas recientes (2026-12-08).

## MAN-CP-MAN-CORR-A03-INICIO-119 (2026-12-07)
- **Tarea:** MAN-CORR-A03 — corregir la legibilidad de la tabla eléctrica M1 y mostrar el aviso de desplazamiento solo cuando exista overflow real.
- **Fase:** 1 — UX y diseño responsive. **Autorización:** continuidad aprobada por el responsable («continua»).
- **Hallazgos:** QA-VIS-033 y QA-VIS-054; M1 §1.2.10, tabla de tres columnas.
- **Auditoría de archivos:** modulos/modulo1.html líneas 288–302 (tabla eléctrica y hint), líneas 339–369 (glosario); assets/css/style.css líneas 157–159 (wrapper y min-width 520px solo para .table-scroll--wide), 324–325 (hint visible incondicionalmente en ≤700 px); assets/js/main.js SHA e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55 (no contiene lógica de hints, pero se carga en los doce módulos).
- **Causa:** el wrapper de la tabla eléctrica carece de .table-scroll--wide, por lo que no recibe min-width 520px y sus tres columnas se comprimen. El hint se muestra por breakpoint, no por overflow. La tabla de glosario (dos columnas) no desborda en 320/390 px, pero también muestra el hint.
- **Dependencias:** M8, M10 y M11 también usan .table-scroll-hint; el ajuste global debe mostrar el aviso solo cuando el wrapper anterior tenga scrollWidth > clientWidth. Los doce módulos cargan main.js.
- **Cambio mínimo planificado:** agregar .table-scroll--wide al wrapper de M1 §1.2.10; cambiar CSS para mostrar el hint mediante clase .is-visible; añadir en main.js medición de overflow con ResizeObserver, actualización al redimensionar y al abrir acordeones/hash. No cambiar textos técnicos ni las tablas de otros módulos.
- **Previsualización preliminar:** con el wrapper wide, la tabla eléctrica tiene 520 px de ancho y desborda wrappers de 264 px (320 viewport) y 334 px (390 viewport); el glosario permanece ajustado al ancho y no desborda. El hint actual aparece en ambos por CSS, confirmando falso positivo en glosario.
- **Tarea realizada en este commit:** auditoría focalizada y checkpoint de inicio; aún no se modifica código.
- **Siguiente paso inmediato:** crear respaldos exactos de modulo1.html, style.css y main.js; aplicar el cambio mínimo y verificar mockup en 320/390/575/576/768/1366 px.
- **HEAD anterior:** ddb48bc205be79341c567549ab4289f0d8267eec. **main:** 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin cambios).




