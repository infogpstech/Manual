### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.
### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.


### MAN-CP-UX-AUD-133 — alt del diagrama de habitáculo y auditoría visual
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3da6d7bec2446cb6b2f13da88119062c5fc9b33c.
- Run 46726135924 success; artifact 15528437913; 84 PNG, TSV válido 84 filas, tamaños/SHA-256 84/84.
- Pages build/deploy run 46726134231: success.
- Se inspeccionaron hojas de contacto de 84 PNG y ampliaron diagramas de pinout, cableado, relé, llave, testigos, habitáculo, formularios y empalmes.
- Hallazgo P0 GV58LAU: tabla incrustada y lista HTML contigua discrepan en señales/funciones; no modificar sin OEM/técnico. GV75W y GV310LAU requieren verificar cobertura textual.
- Diagramas de relé/L200 siguen bloqueados por MAN-SRC-007.
- Se amplió únicamente el alt de m1_inspeccion_de_vehiculo_12.png para incluir rótulos visibles. Imagen, texto técnico, src e IDs no cambian.
- Pendiente: Code Review y Pages build de MAN-133; revisión de formularios/diagramas y browser/lector siguen abiertas.
### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.
### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.


### MAN-CP-UX-AUD-133 — alt del diagrama de habitáculo y auditoría visual
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3da6d7bec2446cb6b2f13da88119062c5fc9b33c.
- Run 46726135924 success; artifact 15528437913; 84 PNG, TSV válido 84 filas, tamaños/SHA-256 84/84.
- Pages build/deploy run 46726134231: success.
- Se inspeccionaron hojas de contacto de 84 PNG y ampliaron diagramas de pinout, cableado, relé, llave, testigos, habitáculo, formularios y empalmes.
- Hallazgo P0 GV58LAU: tabla incrustada y lista HTML contigua discrepan en señales/funciones; no modificar sin OEM/técnico. GV75W y GV310LAU requieren verificar cobertura textual.
- Diagramas de relé/L200 siguen bloqueados por MAN-SRC-007.
- Se amplió únicamente el alt de m1_inspeccion_de_vehiculo_12.png para incluir rótulos visibles. Imagen, texto técnico, src e IDs no cambian.
- Pendiente: Code Review y Pages build de MAN-133; revisión de formularios/diagramas y browser/lector siguen abiertas.


### MAN-CP-UX-AUD-134 — Code Review del alt M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit revisado: 4d5fc5e528ebfe093889fffa391d9b093a8327cf.
- Code Review favorable: cero blocking issues, cero non-blocking de código, cero nitpicks.
- Solo cambia el alt de m1_inspeccion_de_vehiculo_12.png; texto visible, src, IDs, hrefs y orden de imágenes preservados.
- Atributo nuevo 1/1; anterior 0; comparación inversa del archivo coincide exactamente con el respaldo.
- GitHub Pages run 46728047756: build/deploy success.
- MAN-UX-A11Y-133 completada en código y revisión; lector de pantalla/browser y legibilidad móvil pendientes.
- Siguiente: corregir rutas rotas de imágenes en las dos presentaciones (MAN-UX-AUD-039), con respaldo y prueba de existencia de los 13 destinos.
### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.
### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.


### MAN-CP-UX-AUD-133 — alt del diagrama de habitáculo y auditoría visual
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3da6d7bec2446cb6b2f13da88119062c5fc9b33c.
- Run 46726135924 success; artifact 15528437913; 84 PNG, TSV válido 84 filas, tamaños/SHA-256 84/84.
- Pages build/deploy run 46726134231: success.
- Se inspeccionaron hojas de contacto de 84 PNG y ampliaron diagramas de pinout, cableado, relé, llave, testigos, habitáculo, formularios y empalmes.
- Hallazgo P0 GV58LAU: tabla incrustada y lista HTML contigua discrepan en señales/funciones; no modificar sin OEM/técnico. GV75W y GV310LAU requieren verificar cobertura textual.
- Diagramas de relé/L200 siguen bloqueados por MAN-SRC-007.
- Se amplió únicamente el alt de m1_inspeccion_de_vehiculo_12.png para incluir rótulos visibles. Imagen, texto técnico, src e IDs no cambian.
- Pendiente: Code Review y Pages build de MAN-133; revisión de formularios/diagramas y browser/lector siguen abiertas.
### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.
### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.


### MAN-CP-UX-AUD-133 — alt del diagrama de habitáculo y auditoría visual
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3da6d7bec2446cb6b2f13da88119062c5fc9b33c.
- Run 46726135924 success; artifact 15528437913; 84 PNG, TSV válido 84 filas, tamaños/SHA-256 84/84.
- Pages build/deploy run 46726134231: success.
- Se inspeccionaron hojas de contacto de 84 PNG y ampliaron diagramas de pinout, cableado, relé, llave, testigos, habitáculo, formularios y empalmes.
- Hallazgo P0 GV58LAU: tabla incrustada y lista HTML contigua discrepan en señales/funciones; no modificar sin OEM/técnico. GV75W y GV310LAU requieren verificar cobertura textual.
- Diagramas de relé/L200 siguen bloqueados por MAN-SRC-007.
- Se amplió únicamente el alt de m1_inspeccion_de_vehiculo_12.png para incluir rótulos visibles. Imagen, texto técnico, src e IDs no cambian.
- Pendiente: Code Review y Pages build de MAN-133; revisión de formularios/diagramas y browser/lector siguen abiertas.


