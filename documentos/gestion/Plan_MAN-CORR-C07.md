# Plan — MAN-CORR-C07
- Fecha: 2026-12-08.
- Fase: 3 — M2.
- Rama: `redesign/manual-ux-2026-11-30`.
- Auditoría: `Auditoria_MAN-CORR-C07.md`.
- Checkpoint de inicio: MAN-CP-MAN-CORR-C06-QA-C07-AUDITORIA-151.

## Objetivo
Resolver la trazabilidad o aprobación técnica del bloque «Configuración de instalación estándar» sin eliminar ni alterar instrucciones por suposición.

## Estado y secuencia
1. Revisar la auditoría de fuentes y los párrafos exactos de Parte I ¶318, Parte III ¶213/220 y Parte IV ¶155. **Completado.**
2. Mantener el bloque íntegro en `modulos/modulo2.html`; no aplicar cambios productivos sin decisión. **Completado.**
3. Solicitar/esperar fuente técnica identificable o aprobación escrita para C07-01, C07-02 y C07-03. **Bloqueado por dependencia externa.**
4. Al recibir decisión, crear un alcance atómico por instrucción, respaldar el HTML, registrar auditoría/plan si cambia el alcance, implementar, comparar diff y revisar código.
5. Ejecutar inspección visual proporcional en móvil y escritorio y actualizar Beta, changelog y checkpoint.
6. Si no hay aprobación, conservar el bloque y continuar con la siguiente tarea independiente no bloqueada.

## Restricciones
- No cortar ni eliminar conductores como corrección unilateral; la fuente localizada solo indica aislar los conductores no utilizados.
- No ampliar Parte IV ¶155 más allá del cable del botón de pánico.
- No interpretar longitud adicional de arnés como reserva para futuras expansiones.
- No modificar documentos fuente ni `main`.

## Criterio de cierre
C07 solo puede pasar a IMPLEMENTADA cuando exista decisión técnica trazable y cualquier cambio aprobado supere Code Review e inspección requerida. Hasta entonces permanece AUDITORÍA COMPLETADA / IMPLEMENTACIÓN BLOQUEADA.
