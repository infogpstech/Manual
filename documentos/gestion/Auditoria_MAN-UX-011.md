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