### MAN-CP-UX-AUD-134 — Code Review del alt M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit revisado: 4d5fc5e528ebfe093889fffa391d9b093a8327cf.
- Code Review favorable: cero blocking issues, cero non-blocking de código, cero nitpicks.
- Solo cambia el alt de m1_inspeccion_de_vehiculo_12.png; texto visible, src, IDs, hrefs y orden de imágenes preservados.
- Atributo nuevo 1/1; anterior 0; comparación inversa del archivo coincide exactamente con el respaldo.
- GitHub Pages run 46728047756: build/deploy success.
- MAN-UX-A11Y-133 completada en código y revisión; lector de pantalla/browser y legibilidad móvil pendientes.
- Siguiente: corregir rutas rotas de imágenes en las dos presentaciones (MAN-UX-AUD-039), con respaldo y prueba de existencia de los 13 destinos.


### MAN-CP-UX-AUD-135 — corrección de rutas de presentaciones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 6e06231ef4ca761627a0c8cccc3e8c6627f4ed27.
- Respaldos: Capacitacion_Tecnica_GPS.html `1554c1a404ed27b1e8b994b6a2972ac40089a8ba`; Plantilla.html `020d97192811589dadfd2f861b31c187e7edad8c`.
- Se reemplazan 11 prefijos en Capacitacion y 2 en Plantilla: `../images/` → `../assets/images/`.
- 13/13 destinos comprobados en árbol Git; cero rutas antiguas; al revertir prefijo ambos HTML coinciden con respaldo.
- Texto visible, alt, IDs, hrefs y orden de imágenes preservados.
- Siguiente: Code Review y Pages build/deploy; navegador real sigue pendiente.
### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.
### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.


### MAN-CP-UX-AUD-133 — alt del diagrama de habitáculo y auditoría visual
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3da6d7bec2446cb6b2f13da88119062c5fc9b33c.
- Run 46726135924 success; artifact 15528437913; 84 PNG, TSV válido 84 filas, tamaños/SHA-256 84/84.
- Pages build/deploy run 46726134231: success.
- Se inspeccionaron hojas de contacto de 84 PNG y ampliaron diagramas de pinout, cableado, relé, llave, testigos, habitáculo, formularios y empalmes.
- Hallazgo P0 GV58LAU: tabla incrustada y lista HTML contigua discrepan en señales/funciones; no modificar sin OEM/técnico. GV75W y GV310LAU requieren verificar cobertura textual.
- Diagramas de relé/L200 siguen bloqueados por MAN-SRC-007.
- Se amplió únicamente el alt de m1_inspeccion_de_vehiculo_12.png para incluir rótulos visibles. Imagen, texto técnico, src e IDs no cambian.
- Pendiente: Code Review y Pages build de MAN-133; revisión de formularios/diagramas y browser/lector siguen abiertas.
### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.
### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.


### MAN-CP-UX-AUD-133 — alt del diagrama de habitáculo y auditoría visual
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3da6d7bec2446cb6b2f13da88119062c5fc9b33c.
- Run 46726135924 success; artifact 15528437913; 84 PNG, TSV válido 84 filas, tamaños/SHA-256 84/84.
- Pages build/deploy run 46726134231: success.
- Se inspeccionaron hojas de contacto de 84 PNG y ampliaron diagramas de pinout, cableado, relé, llave, testigos, habitáculo, formularios y empalmes.
- Hallazgo P0 GV58LAU: tabla incrustada y lista HTML contigua discrepan en señales/funciones; no modificar sin OEM/técnico. GV75W y GV310LAU requieren verificar cobertura textual.
- Diagramas de relé/L200 siguen bloqueados por MAN-SRC-007.
- Se amplió únicamente el alt de m1_inspeccion_de_vehiculo_12.png para incluir rótulos visibles. Imagen, texto técnico, src e IDs no cambian.
- Pendiente: Code Review y Pages build de MAN-133; revisión de formularios/diagramas y browser/lector siguen abiertas.


### MAN-CP-UX-AUD-134 — Code Review del alt M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit revisado: 4d5fc5e528ebfe093889fffa391d9b093a8327cf.
- Code Review favorable: cero blocking issues, cero non-blocking de código, cero nitpicks.
- Solo cambia el alt de m1_inspeccion_de_vehiculo_12.png; texto visible, src, IDs, hrefs y orden de imágenes preservados.
- Atributo nuevo 1/1; anterior 0; comparación inversa del archivo coincide exactamente con el respaldo.
- GitHub Pages run 46728047756: build/deploy success.
- MAN-UX-A11Y-133 completada en código y revisión; lector de pantalla/browser y legibilidad móvil pendientes.
- Siguiente: corregir rutas rotas de imágenes en las dos presentaciones (MAN-UX-AUD-039), con respaldo y prueba de existencia de los 13 destinos.
### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.
### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.


