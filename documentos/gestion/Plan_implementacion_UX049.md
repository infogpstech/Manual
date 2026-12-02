# Plan UX049 — consolidación de estilos del título de portada

**Tarea:** MAN-UX-AUD-035  
**Checkpoint de inicio:** MAN-CP-UX-AUD-035-START  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** f781a7037d308a89786873d1c82d55772d9e55f5

## Auditoría
El CSS redefine H1 y subtítulo en bloques separados. El valor efectivo de cascada está documentado en Auditoría.md. El HTML mantiene el H1 «Manual de capacitación<br><span>Técnica</span>».

## Alcance
- Consolidar `.cover-copy h1` en una sola regla base con max-width:none, text-align:center, font-size clamp(2rem,5vw,3.3rem), line-height:1.12, letter-spacing:-.025em, margin:0 auto 18px y color #29343d.
- Mantener una sola regla móvil para el tamaño H1: clamp(1.85rem,8vw,2.65rem).
- Consolidar `.cover-copy .portal-subtitle` en una regla base centrada, font-size clamp(1rem,1.5vw,1.15rem), line-height:1.65, max-width:48ch, margin:0 auto y color var(--muted).
- Eliminar las reglas duplicadas/sobrescritas de estos selectores. Mantener `.cover-copy h1 span`, portada, grid, imagen, CTA, breakpoints y el resto del CSS sin cambios.

## Respaldo
Copia exacta de assets/css/style.css en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-035/assets__css__style.css. Blob original: cce907add5832016b6f8cc1b518729c05addc6e1.

## Verificación
1. Comparación inversa contra respaldo; comprobar que solo cambian las reglas H1/subtítulo especificadas.
2. Comparar estilos computados antes/después en Chromium para 1440×900, 768×1024 y 390×844.
3. Generar capturas antes/después de la portada en escritorio, tablet y móvil.
4. Confirmar que H1 conserva dos líneas y el subtítulo mantiene alineación centrada.
5. Revisar diff CSS, sintaxis y Code Review. No modificar index.html ni assets.


## Resultado de implementación y QA
Las reglas duplicadas del H1/subtítulo se consolidaron sin cambiar los estilos computados. Chromium/Playwright comparó antes y después en escritorio 1440×900, tablet 768×1024 y móvil 390×844; las tres capturas del harness aislado resultaron pixel-identical. La imagen real de portada y el sitio desplegado no se incluyeron en el harness, por lo que QA de publicación queda pendiente.
