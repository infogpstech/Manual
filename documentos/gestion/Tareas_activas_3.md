# Tareas activas — continuación 3

Continúa Tareas_activas.md y Tareas_activas_2.md. Se crea esta continuación porque Tareas_activas_2.md se encuentra en 9,905 caracteres y los siguientes registros excederían el límite de 10,000 caracteres. No sustituye registros anteriores.

## MAN-GOV-001 — coherencia de normas, README y tareas
- **Estado:** revisión documental realizada.
- **Normas:** leídos completamente NORMAS_DESARROLLO.md, Normas_repositorio.md y README.txt.
- **Regla aplicada:** no modificar HTML/CSS/JS ni fuentes mientras la auditoría siga abierta. Solo se actualizan documentos de gestión y evidencia.
- **Rutas:** Normas_repositorio.md referencia documentacion/; el repositorio utiliza documentos/gestion/. Registrar para normalización futura; no modificar normas ahora.
- **Checkpoint:** había 31 registros; MAN-CP-SRC2-005 fue archivado íntegro en checkpoint_historico.md y checkpoint.md mantiene 30 registros.
- **README:** todas las casillas de las 18 secciones están marcadas [x], pero el cotejo demuestra brechas. En especial, M5 no desarrolla multímetro ni kit logístico; M8 tiene solo dos filas; desinstalación/reactivación no tienen flujo completo; no hay pruebas responsive reales documentadas. Las casillas no acreditan aceptación.
- **Investigación externa:** no hay herramienta de búsqueda web disponible en esta sesión; no inventar fuentes. Las validaciones OEM requieren fichas oficiales o aprobación técnica.
- **Acciones:** revisar cada checkbox del README contra contenido real y evidencia de prueba; mantener una lista de discrepancias; solo corregir README después de cerrar la auditoría.

## MAN-SRC-011-H — auditoría de Partes I–VI
- **Estado:** en curso; Partes I–II iniciadas, Parte VII revisada extensamente.
- **Siguiente bloque:** Parte II–III: recepción del vehículo, OT/formularios, inspección interior/exterior, procedimiento de encendido, testigos, funcionalidad y comunicación con cliente.
- **Alcance:** revisar cada párrafo, encabezado, tabla, formulario, imagen, pie y numeración; contrastar con M3 y M5; registrar página PDF y línea DOCX cuando estén disponibles.
- **Bloqueos técnicos:** desconexión de batería, identificación de señales, relay/bloqueo, circuito de combustible/ignición, CAN/SRS/HV y procedimientos de medición requieren validación OEM; no ejecutar cambios basados en inferencia.
- **Pruebas visuales:** navegador real móvil/escritorio y consola de errores siguen pendientes; no afirmar validación visual.



### MAN-SRC-011-I — recepción, formularios e inspección (avance)
- **Estado:** cotejadas Parte II líneas 133–168 y Parte III líneas 1–86 con M3; páginas PDF 30, 32 y 37 localizadas.
- **Brechas:** M3 no contiene número de contacto, formulario ControlCar ni higiene/limpieza; numeración del procedimiento difiere de la fuente; falta selector P para automática y modo READY híbrido/EV; el término «tacómetro» está usado como voltímetro; el brillo del probador se presenta como orientación de voltaje.
- **Seguridad:** no universalizar mantener batería conectada; prevalece procedimiento OEM para SRS/HV. No identificar coaxial/fibra/SRS por color o tacto.
- **Imágenes:** M3 tiene 22 imágenes y dos sin alt; imagen21 es un conjunto de dos relés con ratings distintos, imagen22 un diagrama coaxial/fibra. Inspección visual inicial hecha; validación técnica y relación con fuente pendientes.
- **Siguiente:** inspeccionar los medios restantes de Partes II–III y continuar con el cotejo de preinstalación/arnés/relay en Partes III–VI.


### MAN-SRC-011-J — desmontaje, arnés y relé (avance)
- **Estado:** cotejadas Parte III líneas 87–169 contra M4, M6 y M7.
- **Brechas:** M6 no cubre todas las precauciones de desmontaje; M4 cubre parcialmente arnés/tendido; M7 mantiene contradicciones de relé.
- **Riesgos críticos:** pin 85 definido como masa y luego puenteado a pin 30; L200 2025 indica «no puente 30–86» pero la configuración previa usa 30–85; corte puede apagar vehículo si está encendido; ubicaciones por zona no son universales; calibres 16/22 y color café requieren validación por corriente/modelo.
- **Pendientes:** inspeccionar diagramas de relé y las imágenes del arnés; validar polaridad de bobina y diodo/resistencia del relé, esquema L200 2025 y norma de calibres; no cambiar M4/M6/M7 hasta aprobación técnica.