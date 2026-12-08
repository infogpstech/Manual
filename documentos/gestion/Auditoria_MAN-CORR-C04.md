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
