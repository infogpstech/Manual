# Auditoría — MAN-CORR-C04: orden y jerarquía M2

- **Fecha:** 2026-12-07.
- **Hallazgos:** QA-VIS-059 y QA-VIS-068.
- **Fuente:** DOCX Parte I páginas 9–13, artifact 16111492718.
- **Evidencia visual:** artifact QA 16112901093.

## Secuencia de figuras de modelos
La fuente página10 presenta de izquierda a derecha: GV55/GV100, GV300, GMT100 y CalAmp. La web actual usa una imagen compuesta que contiene GV55/GV100, GV300 y CalAmp, seguida por GMT100. La inversión se encuentra dentro del compuesto, por lo que reordenar únicamente los dos archivos no resolvería el problema.

**Solución elegida:** reutilizar el PNG compuesto original, mostrar los primeros dos tercios como una figura, colocar la figura GMT100 en segundo lugar y mostrar el último tercio del PNG como la figura CalAmp. Se usarán dos contenedores de recorte CSS, con el mismo recurso original, sin editar ni recrear imágenes.

## Orden de secciones
La fuente ordena:
1. Clasificación y capacidades.
1.1 Unidades descontinuadas y reemplazo técnico.
1.2 Protocolo ante unidades obsoletas.
2. Unidades actualmente en uso.
2.1 Funcionalidades.
Serie GV300W/GV300LAU y guías posteriores.

La web separa la introducción en el acordeón 2.1 y la arquitectura/modelos en 2.2. Esta división se conserva como navegación digital, pero el contenido interno del acordeón 2.2 se reorganiza para reflejar el orden fuente:
- clasificación y cuatro capacidades al inicio;
- unidades descontinuadas y su definición;
- figuras de modelos descontinuados;
- protocolo ante unidades obsoletas;
- unidades actualmente en uso;
- figuras de unidades actuales;
- funcionalidades de la serie GV300.

## Tablas, listas y diagramas de pinout
- El DOCX presenta tablas para asignaciones de pines.
- La web representa la información mediante listas estructuradas y diagramas asociados.
- Se verificó que el listado GV300 contiene los pines 1–16; GV58LAU contiene seis conductores; GV75W contiene cuatro conductores.
- Se conserva el formato de lista porque separa cada función y color, resulta más cómodo en móvil y no omite datos. Los diagramas originales se mantienen como referencia visual. No se introduce una segunda tabla duplicada.

## Estado antes de implementación
- La jerarquía interna y la secuencia de imágenes requieren corrección.
- El pinout no requiere conversión a tabla; la representación actual conserva los datos.
- La evidencia QA muestra galerías con scroll horizontal interno y sin overflow de página; la corrección debe conservar ese comportamiento.


## Resultado de implementación y previsualización — 2026-12-07

- **Respaldos:** modulos/modulo2.html SHA `3b71d9041546ed7d85c2664e208cc38663b279ef`; assets/css/style.css SHA `62086804b56d06207cfa23ec0b6f147c87cbadf1`.
- **Actualizados:** modulo2.html SHA `47ddd687d21b4f5e2eda7b2bf0591b1ead2c7cde`; style.css SHA `ce0b1a0907c97e1e2f23bf07b418b1b39c1077d5`.
- **Jerarquía:** clasificación/capacidades → unidades descontinuadas → galería → protocolo → unidades actuales → figuras → 2.1 funcionalidades.
- **Galería obsoleta:** GV55/GV100 + GV300 (recorte frontal del PNG original), GMT100, CalAmp (recorte posterior). PNG original intacto, SHA `3c632e060a301d3b7bb933e4d1491b59aa8a0cce`.
- **Recorte:** el recurso original mide 969×350; a altura editorial 260px, se muestran 480px (2/3) y 240px (1/3), con GMT100 de 364px entre ambos.
- **Pinout:** se conservan las listas/diagramas: 16 pines GV300, 6 conductores GV58LAU y 4 GV75W. La revisión confirma que la adaptación de tabla a lista no elimina los datos y mejora lectura móvil.
- **Mockup Playwright/Chromium 390/768/1366:** documentElement.scrollWidth igual a viewport. Galería obsoleta scrollWidth 1108/1116, clientWidth 340/678/1010; actual 1096/1100. Scroll horizontal interno y sin overflow de página.
- **Code Review:** PASS; no se modifican asignaciones técnicas ni recursos fuente; solo HTML M2 y CSS de recorte.
- **Limitación:** mockup focalizado PASS; render integrado del sitio completo pendiente por limitación de red.
