# MAN-UX-EDITORIAL-001 — auditoría editorial y mockup por módulo

- **Fase:** UX101.
- **Prioridad:** P1 (mejora editorial/visual; ejecutar en paralelo a los bloqueos OEM/P0 sin alterar procedimientos técnicos).
- **Estado:** requisitos registrados; auditoría piloto M3 completada estáticamente; mockup e implementación pendientes.
- **Requisitos iniciales:** auditar redundancias y títulos repetidos/dobles; detectar imágenes duplicadas o casi idénticas (incluidas diferencias de brillo) y conservar la versión correcta; evitar títulos demasiado detallados, genéricos o explicativos; colocar imágenes junto al paso que describen; evitar grupos titulados «Referencias visuales…»; ampliar formularios mediante excepciones a la altura normalizada; mantener infografías legibles y responsive; eliminar frases genéricas de referencia visual de títulos, subtítulos, texto y alt.
- **Requisitos derivados:** registrar módulo/sección/ID; mockup por cada M1–M10 en desktop y móvil; matriz imagen→paso textual; comparación visual antes de borrar duplicados; alt text objetivo; formularios sin distorsión ni overflow; pruebas DOM/rutas/IDs y comparación inversa.
- **Auditoría piloto M3:** 3.1.2 contiene m1_inspeccion_de_vehiculo_4.png y m1_inspeccion_de_vehiculo_5.png; 3.1.3 contiene m3_formato_orden_trabajo_recepcion.webp. No hay src de contenido repetido literalmente, pero los tres recursos son candidatos a cotejo semántico/visual. En 3.1.6 hay dos H3 genéricos de «Referencias visuales…» y dos galerías; reubicar cada imagen junto al paso pertinente tras validar contexto.
- **CSS:** altura editorial global 260px; clase .img-formato-orden-trabajo tiene max-width 760px, pero no una excepción efectiva a la altura. Se requiere excepción semántica específica para formularios.
- **Limitación:** no se pudieron inspeccionar los binarios de imagen por el conector GitHub; no decidir cuál tiene el brillo correcto ni eliminar referencias sin cotejo visual.
- **Plan:** documentos/gestion/Plan_implementacion_UX101.md.
- **Siguiente paso:** mockup M3 desktop/móvil y cotejo visual de formularios; después extender auditoría/mockups a M1–M10.


## Avance de auditoría estructural M1–M10 (2026-12-02)
- Inventario H1–H6/IMG: M1 12/1; M2 13/18; M3 29/33; M4 13/16; M5 18/32; M6 7/2; M7 22/12; M8 9/1; M9 4/1; M10 4/0.
- Filtro estático: dos encabezados genéricos de «Referencias visuales…» en M3; referencias repetidas de warning icons en M2/M3/M5 son funcionales.
- No se encontraron src de imágenes de contenido repetidos dentro del mismo módulo. Esto no descarta imágenes distintas visualmente equivalentes.
- Pendiente: inspección visual de binarios/contraste, redundancias semánticas, mapa de ubicación y mockup individual desktop/móvil para cada módulo.



### Implementación inicial — M3 §3.1.6
- **Estado:** cambios HTML/CSS aplicados; mockup responsive creado; verificación estática inicial PASS. QA visual de navegador pendiente.
- **HTML:** se retiraron los dos encabezados «Referencias visuales…» y se distribuyeron las seis imágenes de encendido/preparación junto a los pasos correspondientes. Se conservaron las rutas de los seis recursos.
- **CSS:** excepciones semánticas para `.img-formato-orden-trabajo` y `.img-procedimiento-recepcion`; dimensiones naturales y límite responsive para escritorio, sin altura máxima en móvil. Clase específica para imágenes de pasos.
- **Mockup:** `documentos/gestion/mockups/mockup_editorial_m3.html`, con recursos reales y adaptación por viewport.
- **Respaldos previos:** HTML `e824064f4badf9eecc31262de9cd7dac9ba65631`; CSS `fc9239b2db78ca46db9d46d9a6ac29a4cc6cdc99`. Se conservaron en memoria durante la edición; no se versionaron copias temporales.
- **Pruebas estáticas:** encabezados genéricos retirados; div balanceados 60/60; IDs duplicados 0; imágenes de paso conservadas 1 referencia cada una; imágenes sin alt 0; reglas CSS responsive presentes.
- **Limitación:** no se inspeccionaron los binarios de formularios, por lo que no se elimina ni sustituye ninguna variante. No se declara validación visual real.
- **Commits:** HTML `e19e7ed3174021e52a2df11cabbea57ae3e3c857`; CSS `3ef49f55aef6b2a8b406e0a40215a9c45376156a`; mockup `6e71da913c8942667ee70f0610ef6ed28e404409`.
- **Siguiente:** ampliar la excepción de legibilidad a los otros formularios de M3 solo después de revisar sus usos; completar mockup y matriz de M3; continuar con el módulo de mayor prioridad pendiente.



