# Plan de implementación — QA-VIS-016-M4/M5

## Objetivo
Retirar afirmaciones normativas o medidas específicas de herramientas que no cuentan con respaldo verificable en las fuentes revisadas.

## Cambios
1. M4: reemplazar la etiqueta «Norma Técnica» y la prescripción universal de Western Union por un criterio de selección dependiente del conductor, circuito, entorno y procedimiento aprobado.
2. M5: retirar medidas de cubos y asociación Ford Escape 2008–2012 no respaldadas; conservar la necesidad de disponer de herramientas de distintas medidas y seleccionarlas según la fijación real.

## Archivos
- Producción: `modulos/modulo4.html`, `modulos/modulo5.html`.
- Auditoría: `documentos/gestion/Auditoria_QA-VIS-016_M4-M5.md`.
- Changelog y checkpoint: `documentos/gestion/CHANGESLOGS.md`, `documentos/gestion/checkpoint.md`.

## Respaldo
M4 `2a677c59a1dca8d718e3c08489de54f5ebc740e0`; M5 `ae29b7d36be2ba59419cd27842fb9293791b41ca`.

## Aceptación
- No se presenta una técnica de empalme como norma sin fuente.
- No se vinculan medidas de herramientas a modelos/años sin evidencia.
- Se mantiene el criterio de consultar documentación específica y elegir la herramienta por la fijación real.
- Auditoría, plan, changelog y checkpoint se incluyen en el mismo commit.

## Pruebas
Revisión estática del HTML y del diff; no requiere prueba de navegador al no afectar comportamiento ni presentación.
