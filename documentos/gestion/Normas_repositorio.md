# Normas de desarrollo del repositorio

## Ciclo obligatorio
1. Registrar la tarea en `documentacion/Tareas_activas.md` (crear archivo si falta), conservando requisitos y detalle.
2. Investigar soluciones similares, herramientas, plataformas, funciones, requisitos técnicos, opiniones, incidencias y sugerencias. Documentar fuente y fecha; distinguir evidencia de hipótesis. Si la consulta externa no está disponible, registrar la limitación y no inventar fuentes.
3. Traducir hallazgos a requisitos técnicos verificables.
4. Actualizar la tarea con requisitos iniciales y derivados.
5. Auditar los archivos antes de editar; comprobar cumplimiento, ausencia, implementación parcial, dependencias y riesgos.
6. Registrar auditoría y hallazgos.
7. Diseñar y documentar un plan por fase en `documentacion/Plan_implementacion_Px.md`.
8. Respaldar archivos de trabajo antes de cambios; no versionar copias temporales.
9. Registrar checkpoint de inicio (sesión, checkpoint, fase y tarea) y commit documental equivalente.
10. Implementar cambios controlados.
11. Comparar contra respaldos para detectar regresiones y cambios fuera del alcance.
12. CodeReview: sintaxis, lógica, dependencias, código duplicado, funciones huérfanas, errores y condiciones de carrera. Corregir y repetir hasta aprobar.
13. Pruebas locales con GitHub Actions, CLI, Node u otros medios adecuados. Los bloqueos deben resolverse cambiando método, no debilitando calidad.
14. Registrar cambios y resultados en `CHANGESLOGS.md`.
15. Eliminar respaldos temporales.
16. Checkpoint final con IDs, fase, tarea, estado, pendientes y próxima tarea; commit equivalente.
17. Continuar con la siguiente tarea/fase automáticamente, cuando el alcance y el acceso permitan hacerlo sin comprometer calidad.

## Beta y bloqueos
- Las verificaciones que requieren desplegar servicios de Apps Script se realizarán en beta y no mantendrán por sí solas una tarea abierta.
- Bloqueos de pruebas locales o GitHub Actions no detienen el ciclo: diagnosticar, usar alternativa, corregir y probar de nuevo.
- Resolver bloqueos de escritura/comunicación con GitHub mediante estrategias compatibles con permisos; no simular acciones exitosas.

## CSS, UX y visual
- CSS en archivos dedicados y centralizados; no duplicar bloques o reglas de un mismo elemento.
- Botones compactos, consistentes, con nombres cortos y claros; evitar labels descriptivos extensos.
- Sombras, si se usan, únicamente grises discretos. Paleta sobria, contraste suficiente y animaciones coherentes/no intrusivas.
- Evitar espacios innecesarios en tarjetas, divs, botones, imágenes y textos. Texto del manual justificado.
- Imágenes fieles a su fuente, tamaño y ubicación; responsive y sin bloquear la lectura en móvil.
- Navegación diferenciada para escritorio y móvil, enlaces internos funcionales y títulos que identifiquen el tema.
- Logo Tracklink de tamaño consistente, encabezado compacto y pie de página discreto con autoocultación solo si no perjudica accesibilidad.

## Reglas de gestión documental
- **checkpoint.md:** mantener normas y hasta 30 registros recientes; trasladar registros antiguos a histórico sin borrar normas.
- **Tareas_activas.md:** tareas con ID, fase, requisitos iniciales y requisitos derivados de investigación, auditoría, plan, estado y pendientes. No eliminar registros. Si supera 10,000 caracteres, continuar en `Tareas_activas_2.md` y sucesivos.
- **Planes:** un documento por fase en `documentacion/`.
- **Changelog:** registros incrementales; no borrar entradas previas.
- Marcar tareas como completadas solo tras la implementación y pruebas correspondientes; declarar limitaciones beta explícitamente.
