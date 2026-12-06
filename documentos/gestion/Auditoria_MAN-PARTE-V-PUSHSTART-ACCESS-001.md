# Auditoría MAN-PARTE-V-PUSHSTART-ACCESS-001 — acceso al conector Push Start

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `995942e377af0cf87cb110e40c064de89bb0d610`.
- Fuente: Parte V, bloque 3 del artefacto `fuentes-texto-trazabilidad`.
- Destino: M7, apartado de apagado remoto mediante botón Push Start.
- Backup exacto M7: blob `654329e9450fd770f1ecb6036f846a51c5d38475`.

## Hallazgo
La fuente indica que el acceso al conector del botón puede requerir desmontar uno o varios paneles plásticos, según el diseño del vehículo. M7 describe la identificación y las configuraciones de señal, pero no advierte expresamente sobre ese requisito de acceso ni remite a las técnicas de desmontaje.

## Cobertura relacionada
M5 ya contiene técnicas para desmontar paneles interiores y evitar daños. Por tanto, no se duplicará ese procedimiento; se añadirá una referencia contextual desde M7.

## Alcance mínimo
Añadir una oración en la introducción Push Start: el acceso puede requerir desmontar paneles y debe aplicarse el procedimiento de M5. No incorporar la prueba de aplicar señal negativa descrita en la fuente: M7 prohíbe pruebas energizadas genéricas y exige diagrama OEM/método aprobado.

## Estado
AUDITORÍA COMPLETADA; implementación pendiente.


## Implementación y Code Review — 2026-12-06
- Se añadió una oración en la introducción Push Start de M7 para advertir que el acceso al conector puede requerir desmontar paneles interiores y remitir a las técnicas de desmontaje/protección de M5.
- Diff: una oración; no se modificaron los ejemplos de señal única/doble/positiva ni las precauciones eléctricas.
- Backup M7 blob `654329e9450fd770f1ecb6036f846a51c5d38475`: PASS; al revertir la oración nueva se recupera exactamente el archivo anterior.
- Code Review focalizado: PASS; no se añadieron procedimientos eléctricos ni conexiones nuevas.
- Inspección estática: PASS. Beta visual pendiente.

**Estado:** MIGRACIÓN TEXTUAL COMPLETADA.
