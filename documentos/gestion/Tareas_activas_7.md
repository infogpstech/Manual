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