### Ampliación de formularios M3 §3.1.2
- Se identificaron dos documentos distintos: `m1_inspeccion_de_vehiculo_4.png` (ejemplo de orden de instalación) y `m1_inspeccion_de_vehiculo_5.png` (formulario Tracklink).
- Se asignó la clase semántica `.img-formulario-orden` a ambos contenedores y se extendió la excepción CSS responsive de documentos.
- Ambos recursos permanecen; no se declara duplicidad visual porque aún no se ha comparado el contenido binario.
- Respaldos: HTML `bfc001597ab256593d96d748380e3b20930dd841`; CSS `5c2e03b53b3186175cadb6cfb100d28478f15a9b`.
- Commits: HTML `fb30dfa109b3b3fa63f904aff5dc5f19fe1de1d9`; CSS `57ba7f2468e7d1158df08c8a436cb9e38a28eb60`.



### Auditoría e implementación piloto M1
- **Hallazgo:** H1 «1. Introducción» y H2 «Introducción» repetían el título al inicio de `#m1-introduccion`.
- **Corrección:** el H2 ahora dice «Propósito del manual». Se conserva `id="m1-introduccion-titulo"`, `aria-labelledby`, el H1 y todo el texto del contenido.
- **Respaldo:** blob M1 `5beacc69ea5b95b3ecdf711072b02d26f83d2f7d`.
- **Commit:** `5345edbc8c848988c9ddea78518e493a9a6dfeb3`.
- **Estado:** corrección puntual implementada; falta generar y revisar el mockup M1 desktop/móvil y continuar la auditoría de redundancias del módulo.



### Continuidad de auditoría por módulos — M1 y M2
- **M1:** mockup responsive creado en `documentos/gestion/mockups/mockup_editorial_m1.html`; commit `093fb66bf2d36169ef6b6b869c69917e0a06c47a`. La corrección del H2 redundante conserva IDs y relación ARIA. QA visual de navegador pendiente.
- **M2:** barrido estructural de 13 encabezados y 18 imágenes. Sin duplicados de títulos ni encabezados genéricos detectados. Tres alt vacíos corresponden a iconos decorativos de advertencia; se conservan. Sin cambios de código.
- **Siguiente:** completar auditoría semántica de M1/M2 y continuar el inventario de M3–M10; crear/revisar el mockup responsive de cada módulo.



### M4 — corrección y mockup inicial
- Se retiró la frase de texto «Uso de Terminales Remachables» que repetía el título del acordeón 4.3; el texto explicativo se conserva y comienza como párrafo.
- Se creó el mockup responsive `documentos/gestion/mockups/mockup_editorial_m4.html`.
- Respaldo HTML: `ffe8b205e182ba7f759c81cc07193dc43b168252`; commit de corrección: `59b27cb4c9ed8df26bcab13aa68496a489beaa61`; mockup: `d5b9b615a38c1d4a81af61396d528387c8db9939`.
- No se han eliminado imágenes ni se ha declarado equivalencia visual. QA de navegador pendiente.


### Continuidad de auditoría y mockups — M5, M6 y M7
- **M5:** 18 encabezados/32 imágenes. «Uso correcto» y «Precauciones» se repiten intencionalmente por herramienta; cinco alt vacíos son iconos decorativos; mockup responsive creado en `documentos/gestion/mockups/mockup_editorial_m5.html` (commit `60bf90965917a8b7ac742ac67d3b63d244391c60`).
- **M6:** 7 encabezados/2 imágenes. Sin títulos duplicados ni galerías genéricas; un alt vacío es icono decorativo de precaución. Mockup responsive en `documentos/gestion/mockups/mockup_editorial_m6.html` (commit `1dd10efd3e9ed39e2578132d45724127ead2d25b`).
- **M7:** 22 encabezados/12 imágenes. Sin títulos duplicados; un alt vacío es icono decorativo. Candidato a cotejo visual: `m7_sleep_mode_locks.png` y `m7_sleep_mode_locks.webp`; conservar ambos hasta inspección de binarios. Mockup responsive en `documentos/gestion/mockups/mockup_editorial_m7.html` (commit `51fbfbf374b47451244610cc98be1dd4bce172ce`).
- **M4:** corrección de frase repetida en §4.3 y mockup responsive `documentos/gestion/mockups/mockup_editorial_m4.html`.
- QA de navegador real, comparación de imágenes y contraste continúan pendientes.



