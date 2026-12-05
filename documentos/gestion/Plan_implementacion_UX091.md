# Plan UX091 — clasificación de notas y advertencias

**Tarea:** MAN-UX-WARN-ICONS-001  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit de inicio:** 837f9d5640c4af82497fb8a7857336914562633e

## Iconos
- warning_icon.png: Nota importante.
- warning_icon1.png: Precaución o peligro.

## Regla
Usar precaución si ignorar la indicación puede causar daño al vehículo, error eléctrico/electrónico, conexión incorrecta, funcionamiento inesperado o riesgo de seguridad. Usar nota importante para recomendaciones, recordatorios, trazabilidad y calidad sin riesgo directo por omisión. Evaluar consecuencias, no solo etiquetas.

## Clasificación auditada (12 bloques)
| Módulo | Contenido | Clasificación |
|---|---|---|
| M1 | Regla de fusibles | Nota importante |
| M2 | Orden de conexión de terminal negativa | Precaución |
| M2 | Eliminar conector y conexión directa | Precaución (no valida el procedimiento) |
| M3 | Neutro y freno antes de pruebas | Precaución |
| M3 | Completar orden de trabajo | Nota importante |
| M3 | Registrar anomalías | Nota importante |
| M4 | Riesgos de soldadura automotriz | Precaución |
| M5 | Medición de resistencia/corriente energizada | Precaución |
| M5 | Mantenimiento de herramientas | Nota importante |
| M5 | Riesgos de desconexión de batería | Precaución |
| M7 | Esquema de relé y circuitos críticos | Precaución |
| M9 | Alto voltaje | Peligro |

## Respaldos
Se registran los SHA originales de M1–M10 en Auditoría.md y checkpoint.md. Son blobs de respaldo no versionados.

## Implementación y verificación
Cambiar exclusivamente el atributo src en ocho bloques: M2 (2), M3 (1), M4 (1), M5 (2), M7 (1), M9 (1). No modificar M1/M6/M8/M10. Verificar 12 bloques, distribución 8/4, existencia/rutas de PNG, comparación exacta contra respaldos y diff. QA visual de navegador pendiente si no existe navegador real.

## Resultado de implementación
- Commit funcional: 655b0180aeb09b6cb0e0f0f55cc3c20b9a95cd87.
- Ocho rutas de icono cambiadas y cuatro conservadas según matriz de clasificación.
- Verificación de los diez módulos: 12 bloques; 8 warning_icon1 y 4 warning_icon.
- Code Review del diff PASS: exclusivamente ocho atributos src modificados. Sin cambios en texto, CSS, JS ni estructura.
- Assets presentes y rutas relativas válidas. QA visual de navegador real pendiente.
