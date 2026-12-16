# Auditoría — MAN-M5-TIPO-T-IMAGE-SIZE-024

- Fecha: 2026-12-16.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama `main`: fuera de alcance; no modificada.
- Estado inicial: HEAD `fb0589db483126d3794a306f6946316eceeb794b`.

## Solicitud
Reducir al 50 % el tamaño visual de `m5_empalme_tipoT_2.png` en §5.3.2, conservando el resto del contenido y la composición.

## Implementación
- Se modificó únicamente la regla CSS específica de `.m5-type-t-detail-figure`, estableciendo su ancho en `50%` y centrando la figura dentro de la columna derecha.
- La imagen mantiene `width:100%` respecto de su figura, por lo que su tamaño visual queda reducido a la mitad del ancho anterior.
- No se modificaron HTML, textos, orden, atributos de imagen, otras figuras ni estilos compartidos.
- Se guardaron respaldos íntegros de HTML y CSS previos.

## Validación estática
- Cambio CSS localizado en una única regla.
- HTML sin cambios respecto al estado inicial.
- Las reglas internas de la imagen conservan `width:100%`, `max-width:100%` y `height:auto`.
- No se modificaron otras reglas CSS.
- QA visual en navegador: pendiente.