### MAN-CP-UX-AUD-133 — alt del diagrama de habitáculo y auditoría visual
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3da6d7bec2446cb6b2f13da88119062c5fc9b33c.
- Run 46726135924 success; artifact 15528437913; 84 PNG, TSV válido 84 filas, tamaños/SHA-256 84/84.
- Pages build/deploy run 46726134231: success.
- Se inspeccionaron hojas de contacto de 84 PNG y ampliaron diagramas de pinout, cableado, relé, llave, testigos, habitáculo, formularios y empalmes.
- Hallazgo P0 GV58LAU: tabla incrustada y lista HTML contigua discrepan en señales/funciones; no modificar sin OEM/técnico. GV75W y GV310LAU requieren verificar cobertura textual.
- Diagramas de relé/L200 siguen bloqueados por MAN-SRC-007.
- Se amplió únicamente el alt de m1_inspeccion_de_vehiculo_12.png para incluir rótulos visibles. Imagen, texto técnico, src e IDs no cambian.
- Pendiente: Code Review y Pages build de MAN-133; revisión de formularios/diagramas y browser/lector siguen abiertas.
### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.
### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.
### MAN-CP-UX-AUD-101 — inicio de asignación de IDs ARIA
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 47afa429646082482247189f94dee19226ee89f5.
- Auditoría: M6 tiene 3/3 paneles sin ID; M7 tiene 3/5 sin ID y dos existentes; M10 tiene 3/3 sin ID. Total nueve faltantes.
- Los 11 botones y paneles son adyacentes. main.js ya asigna aria-controls si el panel inmediato tiene ID.
- Respaldos: M6 fd573142970e658f2b63de68368555154542631e; M7 6d82343050dbb4e1a5a6bff4b4219b69caa16031; M10 6293953f54195640450043910563b38fb8473434.
- Plan: Plan_implementacion_UX016.md.
- Estado: checkpoint de inicio; sin cambios HTML en este commit.
- Siguiente: añadir IDs a los nueve paneles, preservar los dos IDs existentes de M7 y verificar asociaciones.


### MAN-CP-UX-AUD-102 — implementación de IDs ARIA
- Fecha: 2026-12-01. Commit de inicio: f7a2f4b8c8086f486b42e2893eb8080f5d8618d0. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron nueve IDs estables a paneles M6 (3), M7 (3 faltantes) y M10 (3).
- Se conservaron los dos IDs existentes de M7.
- Los 11 botones y paneles mantienen adyacencia; 11/11 paneles tienen ID único.
- main.js asigna aria-controls cuando panel.id existe; no se modificó JS.
- Pruebas estáticas: cero IDs duplicados en los tres documentos; conteos M6 3/3, M7 5/5, M10 3/3.
- Browser/lector de pantalla pendiente.
- Siguiente: continuar con el siguiente hallazgo UX priorizado; no cerrar accesibilidad hasta pruebas runtime.


### MAN-CP-UX-AUD-103 — inicio de corrección de enlaces de retorno
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 0907d7a1f8f3cb29350d612db7c8d17735e6cbf2.
- Auditoría M1–M10: 19 enlaces back-to-top; 16 fragmentos rotos en M2/M3/M4/M5/M7/M8/M9 y 3 válidos en M1.
- Decisión: el enlace inferior vuelve al inicio del módulo, no al portal. Se añadirá #inicio-modulo al header de cada módulo y se estandarizará la etiqueta "↑ Volver al inicio del módulo".
- El enlace superior "Volver al Índice Principal" mantiene ../index.html.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX017.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar los diez IDs de header y corregir los 19 enlaces, validar destinos y preservar los links al portal.


### MAN-CP-UX-AUD-104 — enlaces de retorno corregidos
- Fecha: 2026-12-01. Commit de inicio: d4063f6b620e7174cb03bd25de5ffaf58d4690d1. Rama: redesign/manual-ux-2026-11-30.
- Se añadió id="inicio-modulo" a los diez headers.
- Se corrigieron y estandarizaron 19 enlaces inferiores (16 rotos y 3 válidos de M1) a #inicio-modulo con etiqueta "Volver al inicio del módulo".
- Los diez enlaces superiores al portal ../index.html se conservaron.
- Pruebas estáticas: 10/10 headers, 19/19 enlaces inferiores, 10/10 enlaces al portal; cero referencias href al fragmento antiguo.
- Sin cambios al contenido técnico.
- Browser test real pendiente.
- Siguiente: Code Review y continuar con la siguiente tarea P1 de UX/semántica.


### MAN-CP-UX-AUD-105 — Code Review de enlaces de retorno
- Fecha: 2026-12-01. Commit revisado: 7e7f770396c306d98b1cd5757e485b9c2da89196.
- Code Review favorable: diez headers con id="inicio-modulo", 19 enlaces inferiores al destino y diez enlaces superiores al portal preservados.
- M1 se estandarizó junto con M2/M3/M4/M5/M7/M8/M9; M6/M10 reciben el ancla para uniformidad.
- Sin cambios de contenido técnico ni de navegación lateral.
- Browser test real pendiente para scroll y restauración de posición.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog UX.


