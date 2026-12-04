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


## Resultado de implementación
- Fase 2 aplicada en M4; respaldo blob `467ba52cd2b82c69da33bf44759d2c57128a0a59`.
- Diff limitado a un párrafo de advertencia; comparación estructural sin cambios en conteos de etiquetas.
- Pendiente: Code Review, suites Chromium y Pages sobre el commit actualizado.