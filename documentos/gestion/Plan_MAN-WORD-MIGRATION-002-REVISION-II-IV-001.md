# Plan — MAN-WORD-MIGRATION-002 revisión focalizada partes II–IV

## Fase 1 — Auditoría
- Cotejar los bloques integrados de partes II–IV con los TXT trazables y las figuras originales.
- Verificar que las instrucciones dependientes de modelo no se hayan generalizado.
- Registrar diferencias demostrables, dependencias y riesgos.
- Estado: completada en commit documental de inicio.

## Fase 2 — Corrección editorial acotada M4
- Respaldar el HTML actual de `modulos/modulo4.html` sin versionar la copia temporal.
- Corregir únicamente la advertencia sobre desconexión de batería para reflejar la recomendación expresa de no desconectarla durante la instalación, conforme a la fuente Parte III y `Normas_repositorio.md`.
- No añadir procedimientos alternativos ni convertir ejemplos particulares en reglas universales.
- Comparar el archivo completo contra el respaldo y revisar el diff.

## Fase 3 — Code Review y pruebas
- Revisar sintaxis HTML, alcance del diff y consistencia con las normas.
- Ejecutar las tres suites Chromium: responsive, navegación/teclado y axe-core M1–M12.
- Revisar informes axe e incomplete; SUCCESS del job no equivale a cero hallazgos.
- Verificar Pages y que no se alteren módulos, medios ni navegación fuera de alcance.

## Fase 4 — Cierre y continuidad
- Actualizar tarea, changelog y checkpoint con resultados y SHA de commit.
- Limpiar respaldos temporales.
- Continuar con el siguiente bloque confirmado de la migración II–IV, sin importar procedimientos sensibles no validados.


## Cierre de implementación, revisión y QA (2026-12-04)
- Corrección M4 preservada en `8fa9d91a6a030538d61a99b4e851c278c2f834e1`; recomendación de no desconectar la batería visible en HEAD.
- Code Review estático favorable: cambio de un único párrafo; sin modificaciones en procedimientos, pinouts, relés, diagramas o compatibilidad.
- QA de regresión `47397117165` SUCCESS: responsive, navegación/teclado y axe-core M1–M12 (3/3 jobs). Axe: 0 violaciones y 0 críticos/serios; incomplete en M2/M7/M8/M10/M12, M4 sin incomplete.
- Pages `47397382305` SUCCESS. Cuatro commits posteriores al HEAD probado contienen solo documentación; comparación `bee44bcb...`→HEAD actual confirma ausencia de cambios de producción.
- Estado: COMPLETADA para implementación, Code Review y QA automatizado. Beta física/lector de pantalla manual permanecen en la lista global y no bloquean esta corrección editorial.
