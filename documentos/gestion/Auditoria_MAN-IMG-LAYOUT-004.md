# Auditoría MAN-IMG-LAYOUT-004 — distribución responsive común

Fecha: 2026-12-08  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado antes del cambio: `49ff38672de77fa0c437b3fcdb882aab8f831fe4`

## Alcance
Inspección focalizada de la lógica compartida que distribuye imágenes en los módulos. La corrección se inicia con M2 y debe verificarse después en M5 y M7, donde existen antecedentes medidos de galerías con contenido más ancho que el contenedor.

## Hallazgos
1. `assets/js/image-layout.js`: los contenedores consecutivos se convierten en una galería `.image-sequence`; el algoritmo no calcula el ancho útil disponible ni clasifica las imágenes por proporción respecto del espacio restante.
2. `assets/css/style.css`: `.image-sequence` usa `flex-wrap:nowrap`, `overflow-x:auto` y elementos de ancho natural. Las imágenes mantienen una altura común fija de 260 px. Esto provoca desplazamiento horizontal interno en grupos con imágenes anchas.
3. `inspection-image-pair` repite el mismo patrón de fila sin ajuste y scroll horizontal.
4. Evidencia histórica: M5 registra cinco grupos desplazables; M7 registra un grupo GV58LAU con 2241 px de contenido frente a 575/988 px disponibles a 1024/1440 px. M2 registra siete galerías y 18 figuras, aunque el reporte previo solo certificó ausencia de overflow del documento, no ausencia de scroll interno.

## Criterio de cálculo
El ancho útil se obtiene del contenedor real de texto/panel, después de descontar su padding. Ese contenedor ya está dentro de la columna de contenido del layout, por lo que el ancho del panel lateral y el gap externo no se vuelven a restar. Aplicar:
- >65% del ancho útil: imagen centrada al 80%.
- >50% y ≤65%: imagen al 50%.
- ≤50%: conservar tamaño natural limitado al 50% y acomodar en filas cuyo total, con gaps, no exceda el 95%.
- Infografías y órdenes/formularios identificados: altura máxima 90vh, con proporción conservada.

## Implementación
Se modifican únicamente `assets/js/image-layout.js` y `assets/css/style.css`. Se mantienen los elementos, orden y textos alternativos; no se reemplazan recursos. El cálculo se vuelve a aplicar al cambiar el tamaño del contenedor.

## Verificación y limitaciones
- Revisión estática del algoritmo y selectores CSS: realizada.
- Chromium/capturas en 320/390/768/1024/1440 px: pendiente.
- Paridad visual fuente/web de cada módulo: pendiente de cotejo focalizado.
- No se declara PASS ni se cierra el recorrido M1–M12 hasta inspeccionar el render.

## Próximas acciones
1. M2: revisar las siete galerías y 18 figuras con el nuevo layout.
2. M5: verificar orden fuente p.35–36, grupos históricos y triángulo amarillo/rojo.
3. M7: verificar secuencia GV58LAU y galerías de relés/motocicletas.
4. Continuar con los módulos siguientes y actualizar este registro con evidencia por módulo.
