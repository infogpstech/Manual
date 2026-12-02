# Plan de QA visual — MAN-UX-EDITORIAL-001

## Objetivo
Validar que la estructura editorial, las imágenes, formularios, infografías y tablas se lean correctamente en escritorio y móvil sin alterar instrucciones técnicas ni perder información.

## Estado
Preparado como matriz de ejecución. No se registran pruebas como aprobadas hasta ejecutarlas en navegador real.

## Viewports de referencia
- Móvil compacto: 360 × 800 px.
- Móvil estándar: 390 × 844 px.
- Tablet: 768 × 1024 px.
- Escritorio: 1366 × 768 px.

## Matriz por módulo
| Módulo | Estructura / contenido | Imágenes y medios | Comprobaciones especiales |
|---|---|---|---|
| M1 | Jerarquía de título e introducción | Imagen inicial | Sin título duplicado; ancho de lectura |
| M2 | Modelos, periféricos y redes | Etiquetas y secuencias | Alt, orden de imágenes y tablas |
| M3 | Recepción, inspección y encendido | Formularios e infografías | Altura natural, proporción, sin recorte |
| M4 | Herramientas y terminales | Imágenes junto al paso | Evitar bloques visuales aislados |
| M5 | Herramientas y seguridad | Diagramas e iconos | Consistencia de tarjetas y advertencias |
| M6 | Desmontaje, desinstalación y reactivación | Imágenes de procedimiento | Advertencias cercanas al paso crítico |
| M7 | Relés, señales y videos | PNG/WEBP Sleep Mode | Comparar ambas versiones y verificar reproductores |
| M8 | Diagnóstico y fallas | Diagramas y tabla | Tabla desplazable sin desbordar la página |
| M9 | Casos especiales | Aviso de alto voltaje | Confirmar si «Caso 1» requiere evidencia |
| M10 | Fabricantes, glosario y versiones | No aplica | Tablas legibles y acordeones claros |

## Comprobaciones por viewport
1. No debe existir desplazamiento horizontal de la página completa.
2. Los textos no deben quedar ocultos, superpuestos ni cortados.
3. Las imágenes deben conservar proporción, resolución suficiente y contexto con el paso correspondiente.
4. Formularios y documentos deben permitir leer el contenido sin quedar limitados a la altura global de imágenes.
5. Las infografías deben conservar dimensiones útiles, sin deformación ni recorte.
6. Las tablas anchas pueden desplazarse dentro de su contenedor, no dentro de toda la página.
7. Advertencias y precauciones deben permanecer asociadas al procedimiento al que aplican.
8. Verificar enlaces, acordeones, reproductores y navegación del manual.
9. Confirmar que cada alt describe el contenido; los iconos puramente decorativos no deben duplicar texto cercano.
10. Comparar visualmente candidatos de imagen con nombre base igual y revisar referencias antes de retirar recursos.

## Registro de ejecución
| Módulo | 360 px | 390 px | 768 px | 1366 px | Resultado / evidencia |
|---|---|---|---|---|---|
| M1–M10 | Pendiente | Pendiente | Pendiente | Pendiente | No ejecutado |

## Criterio de cierre
No cerrar la tarea hasta que la matriz esté ejecutada, los defectos corregidos y las imágenes candidatas verificadas. Registrar capturas/evidencias y commit de cada corrección.
