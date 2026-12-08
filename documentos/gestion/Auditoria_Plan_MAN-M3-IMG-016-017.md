# MAN-M3-IMG-016-017 — auditoría y plan de integración de infografías

## Auditoría

- Workflow de extracción: run `48102552759`, job `147605480921`.
- La extracción de medios DOCX encontró y verificó los recursos `image16.png` y `image17.png` mediante los SHA256 definidos en `scripts/integrar_infografia_m3.py`.
- La integración falló antes de escribir cambios porque `ANCHOR17` esperaba el encabezado antiguo `m3-procedimiento-estandar-inspeccion`.
- El HTML M3 actual no contiene ese ID; la sección fue renombrada a `m3-inicio-procedimiento-instalacion`, presente una sola vez en `modulos/modulo3.html` (línea 333 en el HEAD revisado).
- `ANCHOR16` sigue presente y las dos infografías no están integradas todavía: cero referencias a `infografia_m3_16.png` y `infografia_m3_17.png`.

## Plan

1. Actualizar `ANCHOR17` al prefijo exacto `      <h2 id="m3-inicio-procedimiento-instalacion"`.
2. Mantener la validación SHA256 de ambos medios DOCX; no alterar sus imágenes.
3. Ejecutar el workflow de integración para insertar image16 y image17 una sola vez en sus anclas correspondientes.
4. Verificar que los dos recursos existan en `assets/images/`, que M3 los referencie una vez y que el estilo `.img-protocolo-inspeccion-visual` preserve proporción y tamaño.
5. Ejecutar QA Chromium y actualizar la matriz de imágenes, changelog, registro maestro y checkpoint con el commit automático del workflow.

## Criterios de aceptación

- El workflow termina sin bloqueo de anclas.
- Las dos imágenes se integran una vez, en el orden previsto por la fuente.
- No se duplican figuras ni se modifica el texto técnico existente.
- M3 carga ambas imágenes en escritorio y móvil sin overflow ni errores.


## Integración MAN-M3-IMG-016-017 — image17 (2026-12-08)

- La infografía `m3_protocolo_inspeccion_visual_interior.webp` estaba disponible en assets y tenía reglas CSS específicas, pero no estaba referenciada en M3.
- Se insertó una sola vez antes del encabezado `m3-inicio-procedimiento-instalacion`, en el contexto de la inspección visual interior, con alt descriptivo y carga diferida.
- La infografía de aseguramiento del área (image16) ya estaba integrada; se conserva sin duplicar.
- Verificación estática: una referencia image16 y una referencia image17; ancla única; CSS específico existente. QA Chromium pendiente.
