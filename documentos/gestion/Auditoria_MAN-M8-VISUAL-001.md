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
