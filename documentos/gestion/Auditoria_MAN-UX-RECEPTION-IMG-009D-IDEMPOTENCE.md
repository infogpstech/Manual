# Auditoría — MAN-UX-RECEPTION-IMG-009D: idempotencia de imágenes de seguridad/encendido
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
HEAD auditado: d60a96a3dc6172cea2d42aa9057cdecb0289eaa5
Run: 47129713277

## Hallazgo
El integrador `scripts/integrar_imagenes_seguridad_m3.py` falla con «BLOCKING: ancla del procedimiento de encendido ausente o duplicada». La ancla buscada esperaba una imagen `m1_inspeccion_de_vehiculo_7.png` inmediatamente después de un párrafo; la estructura M3 actual cambió a listas de pasos semánticos con figuras.

## Estado real del contenido
- `modulos/modulo3.html`, blob `e445333b34cfc45a1f748b9c9d60444e18684ef9`.
- Las cuatro imágenes ya están integradas dentro de `figure.procedure-step__media` en sus pasos correspondientes: freno de estacionamiento, pedal de freno, selector de cambios y botón Start/Stop.
- Los assets ya existen en el repositorio:
  - `m3_freno_estacionamiento.webp`: blob `25942d9c278fc1d6db5a9b8a50e11bd5053104c3`.
  - `m3_pedal_freno_arranque.webp`: blob `ff3a27ccab5175048244ebfc2736a61d0994874c`.
  - `m3_selector_cambios.webp`: blob `50094a0763b5d0014c895df726fea3790fa2342f`.
  - `m3_boton_start_stop.webp`: blob `9a7942ed9e815800cf10a96d5ef29097da29ac4c`.
- La tarea MAN-UX-RECEPTION-IMG-009D ya tenía cierre histórico con commit `80b045d9f45723a2b89b8584b751998cbc3724c6` y Actions `46794312159` SUCCESS. La estructura actual de M3 reorganizó las imágenes dentro del procedimiento paso a paso, por lo que el antiguo integrador de cuadrícula quedó obsoleto.

## Riesgo del comportamiento anterior
- Si se cambiaba el ancla sin revisar la estructura, el integrador habría insertado una segunda copia de imágenes que ya están presentadas junto a las instrucciones que ilustran.
- El script reescribía assets y preparaba un commit de contenido duplicado, pese a que la tarea ya estaba implementada.

## Corrección
- Se convierte el script en auditor idempotente: valida hashes/dimensiones de las fuentes, validez/dimensiones de WebP, referencias únicas, alt no vacío, ubicación dentro de figure e IDs únicos.
- No vuelve a insertar imágenes, no cambia CSS/HTML/assets y no genera commit funcional.
- Si falta una referencia o no cumple el criterio, el script falla de forma explícita para revisión; no intenta reparar con una cuadrícula genérica.
- Respaldo exacto del script: blob `37c9cb2430992bf7eb4e1366e2b86d6ffb0c00cc`.

## Validación
- Code Review estático: pendiente de py_compile y workflow posterior al push.
- Run 47129713277: extracción DOCX/PDF, mapeo (296 referencias) e inventario (645 filas, 0 errores) PASS; falló en este integrador antes de continuar.
- Próximo: repetir workflow completo, verificar integradores restantes y publicación de artefactos TXT/TSV y medios. main intacta.