### Continuidad de auditoría y mockups — M8, M9 y M10
- **M8:** 9 encabezados/1 imagen; sin títulos repetidos; icono decorativo de advertencia. Mockup responsive creado en `documentos/gestion/mockups/mockup_editorial_m8.html`.
- **M9:** 4 encabezados/1 imagen; sin títulos repetidos; icono decorativo de alto voltaje. «Caso 1» en Experiencia de Campo no tiene desarrollo adicional en el bloque visible; queda pendiente confirmar si debe completarse con un caso verificado. Mockup responsive creado en `documentos/gestion/mockups/mockup_editorial_m9.html`.
- **M10:** 4 encabezados/0 imágenes; se retiraron dos H3 que repetían los títulos de los acordeones de Glosario y Control documental. Mockup responsive creado en `documentos/gestion/mockups/mockup_editorial_m10.html`.
- **Estado:** auditoría estructural y mockups M1–M10 creados. Pendientes QA visual en navegador, inspección de binarios y revisión semántica fina de cada sección.

### Mockup M2
- Mockup responsive agregado: `documentos/gestion/mockups/mockup_editorial_m2.html` (commit `8eb874c5a733e7a70cd449108154b914874187a5`). Con ello quedan creados mockups HTML para M1–M10. QA de navegador real pendiente.


### Auditoría transversal de imágenes y CSS — M1–M10
- Inventario de referencias de imágenes: 99 usos y 98 rutas únicas, excluyendo iconos de advertencia.
- Reutilización intermodular de `m2_prevencion_de_corto_circuito_11.png` (M5/M6): conservar, revisar contexto y texto alternativo.
- Candidato PNG/WEBP en M7: mantener ambos hasta cotejo de contenido y dependencias.
- Se detectó una cascada CSS con varias reglas históricas para imágenes y media queries solapadas. No consolidar a ciegas; primero ejecutar QA responsive por clase de imagen.
- Limitación del conector GitHub: no entrega archivos binarios. Comparación visual/brillo y calidad siguen pendientes de inspección con acceso a los recursos.


### MAN-UX-EDITORIAL-001 — actualización M3: matriz imagen→paso y auditoría (2026-12-02)
- Estado: auditoría de asociación completada; sin cambios de código. Mockup M3 existente identificado como parcial.
- Inventario: 33 IMG (30 informativas con alt, 3 iconos decorativos sin alt); 14 imágenes en §3.1.6; §3.1.7–§3.1.9 reúnen otras 7 (4 interiores, 2 exteriores y 1 de comunicación).
- Requisitos derivados: (1) ubicar infografía de identificación después de la instrucción que ilustra; (2) separar visual y semánticamente los seis medios de revisión de voltaje/testigos/funciones, sin cambiar contenido eléctrico no aprobado; (3) ampliar mockup a §3.1.6–§3.1.9; (4) no eliminar ni declarar duplicados los formularios sin comparación binaria/visual; (5) no consolidar CSS sin QA de regresión.
- Hallazgos: M3-EDT-IMG-01 P1, IMG-02 P1, IMG-03 P2, IMG-04 P2, IMG-05 P0 bloqueado por validación técnica/OEM.
- Siguiente paso: actualizar el mockup M3 con cobertura completa del flujo, manteniendo el contenido fuente y las imágenes existentes; continuar después con auditoría semántica por sección.
- Limitaciones: sin acceso a binarios de imágenes ni navegador real; no se declara QA visual ni cotejo de duplicados.


### MAN-UX-EDITORIAL-001 — mockup M3 ampliado (2026-12-02)
- Estado: mockup M3 actualizado para cobertura editorial completa §3.1.1–§3.1.9.
- Se integran 30 imágenes informativas existentes (de 33 IMG del módulo; tres iconos de advertencia decorativos se omiten de la maqueta). Incluye las 14 imágenes de §3.1.6 y los siete medios de §3.1.7–§3.1.9.
- La infografía de identidad queda después de la instrucción de cotejo. Formularios e infografías mantienen dimensiones naturales y flujo responsive.
- Pruebas estáticas: 30 IMG, 0 alt ausentes, 0 IDs duplicados. Mockup HTML estático; QA real de navegador pendiente.
- Sin cambios en modulo3.html, style.css ni recursos binarios. Los apartados eléctricos continúan bloqueados para edición hasta revisión técnica/OEM.
- Siguiente: auditar semánticamente M3 por sección y revisar el contenido no eléctrico; mantener abierta la validación visual responsive.


