# Auditoría — MAN-M5-RELAY-LAYOUT-006

## Alcance
Ajustes de distribución visual y contenido estructurado en la sección 5.2 «Configuración del relé», rama `redesign/manual-ux-2026-11-30`. No modificar `main`.

## Hallazgos
- `modulos/modulo5.html`, líneas 176–185: el primer párrafo está separado de la imagen `m2_configuracion_del_relee_1.png`; el subtítulo «Descripción de los Pines» y su lista duplican información desarrollada nuevamente en el tema siguiente.
- Líneas 186–217: el funcionamiento de los pines está presentado como lista. Se solicita convertir el mismo contenido en una tabla y ubicar `m2_configuracion_del_relee_2.png` a su izquierda.
- Línea 225: la figura `m7_rele_carcasa_sellada.png` aparece en la secuencia de imágenes y debe retirarse de la presentación del módulo.
- Líneas 230–241: la lista ordenada de «Configuración básica para corte de ignición» y `m2_configuracion_del_relee_3.png` aparecen apiladas, no en columnas.
- Líneas 242–248: el contenedor `.warning-box` carece de su cierre antes del siguiente encabezado; esto incorpora contenido posterior en el cuadro de advertencia. La estructura externa de `.text-block` también debe conservar cierres correctos.
- `assets/css/style.css`: ya existen estilos reutilizables para tablas, figuras y advertencias; se añadirán reglas acotadas a las nuevas clases de la sección 5.2.

## Recursos
- Se verificó la existencia de las cuatro imágenes mencionadas en `assets/images/`.
- No se encontró en la biblioteca accesible un PDF/DOCX del módulo 5 para cotejo externo. La tabla conservará la información del contenido HTML actual sin añadir procedimientos nuevos.
- El archivo fuente de `m7_rele_carcasa_sellada.png` se conservará en el repositorio; se retirará únicamente su figura del manual publicado.

## Plan ejecutable
1. Respaldar íntegramente `modulos/modulo5.html` y `assets/css/style.css`.
2. Ubicar la imagen 1 a la derecha del párrafo introductorio.
3. Retirar el encabezado «Descripción de los Pines» y su lista independiente.
4. Transformar el contenido del funcionamiento de los pines en tabla y ubicar la imagen 2 a la izquierda.
5. Retirar de la secuencia la figura de `m7_rele_carcasa_sellada.png`.
6. Ubicar la imagen 3 a la derecha de la lista ordenada de configuración básica.
7. Corregir el cierre y presentación del cuadro de advertencia técnica.
8. Añadir estilos específicos responsive, actualizar auditoría y changelog; comparar con los respaldos y ejecutar Code Review estático.

## Estado
Auditoría previa completada. Respaldos e implementación pendientes.
