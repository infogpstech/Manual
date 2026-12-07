# Registro de tareas activas — continuación 47

## MAN-QA-VISUAL-FUNCIONAL-002 — auditoría visual comparativa por módulos
- **Rama:** redesign/manual-ux-2026-11-30.
- **Fase:** auditoría observacional y comparación visual renderizada; no modificar ni corregir código, contenido, estilos, imágenes o estructura.
- **Auditoría única:** documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md.
- **Normas:** documentos/gestion/NORMAS_DESARROLLO.md y documentos/gestion/Normas_repositorio.md.

### Estado
- **M1–M8: CERRADOS** mediante QA-VIS-055, 070, 072, 073, 074, 075, 076 y 077.
- **M9: CERRADO — QA-VIS-078.** Casos especiales, vehículos restringidos, desinstalación y reactivación.

### Fuentes y alcance M9
- **Web:** modulos/modulo9.html.
- **Word:** Manual Borrador_parte VI.docx, párrs.23–75 (vehículos especiales/restricciones); Manual Borrador_parte VII.docx, párrs.555–721 (desinstalación/reactivación).
- **PDF/HTML relacionado:** índices 100–108 ya renderizados en M6; reutilizar evidencia QA-VIS-075 para §§9.4–9.5.
- **Viewports mínimos:** 360, 390, 768 y 1366 px; expandir todos los acordeones.

### Contenido a cotejar
1. Vehículos híbridos/eléctricos, alto voltaje, Push Start/Smart Key, camiones, autobuses, refrigerados, motocicletas y vehículos de alta gama.
2. Lista de modelos con restricción de bloqueo: Chevrolet Tahoe/Silverado/Suburban; Ford Ranger, Expedition, Everest y series F; Mazda CX-9/CX-90; Chery Tiggo 9 Hybrid; Deepal S05.
3. Caso 9.2 de interferencia por parabrisas térmicos/malla metálica; verificar si contiene desarrollo real o solo encabezado.
4. Desinstalación del dispositivo GPS y restauración de circuitos.
5. Reactivación después de un mes o más, reprogramación y sustitución por unidad REC.
6. Duplicación e inconsistencias entre M6 §§6.6–6.7 y M9 §§9.4–9.5.
7. Método de localización por botón de pánico: comprobar si M9 explica seguir el cable hasta el arnés o solo lo menciona como ayuda.

### Próximos pasos
1. Inspeccionar modulos/modulo9.html, CSS, acordeones, imágenes y navegación.
2. Renderizar Word Parte VI párrs.23–75 y Parte VII párrs.555–721; mapear páginas exactas.
3. Reutilizar como fuente PDF la evidencia M6 de índices100–108 y cotejar con M9.
4. Capturar M9 web a 360, 390, 768 y 1366 px; comprobar overflow, imágenes rotas/alt, escala, orden, recortes y sticky.
5. Confirmar trazabilidad de la lista de modelos y advertencias de alto voltaje.
6. Determinar si 9.2 es un contenido incompleto y si 9.4/9.5 deben consolidarse con M6 o conservarse como procedimientos específicos de casos especiales.
7. Registrar hallazgos con IDs únicos, actualizar Beta/changelog/checkpoint y continuar.

### Restricciones
- No generalizar restricciones de un año/versión a toda una línea de vehículos.
- No intervenir sistemas de alto voltaje.
- No corregir durante la auditoría observacional.
- No modificar main.
