# Plan de implementación MAN-UX110–MAN-UX117 — corrección editorial integral

**Rama:** `redesign/manual-ux-2026-11-30`  
**Inicio:** 2026-12-03  
**Estado:** plan aprobado para auditoría e implementación por fases; sin cambios productivos en este commit.

## Objetivo
Restablecer la relación clara entre texto, pasos e imágenes, mejorar proporciones y legibilidad de los medios, corregir iconos transparentes, simplificar títulos y habilitar navegación secuencial entre módulos, manteniendo la fidelidad técnica de las siete fuentes Word.

## Evidencia de auditoría inicial
- `assets/css/style.css` aplica altura global de 260 px a `.img-container img`; hay excepciones específicas para formularios/infografías y pasos, pero no una regla específica para EPC.
- `modulos/modulo3.html` ubica freno, selector y palanca en contenedores consecutivos después del texto de preparación; el procedimiento de encendido distribuye cada paso en listas separadas y figuras sueltas. EPC aparece en un contenedor genérico.
- `assets/js/image-layout.js` agrupa contenedores de imagen consecutivos en `.image-sequence` sin interpretar el significado del texto anterior; las figuras cuadradas solo flotan cuando tienen un párrafo inmediatamente antes y después. Esto puede romper la asociación imagen/paso.
- `.remote-control-icon` tiene fondo oscuro y padding en la regla base y en el override dentro de `.img-container`, aunque los recursos son PNG usados como iconos transparentes.
- M3 utiliza el título «Flujo de Trabajo Profesional» y la etiqueta de retorno «Volver al inicio del módulo».
- Los módulos no comparten una navegación anterior/siguiente consistente al final del contenido; M1/M2/M3/M9/M10 muestran distintas variantes de retorno y M4–M8 no muestran ese control en el final inspeccionado.
- La imagen EPC es horizontal (1280×520) y hereda una altura de 260 px; por su relación de aspecto ocupa un ancho muy superior al de los testigos de tablero.
- La extracción DOCX está implementada en GitHub Actions y produce texto, medios y mapa párrafo→imagen, pero el pipeline de extracción por sí solo no demuestra paridad de contenido Word→HTML.

## Investigación externa
- Se inspeccionaron las reglas CSS, el algoritmo de distribución de imágenes, las estructuras HTML y el pipeline de extracción DOCX del propio repositorio.
- No hay herramienta de búsqueda web externa habilitada en esta sesión. No se atribuyen soluciones ni afirmaciones OEM a fuentes externas. La terminología BMW/EPC queda bloqueada hasta conseguir manual OEM o fuente técnica verificable.

## Fases

### Fase 0 — registro y auditoría (MAN-UX110–117)
- Registrar tareas y requisitos verificables.
- Registrar hallazgos, dependencias, riesgos y líneas afectadas.
- Identificar las siete fuentes DOCX y la relación con los diez módulos.
- No modificar archivos de producto durante la fase de auditoría.

### Fase 1 — inventario visual y modelo editorial (MAN-UX110/111/117)
- Inventariar medios de M1–M10 con contexto del párrafo/paso.
- Medir dimensiones intrínsecas y renderizadas y revisar capturas.
- Establecer variantes de figura: inline, float izquierda/derecha, bloque, secuencia y lámina completa.
- M3 como primer caso: preparación del vehículo, procedimiento de encendido, EPC, orden de instalación y formulario.
- Aplicar la dimensión renderizada de `m3_procedimiento_recepcion_vehiculo.webp` como referencia para las dos imágenes de formulario, después de medirla en Chromium.
- Revisar infografías compuestas y determinar si sus paneles pueden recortarse sin perder información; no dividir cuando el flujo completo sea más comprensible.

### Fase 2 — iconos transparentes (MAN-UX112)
- Respaldar CSS.
- Eliminar fondo, padding y radio artificial de los dos PNG lock/unlock.
- Verificar alpha, color del pictograma, tamaño y referencias M3/M7.
- Capturas con fondo blanco y superficie del manual.

