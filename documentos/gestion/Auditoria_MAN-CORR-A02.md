# Auditoría focalizada — MAN-CORR-A02: sticky y encabezados

- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Checkpoint:** MAN-CP-MAN-CORR-A02-INICIO-114.
- **Hallazgos base:** QA-VIS-070–080 y QA-VIS-087 de `Auditoria_QA_Visual_Funcional_2026-12-07.md`.

## Evidencia previa reproducible
Los informes QA registran el control «Contenido» en y=8–56 px y encabezados desplazados a y=16–64 px en viewports móviles/tablet. La intersección está confirmada en 360, 390 y 768 px. En 1366 px el botón no se presenta y no existe intersección. Los módulos 2–12 contienen el mismo control; módulo 1 comparte la misma estructura.

## Inspección de código

| Archivo | Ubicación | Estado observado | Impacto |
|---|---|---|---|
| `assets/css/style.css` | línea 1 | `html{scroll-padding-top:1rem}` | Reserva 16 px; insuficiente para el control sticky. |
| `assets/css/style.css` | líneas 16–18 | `.manual-nav-toggle` se muestra sticky en ≤850 px con `top:8px`, padding vertical 10 px y margen inferior 10 px | El control permanece en la parte superior del viewport. |
| `assets/css/style.css` | línea 108 | `#contenido-manual{scroll-margin-top:18px}` | Regla exclusiva de portada; no cubre destinos de módulos. |
| `assets/js/navigation.js` | líneas 145–180 | `navigateToHash` abre acordeones/paneles y llama `scrollIntoView({behavior, block:"start"})` | Alinea el destino en el inicio del viewport sin offset específico para el control sticky. |
| `modulos/modulo1.html`–`modulo12.html` | estructura inicial y contenido | control `.manual-nav-toggle`; encabezado `#inicio-modulo`; paneles con IDs; acordeones reciben IDs en JS | Un offset CSS común puede cubrir los destinos sin duplicar reglas por módulo. |

## Diagnóstico
La evidencia coincide con un problema de offset de desplazamiento, no con un error en el cálculo de hash ni en el control de apertura del panel. La navegación solicita alineación `block:start`, mientras el control sticky ocupa la franja superior. La regla de scroll-padding global de 1rem no reserva la altura necesaria y los targets de los módulos carecen de scroll-margin propio.

## Cambio mínimo propuesto
Añadir dentro de `@media(max-width:850px)` una única regla CSS para:
- `.manual-layout .container > header[id]`
- `.manual-layout main [id]`
- `.manual-layout main .accordion`

con `scroll-margin-top:3.5rem`. Esto cubre el encabezado inicial, los encabezados con IDs, los paneles y los acordeones a los que JavaScript asigna IDs. No modifica la portada, el CSS de escritorio ni la lógica de navegación.

## Dependencias y riesgos
- No hay dependencia de contenido técnico ni de fuentes OEM.
- Riesgo bajo: el cambio solo afecta alineación vertical de destinos internos de módulos en ≤850 px.
- Verificar que los acordeones con IDs dinámicos, los paneles directos y los encabezados con `data-toc-label` quedan visibles.
- El margen de 3.5rem deja aproximadamente 16 px libres bajo el botón (alto observado ~48 px, top 8 px); no debe producir un salto excesivo ni afectar la portada.

## Estado
Auditoría terminada; implementación autorizada. Ningún archivo productivo se ha modificado en esta auditoría.


## Resultado de implementación — 2026-12-07

- **Respaldo exacto:** blob SHA `1f0e46677acdb6e7dc0b67785c6d57c8e278d8d7` (coincide con el SHA original del archivo, sin cambios).
- **Archivo modificado:** `assets/css/style.css`.
- **Cambio:** dentro de `@media(max-width:850px)` se añadió una sola regla:
  ` .manual-layout .container>header[id],.manual-layout main [id],.manual-layout main .accordion{scroll-margin-top:3.5rem} `
- **Cobertura:** encabezado `#inicio-modulo`, encabezados/secciones/paneles con ID y botones accordion (incluidos los IDs asignados dinámicamente por `navigation.js`).
- **Comparación con respaldo:** PASS. El archivo pasa de 376 a 377 líneas; solo se añadió la regla indicada. No hay cambios en `navigation.js`, HTML de módulos ni portada.
- **Code Review estático:** PASS. El selector queda limitado al layout de módulos y al breakpoint móvil/tablet; 3.5rem (56 px) más el scroll-padding existente de 1rem (16 px) da un offset efectivo de 72 px; la previsualización confirmó ~16 px de separación respecto del botón. No se altera la navegación hash/foco ni el comportamiento desktop.
- **Previsualización local focalizada:** PASS en mockup de estructura y estilos relevantes. Playwright 1.57.0 con Chromium 144.0.7559.96; se inspeccionaron capturas 390×844 y 768×1024. Se probaron targets accordion, panel y encabezado en 360×800, 390×844, 768×1024 y 1366×900; cero intersecciones. La página completa del repositorio no pudo cargarse por falta de acceso de red, por lo que queda pendiente la confirmación integrada.
- **Estado:** cambio CSS implementado y revisado estáticamente; aceptación visual final permanece pendiente.


## Actualización de alcance por QA-VIS-076 (2026-12-07)
La inspección observacional M7 registra solapamiento del control sticky «Contenido» con el encabezado «Configuración básica para corte de ignición» a 360/390/768 px. Se mantiene dentro de MAN-CORR-A02. No se declara corregido por la previsualización de mockup; requiere validación integrada y revisión de encabezados que no tengan ID.