### MAN-UX-EDITORIAL-001 — mockup completo y auditoría semántica M3 (2026-12-02)
- Mockup M3: cobertura §3.1.1–§3.1.9; 30/30 imágenes informativas del módulo mapeadas exactamente una vez; tres iconos de advertencia decorativos omitidos.
- Validación estática del mockup: 0 imágenes sin alt, 0 IDs duplicados, 0 rutas de imagen faltantes/extras al comparar por ruta normalizada.
- Auditoría de títulos: sin duplicados exactos; §3.1.5 y §3.1.7 son complementarios. Hallazgos editoriales P1 en §3.1.7 (párrafo y enumeración mezclados), §3.1.8 (dos viñetas redundantes) y §3.1.9 (subprocesos y encabezado de inicio incrustados en párrafo); P2 en título genérico «Aspectos a considerar».
- Siguiente: respaldar modulo3.html y aplicar solo correcciones estructurales/editoriales de §3.1.7–§3.1.9 y reubicar la infografía de identidad. No modificar §3.1.6 eléctrico sin aprobación técnica/OEM.


### MAN-UX-EDITORIAL-001 — implementación editorial M3 §3.1.6–§3.1.9 (2026-12-02)
- Estado: implementada en modulo3.html la reubicación de infografía de identidad, estructuración de §3.1.7, consolidación de viñeta redundante en §3.1.8 y separación de pasos de §3.1.9; se crea H2 3.1.10 para el inicio de instalación.
- Respaldo exacto previo: blob 7e3794e80d4183348fe5fd1e4c972df34048f8aa (no versionado).
- Pruebas: 33 IMG y rutas preservadas; 0 IDs duplicados; 0 alt ausentes nuevos; divs balanceados; H2 nuevo con ID único; errata «faLTEn» y viñeta duplicada eliminadas. CSS/JS/assets sin cambios.
- Limitación: no se ejecutó navegador real. §3.1.6 eléctrico permanece intacto y bloqueado para validación OEM/técnica.


### MAN-UX-EDITORIAL-001 — Code Review y verificación M3 (2026-12-02)
- Commit funcional: 244f284ef90d9fda7098dc283716a584a0ec12bb.
- Code Review estático: favorable, 0 bloqueantes detectados. El nuevo H2 3.1.10 tiene ID/data-toc-label y navigation.js admite h2/h3/h4 identificados.
- Pruebas: imágenes/rutas preservadas; IDs duplicados 0; divs balanceados; 3 iconos decorativos conservan alt vacío; contenido eléctrico intacto. No hubo GitHub Actions runs ni status checks asociados.
- M3 queda implementado editorialmente en la pasada estática; QA real de navegador sigue pendiente. La tarea UX101 permanece abierta para QA visual, cotejo binario de imágenes y revisión de los demás módulos.
- Siguiente: auditoría semántica M1 y M2, sin reabrir correcciones cerradas ni modificar contenido técnico no validado.


### MAN-UX-EDITORIAL-001 — auditoría semántica M1–M2 (2026-12-02)
- M1: 11 encabezados de contenido, 1 imagen informativa con alt, 0 IDs duplicados y 0 títulos duplicados exactos. Hallazgo: «Configuración via SMS (Ejemplos Estándar)» requiere tilde/capitalización; no se detecta duplicidad semántica que justifique eliminar «GPS vs. Rastreador».
- M2: 12 encabezados de contenido, 18 imágenes con alt, 0 IDs duplicados y 0 títulos duplicados exactos. Hallazgos: frase redundante en «Unidades Descontinuadas»; capitalización «Unidades En uso»; jerarquía H2/H3/H4 inconsistente bajo «Unidades en uso» y dentro de 2.3.1.
- Siguiente: aplicar correcciones editoriales delimitadas a M1/M2 tras respaldo exacto. No modificar pinouts, tensiones, conexiones directas ni procedimientos eléctricos pendientes de OEM/técnico.


### MAN-UX-EDITORIAL-001 — implementación editorial M1–M2 (2026-12-02)
- M1: título SMS corregido a «Configuración vía SMS (ejemplos estándar)»; comandos y texto técnico sin cambios.
- M2: frase redundante corregida; capitalización normalizada; jerarquía H2/H3/H4 reorganizada en unidades activas, serie GV300, modelos y configuración estándar de 2.3.1.
- Respaldos exactos previos: M1 c0974159592674506539841a475bac6cd102e96e; M2 73e90b006127151dcbbc1a5b446dd9292b08c7ec (blobs no versionados).
- Pruebas estáticas: rutas de imagen e IDs preservados; conteo de headings sin cambios; ningún pinout, voltaje o procedimiento eléctrico fue alterado. QA navegador pendiente.


