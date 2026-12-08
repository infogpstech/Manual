# Plan de implementación — MAN-SRC-097 / M4-M5

## Objetivo
Completar los criterios de conexión a tierra, aislamiento de empalmes y suspensión segura de intervención, usando la matriz fuente de Parte VII §7 y §8.9.

## Cambios
1. M4: exigir punto de tierra aprobado y superficie conductora limpia, libre de pintura, óxido, grasa y recubrimientos aislantes.
2. M4: asegurar terminal y conductor sin movimiento, vibración ni tensión mecánica.
3. M4: aislar cada empalme por separado y evitar filamentos expuestos o contacto accidental.
4. M5: suspender ante circuito desconocido, falta de diagrama, método de prueba no autorizado o posible afectación de sistemas críticos; no intervenir alta tensión.

## Archivos
- Producción: `modulos/modulo4.html`, `modulos/modulo5.html`.
- Auditoría: `Auditoria_MAN-SRC-097_M4-M5-CIRCUITOS.md`.
- Continuidad: `checkpoint.md`; registro: `CHANGESLOGS.md`.

## Aceptación
- Los criterios son explícitos, pero no prescriben puntos, valores ni pinouts universales.
- Los procedimientos de alta tensión quedan fuera del alcance del técnico GPS no autorizado.
- Auditoría, plan, changelog y checkpoint quedan en el mismo commit.

## Pruebas
Revisión estática de HTML y diff. QA visual/responsive se reserva para la fase final.
