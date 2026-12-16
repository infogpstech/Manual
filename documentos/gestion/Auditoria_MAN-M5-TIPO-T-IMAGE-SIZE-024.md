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

## Registro de commits y resultado
- Respaldo HTML: `0030eaf5499f3f3bf722730a3f82ea571c278f56`.
- Respaldo CSS: `6f015e0be9db58e0067e98eb93da35375bb6d066`.
- CSS (ancho 50 % y centrado): `e12fdcf87efcff7c45ce81c7197214dc0b939e5c`.
- Auditoría: `218f164a0069c25b5db21d36f8857e7ce062a4e5`.
- Checkpoint: `997c43ed6e34b20597875ad48bfb5c2e84d46c55` (actualización previa a este registro).
- Verificación final: HTML idéntico al respaldo; CSS idéntico al respaldo salvo la regla objetivo; la imagen conserva proporción y queda centrada. HEAD de rama: `e12fdcf87efcff7c45ce81c7197214dc0b939e5c`. HEAD de `main`: `cc2891420a52ec2418c6bebdba11a972cd7735f4`.
