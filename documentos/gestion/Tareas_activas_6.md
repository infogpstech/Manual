# Tareas activas — continuación 6

Continúa Tareas_activas.md y sus continuaciones 2–5.

## MAN-CP-UX-AUD-049 — consolidación de prioridades, dependencias y lotes
- **Estado:** consolidación registrada; auditoría no cerrada.
- **Origen:** MAN-CP-UX-AUD-048.
- **Registro:** `documentos/gestion/Consolidacion_prioridades_UX.md`.
- **Prioridad:** P0 seguridad/exactitud; P1 fuente y UX; P2 editorial y recursos; P3 refinamiento.
- **Dependencias:** fuente legible; revisión OEM/experta; respaldo; pruebas locales/visuales; Code Review.
- No se declara aceptación de navegador, cotejo OEM ni lectura integral DOCX II–VII.
- **Siguiente:** desbloquear fuente editorial y cotejo trazable; no editar contenido técnico sin respaldo y validación.

Mantener IDs previos sin duplicarlos y continuar automáticamente el siguiente bloque verificable.

## MAN-CP-UX-AUD-050 — búsqueda alternativa de fuente legible
- Intentos: GitHub contents/base64, raw URL y búsqueda/lectura Library; archivos maestros grandes/incompatibles con canal disponible.
- Fragmento `Modulo 1.pdf` de Library (17 páginas): páginas 1–5 leídas; contenido parcial de protocolo/recepción, no se presume equivalencia de las partes II–VII.
- **Estado:** bloqueo documental sigue abierto; sin cambios funcionales.
- **Siguiente:** buscar fragmentos recuperables y validar procedencia, continuar auditoría sin inferencias.


## MAN-CP-UX-AUD-051 — cotejo parcial del Módulo 1
- Fuente: `Modulo 1.pdf`, páginas PDF 7–17 / impresas 27–37; presentaciones 1–3 como material complementario.
- Registrar `MAN-SRC-M1-001`: discrepancia Smart Key (1 vs 2 pulsaciones), ambigüedad transmisión neutral/Parking, brillo de probador de línea usado como indicio de voltaje, numeración 10.2 sin 10.1 visible.
- **Estado:** hallazgos; sin corrección. Puntos técnicos bloqueados para revisión OEM/experta. Figuras pendientes de verificación visual.
- **Siguiente:** cotejo restante y figuras Módulo 1; seguir localizando fuentes de módulos II–VII.


## MAN-CP-UX-AUD-052 — cotejo visual complementario Módulo 1
- Se inspeccionaron imágenes renderizadas de páginas impresas 27–37.
- `MAN-SRC-M1-002`: 4.4 Higiene está mal jerarquizado bajo Tipos de Cables; 10.2 aparece sin 10.1; el diagrama Smart Key confirma 2 pulsaciones frente a 1 en el párrafo; voltaje/probador y SRS requieren validación técnica.
- Matriz de trazabilidad actualizada por página.
- Estado: auditoría, sin correcciones. Siguiente: continuar cotejo y búsqueda de fuentes restantes.


## MAN-CP-UX-AUD-053 — brechas de cobertura fuente-web
- Comparación: Library `Modulo 1.pdf` pp. 27–37 vs. `modulos/modulo3.html` líneas 175–305.
- Hallazgo: M3 contiene recepción/inspección parcialmente coincidente, pero no se encontró el bloque preinstalación (voltaje, baterías, relé, tipos de cable), advertencia de batería, detalle Smart Key, advertencias SRS ni higiene/limpieza.
- **Pendiente:** revisar módulos web 2, 4 y 5 para descartar que el contenido esté reubicado. Confirmar fuente y destino antes de corregir. Sin cambios HTML.


## MAN-CP-UX-AUD-054 — rastreo de contenido reubicado
- Revisados M2, M4 y M5: batería y coaxial/fibra/SRS aparecen en M5; arnés/relés en M4; M2 sin coincidencias relevantes en búsqueda.
- Se registró diferencia entre la recomendación sobre batería del PDF y la versión condicionada de M5. Requiere decisión técnica autorizada.
- Higiene/limpieza y bloque completo de 12/24 V no localizados en M2/M4/M5; ampliar a M6–M10 antes de declarar ausencia.
- **Siguiente:** revisar estructura/recursos de M4/M5 y buscar higiene/voltaje en M6–M10. Sin cambios funcionales.


## MAN-CP-UX-AUD-055 — rastreo M6–M10
- M7 contiene +12 V, relés y coaxial/fibra; posible duplicación con M5. M10 contiene 12 V en contexto de fabricante/modelo. M6/M8/M9 sin coincidencias en búsqueda.
- Higiene/limpieza no localizada en M2/M4–M10; mantener como posible omisión hasta cotejo integral.
- **Siguiente:** revisar duplicación M5/M7 y auditar estructura/alt de recursos M3/M5. Sin cambios funcionales.


## MAN-CP-UX-AUD-056 — auditoría de imágenes y alt
- M3/M4/M5/M7: 72 referencias, 72 rutas existentes.
- 8 imágenes informativas sin atributo alt: M3 (2), M4 (5), M7 (1). M5: ninguna; iconos de advertencia con alt vacío son decorativos.
- **Siguiente:** revisar M1/M2/M6/M8/M9/M10 y luego pruebas visuales/responsive en navegador. Sin cambios HTML.


