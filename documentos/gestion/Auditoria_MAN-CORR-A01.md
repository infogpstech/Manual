# Auditoría focalizada — MAN-CORR-A01: estado activo de navegación

- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Checkpoint:** MAN-CP-MAN-CORR-A01-INICIO-117.
- **Hallazgo base:** QA-VIS-001 de `Auditoria_QA_Visual_Funcional_2026-12-07.md`.

## Evidencia y archivos

| Archivo | Ubicación | Observación | Impacto |
|---|---|---|---|
| `assets/js/navigation.js` | líneas 175–180 | `updateActiveLink()` borra `aria-current`, lee `location.hash` y asigna estado solo al enlace cuyo href termina con ese hash. | El estado no sigue desplazamiento manual sin cambio de hash. |
| `assets/js/navigation.js` | líneas 107–117, 119–130 | Los clics del índice y resultados de búsqueda actualizan hash, navegan y actualizan el enlace. | Debe conservarse el comportamiento existente. |
| `assets/js/navigation.js` | líneas 394–417 | Se generan enlaces para acordeones con IDs dinámicos y subenlaces M3 para encabezados `data-toc-label`. | El observador debe mapear esos destinos. |
| `assets/js/navigation.js` | líneas 442–443 | `hashchange` y `popstate` llaman a `navigateToHash(true)` y `updateActiveLink()`. | No reemplazar ni duplicar esos eventos. |
| `assets/css/style.css` | línea 11 | Existe estilo para `a[aria-current="location"]`. | No se requiere modificación CSS. |

## Diagnóstico
La lógica existente sincroniza el índice con el fragmento de URL, no con la sección que ocupa la zona visible del documento. El desplazamiento manual no cambia el fragmento; por eso el resaltado permanece obsoleto. El índice es global y contiene rutas a los doce módulos, por lo que un selector basado solo en el fragmento puede escoger un enlace de otra página si los IDs coinciden.

## Diseño de corrección
- Limitar los enlaces observados a aquellos cuya URL resuelta tenga el mismo pathname que la página actual.
- Resolver cada fragmento al elemento DOM correspondiente; incluir acordeones (IDs creados en `loadTOC`) y subencabezados M3.
- Preferir `IntersectionObserver` con banda de activación inmediatamente debajo del control sticky; seleccionar el destino visible más cercano al inicio de esa banda.
- Añadir fallback de scroll pasivo y `requestAnimationFrame` solo si `IntersectionObserver` no está disponible.
- Centralizar la asignación para garantizar un solo `aria-current="location"`.
- Mantener hash/popstate para navegación explícita; el scroll manual solo cambia el estado visual/ARIA y nunca modifica history.

## Riesgos y controles
- Múltiples secciones pueden intersectar simultáneamente: elegir la más cercana al inicio de la banda y no la última entrada recibida.
- Acordeones cerrados contienen destinos ocultos: observarlos no debe activar enlaces hasta que se hagan visibles.
- En M3 hay enlaces anidados a encabezados: deben participar en la misma selección sin perder el vínculo al módulo.
- La lista de módulos en la portada no debe activar un destino del manual como si estuviera dentro de un módulo (`currentModule === 0`).
- Evitar un listener de scroll redundante cuando IntersectionObserver esté disponible.

## Estado
Auditoría completada; implementación autorizada. No se ha modificado código en este documento.


## Resultado de implementación y previsualización — 2026-12-07

- **Respaldo exacto:** blob SHA `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf`, idéntico al SHA original de `assets/js/navigation.js`.
- **Archivo modificado:** `assets/js/navigation.js`.
- **Cambios:** se centralizó la asignación de `aria-current` en `setActiveLink()`; `updateActiveLink()` ahora filtra por pathname actual además de hash; se añadió `initializeScrollTracking()` para observar solo destinos del módulo abierto.
- **Mecanismo:** `IntersectionObserver` con banda dinámica de activación (72 px en móvil/tablet, 16 px en escritorio y 20% de altura visible); fallback pasivo de scroll limitado por `requestAnimationFrame` si IntersectionObserver no está disponible. El observador se reconstruye al cambiar el viewport.
- **Cobertura:** IDs dinámicos de acordeones y subenlaces M3 con `data-toc-label`; enlaces de otros módulos excluidos incluso cuando comparten fragmento/ID.
- **Code Review:** PASS estático. El scroll manual solo cambia el estado visual/ARIA; no altera `location.hash` ni crea entradas de historial. Hashchange/popstate y handlers existentes se conservan.
- **Previsualización local:** Playwright 1.57.0 / Chromium 144.0.7559.96. En 390×844, 768×1024 y 1366×900 se desplazó a dos acordeones y un subencabezado M3; el enlace correcto quedó activo y el enlace de otro módulo permaneció inactivo. Un solo `aria-current` por vez; hash sin cambio. Fallback sin IntersectionObserver verificado en 390×844 y 1366×900.
- **Inspección visual:** capturas de mockup revisadas en móvil y escritorio. No es render del sitio completo; falta validación integrada porque el navegador no puede acceder a GitHub por restricción de red del entorno.
- **Estado:** implementación y mockup focalizado PASS; integración visual del sitio completo pendiente.