### MAN-UX-EDITORIAL-001 — Code Review M1–M2 (2026-12-02)
- Commit funcional: 8097878ffb145fdaa242578e0456887f5a8e5273.
- Code Review estático favorable, sin bloqueantes: estructura H2/H3/H4 consistente en M2; texto M1 corregido; imágenes, rutas e IDs preservados.
- GitHub Actions push: sin runs asociados; status checks no publicados. QA de navegador pendiente.
- M1/M2 quedan implementados en alcance editorial estático. Siguiente: auditoría semántica M4–M7 y revisión de mockups existentes.


### MAN-UX-EDITORIAL-001 — auditoría semántica M4–M7 (2026-12-02)
- M4: 15 imágenes informativas; mockup 8/15. Título genérico «Fotos de Certificación» (P2).
- M5: 27 imágenes informativas; mockup 7/27. «Uso correcto»/«Precauciones» son patrón repetido intencional por herramienta. Nomenclatura P2 en «Pela Cable o Desguarnizador» y «Navaja o Cutter».
- M6: 1 imagen informativa; mockup 1/1; sin hallazgo estructural.
- M7: 11 imágenes informativas; mockup 4/11. Título «Operación Detallada del Relé (Relay) de 5 Pines» contiene duplicación bilingüe. La prueba de cortar cable sospechoso e intentar arrancar sigue bloqueada P0; no modificar sin aprobación OEM/técnica.
- Siguiente: ampliar mockups M4/M5/M7 a cobertura completa, aplicar correcciones de título seguras y conservar los recursos existentes.


### MAN-UX-EDITORIAL-001 — verificación mockups M4/M5/M7 y auditoría M8–M10
- Commit de mockups: 61abfe0f836f92ea002c39cd0f80d4fa4ec3c36a.
- Cobertura estática confirmada: M4 15/15, M5 27/27, M7 11/11; 0 faltantes, extras, duplicados o imágenes sin alt.
- M8: posible rótulo 8.3 incrustado/repetido; pendiente delimitar el contenido. M9 sin hallazgos; M10 organizado por cinco acordeones y sin imágenes.
- Siguiente: revisión del rótulo 8.3 en M8 y Code Review/QA de los mockups ampliados. No modificar contenido OEM/técnico.



### MAN-UX-EDITORIAL-001 — M8 verificado y mockup ampliado
- **Auditoría:** el rótulo 8.3 existe una sola vez en el botón acordeón de `modulos/modulo8.html`; no hay duplicación dentro del panel. Se corrige el hallazgo anterior como falso positivo/desactualizado, sin cambiar el HTML productivo.
- **Mockup:** `documentos/gestion/mockups/mockup_editorial_m8.html` actualizado para cubrir 8.1, 8.2 y 8.3, incluyendo diagnóstico inicial, tabla de fallas, problemas de dispositivo, atención de reclamos y precaución.
- **Respaldo exacto del mockup anterior:** blob `306f8309e0afc7d4b7e8c369bd1ed8e1e65b6d12`.
- **Pruebas estáticas:** 3 secciones, 0 IDs duplicados, 0 títulos duplicados, CSS responsive móvil presente, 0 imágenes/recursos externos. QA navegador pendiente.
- **Estado:** mockup completo a nivel estructural; el módulo productivo no se modifica. Continuar con revisión final de mockups M1–M10 y pruebas autorizadas.



### MAN-UX-EDITORIAL-001 — M2 mockup de cobertura completa
- **Hallazgo:** el mockup previo solo incluía 5/15 imágenes informativas de `modulos/modulo2.html`.
- **Cambio:** se amplía `documentos/gestion/mockups/mockup_editorial_m2.html` para incluir 15/15 imágenes, agrupadas por modelos, etiquetas, conectores/funciones y botón de pánico.
- **Respaldo exacto:** blob previo `1dfa84c6f92c39fb6f9b40c48ef7b911c011df05`.
- **Pruebas estáticas:** 15 imágenes, 0 alt ausentes, 0 IDs/títulos duplicados, responsive móvil presente. No se modificó el módulo productivo ni contenido técnico.
- **Siguiente:** revisar la cobertura editorial de M1, M3 y M9/M10 y ejecutar QA real cuando exista navegador autorizado.



