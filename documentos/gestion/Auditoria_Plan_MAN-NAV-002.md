# MAN-NAV-002 — auditoría y plan del subíndice M3

## Auditoría

### Alcance
Restaurar en el índice lateral M3 los encabezados internos que existen en el HTML pero se omiten del subíndice, sin alterar el contenido ni el diseño de la página.

### Evidencia
- Rama: `redesign/manual-ux-2026-11-30`; HEAD: `bda7b78223af9f5e52c6847edde13010c1de9c90`.
- Archivo afectado: `assets/js/navigation.js`, blob previo `13305b7f5dda6f91ffcbec4395d4f2109a66bac2`.
- El constructor `loadTOC()` recopila los acordeones descendientes del panel raíz M3, pero filtra los encabezados `h2[id^='m3-']` con `heading.closest(".panel") === m3RootPanel`.
- Ese filtro excluye los encabezados que están dentro de paneles secundarios.
- En `modulos/modulo3.html` existe `h2#m3-inicio-procedimiento-instalacion` (3.1.10), dentro de un panel secundario.
- La prueba Chromium de navegación falla al buscar `#manual-toc .toc-sublist a[href$="#m3-inicio-procedimiento-instalacion"]`. Run 394 `48101974746`, job `147603423719`, timeout en `navigation-manual.cjs:193`.
- La captura de escritorio confirma que el panel lateral y el índice general aparecen; la brecha está en el subíndice de M3, no en la visibilidad general del sidebar.

### Causa
El filtro limita la recopilación a encabezados hijos directos del panel raíz, omitiendo encabezados anidados dentro de paneles secundarios.

## Plan de implementación

1. Incluir todos los `h2[id^='m3-']` descendientes de `m3RootPanel`, sin filtrar por el panel más cercano.
2. Conservar todos los enlaces a acordeones secundarios.
3. Ordenar ambos tipos de elementos por posición documental, como ya hace el código.
4. No cambiar CSS, HTML, etiquetas, identificadores ni rutas.
5. Ejecutar el job de navegación y teclado para validar que el subíndice incluya el encabezado, abra los acordeones antecesores y restaure foco/hash al navegar atrás/adelante.

### Criterios de aceptación
- El subíndice M3 incluye `m3-inicio-procedimiento-instalacion` y los demás encabezados h2 con ID `m3-*` presentes en el panel raíz.
- Los enlaces de acordeones secundarios se mantienen.
- El destino abre sus paneles antecesores y recibe foco.
- El historial atrás/adelante restaura hash y foco.
- Sin errores JS/consola ni regresiones en el índice general.

### Exclusiones
No alterar el HTML M3, la estructura de acordeones ni el CSS del sidebar.


## Addendum — QA Chromium 396 y ampliación de hallazgos (2026-12-08)

Run `48102910679`, job `147606748956`: 223/230 checks PASS, 7 FAIL.

1. **Cobertura de sub-TOC M3:** el test esperaba 12 enlaces. La composición correcta es 10 encabezados con `data-toc-label` (h2/h3/h4) más 2 acordeones secundarios. La implementación actual incluía 2 acordeones y 9 h2, omitiendo el h3 `m3-formulario-tracklink`. Además, el texto de enlaces de encabezado debe usar `data-toc-label`, no `textContent`.
2. **Comparación del test:** `m3SubData` mezcla enlaces de encabezados y acordeones; el test los compara directamente contra los 10 encabezados fuente. Debe filtrar por IDs fuente para comparar las 10 etiquetas y comprobar por separado los 2 enlaces de acordeón.
3. **Primer foco del buscador:** `loadTOC()` marca `aria-busy=false` antes de habilitar `searchInput`. El usuario/test puede abrir el drawer en esa ventana y recibir foco en el primer enlace. Habilitar el buscador antes de anunciar el TOC como listo.
4. **Foco al cerrar por backdrop:** el handler restaura foco al toggle solo si el foco previo estaba dentro del sidebar. En la interacción verificada el foco estaba en el toggle/área de contenido y terminó en BODY. Un clic en backdrop no interactivo debe cerrar y devolver foco al toggle; un clic en control externo debe enfocar ese control.

No se registraron errores de ejecución JS en las pruebas de M3; el job de baterías M3 PASS. La captura de índice muestra sidebar general visible en escritorio y botón Contenido en móvil.


## Ajustes adicionales confirmados por QA

- Incluir los 10 encabezados h2/h3/h4 con ID `m3-*` y atributo `data-toc-label`, usando ese atributo como etiqueta visible; mantener los dos enlaces a acordeones secundarios. Total esperado: 12.
- Actualizar la aserción del test para comparar solo los 10 enlaces de encabezado con la fuente y comprobar aparte los 2 enlaces de acordeón.
- En `loadTOC()`, habilitar `searchInput` antes de establecer `aria-busy=false`.
- Al cerrar por clic en backdrop, restaurar foco al toggle cuando el destino del clic no sea un control; si es un control, enfocar ese control.
- Repetir el job de navegación y teclado y exigir 230/230 PASS.


## Cierre QA Chromium — 2026-12-08

- Run `48107286134`, job `147622369619`, artefacto `16189036243`: **230/230 PASS**, cero fallos.
- Subíndice M3: 12 enlaces únicos, 10 encabezados h2/h3/h4 comparados con `data-toc-label` y dos enlaces a acordeones internos.
- Enlace al subtema 1 y al subtema 12: ambos abren paneles antecesores, cierran drawer, actualizan hash y enfocan destino.
- Buscador recibe el primer foco; Tab envuelve al buscador; backdrop cierra drawer y restaura foco a `manual-nav-toggle`; sin overflow móvil.
- MAN-NAV-002 queda **cerrada**. La regresión del subíndice lateral M3 queda corregida y validada.
