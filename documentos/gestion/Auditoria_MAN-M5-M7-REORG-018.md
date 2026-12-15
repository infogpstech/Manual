# Auditoría — MAN-M5-M7-REORG-018

## Alcance
- Repositorio: `infogpstech/Manual`.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main` — NO MODIFICAR.
- Reestructurar el contenido final del módulo 5 y su ubicación temática en el módulo 7.
- Cambios previstos: trasladar «Evaluación de viabilidad del corte remoto de motor» y «Selección de la fuente de alimentación» al módulo 7; dejar «Botón de pánico» como último tema del módulo 5; cambiar el título principal del módulo 7 a «Proceso de Instalación».
- No modificar conexiones, valores eléctricos, advertencias, imágenes, CSS, JavaScript ni otros módulos salvo referencias directas necesarias.

## Fuentes y archivos revisados
- `documentos/gestion/NORMAS_DESARROLLO.md` (norma protegida; solo lectura).
- `documentos/gestion/Norma_contextual_contenido.md`.
- `documentos/gestion/Checkpoint.md`.
- `README.txt`.
- `modulos/modulo5.html`.
- `modulos/modulo7.html`.
- `index.html` y `assets/js/navigation.js` para comprobar cómo se obtiene la navegación de módulos.
- `documentos/fuentes/manual/manual.html` y registro previo `Auditoria_MAN-M5-MIGRACION-EMPALMES-PANICO-016.md` para la trazabilidad de la migración de las páginas 47–57 y la ubicación del botón de pánico.
- `Auditoria_MAN-M5-CUT-REORG-009.md` para comprobar la reubicación temática previa de estrategias de inmovilización.

## Hallazgos
1. `modulos/modulo5.html`, acordeones 5.7 y 5.8: contiene «Evaluación de viabilidad del corte remoto de motor» y «Selección de la fuente de alimentación» después de «Botón de pánico» (5.6). Son bloques independientes que no corresponden al tema de arnés, empalmes, terminales y periféricos.
2. `modulos/modulo7.html`, apartado 7.2.1: ya desarrolla la alimentación positiva constante, la selección de una línea estable y la protección del circuito. Es el contexto adecuado para integrar los criterios de selección de la fuente de alimentación del GPS, sin crear un bloque desconectado.
3. `modulos/modulo7.html`, apartado 7.5: desarrolla los criterios y restricciones de apagado remoto, identificación documental de circuitos y estrategias de inmovilización. Es el contexto adecuado para integrar la evaluación de viabilidad antes del desarrollo de los métodos.
4. `modulos/modulo5.html`: «Botón de pánico» (5.6) ya contiene funcionamiento, polaridad, instalación, galería y ejemplos de ubicación. Al retirar 5.7 y 5.8, queda como último tema del módulo sin necesidad de renumerarlo.
5. `modulos/modulo7.html`: el título HTML y el encabezado principal dicen «Señales y relés». La navegación lateral se construye dinámicamente; no se encontró un nombre de módulo 7 codificado en `index.html` ni en la lógica de navegación.
6. La norma CONTEXT-001 requiere integrar el contenido en explicaciones existentes, ajustar jerarquía y referencias, conservar todos los criterios y evitar duplicaciones.

## Plan de implementación
1. Crear respaldos íntegros de M5 y M7 antes de modificarlos.
2. En M5, retirar los acordeones 5.7 y 5.8 con su contenido completo; conservar íntegro el acordeón 5.6 «Botón de pánico» como tema final.
3. En M7, integrar los dos bloques dentro de los apartados existentes:
   - Fuente de alimentación: dentro de 7.2.1 «Alimentación positiva constante».
   - Viabilidad del corte remoto: dentro de 7.5 «Métodos de Apagado Remoto: Criterios y Restricciones», antes del desarrollo de identificación y métodos.
4. Mantener el contenido técnico, las condiciones, las advertencias y las limitaciones. Evitar repetir criterios que ya estén explicados en el contexto destino; si se integran en una explicación existente, conservar todos los detalles distintivos.
5. Cambiar el título de la pestaña del navegador y el encabezado principal de M7 a «7. Proceso de Instalación».
6. Comparar ambos archivos con los respaldos; validar estructura HTML, acordeones, títulos, presencia única de los contenidos, enlaces internos e imágenes.
7. Ejecutar Code Review estático y actualizar auditoría, changelog y checkpoint. No modificar `main`.

## Estado de auditoría
Hallazgos y tareas delimitados. No se han modificado archivos productivos durante esta fase.
