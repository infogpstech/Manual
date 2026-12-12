# Auditoría — MAN-M5-RELAY-HEADING-009

## Alcance
Ajuste del encabezado de la tabla de terminales del relé de cinco pines en §5.2 del módulo 5. Rama de trabajo: `redesign/manual-ux-2026-11-30`. La rama protegida `main` no debe modificarse.

## Hallazgos
- `modulos/modulo5.html`, bloque de funcionamiento: el texto «Función y funcionamiento de los terminales del relé de cinco pines» está implementado como caption dentro de la tabla.
- El usuario solicita que el título sea «Funcionamiento» y aparezca alineado a la izquierda por encima del conjunto que contiene `m2_configuracion_del_relee_2.png` y la tabla.
- `assets/css/style.css`, reglas de §5.2: el diseño de dos columnas ya coloca la imagen a la izquierda y la tabla a la derecha. Se requiere únicamente una regla específica para alinear el nuevo encabezado a la izquierda y espaciarlo del contenido.

## Dependencias e impacto
- Archivos afectados: `modulos/modulo5.html` y `assets/css/style.css`.
- Se conserva la distribución horizontal existente, el contenido de las cinco filas de la tabla, la imagen, sus atributos y el resto de la sección.
- No se prevén cambios en JavaScript, navegación, otros módulos ni recursos gráficos.

## Respaldo previo
Se crea copia íntegra de ambos archivos antes de la implementación en:
- `documentos/gestion/respaldos/MAN-M5-RELAY-HEADING-009/modulo5.html.bak`
- `documentos/gestion/respaldos/MAN-M5-RELAY-HEADING-009/style.css.bak`

## Criterios de aceptación
1. El texto exacto «Función y funcionamiento de los terminales del relé de cinco pines» deja de aparecer como caption.
2. Se muestra un encabezado «Funcionamiento» inmediatamente antes del contenedor horizontal de imagen y tabla.
3. El encabezado queda alineado a la izquierda en escritorio y móvil.
4. Imagen, tabla, cinco terminales y orden de contenidos permanecen intactos.
5. HTML y CSS superan validación estática y Code Review del diff.