### MAN-CP-UX-AUD-106 — inicio de corrección de foco TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: cd04ce15d613689ec6751b1ace638526cdd39e67.
- Auditoría navigation.js: abrir menú enfoca primer enlace; Escape/toggle restaura foco al toggle; clic exterior no restaura; navegación TOC cierra sidebar pero deja foco en enlace oculto; hash inicial/popstate tampoco enfocan destino.
- Decisión: enfocar botón accordion cuando el hash apunta al panel; enfocar heading/destino en otros casos, añadiendo tabindex=-1 solo si hace falta.
- Mantener clic exterior sin restauración, Escape/toggle con restauración y aviso role=status.
- Respaldo: navigation.js c4c2c163b1f7ee7c815a0ca1c50a5dff0385e79f.
- Plan: Plan_implementacion_UX018.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: implementar el foco tras cierre del sidebar y verificar rutas de hash, recarga, historial y error de fetch mediante pruebas estáticas/simuladas.


### MAN-CP-UX-AUD-107 — implementación de foco TOC
- Fecha: 2026-12-01. Commit de inicio: 99ef5126ed37e29e27755fa7527e21440123fcee. Rama: redesign/manual-ux-2026-11-30.
- navigateToHash admite moveFocus y enfoca botón accordion para paneles o destino para headings/otros elementos; añade tabindex=-1 solo cuando hace falta.
- TOC mismo módulo, hash inicial, hashchange y popstate mueven foco después del cierre/scroll.
- Hash inexistente usa toggle como fallback.
- Clic exterior enfoca control pulsado; si el foco estaba en sidebar y el clic no es enfocable, vuelve al toggle. Resize a móvil con foco dentro del sidebar también usa toggle.
- Escape/toggle conservan restauración; aviso role=status y reduced-motion preservados.
- Pruebas: V8 syntax PASS; comprobaciones estáticas PASS. Browser/teclado real pendiente.
- Siguiente: Code Review y continuar con tareas P1 restantes.


### MAN-CP-UX-AUD-108 — Code Review foco TOC
- Fecha: 2026-12-01. Commit revisado: 41a3c711a166d9f507ce3ad333c09a3b5a688dea.
- Code Review favorable; focusElement se probó con elementos simulados: agrega tabindex=-1 solo a destino no naturalmente enfocable y aplica preventScroll.
- TOC mismo módulo, hash inicial, hashchange y popstate llaman navigateToHash(true).
- reduced-motion, role=status, Escape/toggle, clic exterior y resize preservados.
- Sintaxis V8 PASS. Browser/teclado/lector de pantalla real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 de rendimiento/UX: desacoplar controles del TOC de la carga fetch de módulos.


### MAN-CP-UX-AUD-109 — inicio de desacoplamiento del TOC
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3271616988eb9407391c4f7656f50a0473c6bc04.
- Auditoría: DOMContentLoaded espera Promise.all de diez módulos antes de registrar controles/listeners. Fetch lento bloquea toggle, Escape, cierre exterior y hash.
- Diseño: callback DOMContentLoaded síncrono; listeners primero; carga progresiva por módulo con grupos placeholder; timeout individual 10 s mediante AbortController; avisos role=status.
- Hash/foco del módulo actual se resolverá al completar su grupo, sin esperar a los demás.
- Preservar foco, reduced-motion, sub-TOC M3, apertura de paneles y navegación.
- Respaldo: navigation.js cb77a0e197792c854ebfb2bb5fb22ca4f3afa81f.
- Plan: Plan_implementacion_UX019.md.
- Estado: checkpoint de inicio; sin cambios JS.
- Siguiente: refactorizar inicialización, ejecutar harness de fetch pendiente/lento/fallido y revisar diff.


### MAN-CP-UX-AUD-110 — TOC no bloqueante implementado
- Fecha: 2026-12-01. Commit de inicio: 42b948dea24963a189954acf14d01ef1cf10ce6e. Rama: redesign/manual-ux-2026-11-30.
- DOMContentLoaded ahora es síncrono; listeners de toggle, TOC, Escape, clic exterior, resize, hashchange y popstate se registran antes de fetch.
- loadTOC inicia después; diez grupos placeholder mantienen orden 1–10 y se rellenan progresivamente.
- Timeout individual 10 s con AbortController/Promise.race; cada fallo conserva enlace directo y aviso local; resumen role=status y aria-busy.
- Hash/foco del módulo actual se resuelve al completar su grupo; sub-TOC M3, reduced-motion y foco accesible preservados.
- Harness: diez fetch pendientes, controles activos y menú abierto; un timeout, un error de red y ocho respuestas exitosas; ocho grupos cargados, dos avisos, resumen role=status, aria-busy false.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: Code Review del refactor y continuar con backlog UX.


### MAN-CP-UX-AUD-111 — Code Review TOC no bloqueante
- Fecha: 2026-12-01. Commit revisado: 3237bfea58f8c686824c38fd6ec95dca87237f37.
- Code Review favorable; listeners registrados antes del fetch, grupos placeholder progresivos y timeout individual de 10 s revisados.
- Harness: controles operativos con fetch pendiente; timeout/error aislados; ocho módulos cargados; avisos role=status y aria-busy validados.
- foco, reduced-motion y sub-TOC M3 preservados.
- Sintaxis V8 PASS. Browser/red lenta real pendiente.
- Siguiente: continuar con el siguiente hallazgo P1 semántico; type=button en 30 acordeones y 10 toggles.