### Fase 3 — EPC/BMW (MAN-UX116)
- Medir EPC, definir tamaño de testigo y ubicarlo junto al grupo correcto.
- Verificar en documentación OEM la terminología de EPC y de los avisos BMW; no insertar BMW/EPC hasta resolver la equivalencia.
- Conservar la explicación de Check Engine separada cuando represente un testigo diferente.

### Fase 4 — navegación (MAN-UX113)
- Diseñar una barra compacta anterior/siguiente dentro del contenido al final de cada módulo.
- Definir extremos M1/M10, etiquetas y destino.
- Simplificar retorno a «Volver al inicio».
- Automatizar pruebas de rutas M1–M10, teclado y móvil.

### Fase 5 — títulos y composición (MAN-UX114/117)
- Revisar títulos H1–H4 y etiquetas TOC; acortar sin eliminar información del cuerpo.
- Alinear títulos a la izquierda; mantener párrafos justificados.
- Ajustar guionado/espaciado para español y composición de figuras a ambos lados del párrafo.
- Verificar lectura y responsive en cuatro viewports.

### Fase 6 — paridad Word/HTML (MAN-UX115)
- Ejecutar extracción completa de las siete fuentes DOCX y PDF cuando aplique.
- Comparar texto, listas, tablas, notas, advertencias e imágenes por sección.
- Registrar todas las diferencias y decisión editorial antes de integrar.
- No trasladar instrucciones inseguras, específicas de modelo no validadas, duplicados ni material sin autorización.

### Fase 7 — QA y cierre por tarea
- Copias exactas previas a cada cambio; no versionar respaldos temporales.
- Comparación contra blobs de respaldo.
- Code Review: bloqueantes, no bloqueantes y nitpicks.
- Chromium 360/390/768/1366 px, imágenes decodificadas, overflow, enlaces, foco, capturas y axe-core.
- Actualizar auditoría, tareas, changelog y checkpoint en cada commit.
- Cerrar solo tareas con evidencia suficiente; no declarar accesibilidad integral sin lector de pantalla real.

## Criterios globales de aceptación
- Imágenes proporcionales, legibles y junto al texto/paso correspondiente.
- Orden de secuencias inequívoco; iconos PNG transparentes sin fondo CSS.
- EPC en escala coherente con los demás testigos; mención BMW solo con fuente OEM.
- Botones anterior/siguiente funcionales y labels cortos.
- Títulos económicos; cuerpo íntegro, párrafos justificados y títulos alineados a la izquierda.
- Matriz de paridad de las siete fuentes Word con decisión para cada bloque.
- Cero rutas rotas, overflow, imágenes fallidas o regresiones de navegación.

## Punto de continuación
La primera tarea de implementación será MAN-UX110/111 en M3 tras completar el inventario visual y guardar respaldos exactos. El commit de registro no contiene cambios en HTML/CSS/JS de producción.


## Avance MAN-UX110/111 — primer caso M3 (2026-12-03)
- Preparación y encendido se estructuran como listas de pasos con texto y figura dentro del mismo elemento `li`; el script automático de galerías ya no separa estas figuras porque no son contenedores hermanos.
- Se aplica escala compacta a las imágenes de cada paso (120 px escritorio / 88 px móvil), con dos imágenes solo en los pasos donde la comparación ayuda a entender la acción.
- La infografía de orden de trabajo y la de procedimiento de recepción comparten límites CSS 680×900 px.
- EPC se limita a 112×46 px.
- Se amplía QA para validar orden, carga, tamaño y coherencia de límites.
- Este avance no cierra MAN-UX110/111: falta QA visual completa de M1–M10 y aplicar los hallazgos adicionales.


## Avance MAN-UX112 — iconos transparentes (2026-12-03)
- Reglas base y override de `.remote-control-icon` pasan a fondo transparente, padding 0 y border-radius 0; se mantiene altura 24px y ancho máximo 24px.
- QA visual comprueba estilo calculado y dimensiones en todos los módulos.
- Estado: implementación lista; pendiente workflow Chromium y revisión visual de capturas.


