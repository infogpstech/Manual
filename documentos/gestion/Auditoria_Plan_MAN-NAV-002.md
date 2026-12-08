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
