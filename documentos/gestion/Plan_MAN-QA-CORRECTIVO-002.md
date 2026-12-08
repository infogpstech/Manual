# Plan de implementación por fases — MAN-QA-CORRECTIVO-002

- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Base protegida:** `main` — NO MODIFICAR.
- **Fuente:** `Backlog_ejecutable_QA_VIS_001-090.md`.
- **Estado:** plan aprobado documentalmente; ejecución productiva no iniciada en este commit.
- **Objetivo:** resolver los hallazgos reales QA-VIS-001–090 mediante lotes trazables, sin repetir auditorías cerradas ni alterar procedimientos sin validación.

## Estrategia

La secuencia prioriza primero decisiones que bloquean procedimientos técnicos; en paralelo pueden ejecutarse tareas visuales/editoriales independientes cuando exista evidencia suficiente. Los cambios de contenido y de UX global se separan para poder identificar regresiones. Cada fase se puede subdividir en commits pequeños por archivo.

## Fases

### Fase 0 — Preparación de ejecución y decisiones técnicas (gate)

**Tareas:** preparar cada respaldo y diff base; cerrar decisiones de GV58LAU/GV75W/GV300, método de voltaje, soldadura/micrófono, Smart Key, alternador PDF/DOCX y ubicación JC371. Resolver trazabilidad de contenido añadido M1/M2/M6/M9/M10, privacidad image11 y permisos de recursos OEM.

**Paquetes:** C01–C03, B03–B05, D02–D03, D07, E05–E07, F08, G01, G04.

**Dependencias:** respuesta técnica/OEM por modelo/revisión, decisión editorial cuando no existe fuente directa y autorización para uso de recursos.

**Salida:** registro escrito por decisión, fuente, alcance, responsable, fecha y texto/diagrama que queda autorizado. Los ítems no resueltos permanecen bloqueados individualmente; no bloquean tareas independientes.

### Fase 1 — Correcciones UX seguras y transversales

**Tareas:** A01 navegación activa; A02 sticky/offsets; A03 tabla M1; A04 alineación/títulos; A05 semántica de avisos tras clasificación contextual; A06 galerías y video.

**Archivos:** `assets/js/navigation.js`, `assets/css/style.css`, `modulos/modulo1.html`, `modulos/modulo2.html`, `modulos/modulo7.html` y módulos afectados por sticky.

**Orden interno:**
1. inspeccionar causa y selectores reales;
2. corregir sticky/navigation en lote separado de contenido;
3. corregir tabla M1;
4. ajustar propósito/títulos;
5. aplicar semántica de iconos aviso;
6. corregir galerías y verificar reproducción.

**Salida:** sin solapamientos en 360/390/768 px; escritorio 1366 px sin regresión; navegación hash/scroll/teclado coherente; tabla usable; avisos con significado correcto; figuras fieles y video probado.

### Fase 2 — M1: contenido y trazabilidad didáctica

**Tareas:** B01–B05.

**Archivo principal:** `modulos/modulo1.html`.

**Dependencias:** decisión terminológica GNSS, prevalencia PDF/DOCX alternador y aprobación de conceptos eléctricos añadidos.

**Orden:** competencias → glosario → fundamentos 1.2 y matriz de trazabilidad → GNSS → alternador.

**Salida:** cobertura de fuente comprobada, conceptos añadidos aprobados, definiciones y términos precisos, tablas legibles y sin contenido inventado.

### Fase 3 — M2: modelos y periféricos

**Tareas:** C01–C07.

**Archivos:** `modulos/modulo2.html`, recursos originales `assets/images/`.

**Dependencias:** validación de conexiones/modelos, inventario de imágenes fuente y decisión del bloque de configuración estándar.

**Orden:** modelos/pines → botón de pánico → antena/micrófono/parlante → buzzer/sensores → tablas y figuras → bloque sin fuente.

**Salida:** pines/colores correctos por variante, precauciones exactas, figuras originales en contexto, orden fuente y responsive correcto. Ningún añadido sin respaldo.

### Fase 4 — M3–M5: recepción, medición y cableado

**Tareas:** D01–D07 y E01.

**Archivos:** `modulos/modulo3.html`, `modulos/modulo4.html`, `modulos/modulo5.html`, recursos asociados.

**Dependencias:** decisiones Smart Key, probador de línea/multímetro, método de soldadura, referencia Western Union y medidas de herramientas.

**Orden:** recepción → Smart Key → medición M3/M5 → fotos de batería/herramientas/relé → micrófono/empalmes → revisión de repetición M4/M5/M6.

**Salida:** secuencia de recepción fiel, método eléctrico único y aprobado, herramientas trazables, micrófono completo y métodos de empalme sin contradicción.

