# Auditoría — MAN-M5-RELAY-DIAGNOSTICS-007

## Alcance
Correcciones de contenido y presentación en los módulos 5 y 8, rama `redesign/manual-ux-2026-11-30`. La rama protegida `main` no se modificó.

## Hallazgos
- `modulos/modulo5.html`: la nota sobre variación de polaridad de la bobina permanecía debajo de la tabla de pines, aunque se solicitó retirarla.
- La figura `m7_reles_prolink_12v_24v.png` aparecía separada del tema «Selección del relé según el voltaje», por lo que no compartía el espacio horizontal con su explicación.
- La figura `m2_configuracion_del_relee_3.png` utilizaba una columna de 32 % en escritorio y 30 % en móvil, además de un límite de altura de 300 px.
- Los temas «Diagnóstico de zumbido o vibración del relé» y «Diagnóstico cuando el vehículo no enciende después del bloqueo» seguían dentro del módulo 5, aunque corresponden al módulo de configuración y diagnóstico (módulo 8).
- `modulos/modulo8.html` ya incluía apartados equivalentes en §8.3: «El vehículo no arranca después de una prueba de bloqueo» y «Evaluación de un relé con zumbido o vibración». La migración debía integrarse en esos apartados, no crear temas duplicados.

## Revisión de fuentes
- Se consultó `documentos/gestion/NORMAS_DESARROLLO.md` y se siguió el flujo de auditoría, respaldo, implementación, comparación, Code Review y registro.
- Se buscaron los documentos fuente del módulo 5 y módulo 8 en la biblioteca accesible; no se localizó una fuente original pertinente para cotejar estos dos apartados. Por ello, se conservaron e integraron los detalles ya presentes en el HTML del manual, sin inventar procedimientos ni declarar cotejo documental externo.
- Se revisó el checkpoint existente. No se encontró `Tareas_Activas.md`; la continuidad se registró en `documentos/gestion/Checkpoint.md`.

## Respaldo previo
Se crearon copias íntegras antes de modificar:
- `documentos/gestion/respaldos/MAN-M5-RELAY-DIAGNOSTICS-007/modulo5.html.bak`
- `documentos/gestion/respaldos/MAN-M5-RELAY-DIAGNOSTICS-007/modulo8.html.bak`
- `documentos/gestion/respaldos/MAN-M5-RELAY-DIAGNOSTICS-007/style.css.bak`

Se compararon los cambios con estos respaldos. Los tres respaldos se compararon con las versiones previas registradas y se eliminaron después de la revisión final, conforme a la norma de limpieza.

## Implementación
1. Se retiró de M5 el texto solicitado sobre disposición y polaridad de la bobina.
2. Se trasladó `m7_reles_prolink_12v_24v.png` al tema «Selección del relé según el voltaje», a la derecha del párrafo dentro de una composición horizontal.
3. Se aumentó el ancho de la columna de `m2_configuracion_del_relee_3.png` en un 10 % relativo: escritorio de 32 % a 35.2 % y móvil de 30 % a 33 %. El límite de altura de esa imagen pasó de 300 px a 330 px; se mantiene `height:auto` y `object-fit:contain` para conservar proporciones y adaptación.
4. Se retiraron de M5 los dos apartados de diagnóstico solicitados.
5. Se integró en M8 el mecanismo de oscilación repetitiva de la bobina y una comprobación guiada por el diagrama de instalación, sin cambios por ensayo.
6. Se incorporó en el diagnóstico de no-arranque de M8 la referencia visual de fusibles dañados, manteniendo la confirmación por especificación y medición. Se aprovechó el apartado existente, sin duplicarlo.

## Verificación estática
- M5: 283 etiquetas de apertura y 283 de cierre; sin errores de anidamiento.
- M8: 287 etiquetas de apertura y 287 de cierre; sin errores de anidamiento.
- CSS: llaves balanceadas.
- M5: tres acordeones principales conservados; la nota retirada ya no aparece; los dos encabezados de diagnóstico ya no aparecen; la imagen ProLink tiene una sola referencia y está en el tema de selección por voltaje; la imagen del esquema de corte conserva una sola referencia.
- M8: un apartado de diagnóstico de no-arranque y uno de evaluación de zumbido; los detalles complementarios están integrados en esos temas existentes.
- Code Review estático: PASS, sin problemas estructurales bloqueantes detectados.
- QA visual en navegador: pendiente; no se declara validación visual en móvil ni escritorio.

## Estado
Implementación aplicada y validada estáticamente. Implementación, verificación estática, Code Review, registro y limpieza de respaldos temporales completados.