### Ajuste de equivalencia de tamaño — 2026-12-03
- Se detectó durante revisión de diff que la regla específica de formato de orden conservaba max-height 1100px. Se normaliza a 900px, igual que la infografía de recepción.
- La prueba compara max-width y max-height calculados para ambos recursos.


## Avance MAN-UX113 — navegación secuencial (2026-12-03)
- La barra se genera desde `navigation.js` para los diez módulos, dentro de `main` y después del contenido.
- «Anterior»/«Siguiente» enlazan módulos contiguos; extremos ocultan el control no aplicable. «Volver al inicio» enlaza a `#inicio-modulo`.
- Se retiran los bloques legacy `.back-to-top` al generar la navegación para evitar duplicados y ubicaciones dentro de acordeones.
- QA amplía pruebas de estructura y navegación real entre M5/M6.


### Diagnóstico y corrección QA — MAN-UX110/111 (2026-12-03)
- Run 47021246910: 60/63 controles sin fallos; 3 aserciones M3 relacionadas con excepción EPC y límites responsive de las infografías.
- Captura móvil M3 inspeccionada: pasos de preparación y encendido se leen en orden y las imágenes permanecen junto a cada acción; EPC se muestra reducido.
- Ajuste: excepción EPC añadida al cálculo de imágenes estándar; reglas finales de procedimiento/formulario comparten max-width/max-height también en móvil.
- Pendiente nueva ejecución completa.


## Cierre MAN-UX112/113 y avance MAN-UX114/117 — 2026-12-03
- Run 47021804830 SUCCESS: responsive 63/63 PASS; navegación/teclado 105/105 PASS; axe-core 22 escaneos, 0 violaciones; Pages build/deploy SUCCESS.
- MAN-UX112 y MAN-UX113 cerradas.
- Se acortan títulos redundantes de M3 sin cambiar IDs; H1–H4 de módulos se alinean a la izquierda. Párrafos siguen justificados y reciben guionado automático.
- Se amplían ligeramente imágenes de los pasos en móvil (100px alto) para mejorar legibilidad manteniendo la composición lado a lado.
- El nuevo harness verifica alineación, justificación y guionado en todos los módulos; ejecución pendiente.


## Cierre MAN-UX112/113 y avance MAN-UX114/117 — 2026-12-03
- Run 47021804830 SUCCESS: responsive 63/63 PASS; navegación/teclado 105/105 PASS; axe-core 22 escaneos, 0 violaciones; Pages build/deploy SUCCESS.
- MAN-UX112 y MAN-UX113 cerradas.
- Primera ronda M3 de títulos/tipografía aprobada en run 47022490483: responsive 63/63 PASS, navegación 105/105 PASS, axe 22 escaneos/0 violaciones, Pages SUCCESS.
- Se acortan títulos redundantes de M4/M7/M8/M9 manteniendo IDs y numeración; las tarjetas de pasos en M3/M8/M9 pasan a alineación izquierda, mientras los párrafos extensos siguen justificados y con guionado.
- QA del commit 23d1ce4 pendiente.


## MAN-UX114/117 — validación de segunda ronda (2026-12-03)
- Run 47023437636 SUCCESS: 63/63 responsive, 105/105 navegación, axe 22 escaneos/0 violaciones.
- Captura M9/390 inspeccionada: el título es más breve y las tarjetas de cinco pasos ya no justifican líneas estrechas; el texto se alinea a la izquierda. M3 mantiene los párrafos justificados y las tarjetas de procedimiento legibles.
- Pages build/deploy SUCCESS en run 47023560829, descendiente que contiene los cambios del commit 23d1ce4.
- MAN-UX114/117 continúan abiertas hasta revisión global de encabezados, párrafos, tablas e imágenes.

## MAN-UX115 — auditoría de paridad Word→HTML (2026-12-03)
- Se añade un comparador de siete TXT DOCX frente a los bloques de texto de M1–M10; produce un inventario candidato, no una decisión automática.
- Run 47023860214 se detuvo en un integrador existente que rechaza cambios CSS no relacionados con image17. Se incorpora un modo parity-only que omite los siete integradores y ejecuta extracción + auditoría.
- Run 47024196537 pendiente; revisar el artefacto y clasificar candidatos por seguridad, vigencia, derechos y correspondencia editorial.


