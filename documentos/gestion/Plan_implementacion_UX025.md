# Plan de implementación UX025 — tablas responsive y contraste de estados

**Tareas:** MAN-UX-TEST-071 / MAN-UX-A11Y-076  
**Checkpoint de inicio:** MAN-CP-UX-AUD-125  
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Evitar desbordamiento de la tabla ancha de M1 en móvil y elevar a 3:1 el borde de estado hover de las tarjetas, sin cambios visuales amplios.

## Respaldos
- M1: `modulos/modulo1.html`, blob `6082ce69a9eec70fcb6188b0da012853d9fd7fa3`.
- M8: `modulos/modulo8.html`, blob `edd42d335e336298392c93bc72ee5c87fc104ff9`.
- CSS: `assets/css/style.css`, blob `11b273d85907ab75691270c8bd03335db22991b4`.

## Cambios
1. Envolver únicamente la tabla de M1 en un contenedor `.table-scroll` con `role=region`, `aria-label` descriptivo y `tabindex=0`.
2. CSS del contenedor: `max-width:100%; overflow-x:auto; overscroll-behavior-inline:contain; -webkit-overflow-scrolling:touch`.
3. Asignar a esa tabla un ancho mínimo de 520px para preservar lectura de cuatro columnas y generar scroll a 320/375 px.
4. Dar al contenedor un foco visible coherente con el estilo global.
5. Cambiar solo `.module-card:hover` border-color de #92989d a #7d8389 (contraste 3.57:1 con #f6f7f7).
6. No envolver M8 ni forzar scroll horizontal en su tabla de dos columnas salvo evidencia posterior.

## Contraste calculado
Texto principal 14.82:1; muted 5.47:1; enlaces 11.38:1; hover 17.75:1; acordeón activo 12.18:1; foco 5.81:1; encabezado tabla 13.57:1; avisos 13.58:1; CTA 9.96:1; botón módulo 8.84:1. El único incumplimiento detectado en estados muestreados es borde hover de tarjeta 2.72:1.

## Pruebas
- Solo una tabla M1 queda dentro de wrapper accesible; M8 permanece sin wrapper.
- Tabla M1 conserva sus 4 columnas, 3 filas, texto, encabezados y datos.
- El wrapper permite scroll y puede recibir foco por teclado.
- CSS de hover pasa 3:1; otros colores y reglas permanecen sin cambios.
- Texto visible, imágenes, links e IDs preservados.
- GitHub Pages build/deploy.
- Navegador real a 320/375/768/851/1280, orientación y lector de pantalla pendiente de entorno autorizado.

## Aceptación
M1 tiene scroll horizontal accesible en ancho reducido; M8 no recibe scroll innecesario; hover de tarjeta alcanza al menos 3:1; no se declara aceptación visual sin navegador.


## Resultado de implementación — MAN-126
- M1: wrapper horizontal accesible aplicado a la tabla de cuatro columnas; ancho mínimo 520px y foco visible.
- M8: tabla de dos columnas sin wrapper, sin cambios.
- Hover de tarjeta: borde #7d8389, ratio 3.57:1 frente al fondo #f6f7f7.
- Texto visible, IDs, hrefs y src de M1 preservados; CSS braces balanceados; sin reglas duplicadas.
- Browser/lector de pantalla y Pages build pendientes.


## Code Review — MAN-127
- Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707.
- Blocking issues: 0; non-blocking de código: 0; nitpicks que requieran cambio: 0.
- M1 wrapper accesible y min-width revisados; M8 permanece fluida.
- Borde hover 3.57:1; focus outline 2px; texto/IDs/links/src preservados.
- GitHub Pages build/deploy run 46724558028: success.
- Resultado: favorable. Browser/lector de pantalla siguen pendientes.
