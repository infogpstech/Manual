# Auditoría correctiva — MAN-SOURCE-EXTRACTOR-CSS-SELECTORS-001

- Fecha: 2026-12-03.
- Rama: redesign/manual-ux-2026-11-30.
- Commit base: 1068263efa15f79b297d2e76cb4f721268802e1f.
- Archivo afectado: scripts/integrar_infografia_m3.py.
- Evidencia: GitHub Actions run 47208595031, job extract.

## Hallazgo
El run 48 completó la extracción de los 9 DOCX (Dashcam, ST-907 y Manual Borrador I–VII) y 3 PDF (Dashcam 15 páginas, ST-907 2 páginas y Manual Borrador 115 páginas). El mapa DOCX contiene 296 referencias; el inventario registra 645 filas, 524 archivos únicos, 97 referencias duplicadas reutilizadas y cero errores.

El workflow se detuvo en scripts/integrar_infografia_m3.py con «BLOCKING: selector CSS de infografía duplicado».

La inspección de assets/css/style.css confirma que cada selector afectado aparece dos veces: una en la regla base compartida de dimensiones (líneas 167–175) y otra en el grupo @media(max-width:700px) (líneas 210–220). La segunda aparición es un override responsive legítimo, no una duplicación de regla base.

## Corrección
- Aceptar exactamente 0 apariciones cuando la regla aún no existe o 2 apariciones cuando existe regla base + override móvil.
- Bloquear cantidades distintas (1 o más de 2) para detectar estados parciales o duplicaciones adicionales.
- Mantener comparación inversa CSS, balance de llaves, hashes de medios y validaciones HTML existentes.
- No modificar reglas visuales ni assets productivos por este ajuste.

## Resultado esperado
El integrador reconoce las reglas base/móvil y continúa con los integradores restantes. Repetir workflow completo y revisar el siguiente bloqueo, si aparece.
