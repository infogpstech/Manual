# Plan de implementación UX096 — nuevas tareas de contenido, imágenes y navegación

**Repositorio:** infogpstech/Manual  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Base documental:** normas del repositorio y estado del checkpoint consultados el 2026-12-02.  
**Estado:** plan inicial; no autoriza cambios funcionales antes de auditoría específica.

## Objetivo
Registrar y organizar ocho nuevas tareas solicitadas por el usuario, respetando su numeración original (1–6 y 8–9). La implementación se realizará por subtareas verificables, con respaldo, auditoría, comparación inversa, Code Review y pruebas.

## Paquetes de trabajo y dependencias

### UX096-A — imágenes y composición editorial
1. MAN-UX-IMG-HEIGHT-002: inventario global de imágenes, reglas de altura/ancho y excepciones de warning/nota.
2. MAN-UX-IMG-FLOW-003: inspección de orientación, párrafo, orden DOM y colocación lateral o posterior.
3. MAN-UX-IMG-GAPS-001: lista priorizada de recursos visuales faltantes.

Dependencia: completar inventario visual/DOM antes de modificar CSS o mover figuras. No alterar assets ni contenido técnico como parte de una corrección de layout.

### UX096-B — estructura y navegación
4. MAN-UX-STRUCTURE-004: mapa de estructura pedagógica; introducción al principio y glosario al final.
5. MAN-UX-NAV-INDEX-001: mantener sidebar visible en escritorio al volver al índice.

Dependencia: auditar primero el shell global, anchors, estado del sidebar, rutas y TOC. Resolver navegación sin cambiar la estructura hasta tener mapa de impacto.

### UX096-C — presaberes y electrónica automotriz
6. MAN-UX-PRESABERES-BUSCAM-001: conceptos BUS/CAN, HighCam y LowCam.
7. MAN-UX-ELEC-VEHICLE-001: gestión de energía, sensor del polo negativo, IPDM E/R y particularidades por fabricante/modelo.

Dependencia: investigación de documentación oficial y precisión de nomenclatura. «CAM» debe confirmarse frente a «CAN»; HighCam/LowCam no se tratarán como términos universales. Los conceptos se explicarán sin pinouts ni procedimientos de intervención.

### UX096-D — herramientas de diagnóstico
8. MAN-UX-OBD2-TOOLS-001: módulo de multímetro y escáneres OBD-II, Steren SCAN-03/variantes, Torque y EOBD Facile.

Dependencia: verificar variante de adaptador, protocolo, tipo de radio, sistema operativo y documentación de apps antes de escribir pasos de emparejamiento. Separar lectura, registro y borrado de DTC; explicar límites de OBD-II genérico y que borrar códigos no repara averías.

## Secuencia de ejecución
1. Registrar tareas y plan (este documento).
2. Continuar la siguiente tarea previa abierta según checkpoint: revisión cruzada MAN-SRC-011-P / P0 de seguridad y cobertura, sin desbloquear procedimientos OEM no aprobados.
3. Ejecutar auditoría específica de las tareas UX096 por paquete.
4. Investigar fuentes oficiales y registrar fecha, enlace, modelo/año/mercado y alcance.
5. Diseñar propuestas y criterios verificables antes de editar.
6. Crear respaldos exactos de los archivos afectados.
7. Implementar cambios mínimos por paquete; no mezclar tareas.
8. Comparar contra respaldos, Code Review y pruebas estáticas/locales/Pages cuando aplique.
9. Actualizar tareas, Auditoría.md, CHANGESLOGS.md y checkpoint.md después de cada fase/commit.

## Riesgos y controles
- Diagramas eléctricos, BUS/CAN, HighCam/LowCam, IPDM y sensores de batería dependen de fabricante, plataforma, año y mercado. No inferir pines, colores, tensiones o procedimientos.
- El borrado de DTC puede eliminar información diagnóstica y readiness; registrar códigos/datos antes y explicar que no corrige la causa.
- Las reglas globales de imagen pueden romper iconos, logos, QR, reproductores, formularios y diagramas horizontales; mantener excepciones por semántica.
- Reordenar módulos puede romper enlaces profundos, navegación lateral, historial, referencias cruzadas y URLs compartidas.
- La petición de «CAM» se conserva literalmente como término pendiente de aclaración técnica; no corregirla silenciosamente a CAN.

