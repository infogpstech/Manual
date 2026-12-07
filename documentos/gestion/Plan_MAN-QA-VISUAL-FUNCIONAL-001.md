# Plan MAN-QA-VISUAL-FUNCIONAL-001 — auditoría visual y funcional del Manual

- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Fase:** auditoría y documentación de hallazgos; sin cambios de código.
- **Auditoría única:** `Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- **Registro maestro:** `Tareas_activas_38.md`.

## Objetivo
Verificar que el manual web reproduzca fielmente el manual consolidado PDF y sus siete partes DOCX, incluyendo contenido, estructura, figuras, dimensiones relativas, recortes, formularios, navegación, acordeones, animaciones y videos.

## Secuencia de ejecución

### Fase A — inventario y delimitación de fuentes
- [x] Identificar PDF consolidado y siete DOCX principales.
- [x] Diferenciar manuales complementarios GPS Tracker ST y Dashcam JC371.
- [x] Verificar HEAD de la rama de trabajo y no modificar `main`.

### Fase B — auditoría estructural y funcional
- [x] Inspeccionar jerarquía de M1–M12, acordeones, enlaces profundos y panel lateral.
- [x] Identificar discrepancia de M3 y falta de subtemas en otros módulos.
- [x] Identificar estado inicial de acordeones y sincronización del tema activo.
- [ ] Probar manualmente apertura contextual, avance automático, navegación, panel lateral, formularios y animaciones en los doce módulos.

### Fase C — auditoría de medios e imágenes
- [x] Inspeccionar muestras visuales de PDF pp.41, 42, 67, 68, 72 y 73.
- [x] Comparar recursos de Parte II image15, Parte IV image34/image36 y figuras Ford Territory de Parte V.
- [x] Clasificar Check Engine, EPC, Lock/Unlock y triángulo amarillo de advertencia.
- [ ] Completar cotejo visual de todos los recursos de las siete partes.
- [ ] Recuperar marco, recorte Word `a:srcRect`, relleno, orientación y posición de cada imagen.
- [ ] Calcular tamaño relativo de fotografías/diagramas y validar infografías/órdenes con el mismo límite editorial.
- [ ] Clasificar omisiones intencionales por derechos, marcas de agua o validación OEM, sin confundirlas con omisiones accidentales.

### Fase D — responsive y reproducción
- [ ] Inspeccionar manualmente 360, 390, 768, 1024 y 1366 px.
- [ ] Clasificar las 34 incidencias del último workflow responsive; separar errores propios y avisos externos.
- [ ] Confirmar audio/video real de los cuatro IDs únicos de M7 y sus enlaces alternativos.
- [ ] Verificar que las imágenes mantengan proporción y no generen scroll horizontal ni composición distinta a la fuente.

### Fase E — cierre de auditoría
- [ ] Registrar todos los hallazgos, evidencia, gravedad, corrección y estado en el único archivo de auditoría.
- [ ] Revisar que no queden páginas/figuras sin clasificación.
- [ ] Presentar el inventario final de correcciones y dependencias.
- [ ] Cerrar la auditoría solo cuando el cotejo de las siete partes y PDF esté completo.

## Criterios de aceptación
1. Cada tema/subtema importante del origen tiene ubicación web identificable.
2. Cada imagen está clasificada como icono, infografía, fotografía, diagrama, formulario u otro recurso.
3. La imagen visible web conserva composición, recorte, proporción, orden y ubicación relativa de la fuente.
4. Check Engine, EPC, Lock, Unlock y triángulos mantienen la escala/función de iconos.
5. Infografías, Orden de Instalación y Orden de Trabajo conservan el tamaño editorial solicitado y siguen legibles en móvil.
6. Los acordeones se abren según contexto y la lectura puede continuar sin clics innecesarios.
7. El panel lateral permanece utilizable y señala el tema visible.
8. Los videos sustituyen QR y reproducen realmente audio/video.
9. Los resultados y limitaciones quedan registrados; no se declara PASS sin evidencia.

## Restricciones
- No modificar HTML, CSS, JavaScript ni assets durante esta fase.
- No crear auditorías separadas por módulo; ampliar `Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- No eliminar ni sobrescribir auditorías históricas.
- No importar imágenes con marcas de agua ni diagramas/pinouts bloqueados sin la validación requerida.
- Las correcciones se implementarán en una fase posterior, con respaldo, auditoría específica, revisión y pruebas.


## Aclaración de estructura editorial obligatoria (2026-12-07)
- El glosario se conserva al final de cada módulo; esta ubicación es correcta.
- La introducción breve permanece en el panel lateral de la portada y la introducción completa al inicio de M1, inmediatamente después de la portada.
- La tabla de contenido del PDF no se replica como página del manual web: la sustituye la navegación propia del panel lateral.
- El panel lateral mantiene navegación independiente por módulos/subtemas y debe sincronizar el elemento activo con la sección visible.
- Estas decisiones no se registrarán como defectos por diferir de la paginación o tabla de contenido del PDF.