### MAN-UX-EDITORIAL-001 — M1: jerarquía y cobertura del mockup
- **Auditoría:** redundancia semántica entre «1.1. Presaberes» y el H3 «Fundamentos y Conocimientos Previos (Presaberes)»; errata «via» sin tilde en configuración SMS.
- **Implementación:** H3 actualizado a «Conceptos básicos del rastreo GPS» y «configurar vía SMS» corregido. Comandos, datos técnicos, IDs y estructura funcional conservados.
- **Respaldo exacto de modulo1.html:** blob `0d77e2fcf8bf1205eb4de0444c61d36840e9beed`.
- **Mockup:** ampliado para representar propósito y secciones 1.1–1.3.
- **Pruebas:** dos sustituciones exactas; 4 secciones; 0 IDs/títulos duplicados; responsive móvil PASS. QA navegador pendiente.
- **Bloqueos:** revisión técnica de «triangulación» y de la regla universal Add-a-Fuse; no modificar sin evidencia aprobada.



### MAN-UX-EDITORIAL-001 — M5 Code Review y cobertura del mockup
- Mockup actualizado: blob `add848af5a208441bf0fe260af6d0beae99abd26`.
- Cobertura estática: 27/27 imágenes informativas, 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs duplicados y rutas existentes.
- «Uso correcto» y «Precauciones» se conservan como patrón paralelo por herramienta; no se consideran duplicados editoriales.
- CSS responsive presente; Code Review estático PASS. M5 productivo e instrucciones técnicas sin cambios. QA navegador pendiente.



### MAN-UX-EDITORIAL-001 — M6/M7 verificación final de mockups
- **M6:** 1/1 imagen informativa; 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs/títulos duplicados, ruta válida y responsive presente.
- **M7:** 11/11 imágenes informativas; 0 faltantes/extras/duplicadas, 0 alt ausentes, 0 IDs/títulos duplicados, rutas válidas y responsive presente.
- Code Review estático PASS. Sin cambios en módulos productivos ni procedimientos eléctricos. La prueba invasiva de corte permanece bloqueada P0. QA navegador pendiente.


### MAN-UX-EDITORIAL-001 — verificación estática agregada M1–M10
- Resultado: 99/99 imágenes informativas incluidas exactamente una vez en los mockups M2–M7; M1 y M8–M10 no tienen imágenes informativas que mapear.
- Faltantes 0, extras 0, duplicadas 0, alt ausentes 0; IDs duplicados 0 en M1–M10.
- Los diez mockups contienen media query responsive móvil.
- M5 repite «Uso correcto» y «Precauciones» como subtítulos deliberados por herramienta.
- No se declara QA de navegador, teclado ni lector de pantalla. La tarea UX101 continúa abierta para pruebas reales y cotejo visual de binarios.


### MAN-UX-EDITORIAL-001 — fidelidad de mockups M3/M9/M10 (2026-12-02)
- **M3:** mockup actualizado para incluir 3.1.10 y el párrafo fuente exacto; 30 imágenes se mantienen, 0 alt ausentes, 0 IDs duplicados y responsive presente.
- **M9:** mockup actualizado con cinco pasos, cinco categorías de vehículo, criterio de suspensión, aviso de alto voltaje y caso 1. El caso de parabrisas térmico no tiene desarrollo en el módulo fuente; queda marcado como vacío editorial, sin añadir procedimiento.
- **M10:** mockup ampliado a 18/18 términos del glosario y 4/4 filas de control documental; fabricantes con texto fuente y jerarquía agrupada.
- Pruebas estáticas: etiquetas principales balanceadas, 0 alt ausentes, 0 IDs duplicados, 0 rutas inexistentes, viewport/media query presentes y 0 recursos externos.
- Code Review estático sin bloqueantes. No se modifica HTML productivo ni contenido técnico.
- Siguiente: QA visual responsive, navegación por teclado/lector de pantalla y cotejo binario de imágenes en entorno autorizado. Mantener pendiente el desarrollo validado del caso 1 de M9.



### MAN-UX-EDITORIAL-001 — títulos M4/M5/M7 normalizados
- M4: «Fotos de Certificación» → «Evidencia fotográfica de la instalación».
- M5: «Navaja o Cutter» → «Navaja o cúter»; «Pela Cable o Desguarnizador» → «Pelacables»; «Otras Herramientas» → «Otras herramientas»; «Desarmadores:» → «Desarmadores».
- M7: «Operación Detallada del Relé (Relay) de 5 Pines» → «Funcionamiento del relé de 5 pines»; mockup alineado.
- Respaldos: M4 `a1c4e9f317f18ba2b060d149ce654c16d3afec73`, M5 `d7f79cd95f2bb925d3b0906426a67c7f43752186`, M7 `09ceea65610b0c8a432665f7a461b53d7e1dff8c`, mockup M7 `5286da630ca33d4a5debc92c864fe50a4c962324`.
- Seis sustituciones textuales; sin cambios de IDs, enlaces, imágenes ni procedimientos. QA navegador pendiente.