### MAN-CP-UX-AUD-112 — inicio de type explícito en acordeones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 071e573be720173847cbee8c7f0f4756b1d3c452.
- Auditoría M1–M10: 30 botones accordion sin type; diez botones manual-nav-toggle ya declaran type="button".
- Decisión: añadir type="button" únicamente a los 30 acordeones; conservar los diez toggles.
- Respaldos M1–M10 registrados en Auditoría.md y Plan_implementacion_UX020.md.
- Estado: checkpoint de inicio; sin cambios HTML.
- Siguiente: aplicar type=button a los 30 acordeones y verificar los 40 controles objetivo.


### MAN-CP-UX-AUD-113 — type=button implementado
- Fecha: 2026-12-01. Commit de inicio: ff5afd79b19c7aa0e6bc655067c91a315b4343ba. Rama: redesign/manual-ux-2026-11-30.
- Se añadió type="button" a 30 acordeones de M1–M10.
- Los diez botones manual-nav-toggle ya tenían type="button" y no se modificaron.
- Conteos por módulo: M1 3, M2 4, M3 1, M4 4, M5 4, M6 3, M7 5, M8 1, M9 2, M10 3.
- Pruebas estáticas: 30/30 acordeones y 10/10 toggles con type=button.
- Sin cambios de JS, ARIA, clases o contenido.
- Siguiente: Code Review y continuar con la siguiente prioridad UX.


### MAN-CP-UX-AUD-114 — Code Review type=button
- Fecha: 2026-12-01. Commit revisado: 20681a1b389238317a07213708a39e8ea382190f.
- Code Review favorable: 30 acordeones reciben type="button"; diez toggles ya tipados permanecen intactos.
- Diff sin cambios de ARIA, clases, textos, IDs, estructura ni JS.
- Siguiente: continuar con el siguiente hallazgo P1 del backlog, inspección visual de imágenes informativas sin alt.


### MAN-CP-UX-AUD-115 — inicio de extracción de PNG para inspección
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 65364d21ebdd4ffc6642e43df0a5fc615e595b02.
- Se actualizan estados de tareas ya implementadas: reduced-motion/foco, enlaces de retorno, IDs/type de acordeones y TOC no bloqueante quedan como implementación estática/harness completada; navegador real sigue pendiente.
- MAN-UX-IMG-073 permanece pendiente porque el canal GitHub no entrega bytes PNG inspeccionables. Se inventariaron 84 assets (34,768,748 bytes); se seleccionaron ocho PNG sin alt.
- Se revisó workflow extraccion-fuentes.yml: publica artifact temporal, tiene workflow_dispatch y trigger push sobre el propio archivo; no hay acción connector de dispatch.
- Se define copiar solo los ocho PNG al artifact, crear manifiesto SHA-256, añadir contents:read y timeout de 30 minutos. El commit disparará el workflow por su trigger push.
- Plan: Plan_implementacion_UX021.md.
- Estado: checkpoint de inicio; sin cambios de código/workflow en este commit.
- Siguiente: actualizar workflow, ejecutar extracción, descargar artifact e inspeccionar visualmente los ocho PNG antes de redactar alt.


### MAN-CP-UX-AUD-116 — inspección visual de imágenes sin alt
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 78da443f32c95a52ef95002c202da40ff3630279.
- Workflow run 46716821513 terminó correctamente; artifact fuentes-extraidas descargado y ocho PNG extraídos con manifiesto SHA-256.
- Inspección visual de las ocho imágenes completada. Descripciones propuestas en Plan_implementacion_UX022.md y Auditoría.md.
- M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png son byte-idénticos; mismo alt propuesto.
- No se modificó ningún HTML ni imagen en este commit.
- Siguiente: añadir los ocho atributos alt y verificar que sean precisos y no cambien otros atributos.


### MAN-CP-UX-AUD-117 — alt de ocho imágenes implementados
- Fecha: 2026-12-01. Commit de inicio: 58673f2ad6e31e3c7665b2672ed59477a636d2e2. Rama: redesign/manual-ux-2026-11-30.
- Se añadieron ocho atributos alt basados en inspección visual.
- M3: 2/2; M4: 5/5; M7: 1/1. Total 8/8.
- src y demás atributos sin cambios; duplicado M4/M7 tiene alt idéntico.
- Pruebas estáticas PASS: 8/8 alt no vacíos, cero imágenes objetivo sin alt.
- Lector de pantalla/browser real pendiente.
- Siguiente: Code Review y continuar con el siguiente hallazgo del backlog.


### MAN-CP-UX-AUD-118 — Code Review de alt
- Fecha: 2026-12-01. Commit revisado: 4bd0bddb2d19fcc69cbf2c2bde41e8a196c73eca.
- Code Review favorable: ocho alt describen el contenido visual; 8/8 src y demás atributos preservados.
- Duplicado M4/M7 mantiene alt idéntico.
- Estado original de MAN-UX-IMG-073 actualizado: implementación estática completa; lector de pantalla pendiente.
- Siguiente: continuar con la normalización semántica de headings M2/M3/M4/M5/M7/M8.


