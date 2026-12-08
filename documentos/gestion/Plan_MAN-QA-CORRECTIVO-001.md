# Plan MAN-QA-CORRECTIVO-001 — consolidación y priorización del backlog

- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Base protegida:** `main` (NO MODIFICAR).
- **Fase:** análisis y planificación; sin implementación.
- **Fuente de hallazgos:** `Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- **Tarea:** `Tareas_activas_51.md`.

## Objetivo
Convertir los hallazgos de la auditoría visual M1–M12 en un backlog único, desambiguado, priorizado y ejecutable. Mantener las diferencias técnicas sin resolver como decisiones pendientes y separar las pruebas Beta físicas de los defectos corregibles por código.

## Secuencia
1. Revisar los hallazgos no resueltos y conservar el estado de cada ID.
2. Desambiguar las colisiones QA-VIS-016, 023, 024 y 031 usando los alias de QA-VIS-089, sin renumerar el historial.
3. Separar decisiones técnicas (pines, alimentación, soldadura, medición de voltaje, alternador) de correcciones editoriales/visuales.
4. Agrupar los hallazgos responsive globales por componente/selector solo después de verificar que la causa sea común.
5. Definir dependencias, prioridad y criterios de aceptación por cambio atómico.
6. Identificar verificaciones Beta que requieren equipo/dispositivo o navegador real.
7. Preparar una matriz final y un plan por lotes.
8. Detenerse antes de editar producción y solicitar autorización expresa.

## Criterios de prioridad
- **P1:** discrepancias técnicas o de conexión que requieren decisión autorizada antes de modificar el procedimiento.
- **P2:** omisiones, contradicciones de contenido, estructura o medios fuente con impacto en la fidelidad del manual.
- **P3:** problemas responsive, navegación, legibilidad, jerarquía visual y presentación editorial.
- **P4:** pruebas manuales/Beta, accesibilidad física, trazabilidad y tareas de validación que no pueden declararse aprobadas por CI.

## Restricciones
- Esta fase no autoriza cambios en HTML, CSS, JavaScript, imágenes, contenido ni estructura productiva.
- No alterar fuentes Word/PDF.
- No cerrar hallazgos por el mero hecho de cerrar la auditoría del módulo.
- No afirmar que las pruebas manuales o físicas se ejecutaron si no hay evidencia.
- Cualquier implementación posterior requiere autorización expresa del responsable.

## Lotes de implementación propuestos (no autorizados todavía)

| Lote | Alcance | Archivos principales | Condición de entrada | Verificación de salida |
|---|---|---|---|---|
| 0 — decisiones técnicas | Resolver discrepancias de pinout/modelo, medición de voltaje, soldadura de micrófono y prevalencia PDF/DOCX | Sin cambios productivos; actas/decisiones en gestión | Respuesta técnica del responsable y/o fuente OEM vigente | Cada decisión tiene fuente, alcance por modelo y criterio de aceptación |
| 1 — modelos, conexiones y periféricos | Aplicar solo decisiones aprobadas en GV58LAU/GV75W/GV300, botón de pánico, micrófono, parlante, buzzer y sensores | `modulos/modulo2.html`, `modulos/modulo3.html`, `modulos/modulo4.html`, `modulos/modulo5.html`, recursos `assets/images/` | Lote 0 cerrado para cada procedimiento afectado; recursos fuente identificados | Comparación contra respaldo, revisión de pinout/texto/figuras y render focalizado |
| 2 — contenido y medios de procedimientos | Restaurar únicamente contenido/figuras confirmados; resolver secuencias, umbrales, diagramas y duplicaciones | `modulos/modulo1.html`, `modulos/modulo6.html`, `modulos/modulo9.html`, `modulos/modulo11.html`, `modulos/modulo12.html` | Fuente precisa y decisión editorial/técnica para cada hallazgo | Cotejo visual fuente-web en móvil/escritorio y revisión de orden, escala, proporción y contexto |
| 3 — UX compartida | Corregir navegación activa, sticky, tablas, iconos, galerías y espaciado; separar defectos por componente real | `assets/js/navigation.js`, `assets/css/style.css`, módulos afectados | Causa común demostrada; cambios agrupados por selector/componente, no por apariencia superficial | Regresión en 360/390/768/1366 px; teclado y enlaces; sin overflow ni solapamiento |
| 4 — Beta y cierre | Validación manual de interacción, ampliación, accesibilidad y aceptación en entorno autorizado | `Pruebas_Beta_Manual.md` y evidencias por módulo | Lotes 1–3 integrados y entorno Beta disponible | Evidencia por navegador/dispositivo, criterios PASS/FAIL y pendientes explícitos |

### Reglas de secuenciación
- Un módulo no se modifica antes de resolver las decisiones técnicas que afectan a sus instrucciones.
- Los cambios de contenido/figuras se mantienen separados de CSS/JS global para poder atribuir regresiones.
- No se combinarán en un mismo lote correcciones de contenido no relacionado con ajustes visuales globales.
- Cada lote tendrá respaldo exacto de los archivos afectados, diff acotado, Code Review, comprobación local proporcional y checkpoint incluido en el commit.
- Si una fuente o decisión sigue pendiente, el lote correspondiente se mantiene bloqueado y se continúa con otro lote independiente.
- El inicio de cualquier lote requiere autorización expresa; esta tabla es planificación, no autorización de ejecución.

## Reconciliación de planes heredados y QA-VIS-090
- Incorporar QA-VIS-090 como decisión técnica P1 de ubicación JC371.
- Antes de cerrar el backlog, verificar los pendientes independientes documentados en UX013, revisión manual de grupos de imágenes, privacidad de image11, MAN-UX-EDT-141 y recursos OEM M10.
- No reabrir MAN-UX-SAFETY-011 ni MAN-ELECTRICAL-CONTENT-102: sus planes documentan cierres satisfactorios. La revisión de esta fase debe centrarse en pendientes reales, no repetir lotes completados.