### MAN-UX-EDITORIAL-001 — resolución de candidatos visuales M3/M7
- M3 formularios 4 y 5 inspeccionados: son documentos distintos (orden de instalación/facturación frente a formulario de recepción y estado del vehículo); conservar ambos.
- M7: locks.png es icono individual de cierre; unlocks.png es icono individual de apertura; locks.webp es secuencia de estados. Funciones distintas; conservar los tres.
- M5/M6 comparten intencionalmente el mismo recurso de herramientas Trim Tools, con alt correcto en ambos contextos.
- No se elimina ni reemplaza ningún medio. Otros candidatos quedan pendientes de inspección.


### MAN-UX-EDITORIAL-001 — validación post-implementación M2/M4
- M2: 15/15 imágenes; 0 faltantes/extras/duplicadas; 0 alt ausentes; IDs/títulos únicos; responsive PASS; mockup incluye 2.3.1–2.3.3 y jerarquía correcta.
- M4: 15/15 imágenes; 0 faltantes/extras/duplicadas; 0 alt ausentes; IDs/títulos únicos; responsive PASS; checklist 4.4.1–4.4.5 presente.
- Code Review estático PASS. Sin cambios en procedimientos OEM ni contenido productivo. QA navegador pendiente.


### MAN-GOV-002 — protección de rama base y publicación (2026-12-02)
- GitHub API: main SHA 9371492ebe968f9b4f6913d1d6f5e319c5e063e9; `protected=false`; rulesets del repositorio vacíos. main no fue modificada. La prohibición de tocar main se mantiene; solicitar a un administrador habilitar protección real.
- GitHub Pages build/deploy del commit 92c0e33513b42ba1c9f81edf6281613d49134c98: run 46991525030, conclusión success. Esto valida publicación, no QA UX.
- No existe una lista Beta independiente en documentos/gestion; Plan_QA_visual_UX101.md es la matriz activa.
- QA navegador real, teclado y lector de pantalla siguen pendientes por ausencia de entorno autorizado; Chromium local bloqueado según Consolidacion_prioridades_UX.md.


### MAN-UX-CSS-099 — validación formal CSS3 (2026-12-04)
- Auditoría: el repositorio contiene una hoja productiva, `assets/css/style.css`. tinycss2 informó 0 errores de sintaxis; Nu HTML Checker usa `--also-check-css`, pero falta evidencia CSS independiente y desglosada.
- Alcance autorizado: incorporar W3C CSS Validator (perfil CSS3) en CI para el SHA exacto del evento; conservar JSON y resumen como artifact.
- No se modifica ni autoformatea CSS productivo. Cualquier error detectado se convierte en tarea atómica antes de corregir.
- Auditoría/plan: `Auditoria_MAN-UX-CSS-099.md`, `Plan_MAN-UX-CSS-099.md`.
- Estado: workflow integrado en el commit de inicio; ejecución y revisión pendientes.


### MAN-UX-CSS-099 — ajuste del transporte del validador (2026-12-04)
- Primer run `47436953365`: W3C CSS Validator respondió HTTP 500 en cuatro intentos al recibir URL remota; no se obtuvo resultado CSS. No se clasifica como defecto de la hoja de estilos.
- Workflow ajustado para enviar el contenido local del checkout del SHA evaluado mediante POST `text=`, evitando la descarga remota del CSS por el validador.
- Siguiente: ejecutar y revisar el nuevo artifact. CSS productivo permanece intacto.


### MAN-UX-RESP-098 — QA Chromium responsive completado (2026-12-04)
- Run `47436016441`, commit evaluado `1debc3fc1eabd7844432c08b553753373dd60073`: **136/136 PASS**, cero incidencias automatizadas.
- Cobertura: 40 mockups M1–M10, 7 comprobaciones M5 productivo, 84 páginas productivas M1–M12, 4 presentaciones y 1 comprobación de embeds M7.
- Viewports productivos: 320/375/390/768/851/1280/1366 px. Sin overflow horizontal, imágenes rotas, alt ausentes, excepciones JS ni recursos locales fallidos.
- Artefacto revisado: `qa-visual-manual-176`, ID `15896455692`; informe declara 136 ejecuciones y 0 fallos. Capturas focales de M5 320/851 y mockups M3/M10 móvil revisadas.
- Dos mensajes de consola de M7: `Permissions policy violation: compute-pressure is not allowed in this document`, emitidos por el contexto del reproductor externo; no son excepciones JS del manual. Registrar como ruido externo no bloqueante.
- Estado: **COMPLETADA** en su alcance automatizado. Prueba física/Beta y revisión manual integral de capturas permanecen separadas.