### MAN-CP-UX-AUD-119 — inicio de normalización semántica de encabezados
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e77d093d6bdfccda0f68a9d9a7120b24244418f9.
- Se auditó M2/M3/M4/M5/M7/M8 y navigation.js; los SHA de respaldo están en Auditoría.md y Plan_implementacion_UX023.md.
- Hallazgos: M2 siete h3 principales; M3 dos h3 y siete h4 principales más subsección; M4 tres h3; M5 siete h4; M7 jerarquía h3/h4/h5; M8 un h4.
- En M3 se separarán descripciones y subtítulos incrustados en siete headings; los textos permanecen literalmente iguales. «Formulario de Tracklink» queda h3 subordinado.
- navigation.js debe incluir h2 en el selector de sub-TOC M3 para conservar los diez enlaces. CSS no requiere cambios.
- Estado: auditoría y plan completados; no se modificó código.
- Siguiente: implementar los cambios semánticos delimitados y ejecutar pruebas estáticas/diff.


### MAN-CP-UX-AUD-120 — implementación semántica de headings
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 045f454baeff707203540cc24d054bc5fce4a0b8.
- Se normalizaron encabezados en M2/M3/M4/M5/M7/M8 conforme al plan UX023.
- M3: siete headings de sección promovidos a h2; siete subtítulos separados a h3; «Formulario de Tracklink» queda h3. Las dos descripciones largas se separaron en párrafos.
- M2: 7 h3→h2. M4: 3 h3→h2. M5: 7 h4→h2. M7: 4 h3→h2, 3 h4→h3, 3 h5→h4. M8: 1 h4→h2.
- navigation.js incluye h2 en el selector del sub-TOC M3.
- Pruebas PASS: texto visible normalizado idéntico en los seis HTML; IDs/data-toc-label preservados; tags heading balanceados; 10/10 headings M3 siguen detectables; CSS sin cambios.
- Code Review y prueba runtime de navegador/lector de pantalla pendientes.
- Siguiente: Code Review del diff y ejecutar validaciones automáticas disponibles.


### MAN-CP-UX-AUD-121 — Code Review de headings
- Fecha: 2026-12-01. Commit revisado: 7103856e7747aa32ab7a9daf241ef865aab0ae2c. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero nitpicks que requieran cambios.
- M2/M3/M4/M5/M7/M8 con jerarquía normalizada; texto visible, IDs y data-toc-label preservados.
- Cero saltos de nivel en secuencia de headings de main; cero IDs duplicados; 10/10 headings de M3 siguen en sub-TOC.
- GitHub Pages build/deploy run 46722001446 terminó success.
- Navegador real y lector de pantalla pendientes como validación transversal UX013; no se declara prueba runtime.
- MAN-UX-SEM-077 queda completada en implementación y Code Review; queda la validación transversal pendiente.
- Siguiente: continuar con siguiente tarea P2 verificable, MAN-UX-SEM-080 (bloques vacíos) y activos sin referencia.


### MAN-CP-UX-AUD-122 — inicio de limpieza de contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: e0356c7322283d5c29a6caa4dc1a62329148a8b4.
- Auditoría MAN-UX-SEM-080 completada: tres bloques `.text-block` vacíos, M2 línea 300 y M5 líneas 166/289.
- CSS existente confirma margen 12px y clearfix; bloques no contienen contenido ni aportan función. Los márgenes de imagen y back-to-top mantienen separación tras retirarlos.
- Respaldos M2/M5 y hashes de activos registrados en Auditoría.md y Plan_implementacion_UX024.md.
- tracklink_logo.png tiene cuatro usos en dos presentaciones, pero ruta rota; no es huérfano y queda en MAN-UX-AUD-039. intro_manual_borrador_i_1.png no tiene referencias activas; se conserva.
- Estado: auditoría/plan completados; sin cambios HTML en este commit.
- Siguiente: eliminar solo los tres contenedores y ejecutar comparación estática.


### MAN-CP-UX-AUD-123 — eliminación de tres contenedores vacíos
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 38fac818d3642da4e67554f497ac29151fd5b028.
- M2: 1 contenedor vacío eliminado. M5: 2 contenedores vacíos eliminados.
- Pruebas PASS: cero bloques objetivo restantes; texto visible normalizado idéntico; src de imágenes, href de enlaces e IDs idénticos en orden.
- CSS, activos y demás contenedores sin cambios.
- Code Review y Pages build pendientes.
- Siguiente: revisar diff, completar Code Review y comprobar GitHub Pages build/deploy.


### MAN-CP-UX-AUD-124 — Code Review de contenedores vacíos
- Fecha: 2026-12-01. Commit revisado: 208d6061d17c682a71985a184b8815fb8e508807. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues y cero non-blocking funcionales.
- Único nitpick: líneas en blanco con espacios residuales; sin efecto DOM/visual.
- Texto visible, src, href e IDs preservados; CSS y activos sin cambios.
- GitHub Pages build/deploy run 46723172392: success.
- MAN-UX-SEM-080 queda completada (implementación, pruebas estáticas y revisión).
- Siguiente: continuar con auditoría P2 de tablas responsive/contraste de estados secundarios; prueba visual real permanece condicionada a navegador autorizado.


