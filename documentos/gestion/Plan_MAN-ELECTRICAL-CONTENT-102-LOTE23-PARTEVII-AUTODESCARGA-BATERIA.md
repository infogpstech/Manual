# Plan — MAN-ELECTRICAL-CONTENT-102, lote 23 / Parte VII: autodescarga de batería

- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: Parte VII DOCX, bloque de estado de batería/autodescarga (806–829).
- Destino: M8 §8.4.5.

## Auditoría
M8 ya incluye el cálculo acumulado a 0,58 mA, la comparación de consumo 180/35/145 mA, la tabla de tensión en reposo, la evaluación con conductancia/carga y la revisión del alternador. Falta una advertencia segura sobre el método fuente de 24–48 h para observar autodescarga.

## Implementación
- Añadir el método solo como comprobación de banco y con autorización del fabricante.
- Advertir de los efectos de desconectar la batería del vehículo.
- Aclarar que la caída de tensión no confirma por sí sola una batería defectuosa.

## Pendientes
- Actualizar matriz de trazabilidad para reflejar cobertura existente y esta ampliación.
- Continuar con los bloques restantes de diagnóstico de Parte VII.