### MAN-UX-CSS-099 — alternativa local al servicio W3C
- W3C CSS Validator devolvió HTTP 500 en dos ejecuciones CI (runs `47436953365` y `47437161394`), tanto con URL remota como con POST del contenido; no produjo diagnóstico CSS.
- Se sustituye la dependencia externa por `css-tree` en CI: parser con posiciones y lexer de propiedades/valores; se conservan JSON y resumen como artifact.
- El workflow no modifica ni formatea automáticamente `assets/css/style.css`. La validación con Nu HTML Checker `--also-check-css` y tinycss2 permanece como evidencia complementaria.
- Estado: tercera implementación de QA; ejecución/revisión pendiente.


### MAN-UX-CSS-099 — revisión del primer reporte css-tree (2026-12-04)
- Run `47437482770`: el parser analizó la hoja y el lexer inspeccionó 856 declaraciones; los 68 diagnósticos fueron exclusivamente la limitación documentada de css-tree al evaluar `var()`, no errores CSS confirmados.
- Ajuste: omitir la comparación semántica de valores que contienen `var()` (sin omitir el parseo estructural), registrar el conteo de declaraciones omitidas y volver a ejecutar.
- Estado: QA en refinamiento; CSS productivo sin cambios.


### MAN-UX-CSS-099 — validación CSS local completada (2026-12-04)
- Run `47437632529`, commit evaluado `7d2f8e5b5c817ca23496bed17912939852ea5023`: **PASS**. Parser/lexer css-tree sin errores.
- Se cotejaron 788 declaraciones de propiedades/valores; 68 valores que contienen `var()` se omitieron solo del cotejo semántico porque el lexer no resuelve custom properties, pero permanecieron dentro del parseo estructural.
- Artifact `css-conformance-manual-4`, ID `15895812769`: `errors=0`, `status=PASS`.
- Evidencia complementaria: tinycss2 previo 0 errores; Nu HTML Checker `--also-check-css` en run `47434486639`, 0 errores/0 warnings globales.
- `assets/css/style.css` sin modificaciones. Estado: **COMPLETADA** en alcance de análisis sintáctico y gramática comprobable; no equivale a certificación completa W3C (servicio externo HTTP 500).


### MAN-UX-A11Y-100 — contraste en axe incomplete (2026-12-04)
- Auditoría del run `47436016441`: M2/M8/M10/M12 conservan incomplete `color-contrast` porque axe no pudo determinar fondos ante elementos parcialmente superpuestos.
- Evidencia previa: M8 44 celdas y M10 10 celdas, ratio mínimo 13.57:1; M12 119 celdas, mínimo 13.57:1, pero no se aplicaba criterio bloqueante. M2 dos leyendas con contraste teórico 14.82:1, sin medición runtime explícita.
- Se amplía harness para medir M2 captions y M8/M10/M12 tables, registrar ratio y posible cobertura del centro. Sin cambios productivos.
- Auditoría/plan: `Auditoria_MAN-UX-A11Y-100.md`, `Plan_MAN-UX-A11Y-100.md`.
- Estado: implementación de pruebas; CI pendiente.


### MAN-UX-A11Y-100 — Code Review de conteos (2026-12-04)
- Se detectó que M12 tiene 119 celdas en la tabla de contraste; el conteo fijo 10 corresponde solo a M10. Se limita la aserción de conteo exacto a M8 (44) y M10 (10); M12 conserva la comprobación de ratio y cobertura sin un conteo fijo incorrecto.
- Corrección exclusiva del harness; reejecutar suite antes de aceptar resultados.


### MAN-UX-A11Y-100 — corrección de parser de color del harness (2026-12-04)
- Run `47437948314` detectó un defecto del propio test: la expresión regular de rgb/rgba quedó doblemente escapada y devolvió ratios 0 aunque los colores computados eran legibles; además no persistía el arreglo de leyendas en JSON.
- Se corrige el patrón regex y se agrega `imageCaptionContrastChecks` al reporte. El conteo M12 ya fue separado de los conteos fijos M8/M10 en el commit `0aef35b`.
- Los diagnósticos del run 177 no se consideran defectos de contraste de producción. Nueva ejecución CI requerida.