### MAN-CP-UX-AUD-125 — inicio de responsive de tablas y contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b163f84aa1194b0abfa92d857d816948ae5c05db.
- Se encontraron dos tablas en M1–M10: M1 cuatro columnas y M8 dos columnas.
- M1 no tiene wrapper; planifica scroll horizontal accesible con min-width 520px. M8 conserva tabla fluida sin scroll forzado.
- Cálculo de contraste: texto, links, acordeones, foco, encabezado de tabla, avisos y botones pasan AA; borde hover de tarjeta 2.72:1, se elevará a #7d8389 (3.57:1).
- No hay disabled/aria-disabled en index/M1–M10 ni estilos :disabled personalizados.
- Browser/lector de pantalla no disponible; se mantiene como pendiente transversal.
- Estado: auditoría y plan completados; sin cambios CSS/HTML en este commit.
- Siguiente: implementar wrapper M1 y ajuste de hover; probar estructura y ratios estáticos.


### MAN-CP-UX-AUD-126 — implementación responsive/contraste
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: 6154c7254a4050087acc886fafcc30b2abee7b1d.
- M1: tabla 4 columnas envuelta en región accesible `.table-scroll`, tabindex=0, aria-label y ancho mínimo 520px; overflow horizontal solo cuando se necesita.
- M8: tabla 2 columnas sin wrapper ni cambios.
- Hover de tarjeta: border-color #7d8389; ratio 3.57:1 frente a #f6f7f7 (antes 2.72:1).
- Pruebas estáticas PASS: texto visible, IDs, hrefs y src M1 preservados; una tabla dentro de wrapper; M8 intacta; CSS braces balanceados.
- Pages build/deploy y Code Review pendientes; browser/lector de pantalla real pendiente.
- Siguiente: Code Review, build/deploy y continuar con el siguiente hallazgo verificable.


### MAN-CP-UX-AUD-127 — Code Review de tablas y contraste
- Fecha: 2026-12-01. Commit revisado: 1d5d12922c32cb0fbef874677cd04c5076dc3707. Rama: redesign/manual-ux-2026-11-30.
- Code Review favorable: cero blocking issues, cero non-blocking de código y cero nitpicks que requieran corrección.
- M1: wrapper accesible, scroll horizontal y min-width 520px; M8 sin wrapper.
- Hover de tarjeta: contraste 3.57:1; foco del wrapper visible.
- Texto, imágenes, enlaces e IDs preservados; CSS balanceado.
- GitHub Pages build/deploy run 46724558028: success.
- Validación real de viewports y lector de pantalla pendiente; no se declara aceptación runtime.
- Siguiente: continuar con revisión de accesibilidad visual de gráficos/texto incrustado y cerrar pendientes transversales solo con entorno autorizado.


### MAN-CP-UX-AUD-128 — inicio de inspección visual de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: ea83d0034c22a56c4123233d33457969f212704d.
- Inventario: 84 PNG, 34,768,748 bytes.
- Contraste CSS de interfaz revisado; falta inspección de textos y etiquetas incrustadas en recursos gráficos.
- Workflow actual copia ocho PNG; plan UX026 lo ampliará temporalmente a 84 con manifiesto SHA-256 y retención de cinco días.
- No se modificarán ni eliminarán originales; el artifact servirá solo para inspección.
- Browser/lector de pantalla real sigue pendiente.
- Estado: auditoría y plan completados; sin cambios en workflow en este commit.
- Siguiente: ampliar extracción y ejecutar workflow en la rama de trabajo.


### MAN-CP-UX-AUD-129 — exportación dinámica de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 2309e9b7625785ae19b25309bea299741a09e9df.
- Se modificó `.github/workflows/extraccion-fuentes.yml` para copiar todos los PNG de `assets/images/` al artifact, en lugar de ocho archivos fijos.
- Manifiesto TSV incluye nombre, tamaño, SHA-256 y estado. Copia sin transformación; retención cinco días.
- No se modificaron imágenes originales ni HTML.
- Push del workflow activará la extracción; run/artifact pendientes.
- Siguiente: verificar ejecución, recuperar artifact y revisar los 84 PNG por grupos.


### MAN-CP-UX-AUD-130 — corrección de manifiesto de imágenes
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 85760d8da9cb837cbe4e1f310d7fee86aa6ddff6.
- Run 46725421732 exportó 84 PNG y finalizó success; tamaño total 34,768,748 bytes.
- Hallazgo: los separadores del manifiesto eran secuencias `\\t`/`\\n` literales, no delimitadores TSV. Los hashes eran recuperables, pero el formato no era estándar.
- Se corrige el workflow usando chr(9)/chr(10). No se alteran imágenes ni HTML.
- Siguiente: regenerar artifact y validar 84 filas TSV y SHA-256 antes de inspección.


