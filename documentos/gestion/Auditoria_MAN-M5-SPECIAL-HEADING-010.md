# Auditoría — MAN-M5-SPECIAL-HEADING-010

## Alcance
Reubicar el encabezado «Configuración especial» para que aparezca encima de las imágenes y del texto explicativo del bloque Mitsubishi L200 GL en el módulo 5. Rama: redesign/manual-ux-2026-11-30. La rama protegida main no debe modificarse.

## Hallazgos
- Archivo modulos/modulo5.html, bloque .m5-special-layout: el encabezado <h2>Configuración especial</h2> está actualmente dentro de .m5-special-images, antes de las dos figuras.
- El texto explicativo «Mitsubishi L200 GL» y sus párrafos están en el contenedor hermano .m5-special-copy. En consecuencia, el encabezado no precede semántica ni visualmente al párrafo.
- Archivo assets/css/style.css: los estilos de margen y tamaño móvil del encabezado están ligados al selector .m5-special-images h2.

## Impacto y dependencias
- Archivos afectados: modulos/modulo5.html y assets/css/style.css.
- Se moverá el encabezado a un nivel inmediatamente anterior a .m5-special-layout y se le asignará una clase específica.
- Se actualizarán únicamente los selectores CSS de margen y tamaño móvil para la nueva ubicación.
- No se alterarán imágenes, párrafos, subtítulo «Mitsubishi L200 GL», advertencias, distribución de columnas ni otros módulos.

## Respaldo previo
Se creará una copia íntegra de cada archivo antes de la implementación en:
- documentos/gestion/respaldos/MAN-M5-SPECIAL-HEADING-010/modulo5.html.bak
- documentos/gestion/respaldos/MAN-M5-SPECIAL-HEADING-010/style.css.bak

## Criterios de aceptación
1. El encabezado exacto «Configuración especial» aparece una sola vez, antes del bloque de imágenes y texto.
2. Las dos imágenes permanecen en el orden actual.
3. El subtítulo y los dos párrafos explicativos permanecen sin cambios.
4. El encabezado mantiene alineación izquierda y espaciado adecuado en escritorio y móvil.
5. HTML y CSS superan comparación, validación estática y Code Review.