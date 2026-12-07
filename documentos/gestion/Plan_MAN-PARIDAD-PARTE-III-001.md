# Plan — MAN-PARIDAD-PARTE-III-001

## Objetivo
Cerrar el triage textual de Parte III sin duplicar contenidos existentes ni publicar métodos que contradigan precauciones técnicas vigentes.

## Resultado del triage
- 152 bloques totales.
- 91 candidatos revisados: 85 cubiertos/encabezados sin contenido independiente, 4 migrados y 2 retenidos por conflicto técnico.
- Candidatos retenidos: 40 (brillo del probador como estimación de voltaje) y 89 (lubricante genérico en clips).
- M3, M4, M5, M6 y M7 contienen la cobertura equivalente descrita en la auditoría.

## Implementaciones asociadas
- M6 §§6.2 y 6.5: fijaciones alrededor de manijas/portavasos y registro de orientación/posición/fotografías. Commit `e067166158c9dc9b4aa1af0107749590048b843c`.
- M3, identificación de voltaje: tacómetro como posible ubicación del indicador y confirmación con multímetro. Commit `6e989bece93d5dfbfe91ddaf8a43e2e7a8f086fb`.

## Próximas actividades
1. Revisar los 13 candidatos de medios originales de Parte III y comparar cada imagen con los recursos actuales, preservando las imágenes independientes y su ubicación contextual.
2. Migrar únicamente los binarios originales cuya ausencia se confirme; no recrear ni sustituir imágenes.
3. Ejecutar QA estructural/visual según el alcance permitido y mantener Beta móvil/escritorio como prueba de aceptación.
4. Continuar el cotejo textual de las Partes IV–VI y otras fuentes; la auditoría integral no se declara terminada.

**Estado:** triage textual cerrado; migración visual pendiente.
