# Plan QA — MAN-UX-RECEPTION-IMG-009F — legibilidad móvil del formulario

Fecha: 2026-12-03  
Rama: redesign/manual-ux-2026-11-30

## Hallazgo
- Recurso: assets/images/m3_formato_orden_trabajo_recepcion.webp, 1200×1031 px.
- En Chromium a 390 px, el contenedor muestra 308×265 px. Los campos y etiquetas pequeñas pierden legibilidad en la vista previa.
- No hay imagen rota ni alt ausente; el problema es de acceso al detalle, no de integridad del asset.

## Cambio propuesto
Añadir debajo de la vista previa un enlace accesible «Ver formulario ampliado» al mismo WebP original, con target=_blank y rel=noopener noreferrer. No editar ni redibujar el formulario y no modificar el texto técnico.

## Pruebas
1. Verificar href exacto y target seguro.
2. Abrir el enlace con Playwright y comprobar popup/HTTP 200 y que el contenido sea el WebP original.
3. Chromium M3 390/1366: enlace visible, foco teclado, sin overflow ni errores JS.
4. Comparación inversa: único cambio funcional es el enlace.
