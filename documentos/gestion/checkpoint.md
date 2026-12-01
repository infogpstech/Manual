### MAN-CP-UX-AUD-087 — parser HTML/CSS y syntax check JS
- Fecha: 2026-12-01. Se procesó el artifact Pages del commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`; compare contra rama actual confirma que solo variaron archivos de gestión, no los archivos del sitio.
- `lxml/libxml2 HTMLParser(recover=False)`: 0 errores de parseo en index.html y M1–M10. Límite: no es parser/validador HTML5 de conformidad.
- `tinycss2`: 0 errores de parseo en `assets/css/style.css`.
- `node --check`: 3 scripts JS pasan sintaxis (`main.js`, `navigation.js`, `image-layout.js`).
- **Estado:** validación estática A/B ampliada; no se ejecutó runtime por bloqueo de Chromium local. Sin cambios funcionales.
- Siguiente: conservar validador HTML5 y pruebas de runtime como pendientes; completar revisión semántica/visual y mantener C–F bloqueadas hasta entorno autorizado.


### MAN-CP-UX-AUD-088 — consolidación de backlog MAN-069–087
- Fecha: 2026-12-01. Se actualizó `Consolidacion_prioridades_UX.md` con el estado de fuentes, validación estática y bloqueo de navegador, y se priorizaron hallazgos recientes.
- Se separaron P0 técnicos/OEM, P1 de cobertura editorial y UX funcional, P2 semántica/recursos y P3 regresión/pulido.
- No se implementaron correcciones funcionales. La fase de auditoría sigue abierta por fuentes II–VII y falta de pruebas de navegador autorizadas.
- Siguiente: continuar la auditoría de módulos/recursos y convertir el backlog P1 en tareas atómicas; no iniciar cambios P0 sin aprobación técnica.


### MAN-CP-UX-AUD-089 — densidad y apoyo visual por módulo
- Fecha: 2026-12-01. Se compararon métricas estructurales de M1–M10 (tamaño HTML, acordeones, paneles, imágenes, bloques de texto, tablas, avisos y listas).
- M6: 3 acordeones, 3 paneles, 0 imágenes, 3.3 KB. M8: 1 acordeón, 1 panel, 0 imágenes, 1 tabla de 2 fallas, 2.1 KB. M9: 2 acordeones, 2 paneles, 1 imagen (icono de advertencia), 2.3 KB. M10: 3 acordeones, 3 paneles, 0 imágenes, 2.4 KB.
- M2–M5 son más extensos y visuales (15–27 imágenes por módulo), M7 contiene 7 imágenes; la diferencia de densidad es marcada.
- **Interpretación:** posible desbalance de cobertura/soporte visual en M6/M8/M9/M10, pero no se clasifica como defecto confirmado sin las fuentes completas II–VII. No añadir imágenes ni texto por inferencia.
- **Estado:** diagnóstico estructural; sin cambios. Siguiente: cotejar esos módulos con fuentes originales cuando se recuperen y determinar si su brevedad es intencional o si falta contenido/figuras.


### MAN-CP-UX-AUD-090 — disponibilidad de extracción de fuentes II–VII
- Fecha: 2026-12-01. Se revisó `.github/workflows/extraccion-fuentes.yml`.
- El workflow extrae DOCX/PDF de `documentos/fuentes/`, texto y medios, y publica artifact `fuentes-extraidas`; está configurado con `workflow_dispatch` y push solo cuando cambia el propio archivo del workflow en la rama de trabajo.
- Las herramientas GitHub disponibles en esta sesión permiten lectura y cambios de repositorio, pero no exponen acción de dispatch de workflow. No se modificó el workflow ni se hizo un commit artificial para dispararlo.
- **Impacto:** no se puede ejecutar la extracción de fuentes II–VII desde esta sesión; continúa la limitación documentada en A.
- **Siguiente:** solicitar/usar un canal autorizado para ejecutar manualmente el workflow y descargar `fuentes-extraidas`; luego cotejar los DOCX/PDF con M2–M10 y medios visuales.


### MAN-CP-UX-AUD-091 — inventario real de fuentes del repositorio
- Fecha: 2026-12-01. Se consultó el árbol Git completo de la rama de trabajo.
- Se confirma que los originales II–VII existen en `documentos/fuentes/`: DOCX II (23,084,740 B), III (19,950,742 B), IV (22,324,821 B), V (23,977,682 B), VI (22,243,863 B), VII (12,177,399 B), además de `Manual Borrador.pdf` (13,957,866 B).
- **Corrección de estado:** las fuentes II–VII no están ausentes; el problema es que el conector no permite extraer/leer estos binarios de forma útil. La vía definida es `extraccion-fuentes.yml`, pero falta ejecutar el dispatch.
- Se añadió el inventario y la aclaración a `Consolidacion_prioridades_UX.md`.
- **Siguiente:** ejecutar workflow de extracción por UI/API autorizada, descargar artifact y comparar texto/medios con M2–M10.


### MAN-CP-UX-AUD-092 — profundidad del índice lateral en M3
- Fecha: 2026-12-01. Se cotejó la lógica de TOC (`navigation.js` consulta solo `.accordion`) con la estructura de M1–M10.
- M3 contiene un único acordeón para todo el bloque «7. Protocolo de Inspección y Recepción del Vehículo», con subsecciones internas, 11 bloques de texto y 22 imágenes. El TOC lateral solo ofrece ese único enlace y no permite saltar a los subtemas internos.
- M8 también tiene un solo acordeón, pero su contenido es breve (una tabla); no se clasifica igual de prioritario.
- **Impacto:** navegación profunda limitada y desplazamiento largo dentro de M3, especialmente en móvil.
- **Estado:** hallazgo UX confirmado por estructura/código; sin cambios. Siguiente: definir si se divide M3 en acordeones por etapas o si el TOC incorpora encabezados internos con IDs estables, cuidando no duplicar contenido ni alterar el orden fuente.


### MAN-CP-UX-AUD-093 — reduced-motion también en openSection
- Fecha: 2026-12-01. Se amplió la revisión de movimiento a `assets/js/main.js`.
- La función global `openSection(id)` también llama `panel.scrollIntoView({behavior:"smooth", block:"start"})` sin consultar `prefers-reduced-motion`. Por tanto, el hallazgo de CP-071 no se limita a `navigation.js`.
- La inicialización de acordeones en `main.js` asigna `aria-expanded` y solo establece `aria-controls` si el panel tiene ID; los nueve paneles sin ID continúan sin relación ARIA.
- **Estado:** revisión estática; sin cambios JS. Siguiente: centralizar desplazamiento accesible para navigation.js y main.js y respetar preferencia del sistema en ambos caminos.


### MAN-CP-UX-AUD-094 — verificación de uso de openSection
- Fecha: 2026-12-01. Se buscó `openSection(` en index.html, M1–M10 y los tres scripts compartidos.
- Resultado: solo aparece la definición en `main.js`; no hay invocaciones desde el HTML/JS actual.
- **Corrección de alcance:** el scroll suave de `openSection` no se activa en el flujo actual. Se conserva como deuda preventiva/dead code, no como defecto de runtime reproducido. El uso activo de scroll suave sin reduced-motion está en `navigation.js:navigateToHash`.
- **Siguiente:** decidir en revisión de código si se conserva y adapta `openSection` o se elimina como función sin uso; no priorizarlo sobre el camino activo de navegación.


### MAN-CP-UX-AUD-095 — smoke test HTTP del sitio compilado
- Fecha: 2026-12-01. Se levantó servidor HTTP local sobre el artifact Pages del commit `eed0e2e61b6fb091159de49f8fb2669ac4940604`; compare con la rama actual confirma que solo cambiaron documentos de gestión.
- Index + M1–M10: 11/11 HTTP 200.
- Referencias locales `href/src`: 144/144 HTTP 200; cero fallos.
- **Límite:** smoke test de archivos en artifact local; no prueba el dominio público, ejecución JS, interacción, responsive, foco, consola ni accesibilidad. Chromium sigue bloqueado por política.
- **Estado:** smoke test de rutas/recursos completado; sin cambios de código.


### MAN-CP-UX-AUD-096 — inicio de implementación reduced-motion
- **Fecha:** 2026-12-01. **Rama:** `redesign/manual-ux-2026-11-30`. **Commit base:** `8e9757921bb288a97d7444b8af550adc9e8b00c9`.
- Estado GitHub verificado: rama con 716 commits ahead y 1 behind respecto a main; no se modifica ni sincroniza main.
- Auditoría de `main.js` y `navigation.js` completada. Se confirma que navigation.js es el camino activo de hash/TOC; openSection no tiene llamadas internas localizadas.
- **Decisión:** conservar openSection como función global de compatibilidad y adaptar su scroll junto con navigateToHash.
- **Respaldos exactos:** main.js blob `6841e7e1c419323160f7952dd81b9f97ebf0c160`; navigation.js blob `f53bd7f9faaba5a1ca964a657293b986f7b61295`.
- **Plan:** `Plan_implementacion_UX014.md`.
- **Estado:** checkpoint de inicio; no se modifica código en este commit.
- **Siguiente:** implementar el cambio mínimo en ambos scripts y ejecutar pruebas de sintaxis y comportamiento simulado.

### MAN-CP-UX-AUD-097 — implementación reduced-motion
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit de inicio: ac7a755df1f53ac301836ad59f7d0bca53e8f4e9.
- Se actualizaron únicamente assets/js/main.js y assets/js/navigation.js: ambos consultan prefers-reduced-motion antes de desplazarse.
- Con reduce se utiliza behavior auto; sin reduce se conserva behavior smooth.
- openSection(id) permanece como función global de compatibilidad.
- Comparación: una sustitución exacta en cada archivo; no cambian los demás flujos.
- Pruebas: compilación sintáctica V8 2/2 PASS; simulación reduce/no-preference PASS.
- Limitación: no se ejecutó navegador real ni prueba de interacción; sigue pendiente de entorno autorizado.
- Siguiente: Code Review del diff y continuar con la tarea de navegación profunda de M3 (MAN-UX-NAV-092).
### MAN-CP-UX-AUD-098 — inicio de navegación profunda M3
- Fecha: 2026-12-01. Rama: redesign/manual-ux-2026-11-30. Commit base: 468432a84bf1540060c3e5984fbdccc2dce7fd85.
- Se verificó que el último commit es MAN-UX-A11Y-097; la rama continúa separada de main y main no se modifica.
- Auditoría de M3, navigation.js y style.css: un acordeón contiene dos h3 y siete h4; el TOC solo indexa acordeones; los headings internos no tienen IDs estables.
- Se define añadir nueve destinos internos, etiquetas data-toc-label y sublista TOC para M3; navigateToHash abrirá el panel ancestro antes del scroll.
- Respaldos: modulo3.html 697f3098379e6728f5a164221a7ae829cb035a29; navigation.js 3503d5013eceb4d0f99fcbaf6fed5a7adb7aaec0; style.css 46a4a3aec90c8ac0a37b2c40ec51ba138dafec7c.
- Plan: Plan_implementacion_UX015.md.
- Estado: checkpoint de inicio; no se modifica código en este commit.
- Siguiente: implementar el TOC secundario y apertura del panel contenedor, probar IDs, destinos y sintaxis.

### MAN-CP-UX-AUD-099 — implementación de navegación profunda M3
- Fecha: 2026-12-01. Commit de inicio: 974cb594d37793d23caf9e6ae4bbe856c3a0189a. Rama: redesign/manual-ux-2026-11-30.
- Se asignaron IDs estables y data-toc-label a diez headings del panel M3 (dos h3 y ocho h4). Se corrige el conteo de CP098, que indicó siete h4.
- navigation.js genera diez subenlaces bajo el acordeón principal, solo para M3.
- navigateToHash abre el panel ancestro cuando el hash apunta a un heading interno.
- style.css agrega sangría y jerarquía visual a .toc-sublist.
- Sin cambios de texto visible, numeración, imágenes ni orden de contenido.
- Pruebas: diez IDs/labels presentes, cero IDs duplicados, V8 syntax PASS, CSS braces PASS.
- Browser test real, teclado, historial y viewports siguen pendientes de entorno autorizado.
- Siguiente: Code Review del diff y continuar el backlog UX priorizado.


### MAN-CP-UX-AUD-100 — Code Review de navegación M3
- Fecha: 2026-12-01. Commit revisado: 10a53e9c67bb9a8fbe5f3379728942f12031d70b.
- Se revisó el diff de M3, navigation.js y style.css; los cambios funcionales se mantienen dentro del alcance.
- Confirmados diez IDs/data-toc-label únicos, sublista TOC solo para M3 y apertura del panel ancestro en hash interno.
- Se corrigió un cambio documental accidental en MAN-UX-SEM-082: permanecen nueve paneles sin ID pendientes. Se corrigieron los criterios de aceptación del plan/tarea a diez subtemas.
- **Resultado:** Code Review favorable tras correcciones documentales; sin cambios adicionales de código.
- **Pendiente:** prueba real de clicks, hash, historial, teclado, foco, scroll y responsive en entorno autorizado.
- **Siguiente:** continuar con el siguiente lote UX priorizado y mantener la prueba de navegador como pendiente explícita.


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
