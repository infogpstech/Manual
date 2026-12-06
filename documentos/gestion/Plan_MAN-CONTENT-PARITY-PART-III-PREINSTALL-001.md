# Plan — MAN-CONTENT-PARITY-PART-III-PREINSTALL-001

1. Cotejar Parte III §VI, párrafos 50–121 con M3/M5: completado.
2. Confirmar 12/24 V, serie/paralelo, métodos de medición y relé: cobertura presente; no cambiar.
3. Resolver contradicción M3/M5 sobre desconexión de batería usando procedimiento OEM y precauciones SRS: pendiente.
4. Añadir en M5 criterio seguro de identificación de CAN/coaxial/fibra óptica sin generalizar por color o apariencia: pendiente.
5. Respaldar M3/M5 por sus blobs originales: completado.
6. Implementar únicamente los dos cambios textuales aprobados: pendiente.
7. Comparar diffs, revisar HTML y ejecutar Code Review: pendiente.
8. Actualizar tareas, Beta, matriz, changelog y checkpoint: pendiente.


## Ejecución y verificación — 2026-12-05
1. Auditoría y respaldo por blob inmutable M3/M5: completado.
2. Unificar en M3 la desconexión de batería bajo criterio OEM, no automático: completado.
3. Añadir en M5 precaución de identificación y manipulación de CAN/coaxial/fibra óptica: completado.
4. Comparar cambios con respaldo: PASS; M3 una línea sustituida, M5 una línea añadida.
5. Code Review focalizado: PASS; sin cambios fuera del alcance.
6. Validación de fragmentos HTML con HTMLParser: PASS.
7. Beta práctica/validación OEM por modelo: pendiente; no se declara ejecutada.
