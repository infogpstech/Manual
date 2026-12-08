# Auditoría visual M8 — MAN-M8-VISUAL-001

## Alcance
Cotejo visual de las páginas fuente 109–115 (`manual109.png` a `manual115.png`) contra `modulos/modulo8.html`, con foco en advertencias, composición, escala y responsive.

## Hallazgos
- Las páginas 109 y 111–114 no contienen figuras técnicas con información que deba trasladarse al módulo web.
- La página 110 muestra dos triángulos amarillos de advertencia; la página 115 muestra otro triángulo amarillo y un rectángulo azul vacío, sin texto, símbolos ni datos identificables.
- M8 contiene tres bloques de advertencia: «DETENER Y ESCALAR», «PRECAUCIÓN» y «PRECAUCIÓN EN LAS MEDICIONES». Los tres se refieren a posibles daños eléctricos, del vehículo o del instrumento si se actúa sin procedimiento autorizado.
- Se conserva el triángulo rojo `warning_icon1.png` en esos tres bloques conforme a la regla de iconografía del proyecto: rojo cuando ignorar la advertencia puede causar daño al sistema eléctrico. No se copia el rectángulo azul vacío de la página 115 porque no contiene información interpretable ni recurso equivalente.

## Estado del HTML
- Tres bloques `.warning-box`, tres iconos `.warning-icon`, sin otras imágenes de contenido.
- Los iconos utilizan ancho fijo y alto automático para mantener la proporción natural.
- No se identificó una figura técnica faltante que pueda recuperarse sin inventar contenido.

## QA
- Se añade Chromium focalizado en siete viewports (320, 360, 390, 430, 768, 1024 y 1440 px).
- Criterios: tres advertencias y tres iconos; recursos cargados; alt presente; proporción natural; cero overflow horizontal y errores JS/consola.
- Resultado pendiente de workflow.


## Corrección de la prueba — 2026-12-08

- El primer artifact `qa-m8-visual-434` se descarta como evidencia de geometría porque el script midió los tres iconos dentro de paneles de acordeón cerrados (rectángulos 0×0).
- Se corrigió `m8-visual-layout.cjs` para expandir los cuatro acordeones antes de medir y exigir dimensiones visibles mayores que cero, además de confirmar el estado expandido.
- Se requiere repetir Chromium en siete viewports antes de cerrar MAN-M8-VISUAL-001.


## Resultado QA válido — PASS (2026-12-08)

- Artifact: `qa-m8-visual-436`, ID `16201048154`, run `48134449441`.
- Chromium PASS en siete viewports (320–1440 px), con los cuatro acordeones expandidos.
- Tres iconos visibles de 34×37.11 px, proporción natural preservada; tres bloques de advertencia, cero imágenes rotas/alt ausentes y cero overflow.
- El artifact anterior `qa-m8-visual-434` se mantiene descartado porque medía paneles cerrados.
- MAN-M8-VISUAL-001 completada.

## MAN-M8-EDIT-001 — referencias al manual y a la fuente (2026-12-08)

- Archivo actual: `modulos/modulo8.html`, blob `d7ebe7034e8948f3f6dbe89558d811ecd534a87d`.
- Línea 169 aprox.: «En la configuración descrita en este manual…». La indicación debe describir directamente la configuración y aclarar que no es universal, sin referirse al manual.
- Línea 258 aprox.: «La fuente documenta una lectura puntual de 0,58 mA…». Mantener el valor como ejemplo puntual y no como especificación universal, pero retirar la referencia editorial a la fuente; describirlo como «Se registró una lectura puntual…» si el dato está validado.
- El resto de las menciones a manual del vehículo, documentación técnica OEM y ficha técnica vigente son referencias técnicas necesarias para la seguridad y no se clasifican como metatexto editorial.
- Estado: ABIERTO para fase de corrección autorizada. No se modificó HTML/CSS/JS ni recursos.

## QA vigente de M8 — confirmación del run 48134449441

- El job «Chromium · auditoría visual M8» y el job general `chromium-responsive` terminaron en success.
- La evidencia focalizada válida sigue siendo `qa-m8-visual-436`, ID `16201048154`: cuatro acordeones expandidos, tres iconos visibles a 34×37.11 px, proporción natural preservada, cero imágenes rotas, cero alt ausentes y cero overflow en siete viewports.
- MAN-M8-VISUAL-001 queda completada para el alcance de figuras/advertencias y responsive. MAN-M8-EDIT-001 permanece abierta como observación editorial separada.

## Implementación editorial M8 — 2026-12-08

- En `modulos/modulo8.html` §8.4.2 se eliminó la frase «La fuente documenta…» y se redactó como medición registrada de una unidad GV310LAU.
- Se conserva el valor 0,58 mA y la aclaración de que es un ejemplo puntual, no especificación universal.
- No se movieron tablas ni imágenes.
- Commit: `0e8131e23dc947ebc54bcccb323e4a87427f019d`.


## MAN-M8-EDIT-002 — referencias metatextuales residuales (2026-12-08)

- HTML vigente `modulos/modulo8.html`: §8.4.1, «En la configuración descrita en este manual…» (línea 169 aprox.); §8.5, «Como referencias nominales indicadas en la documentación de los modelos de este manual…» (línea 248); §8.5, «Una lectura de referencia incluida en la fuente…» (línea 283); y «La fuente menciona una nueva medición…» (línea 306).
- Los cuatro textos no aparecen literalmente en los Word de fuente revisados (Parte V–VII); son referencias editoriales añadidas en la web. No deben explicar al lector la estructura del manual ni la procedencia del dato.
- Mantener los datos técnicos y sus límites: configuración de cable blanco/café, valores nominales por modelo, lectura puntual 180/35/145 mA como ejemplo no universal y condición de medición en banco autorizado. Reformular directamente el contenido sin mencionar «este manual» o «la fuente».
- Estado: ABIERTO para fase de corrección autorizada. No se modificó HTML/CSS.
