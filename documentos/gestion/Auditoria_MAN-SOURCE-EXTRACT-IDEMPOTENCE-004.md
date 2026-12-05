# Auditoría MAN-SOURCE-EXTRACT-IDEMPOTENCE-004 — integradores en modo paridad

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main`.
- Evidencia inicial: run `47522222504`, job `extract`, fallo en `integrar_st907_sin_pdf.py` después de completar extracción de textos/medios sin errores.
- Mensaje exacto: `No se encontró figura ST-907 para reemplazo.`.

## Causa

- M11 ya no usa la figura `st907_referencia_arnes.webp` que el integrador intenta reemplazar; el HTML actual utiliza el recurso de arnés validado `imagen st907_referencia_arnes2.png`.
- El script interpretaba esta migración posterior como error, en vez de reconocer que la figura vigente ya estaba integrada.
- El workflow declaraba que `[parity-only]` omite integradores de imágenes, pero las etapas ST-907, Dashcam y motocicletas no tenían esa condición y podían alterar páginas durante una extracción solo de paridad.

## Corrección aplicada

1. `integrar_st907_sin_pdf.py` reconoce la figura de arnés vigente en M11 y la conserva; sigue validando la existencia del medio fuente y procesa la figura de orden de trabajo. Si no encuentra ni el patrón anterior ni la figura actual aprobada, mantiene el bloqueo.
2. `extraccion-fuentes.yml` aplica la condición `[parity-only]`/ `paridad` también a los pasos ST-907, Dashcam y motocicletas. El modo de paridad no ejecutará integradores ni commits automáticos sobre módulos.
3. No se modifican M11, M12, M4, assets ni fuentes originales.

## Criterios de aceptación

- El script reconoce la estructura actual de M11 sin relajar la validación de ausencia de PDF.
- El modo paridad se limita a extracción, inventario y reporte de candidatos; no ejecuta integradores productivos.
- La compilación Python y la sintaxis del workflow se validan en el workflow de extracción.

## Estado

- Corrección implementada y validada con run `47522657129` SUCCESS (commit `231bdd1b08a4fe40a08c1f4e6c0ab84ba400a696`).
- `py_compile` de todos los scripts: SUCCESS; self-test del extractor: PASS; extracción de texto y mapeo de imágenes: SUCCESS; inventario 645 filas, 293 medios PDF nuevos, 24 páginas fallback, 261 medios DOCX auditados, 97 duplicados reutilizados, 0 errores; auditoría Word→HTML: 35 bloques.
- En modo `[parity-only]`, los integradores M3/M5/M7, ST-907, Dashcam y motocicletas quedaron SKIPPED; auditoría y publicación de artefactos SUCCESS. No se generaron commits automáticos ni se modificaron módulos/assets.
- El fallo inicial no afectó archivos productivos: ocurrió antes de los integradores posteriores y no produjo commit automático.


## Resultado final
- El modo `[parity-only]` se ejecutó correctamente: extracción/paridad sí; todos los integradores productivos omitidos. La corrección de idempotencia y las condiciones del workflow quedan aceptadas.
