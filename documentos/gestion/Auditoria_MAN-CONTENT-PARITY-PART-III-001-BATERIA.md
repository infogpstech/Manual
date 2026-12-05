# Auditoría — MAN-CONTENT-PARITY-PART-III-001 / advertencia de batería

**Fecha:** 2026-12-05  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Archivo auditado:** `modulos/modulo3.html`, bloque «Identificación del Voltaje de operación» y «Verificación del Sistema de Baterías» (aprox. líneas 272–291).  
**Fuente:** `documentos/fuentes/Manual Borrador_parte III.docx`, párrafos 50–62; normativa `documentos/gestion/Normas_repositorio.md`, regla «Desconexión de batería».

## Hallazgo

La fuente indica expresamente que no se recomienda desconectar la batería durante la instalación. M3 actualmente explica la identificación de voltaje, baterías en serie/paralelo y comprobaciones en cabina, pero no muestra esa advertencia. La normativa del repositorio exige conservar la recomendación de no desconectar: en determinados modelos, la desconexión/reconexión puede encender testigos; en algunos Honda los testigos pueden apagarse solo después de conducir, acción que el técnico no tiene permitido realizar. No se debe sugerir desconectar como alternativa ni conducir para apagar testigos.

## Dependencias e impacto

- El bloque es parte de las consideraciones preinstalación de M3; no depende de CSS/JS.
- Omisión de una restricción operativa importante que puede causar incidencias posteriores a la reconexión.
- Debe conservarse el alcance condicional: el ejemplo Honda no se generaliza a todos los vehículos.
- No añadir procedimientos de desconexión/reconexión, reset ni conducción del vehículo.

## Alcance

Insertar una advertencia breve junto a la identificación del voltaje, antes de las verificaciones de batería. Indicar que no se desconecte la batería durante la instalación; mencionar de forma condicional la posible aparición de testigos y el ejemplo Honda conforme a la normativa; prohibir que el técnico conduzca para intentar apagarlos y remitir a escalamiento/procedimiento autorizado.

## Verificación

Comparar contra respaldo exacto, revisar diff limitado a la advertencia y cotejar con la fuente/normativa. Code Review focalizado; sin suites automatizadas locales ni dependencia de Actions.
