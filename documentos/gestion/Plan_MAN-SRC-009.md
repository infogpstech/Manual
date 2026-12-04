# Plan MAN-SRC-009 — diagnóstico de descarga de batería en M8

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Fase documental completada

1. Recuperar `Texto pegado.txt` desde Biblioteca: completado.
2. Extraer Parte VII DOCX: run `46878861942`, artifact `15602995648`; fuente blob `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`.
3. Comparar los conceptos y tablas: completado. Los textos son similares pero no idénticos; `Texto pegado.txt` no tiene procedencia/versionado probado.
4. Verificar PDF compilado: no contiene el bloque equivalente de diagnóstico; no asignar páginas PDF.
5. Verificar M8: el panel 8.4.1–8.4.6 ya cubre los conceptos principales, con caveats y dos tablas. No editar ni duplicar.
6. Revisar medios Parte VII: 23 recursos; no hay figura específica de diagnóstico de batería/consumo.

## Fase técnica pendiente

- Validar capacidades y comportamiento de batería interna por modelo/firmware.
- Validar corriente de consumo externo y condición del ejemplo 0,58 mA.
- Resolver la frase ambigua ±0,60 mA; no convertirla en criterio universal.
- Validar medición en serie/pinza DC, tiempos de reposo y comparación GPS conectado/desconectado.
- Validar prueba temporal bajo ignición y efectos sobre servicios/funciones.

## Criterio de cierre

Cerrar solo cuando se disponga de documentación OEM o aprobación técnica identificable para los puntos anteriores. No se requieren cambios HTML adicionales en el estado actual.
