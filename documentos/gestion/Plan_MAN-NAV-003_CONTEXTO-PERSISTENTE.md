# Plan — MAN-NAV-003 / contexto persistente del panel lateral

## Archivos

- Producción: `assets/js/navigation.js`.
- Prueba: `scripts/qa/navigation-manual.cjs`.
- Evidencia: `documentos/gestion/Auditoria_MAN-NAV-003_CONTEXTO-PERSISTENTE.md`.
- Continuidad: `documentos/gestion/checkpoint.md`.
- Registro: `documentos/gestion/Registro_maestro_tareas_planes.md`.

## Implementación

1. Conectar `saveSidebarState()` al cambio del enlace activo y al scroll interno del panel.
2. Persistir href, módulo, hash, etiqueta y posición de scroll.
3. Resolver el enlace recordado por href al abrir, no por texto ambiguo.
4. Llevar el enlace recordado al área visible del panel y enfocar con `preventScroll`.
5. Guardar el enlace elegido desde TOC/búsqueda antes de navegar.
6. Inicializar un tema actual razonable cuando se abre un módulo sin hash y todavía no hay intersección detectada.
7. Añadir cobertura Chromium para persistencia, reapertura, recarga e historial.

## Aceptación

Cumplir los cinco criterios de la auditoría; conservar las pruebas actuales de navegación, sub-TOC M3, accesibilidad, historial y drawer responsive.