### MAN-CP-UX-AUD-131 — inicio de incidencia de navegación de portada
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 1ac7aa8e94079b4181aefbc7b755464722f55bd0.
- Se registra MAN-UX-NAV-131: el botón «Contenido» de index.html no despliega la barra lateral.
- Auditoría estática inicial: HTML contiene botón, panel y contenedor; navigation.js registra listeners de toggle/layout y controla clases/ARIA; CSS contiene reglas de visibilidad/posición del panel.
- No se confirma todavía la causa. Propagación del click, cascada CSS, inicialización y z-index quedan como hipótesis por reproducir.
- No se modificó código. Normas del proyecto y rama protegida main permanecen intactas.
- Siguiente: completar auditoría línea por línea, probar el flujo con harness, respaldar los archivos candidatos y registrar checkpoint de implementación antes de corregir.


### MAN-CP-UX-AUD-132 — auditoría del botón Contenido
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: b40ac07f07bef7222476f9374080b0edccba246e.
- index.html contiene una vez los cuatro nodos/IDs requeridos; script navigation.js diferido.
- Selectores JS coinciden con HTML; listener del layout excluye clicks en botón y descendientes.
- CSS .portal-sidebar.is-open prevalece sobre display:none; z-index panel 60, overlay 55, botón 65.
- Harness determinista PASS: abrir, click en SVG descendiente, cerrar, click exterior, ARIA y foco.
- No se encontró causa estática; no se aplicó parche especulativo.
- Siguiente: navegador autorizado para reproducir; si no se dispone, continuar tareas estáticas independientes y conservar el bloqueo runtime.


### MAN-CP-UX-AUD-133 — alt del diagrama de habitáculo y auditoría visual
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 3da6d7bec2446cb6b2f13da88119062c5fc9b33c.
- Run 46726135924 success; artifact 15528437913; 84 PNG, TSV válido 84 filas, tamaños/SHA-256 84/84.
- Pages build/deploy run 46726134231: success.
- Se inspeccionaron hojas de contacto de 84 PNG y ampliaron diagramas de pinout, cableado, relé, llave, testigos, habitáculo, formularios y empalmes.
- Hallazgo P0 GV58LAU: tabla incrustada y lista HTML contigua discrepan en señales/funciones; no modificar sin OEM/técnico. GV75W y GV310LAU requieren verificar cobertura textual.
- Diagramas de relé/L200 siguen bloqueados por MAN-SRC-007.
- Se amplió únicamente el alt de m1_inspeccion_de_vehiculo_12.png para incluir rótulos visibles. Imagen, texto técnico, src e IDs no cambian.
- Pendiente: Code Review y Pages build de MAN-133; revisión de formularios/diagramas y browser/lector siguen abiertas.


### MAN-CP-UX-AUD-134 — Code Review del alt M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit revisado: 4d5fc5e528ebfe093889fffa391d9b093a8327cf.
- Code Review favorable: cero blocking issues, cero non-blocking de código, cero nitpicks.
- Solo cambia el alt de m1_inspeccion_de_vehiculo_12.png; texto visible, src, IDs, hrefs y orden de imágenes preservados.
- Atributo nuevo 1/1; anterior 0; comparación inversa del archivo coincide exactamente con el respaldo.
- GitHub Pages run 46728047756: build/deploy success.
- MAN-UX-A11Y-133 completada en código y revisión; lector de pantalla/browser y legibilidad móvil pendientes.
- Siguiente: corregir rutas rotas de imágenes en las dos presentaciones (MAN-UX-AUD-039), con respaldo y prueba de existencia de los 13 destinos.


### MAN-CP-UX-AUD-135 — corrección de rutas de presentaciones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 6e06231ef4ca761627a0c8cccc3e8c6627f4ed27.
- Respaldos: Capacitacion_Tecnica_GPS.html `1554c1a404ed27b1e8b994b6a2972ac40089a8ba`; Plantilla.html `020d97192811589dadfd2f861b31c187e7edad8c`.
- Se reemplazan 11 prefijos en Capacitacion y 2 en Plantilla: `../images/` → `../assets/images/`.
- 13/13 destinos comprobados en árbol Git; cero rutas antiguas; al revertir prefijo ambos HTML coinciden con respaldo.
- Texto visible, alt, IDs, hrefs y orden de imágenes preservados.
- Siguiente: Code Review y Pages build/deploy; navegador real sigue pendiente.


### MAN-CP-UX-AUD-136 — Code Review de rutas de presentaciones
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit revisado: f7f0b096316c7e62ff0cf5dab2be8a41c6513203.
- Code Review favorable: cero blocking, non-blocking funcionales y nitpicks.
- Capacitacion_Tecnica_GPS.html 11/11; Plantilla.html 2/2; 13/13 rutas existen en assets/images.
- Contenido, texto, alt, IDs, hrefs, clases y orden preservados; comparación inversa idéntica a respaldos.
- GitHub Pages run 46728537038: build/deploy success.
- MAN-UX-AUD-039 queda completada en código y revisión; visualización real pendiente.
- Siguiente: continuar con auditoría de contenido/editorial que pueda cotejarse con fuente recuperada; mantener sin cambios los procedimientos eléctricos P0 que requieren validación OEM.
