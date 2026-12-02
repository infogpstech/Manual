# Tareas activas — continuación 7

Continúa Tareas_activas.md y sus continuaciones 2–6. Registro de la auditoría de correspondencia de relés.

## MAN-UX-RELAY-IMG-002 — verificar identidad y ubicación de Parte II image8
- **Fase:** auditoría de correspondencia visual y validación técnica.
- **Estado:** auditoría visual completada; integración bloqueada por identidad técnica insuficiente.
- **Fuente:** Parte II image8.png, artifact GitHub Actions 15565065767.
- **Hallazgo:** la imagen muestra un relé gris diferente del relé Bosch negro ya publicado en M7. La resolución y la vista de terminales no permiten confirmar inequívocamente el modelo ni el número de pines.
- **Contexto:** Parte II enumera un relé de cinco pines para el kit; M7 contiene imágenes y diagramas de terminales 30/85/86/87/87a.
- **Restricción:** no insertar image8 en M7 ni describir conexiones hasta verificar modelo y pinout con documentación OEM legible. No inferir el número de terminales.
- **Criterio de aceptación:** identificar modelo/terminales, confirmar correspondencia con el texto fuente, decidir ubicación y alt; después respaldar M7, implementar y comparar inversamente.
- **Plan:** documentos/gestion/Plan_implementacion_UX063.md.
- **Siguiente:** continuar la matriz de recursos con figuras cuya identidad y ubicación estén verificadas; mantener QA visual responsive pendiente.


## MAN-UX-PARTV-IMG-006A — inventario visual inicial de Parte V
- **Estado:** inspección visual de los 31 medios completada; asignación por sección y publicación pendientes.
- **Confirmado:** image24 es duplicado píxel a píxel de warning_icon.png; no se duplica.
- **QR:** image10/11/12/29 tienen destinos recuperados en el registro previo, pero siguen sin publicar hasta validar contenido, disponibilidad y autorización.
- **Relés:** image4/18/23 son diagramas distintos y no sustituyen automáticamente las figuras actuales de M7.
- **Fusileras y cableado:** image5/6/7/15/16/17/31 y fotografías restantes requieren modelo/contexto/ubicación exactos.
- **Sin cambios de código/assets.** Siguiente: cotejar contexto de cada recurso con la fuente y clasificar publicar/reutilizar/excluir.
- **Plan:** documentos/gestion/Plan_implementacion_UX064.md.