## MAN-CP-UX-AUD-057 — inventario de imágenes M1–M10
- 89 referencias img, todas con ruta existente; 8 imágenes informativas sin alt (M3 2, M4 5, M7 1). M6/M8/M10 sin imágenes; M1/M2/M9 sin alt ausente.
- Inventario estático completo; navegador pendiente.
- **Siguiente:** auditoría de jerarquía de encabezados, semántica y enlaces internos M1–M10; pruebas automatizadas disponibles.


## MAN-CP-UX-AUD-058 — semántica y anclas M1–M10
- Saltos de encabezado en M2/M3/M4/M5/M7/M8.
- 16 enlaces `#intro_manual_borrador_i` sin destino local en M2/M3/M4/M5/M7/M8/M9; no hay IDs duplicados.
- **Siguiente:** definir destino global/local de “Volver al Índice” y auditar enlaces entre páginas. Navegador pendiente; sin cambios HTML.


## MAN-CP-UX-AUD-059 — enlaces locales a archivos
- CSS compartido e índice principal existen en los diez módulos; cero enlaces de archivo rotos.
- Los fragmentos “Volver al Índice” siguen pendientes según MAN-CP-UX-AUD-058.
- **Siguiente:** revisar scripts, navegación global y accesibilidad de botones/acordeones. Sin cambios HTML.


## MAN-CP-UX-AUD-060 — referencias CSS/JS
- 40 referencias de CSS/JS en M1–M10; 40 destinos existentes.
- **Siguiente:** auditar semántica de controles y lógica de acordeones/navegación; después pruebas automatizadas. Sin cambios HTML/JS.


## MAN-CP-UX-AUD-061 — revisión JS de navegación
- main.js: acordeones con aria-expanded/controls; openSection(id) sin invocaciones localizadas (posible legacy).
- navigation.js: TOC, hash, paneles, Escape y focus trap; requiere pruebas de navegador/teclado.
- **Siguiente:** localizar pruebas/lint, validar HTML y preparar plan de corrección para anclas y alt. Sin cambios JS.


## MAN-CP-UX-AUD-062 — infraestructura de pruebas UX
- No se encontró package.json, Playwright/Puppeteer, suite de tests ni validador HTML configurado. Workflow actual solo extrae fuentes.
- Confirmados riesgos de foco y reduced-motion en navigation.js; relacionados con CP-026/027.
- Plan: `documentos/gestion/Plan_implementacion_UX013.md`.
- **Siguiente:** seleccionar herramienta de validación HTML y estrategia de prueba reproducible; ejecutar auditoría estática primero. Sin cambios funcionales.


## MAN-CP-UX-AUD-063 — botones y paneles
- 30 acordeones y 10 toggles sin type explícito; no se detectó form contenedor actual (prevención).
- 9 paneles sin ID en M6/M7/M10; aria-controls no se genera para ellos. Confirmado CP-022.
- **Siguiente:** inspeccionar estructura de paneles y definir IDs estables antes de corregir; ejecutar validador HTML. Sin cambios.


## MAN-CP-UX-AUD-064 — CI sin ejecución asociada
- Commit revisado: `59db77d1f9e60e8d6768157307fee393c14c3b6c`; status checks vacío y sin workflow runs asociados.
- No declarar aprobación automatizada. El workflow actual no corre ante cambios ordinarios de interfaz.
- **Siguiente:** continuar auditoría de contenido/recursos y preparar validación reproducible UX013.


## MAN-CP-UX-AUD-065 — fuentes PPTX Módulo 1
- Localizados 3 PPTX: protocolo/orden, recepción/inspección y preinstalación; más `Modulo 1.pdf`. Extractos corroboran temas y secuencia; lectura visual completa pendiente.
- Fuentes II–VII no localizadas en búsquedas dirigidas de Library.
- **Siguiente:** cotejar presentaciones 2/3 con M3/M5/M7 y continuar búsqueda de fuentes restantes. Sin cambios HTML.


## MAN-CP-UX-AUD-066 — rectificación de cobertura M3
- M3 sí contiene voltaje 12/24 V, baterías serie/paralelo, verificación de cabina y selección de relé (184–207), además de testigos, funciones, inspección y comunicación (211–306). Rectifica CP-053.
- Batería/cables sensibles reubicados también en M5/M7; armonizar sin duplicar. Higiene/limpieza posible omisión pendiente. Probador de línea y Smart Key requieren validación técnica.
- **Siguiente:** cotejar presentación 2 con detalle M3 y continuar revisión de contenido técnico sin modificarlo.


## MAN-CP-UX-AUD-067 — detalle de recepción M3
- Lista de inspección interior parcial: faltan referencias textuales a empaques de puertas, tapicería del techo y palanca de cambios (M3 242–248).
- Presentación 2 pide neutral o P; M3 solo menciona neutral para mecánicos. Revisar condición P para automáticos con criterio técnico.
- Smart Key sigue bloqueado por discrepancia de fuente PDF. Sin cambios HTML.
- **Siguiente:** cotejar orden/recepción y figuras; preparar corrección atómica tras validar procedimiento.


## MAN-CP-UX-AUD-068 — higiene y limpieza
- Presentación 3, diapositivas 11–12, contiene lista de higiene y limpieza final. M1–M10: solo mención aislada a guantes en M5; procedimiento completo no localizado.
- **Siguiente:** confirmar ubicación editorial y búsqueda por sinónimos/figuras; sin cambios HTML.
