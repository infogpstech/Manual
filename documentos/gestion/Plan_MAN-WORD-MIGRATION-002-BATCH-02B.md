# Plan de implementación — MAN-WORD-MIGRATION-002 lote 2B

1. Auditoría de M5 §5.1 «Pelacables» frente a Parte II Word: completada.
2. Verificar que la fuente DOCX corresponde al HEAD: SHA `ca4b40a7f713224b93b77fc8923445afa6a94cf0`, coincidente con el commit de extracción.
3. Antes de editar, crear respaldo exacto no versionado de `modulos/modulo5.html`.
4. Añadir únicamente el criterio de conservar la mayor cantidad posible de filamentos, especialmente en líneas de alimentación y tierra.
5. Comparar diff, revisar que no se duplique el contenido existente y ejecutar Code Review.
6. Ejecutar QA responsive, navegación, axe y Pages; inspeccionar capturas.

7. [ ] Revisar resultados de Actions y cerrar únicamente con PASS.