## MAN-UX115 — corrección del comparador Word→HTML (2026-12-03)
- Se corrige conversión de indice_bloque a cadena al construir las entradas Markdown.
- Se fuerza la ruta parity-only con marcador reconocido por el workflow, evitando ejecutar integradores M3/M5/M7 en la auditoría de contenido.
- Verificación: run 47030790947 falló en integrador M3 antes del comparador; run 47031072302 pendiente, con extracción y pruebas iniciales superadas.
- Criterio de aceptación: extractor y mapa completos, comparador sin excepciones, TSV/Markdown generados y artefacto subido; no se cierra hasta revisar los candidatos manualmente.


## MAN-UX115 — resultado de auditoría Word→HTML (2026-12-03)
- Run 47031072302 SUCCESS; artefacto 15683977547.
- 1,649 bloques comparados en siete DOCX. El reporte contiene 79 exactos, 327 probables, 464 para revisión de paráfrasis y 779 posibles omisiones según los umbrales actuales.
- Los estados no equivalen a omisiones reales: el comparador no interpreta contexto, índice, dedicatorias, contenido duplicado ni vigencia técnica. Revisar por secciones y priorizar contenido operativo vigente.
- Fase siguiente: revisión humana Parte III/VI/VII y luego I/II/IV/V; identificar duplicados y contenido de seguridad; cruzar cada candidato con imagen asociada, sección destino y derechos.
- No cerrar paridad hasta clasificar cada candidato relevante como incorporado, ya cubierto/parafraseado, obsoleto/no aplicable o bloqueado por fuente/seguridad.


## MAN-UX110/111-M3-CHROMIUM-01 — cierre visual del piloto M3
- Añadir al mockup los tres avisos fuente y sus iconos decorativos.
- Incorporar estilo `.warning-box` compacto con icono 34×34, alineación superior y texto legible.
- Extender QA Chromium: 36 imágenes y 3 avisos; imágenes cargadas y alt válido; iconos de aviso 34×34; pasos de preparación/encendido en orden y con imagen asociada; composición sin overflow a 360/390/768/1366.
- Inspeccionar capturas reales de Chromium antes de aprobar.
- No tocar HTML productivo M3.
- La Beta posterior al despliegue se documenta por separado y no bloquea el avance.

### Implementación MAN-UX110/111-M3-CHROMIUM-01 — 2026-12-03
- Mockup M3 completado con los tres avisos de fuente y sus iconos decorativos.
- Estilos de avisos: 34×34 px, flex alineado al inicio, texto independiente y sin desbordamiento.
- QA visual amplía los controles específicos M3 para 36 imágenes, 3 avisos, iconos, centrado de medios y tarjetas.
- Se mantienen las 40 ejecuciones de mockups M1–M10 y los 20 controles de páginas productivas existentes.
- Respaldos: mockup 9ef3300ff7271484a02cf74a49802178416ff783; script 2481e380c1c0eaf5accbfb59e269f936154ab53f.
- No se modifica HTML productivo. Pendiente ejecutar workflow y revisar capturas M3.

### Iteración QA 1 — diagnóstico y ajuste
- Run 47102387912: axe y navegación PASS; responsive FAIL únicamente por 4 falsos positivos de centrado de iconos de control remoto inline en las leyendas M3.
- Las capturas M3 móvil/escritorio y el JSON confirman: 36 imágenes cargadas, 3 avisos 34×34, 0 overflow y 0 alt ausentes.
- Se excluyen los iconos inline de la prueba de centrado; la prueba específica de avisos se conserva. Repetir Chromium antes de cerrar.


