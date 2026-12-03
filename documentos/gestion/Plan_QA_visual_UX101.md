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


## Actualización de ejecución estática — M1–M10 (2026-12-02)

### Resultados estáticos
| Módulo | Medios informativos | Cobertura del mockup | Resultado estructural |
|---|---:|---:|---|
| M1 | 0 | 0/0 | Jerarquía y secciones 1.1–1.3 representadas |
| M2 | 15 | 15/15 | Alt, rutas e IDs verificados |
| M3 | 30 | 30/30 | Incluye sección 3.1.10 |
| M4 | 15 | 15/15 | Imágenes asociadas a secciones |
| M5 | 27 | 27/27 | Seguridad agrupada sin secciones duplicadas |
| M6 | 1 | 1/1 | Medio informativo asociado |
| M7 | 11 | 11/11 | Recursos Sleep Mode conservados |
| M8 | 0 | 0/0 | 8.1–8.3 representadas |
| M9 | 0 | 0/0 | Cinco categorías y caso 1 reflejados sin inventar procedimiento |
| M10 | 0 | 0/0 | 18 términos y 4 filas de control documental |

- Total: **99/99 imágenes informativas** representadas exactamente una vez en los mockups M2–M7; M1 y M8–M10 no tienen imágenes informativas que mapear.
- Diez mockups: viewport meta 10/10; media query móvil 10/10; alt ausentes 0; IDs duplicados 0; rutas de imagen inexistentes 0; recursos externos 0.
- M3/M9/M10: balance estático de etiquetas section/div/article/figure/p/list/table sin diferencias.
- M5: «Uso correcto» y «Precauciones» se repiten por herramienta de forma intencional.

### Pruebas reales pendientes
| Módulo | 360 px | 390 px | 768 px | 1366 px | Teclado/lector | Estado |
|---|---|---|---|---|---|---|
| M1–M10 | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente | No ejecutado |

- No se declara aprobación visual, funcional ni de accesibilidad sin ejecución en navegador real.
- La consolidación de prioridades registra que Chromium local está bloqueado por política de la organización. No se intenta eludir esa restricción.
- El workflow de GitHub Pages del commit 787ec143ff2dd666d624508a0adbece446153347 estaba in_progress al último sondeo. Su build/deploy no sustituye QA visual.
- Pendientes específicos: no desbordamiento horizontal, foco y navegación de acordeones, enlaces, tabla M8, reproductores M7, lector de pantalla, reduced-motion, proporción/recorte de imágenes y cotejo visual/binario de PNG/WEBP Sleep Mode.

### Criterio de cierre actualizado
La revisión estática de mockups queda completada; MAN-UX-EDITORIAL-001 sigue abierta hasta ejecutar la matriz de navegador, corregir defectos observados y verificar medios candidatos. No cerrar con pruebas pendientes.


## Actualización C2 — M2/M4 (2026-12-02)
| Comprobación | M2 | M4 |
|---|---:|---:|
| Imágenes informativas cubiertas | 15/15 | 15/15 |
| Faltantes / extras | 0 / 0 | 0 / 0 |
| Alt incorrectos o ausentes | 0 | 0 |
| Rutas de imagen inexistentes | 0 | 0 |
| IDs duplicados | 0 | 0 |
| Etiquetas estructurales balanceadas | PASS | PASS |
| Viewport y media query móvil | PASS | PASS |
- M2 jerarquía 2.3 H2 → 2.3.1–2.3.3 H3 → subtítulos H4, alineada con el módulo fuente.
- M4 incluye las cinco secciones 4.4.1–4.4.5 y los apartados de tendido, ubicación, protocolo GV300 sin pinouts y evidencia.
- QA de navegador/teclado/lector de pantalla sigue pendiente; esta tabla solo certifica comprobaciones estáticas.


## Estado de publicación y gobernanza (2026-12-02)
- GitHub Pages build/deploy del commit 92c0e33513b42ba1c9f81edf6281613d49134c98: **success** (run 46991525030).
- El despliegue no sustituye QA visual/funcional. Pruebas 360/390/768/1366 px, teclado y lector de pantalla siguen pendientes.
- GitHub informa `main.protected=false` y no hay rulesets configurados; main SHA 9371492ebe968f9b4f6913d1d6f5e319c5e063e9. No se modificó main; solicitar protección real a un administrador.
- No se encontró una lista Beta separada; este documento es la matriz QA vigente.


