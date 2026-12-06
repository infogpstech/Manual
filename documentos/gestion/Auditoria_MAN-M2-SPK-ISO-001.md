# Auditoría MAN-M2-SPK-ISO-001 — aislamiento individual de conexiones del parlante

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `5cb7475583b5c9e9c318ea9432089a83d1597c8e`.
- Fuente: Parte VII, párrafos 68–71.
- Destino: M2 §2.3.4 «Servicio de parlante».
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-ISO-001/modulo2.html`, blob `ddc89449a8d1325739b3fc8d144eeb81b1e8a799`.

## Hallazgo
M2 §2.3.4 conserva la referencia condicionada de los conductores de audio y exige confirmar el diagrama de la unidad/revisión. También ordena proteger conectores y cableado. La fuente añade un criterio específico de cierre que no está expresado en M2: verificar que cada conductor corresponde al pin documentado y que las uniones quedan individualmente aisladas para evitar contactos entre circuitos y falsos contactos.

## Alcance mínimo
Añadir una oración al párrafo de instalación/conexión del parlante para exigir verificación de correspondencia conductor-pin conforme al diagrama exacto y aislamiento completo de cada unión. No reiterar pinouts ni convertir la referencia GV300W/GV310LAU en asignación universal.

## Verificación
Cotejo de párrafos 68–71; backup exacto; diff limitado a un párrafo; Code Review e inspección estática. No depender de Actions ni declarar QA de navegador no ejecutado.

## Estado
AUDITORÍA COMPLETADA; implementación pendiente.
