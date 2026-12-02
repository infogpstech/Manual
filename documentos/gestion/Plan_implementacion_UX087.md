# Plan UX087 — auditoría de consumo parasitario, batería y sistema de carga

**Tarea:** MAN-SRC-011-E-BATTERY  
**Fase:** P0 — validación técnica/OEM  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit de inicio:** d2e6314000626f5043c40377178f27b65ad1bcf7

## Fuente
Parte VII, diagnóstico de consumo parasitario, comparación GPS conectado/desconectado, prueba temporal de alimentación a ignición, batería interna, batería y alternador. Artifact 15602995648; SHA-256 ZIP a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4.

## Hallazgos
- ±0,60 mA aparece como criterio ambiguo y no debe utilizarse como límite universal.
- El tiempo de reposo varía por modelo y requiere procedimiento OEM.
- Medición de corriente con multímetro en serie exige rango/entrada correctos y puede causar daño si se arranca o activa un consumidor de alta corriente.
- La prueba temporal de alimentación a ignición puede afectar funciones que requieren alimentación permanente y no aplica a todos los modelos.
- La prueba de batería desconectada durante 24–48 horas no es universal y puede afectar configuraciones o sistemas.
- El voltaje en reposo no determina por sí solo capacidad de arranque; se requiere prueba adecuada y especificación de batería.

## Decisión
Mantener M8 como triage no invasivo. No publicar valores, umbrales, conexiones de medición, prueba temporal, procedimiento de desconexión ni diagnóstico de alternador hasta contar con procedimientos OEM/empresa aprobados.

## Validación requerida para desbloquear
- Fichas del GPS y firmware.
- Procedimiento OEM de reposo y batería por vehículo.
- Instrumento y método aprobados, con límites de seguridad.
- Aprobación del responsable técnico para cada procedimiento.

## Resultado
- La matriz distingue triage de M8 de pruebas técnicas no autorizadas.
- Se documentan umbrales, mediciones, tiempos de reposo, prueba temporal y batería como dependencias OEM.
- Sin cambios funcionales en el sitio.