## Regresión estática de navegación (2026-12-02)
- index + M1–M10: 195 referencias locales, 0 rutas rotas, 0 fragmentos cruzados rotos, 0 IDs duplicados.
- 38/38 acordeones con type=button y panel adyacente identificado; main.js presente en 10/10 y gestiona aria-controls/aria-expanded dinámicamente.
- QA navegador/teclado/lector de pantalla sigue pendiente; esta comprobación no equivale a ejecución real.
- Evidencia detallada: Auditoria_Navegacion_Estatica_2026-12-02.md.


## Regresión estática independiente de mockups M1–M10 — 2026-12-02
- Árbol auditado: HEAD `b129c84430441d968cff7064ff6e89779a2ee285`; 10/10 mockups localizados en `documentos/gestion/mockups/`.
- Conteo bruto de etiquetas `img`: M1 0, M2 15, M3 33, M4 17, M5 27, M6 1, M7 10, M8 0, M9 0, M10 0. Estos conteos incluyen iconos inline cuando están presentes y no deben confundirse con el inventario de imágenes informativas.
- 0 atributos alt ausentes/vacíos en las etiquetas img inspeccionadas; 0 IDs duplicados; 0 rutas locales inexistentes.
- Balance de etiquetas comprobadas (section/div/article/figure/p/ul/ol/li/main/body/html/table/tr/td/th): 0 diferencias en los diez archivos.
- Viewport meta: 10/10. Media query móvil max-width 700px: 10/10.
- **Resultado:** regresión estática PASS para las comprobaciones anteriores. No es validación con parser HTML5, navegador, capturas, teclado ni lector de pantalla.
- **Pendiente obligatorio:** ejecutar la matriz 360/390/768/1366 px y las pruebas de navegación/accesibilidad en navegador autorizado. No declarar cierre UX101.


## QA real con Chromium — matriz responsive M1–M10 (2026-12-03)

- Ejecución GitHub Actions: run `47005493436`, conclusión SUCCESS; commit evaluado `51d35d7fcedd991dc7251db0d9f1d5269b8b4d60`.
- Playwright + Chromium: **40/40 ejecuciones PASS**, 10 mockups × 4 viewports.
- Viewports: 360×800, 390×844, 768×1024 y 1366×900.
- Resultado consolidado: 0 overflow horizontal, 0 imágenes rotas, 0 alt ausentes/vacíos, 0 excepciones JS y 0 fallos HTTP/recursos locales detectados.
- Defecto inicial M5 corregido: imágenes en `.tool .media` no estaban limitadas al ancho de la tarjeta. Se añadió `max-width:100%`, altura automática y `object-fit:contain` solo al mockup M5. La repetición aprobó las 40 combinaciones.
- Artefacto visual final: `qa-visual-manual-5`, ID `15672181056`; incluye 40 capturas PNG y reportes JSON/Markdown. Artefacto de navegación complementario: `qa-navigation-manual-5`, ID `15671821388`.
- La revisión visual focal de M5 a 360 px confirma que las imágenes ahora permanecen dentro de la columna móvil.
- Alcance: mockups M1–M10 servidos por HTTP local. No se debe extrapolar el PASS a cada estado interactivo del sitio productivo.
- **Pendiente para cerrar UX101:** revisión manual con lector de pantalla, evaluación de contraste/WCAG y comprobación manual de todos los enlaces/reproductores embebidos. El smoke test de teclado del menú se documenta en MAN-UX105.


## QA Chromium de módulos productivos M1–M10 (2026-12-03)
- Run `47009179316` SUCCESS; **63/63 ejecuciones PASS** en la suite ampliada.
- Desglose: 40 mockups M1–M10 × cuatro viewports; 3 pruebas específicas de figura/leyenda en M5 productivo; 20 pruebas de módulos productivos M1–M10 × 390/1366 px.
- En producción se expandieron todos los acordeones y se forzó la decodificación de imágenes antes de medir/capturar.
- Resultado 20/20: 0 overflow horizontal, 0 imágenes rotas, 0 imágenes sin atributo alt, 0 excepciones JS y 0 fallos de recursos locales. Los alt vacíos de iconos decorativos se conservaron como válidos.
- Todos los acordeones quedaron abiertos: M1 3, M2 4, M3 1, M4 4, M5 4, M6 7, M7 5, M8 3, M9 2, M10 5.
- Artefacto `qa-visual-manual-16`, ID `15673493511`, incluye 63 capturas y reportes. La ejecución no sustituye una inspección humana exhaustiva de cada captura ni la evaluación con lector de pantalla.
