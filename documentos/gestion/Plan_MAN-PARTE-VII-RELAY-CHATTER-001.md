# Plan de implementación MAN-PARTE-VII-RELAY-CHATTER-001

## Fase 1 — Preparación
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` permanece protegida y no se modifica.
- Archivo objetivo: `modulos/modulo7.html`.
- Respaldo de comparación: blob previo `26dad755f40d03a6dba967e23123c6d09deea433`.
- Alcance: añadir un bloque de diagnóstico junto a la explicación de configuración del relé, dentro de 7.1.

## Fase 2 — Implementación
Añadir:
- síntoma de zumbido/vibración al recibir la señal de bloqueo;
- explicación del ciclo de realimentación cuando la bobina pierde y recupera alimentación por el mismo contacto que conmuta;
- indicación de apagar el sistema antes de revisar conexiones;
- revisión de extremos y terminales solo conforme al diagrama de la configuración real, sin prescribir inversión universal;
- criterios de verificación: conmutación estable, ausencia de zumbido/vibración y calentamiento anormal, y recuperación del funcionamiento al desactivar el bloqueo.

No modificar diagramas, pines, colores, conexiones de otros casos ni procedimientos ajenos al diagnóstico.

## Fase 3 — Revisión
- Comparar el archivo final con el blob de respaldo.
- Confirmar que el diff se limita al bloque nuevo.
- Realizar Code Review focalizado de coherencia con las advertencias y topologías ya existentes en M7.
- Inspección estática manual del HTML y del contexto del nuevo bloque.
- No ejecutar suites automatizadas ni depender de GitHub Actions para aceptar esta migración textual; la validación Beta visual/práctica queda registrada como pendiente.

## Fase 4 — Registro y cierre
Actualizar la tarea activa, `CHANGESLOGS.md` y `checkpoint.md`; eliminar temporales de trabajo y registrar el commit final. Después, continuar con el siguiente candidato real de Parte VII/PDF.