## Cierre MAN-UX110/111 y continuación MAN-UX114/117 — 2026-12-03
- MAN-UX110/111 piloto M3 y QA visual de mockups M1–M10: COMPLETADOS.
- Run 47103048251 SUCCESS: 63/63 responsive; 105/105 navegación/teclado; 22 escaneos axe, 0 violaciones. Pages SUCCESS.
- Capturas M1–M10 revisadas en 390 y 1366 px; M3 incluye 36 imágenes y tres avisos, sin overflow.
- Nueva tarea MAN-UX114/117-M8-TABLE-01: hacer legible la tabla M8 8.1.2 en móvil reutilizando el patrón `.table-scroll.table-scroll--wide` que ya existe y se usa en M10.
- Aceptación: tabla M8 con wrapper accesible (role region, aria-label, tabindex 0), scroll horizontal interno en 390 px, sin overflow de página; no modificar contenido/filas.
- Extender QA Chromium para verificar las tablas de M8 y M10, el comportamiento responsive y la accesibilidad del contenedor.
- Beta post-despliegue no bloquea.


### Implementación — MAN-UX114/117-M8-TABLE-01
- M8 8.1.2 reutiliza el wrapper desplazable de M10 para evitar columnas excesivamente estrechas en móvil.
- Se mantiene intacto el contenido de la tabla (8 filas × 2 columnas).
- QA verifica overflow interno, no overflow de página, etiqueta/rol/tabindex y foco por teclado; compara estructura M8 8×2 y M10 4×2.
- Respaldos M8/script: 4e960b9956eff66b37b9257403ce4f460553e5e0 / 54695a79c0673b87b06d9cfcb47038c7091bf7ed.
- Pendiente ejecutar workflow Chromium, inspeccionar capturas M8 390/1366 y corregir cualquier incidencia real.


## Cierre MAN-UX-AUD-039 y continuidad MAN-UX114/117 — 2026-12-03
- MAN-UX-AUD-039: 13 rutas de imágenes ya correctas; harness amplió cobertura a ambas presentaciones en 390/1366.
- QA run 47108360094 SUCCESS: 67 ejecuciones/0 fallos; presentaciones HTTP 200, 11/11 y 2/2 imágenes cargadas, 0 alt ausentes, 0 overflow.
- Pages run 47108357506 SUCCESS.
- Siguiente: inspección visual comparativa de capturas M1–M10 móvil/escritorio; Beta se mantiene como seguimiento posterior al despliegue.


## MAN-UX114/117 — revisión de incomplete de contraste M8/M10
- axe run 47108360094: 0 violaciones; incomplete de color-contrast en M8/M10 móvil por celdas parcialmente recortadas dentro de regiones de scroll.
- M7: cuatro iframes externos con title, sin análisis cross-origin.
- Se instrumenta Chromium para calcular contraste real de las celdas M8/M10 usando el color de texto y el fondo opaco efectivo, 4.5:1 mínimo.
- No retirar scroll horizontal ni cambiar contenido de tabla para silenciar el incomplete.


## Resultado MAN-UX114/117 — contraste M8/M10
- Run 47109886548 SUCCESS: axe-core, responsive 67/67 y navegación/teclado 105/105; Pages run 47109885247 SUCCESS.
- Verificación Chromium adicional: 18/18 celdas M8 y 10/10 M10 con ratio 13.57:1 mínimo, por encima de 4.5:1.
- Se conserva el estado incomplete axe móvil por clipping horizontal, con evidencia de contraste suficiente; no se cambia el wrapper accesible.
- M7 mantiene cuatro iframes externos titulados no auditables cross-origin.
- La revisión global MAN-UX114/117 sigue en curso.


## MAN-UX114/117 — descubribilidad de tablas en móvil
- M8 8.1.2 y M10 10.5 conservan scroll horizontal, pero no indican que se puede deslizar.
- Añadir pista textual debajo de las tablas en producción y mockups, solo hasta 700 px.
- Validar Chromium a 390/1366; conservar tabla desplazable y foco accesible.


## Cierre MAN-UX114/117-TABLE-SCROLL-HINT
- M8/M10 y mockups muestran una indicación de desplazamiento horizontal solo en móvil.
- Chromium run 47111390734 SUCCESS: 67/67, 0 incidencias; navegación 105/105; axe sin violaciones; Pages SUCCESS.
- Capturas móviles revisadas; no se observan solapamientos ni overflow.
- La revisión global M1–M10 continúa.
