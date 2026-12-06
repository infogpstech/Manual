# Plan — MAN-PARIDAD-PARTE-VII-001

## Objetivo

Cerrar de forma controlada los 231 candidatos automáticos `POSIBLE_OMISION` de Parte VII mediante cotejo contextual con M1–M12. La similitud automática solo prioriza; no demuestra una omisión.

## Método por lotes

1. Ordenar candidatos por menor puntuación y agrupar por sección/tema para evitar duplicados.
2. Verificar el contenido fuente completo y la ubicación actual en M1–M12.
3. Clasificar cada candidato como: cubierto, migrado previamente, omisión confirmada, discrepancia OEM, privacidad/aviso, no universal/no seguro o duplicado.
4. Migrar solo omisiones confirmadas y seguras, con backup, auditoría, plan, Code Review, Beta y checkpoint por commit.
5. Mantener las discrepancias técnicas como pendientes OEM; no inventar pinouts, secuencias LED ni valores universales.
6. Al cerrar cada lote, actualizar el contador restante y continuar con el siguiente sin reiniciar los ya revisados.

## Estado

- Total: 231 candidatos.
- Lote 1: primeros 60 revisados; 59 cubiertos/migrados y 1 retenido por privacidad (bloque 9).
- Pendientes: 171.
- Auditoría principal: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`.

## Próximo paso

Revisar candidatos 61–120, manteniendo prioridad a brechas técnicas no cubiertas y dejando fuera instrucciones de intervención que requieran validación OEM o autorización de privacidad.

**Estado:** en ejecución.


## Lote 2 completado

- Candidatos 61–120: 60 revisados; todos cubiertos por M1–M9 o corresponden a encabezados/acciones ya integradas.
- Acumulado: 120/231 revisados; 119 cubiertos/migrados y 1 retenido por privacidad.
- Pendientes: 111.
- Próximo: candidatos 121–180.


## Lote 3 completado

- Candidatos 121–180: 60 revisados; todos tienen cobertura equivalente en M1–M12.
- Acumulado: 180/231 revisados; 179 cubiertos/migrados y 1 retenido por privacidad.
- Pendientes: 51.
- Próximo: candidatos 181–231.


## Cierre de triage — 2026-12-06

- Lotes 1–4 completados: 231/231 candidatos revisados.
- 230 cubiertos/migrados o clasificados como no universales/específicos de modelo; 1 retenido por privacidad/aviso.
- No quedan candidatos sin revisar en el conjunto automático de Parte VII.
- **Estado:** triage cerrado; la decisión sobre el bloque de micrófono oculto queda fuera de la migración hasta revisión de privacidad.
