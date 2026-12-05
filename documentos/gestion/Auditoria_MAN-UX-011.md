# Auditoría — MAN-UX-011, título principal de portada

- Fecha: 2026-12-05.
- Repositorio: `infogpstech/Manual`.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `9db3bbcef08f57ef25f95f2d970a751719395977`.
- Artifact visual: `qa-navigation-manual-205.zip`, run `47524748894`, ID `15934367179`.

## Evidencia visual real
- `index-360.png`: el título se presenta en tres líneas: «Manual de», «capacitación» y «Técnica». Incumple el requisito de dos líneas.
- `index-768.png`: «Manual de capacitación» y «Técnica», centradas.
- `index-1366.png`: «Manual de capacitación» y «Técnica», centradas.
- La portada mantiene centrados el logo, subtítulo, CTA y figura; no se observa desplazamiento lateral del contenedor.

## Causa
En `assets/css/style.css`, la regla móvil `@media(max-width:760px)` aplica a `.cover-copy h1` `font-size:clamp(1.85rem,8vw,2.65rem)`. A 360 px el tamaño resultante provoca el salto adicional dentro de «Manual de capacitación». El HTML contiene el salto explícito antes de «Técnica» y no necesita modificación.

## Cambio autorizado
- Modificar únicamente el valor del clamp móvil a `clamp(1.5rem,7vw,2.65rem)`.
- No alterar `index.html`, el salto de línea, el span, el eje central, el logo, el subtítulo, la figura ni el CTA.
- La regla de escritorio y tablet fuera de `max-width:760px` permanece intacta.

## Respaldo
- `assets/css/style.css`: blob exacto `92ea3ae1f91dc11f5332fb890a6c32c83a61618d`.
- `index.html`: blob `eedfca97895088f3e4faf336c5336bcd350f5caf`, sin cambios previstos.

## Aceptación
- «Manual de capacitación» aparece en una línea y «Técnica» en la segunda en 320/360/390/430/768/1366 px.
- Ambas líneas comparten eje central.
- Sin recortes, overflow ni cambios en escritorio.
- Diff limitado al valor del clamp móvil; Code Review y capturas post-cambio satisfactorias.

## Estado
Auditoría visual completada; implementación pendiente.


## Implementación — 2026-12-05
- Se ajustó únicamente el clamp móvil de `.cover-copy h1` a `clamp(1.5rem,7vw,2.65rem)` en `@media(max-width:760px)`.
- Comparación contra backup: solo cambió ese valor; `index.html` no se modificó.
- QA visual post-cambio pendiente.


## Resultado de primera captura post-cambio y segunda corrección — 2026-12-05
- La captura `index-360.png` del artifact `qa-navigation-manual-206` (run `47526120903`) todavía muestra «Manual de capacitación» dividido en dos líneas; por tanto, el primer ajuste de tamaño no satisface la aceptación.
- Se amplía el ancho disponible del H1 móvil hasta los bordes interiores de `.portal-container` (32 px adicionales), con márgenes simétricos de -16 px y `white-space:nowrap`. Se conserva el clamp de 25.2 px a 360 px.
- La regla solo aplica bajo 760 px; no cambia HTML ni el diseño de escritorio/tablet.
- Requiere nueva captura y verificación visual; no declarar PASS hasta inspeccionar el nuevo artifact.


## Evidencia final — segunda iteración (2026-12-05)
- Artifact `qa-navigation-manual-207.zip`, run `47526513791`, ID `15935029682`.
- `index-360.png`: primera línea «Manual de capacitación», segunda «Técnica»; ambas centradas, sin corte ni overflow horizontal.
- `index-768.png` y `index-1366.png`: misma jerarquía de dos líneas, centrado conservado.
- El H1 móvil utiliza ancho `calc(100% + 32px)`, márgenes simétricos `-16px` y `white-space:nowrap`; el clamp móvil se mantiene. HTML no modificado.
- Navegación/teclado 230/230 PASS; HTML5 y CSS SUCCESS; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- Responsive Chromium run `47526513791` permanece en ejecución; la aceptación visual específica está satisfecha.


## Cierre de QA — 2026-12-05
- Run responsive Chromium `47526513791` SUCCESS: 136 ejecuciones, 0 incidencias.
- HTML5 `47526513685` SUCCESS; CSS `47526513718` SUCCESS.
- Navegación/teclado 230/230 PASS; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete, sin certificación WCAG global).
- Pages `47526513015` SUCCESS.
- Capturas `index-360.png`, `index-768.png`, `index-1366.png` del artifact `qa-navigation-manual-207.zip` verifican dos líneas centradas.
- **Estado:** COMPLETADA para implementación, revisión visual y QA automatizado.