## Criterios globales de aceptación
- Cada tarea tiene auditoría y fuentes trazables.
- Ningún procedimiento eléctrico se publica como universal.
- Todas las imágenes mantienen proporción y contexto; el texto no queda interrumpido.
- Índice, sidebar, enlaces y anchors funcionan en escritorio y móvil.
- Los conceptos técnicos son sencillos pero exactos, con fuente oficial por afirmación.
- Se documentan limitaciones de navegador real, despliegue o compatibilidad cuando no puedan probarse.


## Avance UX096-A — auditoría estática de imágenes (2026-12-02)
- CSS actual: regla global img con max-width:100% y height:auto; .img-container img limita max-height a 340px escritorio y 280px móvil. No establece una altura uniforme real. Excepciones actuales usan max-height:none/360px y portada con reglas propias.
- warning-icon: 24×24 px. Total 12 iconos warning; deben conservar una regla independiente y el recurso maestro.
- Inventario M1–M10: 108 img; 96 figuras no-warning y 12 warning. M2=17, M3=33, M4=16, M5=30, M7=10; M6/M8/M10 sin figuras; M1/M9 solo warning.
- .figure-float/.figure-float-right y .image-sequence existen en CSS pero no se aplican en los diez módulos. Ningún img se detectó anidado dentro de <p>; sin embargo, hay contenedores de imagen intercalados en bloques de texto, y no se ha verificado aún la continuidad semántica de cada párrafo.
- **Decisión:** auditoría estática inicial completada; no cambiar CSS/HTML hasta clasificar visualmente orientación y contexto. Siguiente: inspeccionar imágenes por módulo, generar inventario orientación/contexto y proponer alturas/anchos por clases semánticas; luego respaldo e implementación mínima.


## Avance UX096-A — lista preliminar de figuras faltantes
- Se crea documentos/gestion/IMAGENES_FALTANTES_MODULOS.md.
- M6/M8/M10 no tienen imágenes; M1/M9 solo muestran iconos warning. Se proponen figuras conceptuales para desmontaje, flujo de diagnóstico, evaluación de factibilidad, GNSS/CAN y arquitectura de gestión de energía/IPDM E/R.
- Las figuras específicas de BMW/Mercedes/Nissan/Mitsubishi/ZNA quedan bloqueadas hasta documentación OEM por modelo/año/mercado. Sin creación ni integración de imágenes en esta fase.


## UX096-B — MAN-UX-NAV-INDEX-001: auditoría y corrección inicial
- Causa confirmada: el CSS ocultaba .portal-sidebar por defecto y solo la mostraba con .is-open; el enlace de regreso carga index.html y reinicia el estado.
- Implementación CSS: en escritorio (>=851px), portal-layout usa dos columnas, el sidebar se muestra sticky con scroll propio y el toggle se oculta. Las reglas de drawer móvil permanecen sin cambios.
- Archivo modificado: assets/css/style.css. Snapshot previo exacto: blob 0da2d27279463351894c93e0ebb66f84249e75ae.
- Pendiente: comparación inversa, Code Review, pruebas CSS/HTML estáticas y QA real desktop/tablet/móvil.


## UX096-B — MAN-UX-STRUCTURE-004: auditoría inicial
- M1 contiene un acordeón «Términos y Conceptos Claves» con 18 entradas antes de fundamentos de electrónica; no cumple el requisito de glosario al final.
- Secuencia actual M1–M10: Introducción, Sistemas GPS, Preparación, Arnés y conexiones, Seguridad y herramientas, Desmontaje, Señales y relés, Configuración y diagnóstico, Casos especiales, Fabricantes.
- navigation.js genera el TOC con diez módulos fijos y enlaces desde acordeones. Mover el glosario a M10 es menos disruptivo que crear M11, pero requiere actualizar IDs, anchors y referencias.
- No se modifica contenido ni navegación en esta auditoría. Próximo: diseñar mapa de dependencias y orden objetivo antes de reubicar secciones.