### Fase 5 — M6–M10: desmontaje, reactivación y casos especiales

**Tareas:** E02–E07.

**Archivos:** `modulos/modulo6.html`, `modulos/modulo7.html`, `modulos/modulo9.html`, `modulos/modulo10.html`.

**Dependencias:** fuente para el método de botón de pánico, umbral/REC, 9.2 M9 y contenido adicional sin fuente.

**Orden:** método botón de pánico y figura (canónico M6 con referencia M9) → umbral/REC → contenido adicional de desmontaje → 9.2 → contenido M10 solo si aparece fuente/aprobación.

**Salida:** no se pierde procedimiento fuente, no se duplica contenido sin propósito y las secciones sin fuente quedan señaladas como pendientes sin texto inventado.

### Fase 6 — M11–M12: diagramas y composición de medios

**Tareas:** F01–F08.

**Archivos:** `modulos/modulo11.html`, `modulos/modulo12.html`, recursos de imagen originales.

**Dependencias:** decisión técnica/OEM para ubicación JC371; identificación de figura celular compuesta.

**Orden:** ST-907 → tabla operación → LED → numeración → pares de fotos → figura celular → encabezado 4.7 → ubicación de montaje cuando se resuelva.

**Salida:** diagrama completo, estados LED fieles, secuencia/numeración correcta, figuras nítidas y proporcionales, ubicación de Dashcam aprobada.

### Fase 7 — Beta, accesibilidad y cierre

**Tareas:** G01–G05 y todos los criterios manuales pendientes por módulo.

**Pruebas:** ampliación manual de imágenes, teclado, lector de pantalla, axe incomplete, navegación real, video, privacidad y aceptación física cuando aplique.

**Salida:** cada prueba documenta navegador/dispositivo, viewport, pasos, resultado y evidencia; PASS solo cuando se ejecutó. Los bloqueos externos se mantienen visibles con responsable/causa.

## Orden de ejecución y paralelismo permitido

- Fase 0 se atiende primero para los ítems técnicos; no bloquea Fase 1 ni tareas editoriales que no dependan de esas decisiones.
- Fases 2–6 se pueden ejecutar por paquetes independientes una vez satisfechas sus dependencias particulares.
- No mezclar en un commit un cambio global CSS/JS con restauración de contenido técnico.
- Los módulos M8 y partes observacionales cerradas solo reciben cambios si un paquete identifica un defecto concreto; no repetir su auditoría completa.
- El trabajo manual Beta puede prepararse en paralelo, pero la aceptación final depende de que los paquetes correctivos estén integrados.

## Ciclo obligatorio por paquete

1. Confirmar ID QA, archivo, rango, fuente y criterio de aceptación.
2. Inspeccionar versión actual del archivo y dependencias directas.
3. Crear respaldo exacto temporal fuera del repositorio/versionado.
4. Aplicar cambio mínimo relacionado con la tarea.
5. Comparar respaldo/diff y revertir cualquier cambio fuera de alcance.
6. Code Review: sintaxis, lógica, dependencias, duplicación, funciones huérfanas y errores.
7. Inspección visual focalizada con estilos reales en móvil y escritorio; revisar texto, imágenes, iconos, proporción, posición y overflow.
8. Pruebas proporcionales al riesgo; no repetir suites completas sin cambio relevante.
9. Actualizar auditoría/tarea, `CHANGESLOGS.md` y `checkpoint.md`.
10. Commit que incluya el checkpoint; limpiar respaldos temporales.
11. Confirmar que `main` no cambió y pasar a la siguiente tarea ejecutable.

## Riesgos y bloqueos que no se deben ocultar

- Decisiones técnicas no resueltas: no editar instrucciones de conexiones, medición, soldadura, Smart Key o ubicación JC371.
- Contenido sin fuente directa: no inventar ni borrar por iniciativa propia.
- Recursos OEM: no incorporar sin procedencia y autorización.
- Datos de imagen image11: no republicar sin confirmar anonimización.
- Accesibilidad manual y aceptación física: no marcar PASS por CI.
- Hallazgos de auditoría/proceso (QA-VIS-027–028, 030–031, 035–040, 045–055, 056–088) no se convierten artificialmente en defectos de código; su evidencia alimenta las tareas concretas mapeadas en el backlog.

## Próxima tarea operativa

**MAN-CORR-A02 — corregir solapamiento sticky/encabezados**, después de inspección focalizada de los módulos y selectores implicados. Es un defecto visual transversal, reproducible en móvil/tablet y no depende de las decisiones eléctricas. No se debe modificar el código hasta iniciar la fase de implementación con respaldo y checkpoint de inicio.
