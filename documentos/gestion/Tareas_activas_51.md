# Registro de tareas activas — continuación 51

## MAN-QA-CORRECTIVO-001 — consolidación y priorización del backlog M1–M12
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Base:** `main` — NO MODIFICAR.
- **Fase:** análisis, desambiguación y planificación; sin implementación productiva.
- **Auditoría fuente:** `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- **Plan:** `documentos/gestion/Plan_MAN-QA-CORRECTIVO-001.md`.
- **Checkpoint inicial:** MAN-CP-MAN-QA-CORRECTIVO-001-INICIO-106.

### Estado de partida
- Auditoría visual M1–M12 cerrada observacionalmente mediante QA-VIS-055, 070 y 072–088.
- QA-VIS-089 documenta colisiones de identificadores históricos; utilizar los alias definidos y no renumerar registros anteriores.
- Los hallazgos correctivos siguen abiertos según su estado individual. El cierre visual de un módulo no equivale a corregir sus incidencias.
- No existe autorización para modificar HTML, CSS, JavaScript, contenido o recursos productivos durante esta fase.

### Backlog priorizado para análisis
**P1 — validación técnica previa a cualquier corrección**
- [ ] Revisar con criterio técnico autorizado las discrepancias de modelo/conexión GV58LAU y GV75W (QA-VIS-005, QA-VIS-006, QA-VIS-062).
- [ ] Resolver la discrepancia sobre el método de medición de voltaje con probador de línea entre M3/M5 (QA-VIS-012, QA-VIS-017).
- [ ] Resolver la contradicción entre prohibición general de soldadura y procedimiento de micrófono (QA-VIS-014, QA-VIS-015, QA-VIS-065).
- [ ] Revisar las diferencias entre PDF y DOCX sobre alternador/sistema de carga y establecer prevalencia documental (QA-VIS-025, QA-VIS-043).
- [ ] Revisar asignaciones de pines/colores y condiciones particulares de versiones GPS antes de proponer cambios (QA-VIS-008, QA-VIS-009, QA-VIS-061, QA-VIS-062).

**P2 — fidelidad de contenido, estructura y medios fuente**
- [ ] Recuperar contenido/precisiones fuente omitidas o condensadas en M1 (QA-VIS-002, QA-VIS-003) y decidir las ampliaciones sin fuente directa (QA-VIS-024, QA-VIS-026).
- [ ] Revisar secuencia de recepción e indicaciones Smart Key en M3, sin inventar un procedimiento universal (QA-VIS-010, QA-VIS-011).
- [ ] Revisar contenido y medios de periféricos M2/M4: micrófono, parlante, buzzer, sensores, pines y figuras (QA-VIS-015, QA-VIS-057, QA-VIS-060, QA-VIS-065, QA-VIS-066).
- [ ] Completar método/figura de localización por botón de pánico y criterios de reactivación cuando proceda (QA-VIS-019, QA-VIS-020; revisar también QA-VIS-078).
- [ ] Revisar orden de figuras y representación de modelos GPS (QA-VIS-042, QA-VIS-068).
- [ ] Revisar diagramas y detalles gráficos de M11 (etiqueta pin 87a y texto literal \\n) (QA-VIS-080).
- [ ] Revisar estructura, colores LED, marcadores de pasos, composición de fotografías, figura celular duplicada y orden del encabezado 4.7 en M12 (QA-VIS-081–086).
- [ ] Revisar el caso 9.2 incompleto de M9 y su fuente antes de redactar o completar contenido (QA-VIS-078).

**P3 — UX, responsive y presentación global**
- [ ] Consolidar el solapamiento del control sticky «Contenido» observado en varios módulos y viewports (QA-VIS-073–087; comprobar hallazgos individuales antes de agrupar cambios).
- [ ] Revisar tabla comprimida M1 en móvil y alineación/justificación de propósito (QA-VIS-029, QA-VIS-033).
- [ ] Revisar escala/tratamiento de avisos triangulares, clasificación contextual y economía del lenguaje (QA-VIS-032, QA-VIS-034, QA-VIS-041, QA-VIS-044, QA-VIS-063).
- [ ] Revisar galerías y reproducción de video M7 sin asumir que la captura negra equivale a fallo de reproducción (QA-VIS-076).

**P4 — aceptación Beta y trazabilidad**
- [ ] Mantener pendientes las pruebas que requieren dispositivo/navegador real, ampliación manual de imágenes, teclado y validación de accesibilidad manual.
- [ ] Revisar la cobertura Beta por módulo y no marcar como PASS comprobaciones no ejecutadas.
- [ ] Mantener alias de desambiguación para QA-VIS-016, 023, 024 y 031; verificar unicidad desde QA-VIS-090.

### Entregables de esta fase
- [x] Matriz consolidada de hallazgos no resueltos, prioridad, dependencia, decisión técnica requerida y evidencia: `Matriz_backlog_correctivo_M1-M12.md`.
- [x] Lista de cambios atómicos por archivo, sin aplicar cambios: `Lista_cambios_atomicos_MAN-QA-CORRECTIVO-001.md`.
- [x] Plan de fase y criterios de prioridad documentados en `Plan_MAN-QA-CORRECTIVO-001.md`; el plan de implementación por lotes sigue pendiente de validar con el responsable.
- [ ] Solicitud de autorización expresa antes de modificar archivos productivos.

### Restricciones
- No corregir ni implementar durante esta fase.
- No resolver contradicciones técnicas por suposición ni sustituir los procedimientos fuente.
- No eliminar ni reescribir registros históricos.
- No modificar documentos Word/PDF fuente.
- No modificar `main`.

### Adenda de alcance — QA-VIS-090 y tareas previas aún abiertas (2026-12-07)
- [ ] Resolver con decisión técnica/OEM la ubicación de montaje JC371: inferior central frente a superior central detrás del retrovisor (QA-VIS-090).
- [ ] Reconciliar el plan de grupos de imágenes `Plan_MAN-IMG-GROUPS-AUDIT-003.md` con la evidencia M1–M12: identificar qué grupos ya tienen cotejo visual suficiente y cuáles conservan revisión manual pendiente; no repetir lo ya cubierto.
- [ ] Reconciliar UX013: `Plan_MAN-UX-TEST-086.md`, `Plan_MAN-UX-TEST-087.md` y `Plan_MAN-UX-A11Y-105.md`. Nu HTML Checker quedó completado, pero navegación/teclado real, lector de pantalla y nodos axe incomplete requieren estado individual y evidencia; no declararlos cerrados por CI.
- [ ] Resolver privacidad del formulario/imagen image11 de Parte II según `Plan_MAN-UX-RECEPTION-IMG-009-CIERRE-002.md`; no redistribuir el original sin confirmación de datos ficticios o versión anonimizada autorizada.
- [ ] Verificar el estado actual de MAN-UX-EDT-141 y de los recursos OEM pendientes M10 en `IMAGENES_FALTANTES_MODULOS.md`; mantener bloqueados los elementos sin fuente/licencia/validación.
- **Tareas previas ya cerradas y no reabrir:** MAN-UX-SAFETY-011 / MAN-UX-IGN-SAFE-012 (corrección M7 §7.2.3), MAN-ELECTRICAL-CONTENT-102 (migración general segura), MAN-UX-EDITORIAL-MOCKUPS-001, MAN-UX-GLOBAL-IMG-009, MAN-IMG-GROUP-ORDER-004 y MAN-UX-IMG-FLOW-003.


## Cierre de MAN-QA-CORRECTIVO-001 — 2026-12-07
- [x] Matriz de hallazgos M1–M12 creada.
- [x] Lista de cambios atómicos por archivo creada.
- [x] Propuesta inicial de lotes creada.
- [x] Reconciliación de QA-VIS-090 y pendientes UX/Beta heredados registrada.
- **Estado:** fase de consolidación inicial cerrada como entregable de planificación. No hubo cambios productivos.
- **Continuación vigente:** MAN-QA-CORRECTIVO-002 en `Tareas_activas_52.md`, que convierte QA-VIS-001–090 en tareas ejecutables y establece fases 0–7.
- **Siguiente tarea operativa:** MAN-CORR-A02 — inspeccionar y corregir el solapamiento sticky/encabezados en móvil/tablet, con respaldo y checkpoint de inicio antes de editar.