## Corrección de auditoría UX096-A — image-layout.js
- Se inspecciona assets/js/image-layout.js. El script sí añade .figure-float/.figure-float-right a cada figura individual alternando lados y agrupa figuras consecutivas en .image-sequence.
- El algoritmo no mide orientación ni distingue imagen horizontal de cuadrada/vertical; por tanto, puede flotar una figura horizontal y alterar el flujo de lectura.
- Se corrige el registro anterior: las clases no aparecen en HTML, pero son aplicadas dinámicamente por JavaScript.
- Requisito de implementación: clasificar por proporción real y contexto; flotación solo para figuras cuadradas/verticales; horizontales después del párrafo completo; secuencias en bloque; móvil apilado.


## UX096-A — implementación MAN-UX-IMG-FLOW-003
- Causa confirmada: image-layout.js alterna floats sin inspeccionar proporción intrínseca.
- Algoritmo propuesto: ratio >=1.25 horizontal → bloque a ancho disponible, clear both; ratio <1.25 → float lateral alternado en escritorio; grupos consecutivos → image-sequence; dimensiones no disponibles/errores → bloque seguro; no mover nodos ni alterar orden.
- Mantener grids especiales, warning-icon, excepciones semánticas y comportamiento móvil sin floats.
- Respaldos íntegros de image-layout.js y style.css creados en `documentos/gestion/respaldo/2026-12-02_MAN-UX-IMG-FLOW-003/` antes del cambio.


## Resultado MAN-UX-IMG-FLOW-003 — implementación inicial
- Clasificación por dimensiones intrínsecas: cuadradas/verticales (<1.25) flotan alternando en escritorio; horizontales (>=1.25) se muestran como bloque; dimensiones desconocidas degradan a bloque; grupos consecutivos conservan `.image-sequence`.
- Implementación en `assets/js/image-layout.js` y regla aislada en `assets/css/style.css`. No se reordenan nodos.
- Sintaxis JS, simulación DOM y checks CSS/diff PASS. Sin QA navegador.
- Tarea permanece abierta para revisión contextual individual y responsive.
- **Siguiente:** MAN-UX-IMG-HEIGHT-002 — uniformidad de altura y excepciones.


## UX096-A — MAN-UX-IMG-HEIGHT-002: auditoría y diseño
- 96 figuras no-warning dentro de `.img-container`/grids y 12 iconos warning. Regla actual limita max-height (340px escritorio/280px móvil) sin uniformar altura; secuencias 320/280px, grid 360px y clases de infografías/formulario anulan límites.
- Los avisos y notas importantes comparten `.warning-box`/`.warning-icon`; iconos actuales 24×24px.
- Diseño: figuras de `.img-container` a 260px de alto, ancho automático, proporción conservada y `object-fit:contain`; armonizar overrides especiales/secuencias/grids. Warning icon separado a 30×30px. Cover y embeds quedan fuera.
- Respaldo CSS íntegro en `documentos/gestion/respaldo/2026-12-02_MAN-UX-IMG-HEIGHT-002/`.
- Riesgo: panorámicas pueden reducir su altura por max-width; validar legibilidad visual antes de cerrar.


## Resultado MAN-UX-IMG-HEIGHT-002 — implementación inicial
- Figuras `.img-container` con altura de 260px, `width:auto`, `max-width:100%` y `object-fit:contain`; secuencias, grid, infografías y formulario armonizados. Iconos warning separados y ampliados a 30px.
- Respaldo CSS y comparación inversa exacta PASS; Code Review estático y balance CSS PASS.
- QA navegador pendiente para revisar panorámicas, desktop y móvil. Tarea no cerrada hasta QA visual.


## UX096-B — MAN-UX-STRUCTURE-004: auditoría de reubicación del glosario
- M1 contiene 3 acordeones (control documental, glosario de 18 términos, fundamentos de electrónica); M10 contiene 3 (VAG, Toyota/Lexus, BMW/Mini).
- Se trasladará íntegro el acordeón y panel del glosario al final de M10 como 10.4, renombrando el id de panel. M1 se queda con control documental y fundamentos; renumerar fundamentos como apartado 2.
- `navigation.js` genera TOC desde los diez módulos y no requiere modificar su contador; `main.js` depende de la pareja botón/panel contigua. No se hallaron referencias al id del glosario desde M2–M10.
- No se cambiará el orden de los diez módulos sin mapa de prerrequisitos; se preserva su progresión actual.
- Respaldos íntegros M1/M10 creados en `documentos/gestion/respaldo/2026-12-02_MAN-UX-STRUCTURE-004/`.


## Resultado MAN-UX-STRUCTURE-004 — glosario reubicado
- El glosario de 18 entradas se mueve de M1 a final de M10 como 10.4; M1 queda con control documental/presaberes y fundamentos de electrónica (1 y 2).
- No se modifica el cargador del TOC ni el número fijo de módulos; el nuevo acordeón se incorpora por detección dinámica.
- Pruebas estáticas PASS. QA navegador y mapa global de prerrequisitos pendientes.


## UX096-C — MAN-UX-PRESABERES-BUSCAM-001: auditoría interna
- M2 sección 17 introduce CAN/LIN de forma muy breve; M5 describe pares trenzados; M7 solo advierte no intervenir líneas CAN. No hay desarrollo sobre CAN-H/CAN-L, seguridad ni relación con GPS.
- HighCam/LowCam/BUS CAM no aparecen en M1–M10. «CAM» no se corrige silenciosamente a CAN.
- La búsqueda web externa no está disponible en esta sesión; no se incorporan fuentes ni afirmaciones técnicas nuevas. Pendiente identificar fabricante/contexto de HighCam/LowCam y consultar documentación oficial.
- Mantener el trabajo en fase de auditoría; no escribir contenido técnico sin fuente verificable.


## UX096-C — MAN-UX-ELEC-VEHICLE-001 y UX096-D — MAN-UX-OBD2-TOOLS-001: auditoría interna
- M10 solo contiene fichas breves de VAG, Toyota/Lexus y BMW/Mini; no desarrolla IBS, gestión energética Mercedes-Benz ni IPDM E/R Nissan/Mitsubishi/ZNA.
- M5 incluye multímetro y una mención general a scanner, pero no OBD-II, SCAN-03, Torque o EOBD Facile; tampoco se explican DTC, freeze frame o readiness.
- La búsqueda web externa no está disponible en esta sesión. No se redactan procedimientos, compatibilidades o particularidades OEM sin manuales oficiales.
- Pendiente conseguir manual de Steren SCAN-03 por variante y documentación oficial de Torque/EOBD Facile; para fabricantes, manuales de servicio OEM por modelo/año/mercado.


## Auditoría contextual adicional — MAN-UX-IMG-FLOW-003
- Hallazgo: selector actual `.panel, .text-block` aplica floats a figuras de nivel panel, que pueden compartir línea con el siguiente bloque de texto independiente; además no evita floats junto a headings.
- Diseño: procesar solo `.text-block`; float únicamente si figura tiene hermanos `p` antes y después; panel-level, headings y grupos se renderizan en bloque/secuencia.
- Mantener altura 260px, ancho auto, proporción, warning-icon 30px y reglas responsive existentes.
- Respaldo JS 04021c128187bb7d2a619d5e628af8f6432af02c; CSS e536a078c4cb0cfbeee62ff4c37c80761e8d0f8f.


## Resultado parcial MAN-UX-IMG-FLOW-003 — corrección contextual
- Selector limitado a `.text-block`; floats solo entre párrafos hermanos; panel-level y contextos ambiguos en bloque.
- Se preservan grupos consecutivos, horizontales, dimensiones desconocidas, altura 260px, warning-icon 30px y reglas responsive.
- Diff funcional limitado a image-layout.js y style.css. QA visual navegador pendiente.


## Pruebas locales MAN-UX-IMG-FLOW-003
- Node syntax check PASS; harness DOM simulado 6/6 PASS.
- La validación no reemplaza QA visual en navegador real; pendiente desktop/tablet/móvil.


## MAN-UX-IMG-GAPS-001 — auditoría visual y reutilización segura en M6 (2026-12-02)
- Se inspeccionaron M1/M6/M8/M9/M10 y las fuentes visuales de Partes II/III/VII.
- M6 no tiene figuras contextuales; M5 ya contiene `m2_prevencion_de_corto_circuito_11.png`, imagen genérica de herramientas plásticas para desmontar molduras. Es reutilizable sin crear un asset nuevo ni mostrar un vehículo/modelo concreto.
- Alcance de implementación mínima: insertar esa imagen bajo la advertencia de uso de Trim Tools en M6 §6.1, con el alt text ya validado en M5. No mover ni alterar imágenes de M5.
- M8 ya contiene tabla de fallas; los recursos de fusibles de Parte VII image20–23 son candidatos, pero derechos, exactitud y valores requieren revisión. No integrarlos en esta fase.
- M1/M9 requieren ilustraciones conceptuales originales/licenciadas; M10 queda bloqueado a documentación OEM para IBS/gestión energética/IPDM E/R.
- Respaldo previo M6: pendiente de capturar inmediatamente antes de la edición. Sin cambios CSS ni procedimientos técnicos.


### Resultado de MAN-UX-IMG-GAPS-001 — reutilización M6 (2026-12-02)
- M6 §6.1 incorpora una figura de herramientas plásticas ya publicada en M5; no se creó ni modificó asset.
- Comparación exacta contra respaldo M6 PASS; div balanceados, IDs únicos, referencia única y contenedor existente.
- El inventario por módulo queda actualizado. M1/M8/M9/M10 mantienen recursos pendientes por falta de derechos, evidencia o documentación OEM.
- La tarea queda parcialmente implementada; QA visual responsive pendiente.


## MAN-UX-PRESABERES-BUSCAM-001 — resultado de búsqueda interna (2026-12-02)
- Búsqueda exacta en siete TXT DOCX y PDF: no se localizaron HighCam, LowCam ni BUS CAM.
- CAN aparece solo como referencia general a red de comunicación multiplexada en Parte I/II y en el PDF; M2 §2.4 ya cubre CAN/LIN y M7 advierte no intervenir líneas CAN.
- No se añade ni se corrige «CAM» a «CAN» sin identificar el contexto/fuente original. La ampliación queda bloqueada hasta disponer de documentación oficial o aclaración técnica del término.


## Revalidación MAN-SRC-011-P — 2026-12-02
- Relectura actual M2/M4/M7/M9 completada y referencias sincronizadas en `Matriz_trazabilidad_fuentes_web.md`.
- Persisten cuatro bloqueos M7: relé L200 2025, afirmación comparativa de corte de arranque, método genérico de motocicletas y prueba invasiva de cortar cable. M2 conserva recomendación de conexiones directas sobre conector defectuoso.
- M2 describe señales/pines de audio; M4 menciona micrófono como componente, pero ninguno contiene gobernanza de privacidad/consentimiento/retención. No añadirla sin política corporativa aprobada.
- M9 conserva criterios generales de factibilidad; no se añade lista de modelos.
- Sin cambios funcionales ni pruebas eléctricas. Continuar en paralelo con UX096-A y otras tareas editoriales no dependientes de aprobación OEM.


### UX096-A — aclaración de extracción de candados (2026-12-02)
- La imagen de filas de candados identificada en Parte V image13 / VI image9 es una extracción errónea de una figura fuente recortada a un solo icono; no se considera secuencia ni recurso compuesto válido.
- No importar esa extracción. Los dos PNG individuales lock/unlock ya se utilizan inline en M7; el WebP compuesto fue retirado tras rastreo global sin referencias.
- Matrices de Parte V y Partes II/III/IV/VI actualizadas. Se conserva el DOCX fuente sin modificar.


### UX096-A — MAN-UX-IMG-GAPS-001: flujo M9 implementado (2026-12-02)
- La lista existente de cinco criterios de factibilidad en M9 se presenta como tarjetas numeradas con clase `.feasibility-flow`.
- Se conserva `ol/li`, texto y orden; no se duplica contenido ni se crea imagen raster. El CSS es aislado y responsive por diseño de una columna.
- Mockup M9 actualizado. Comparación inversa exacta, 5 pasos, IDs únicos, CSS balanceado, Code Review estático sin bloqueantes.
- Pendiente: QA visual real; M1/M8/M10 y figuras restantes siguen sujetos a fuentes, derechos y validación OEM.


### UX096-A — MAN-UX-IMG-GAPS-001: flujo M8 implementado (2026-12-02)
- M8 §8.1.1 convierte la lista no invasiva de seis pasos en tarjetas numeradas mediante `.diagnostic-flow`.
- Mockup M8 actualizado con los seis pasos completos de producción; se conserva la lista de reclamos por separado.
- CSS comparte reglas con el flujo de factibilidad M9. Comparación inversa exacta; IDs únicos; div/CSS balanceados; Code Review estático sin bloqueantes.
- No se crean assets ni se añaden pasos. QA visual de navegador pendiente.
