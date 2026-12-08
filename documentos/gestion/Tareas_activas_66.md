# Registro de tareas activas — continuación 66

## MAN-CORR-C06 — completar fidelidad de contenido de periféricos M2 y revisar CAN/BCM

- Fecha: 2026-12-08.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Prioridad: media.
- Rama: redesign/manual-ux-2026-11-30.
- Base protegida: main — NO MODIFICAR.
- Estado: AUDITORÍA Y PLAN COMPLETADOS; implementación pendiente.
- Checkpoint de inicio: MAN-CP-MAN-CORR-C06-INICIO-149.

### Requisitos iniciales
- Completar fidelidad de los detalles fuente de antena, micrófono MICP/AGND, aislamiento, preparación/alimentación del parlante y condiciones del sensor de temperatura.
- Revisar las afirmaciones CAN/BCM añadidas sin trazabilidad directa.

### Requisitos derivados de auditoría
- Antena: especificar GV310LAU, recomendación condicionada GV300W en baja cobertura GNSS/redes limitadas como 2G; conector tipo F roscado; no forzar ni doblar excesivamente; no cortar/modificar/extender cable; antena y GPS no deben ocultarse juntos.
- Micrófono: compatibilidad GV300W/GV310LAU; rojo→pin 1 MICP; dorado→pin 2 AGND, cable gris con línea negra; conductores esmaltados con puntas estañadas; soldadura recomendada, aislamiento individual con termorretráctil/cinta; cola de rata como alternativa si no se puede soldar.
- Confidencialidad micrófono: ajustar texto al alcance fuente y norma repositorio; únicamente titular del contrato, conversación privada y sin terceros; no añadir representante autorizado ni normativa aplicable.
- Parlante: rojo positivo, negro GND; señales blanco→pin 9 morado, azul→pin 10 morado/línea negra; derivación de alimentación desde arnés GPS recomendada; soldadura de señales de audio recomendada; fijación en soporte metálico fijo.
- Buzzer: conforme; no modificar.
- Temperatura: la integración requiere módulo adicional; módulo/sensor deben configurarse y asociarse al GPS. No inventar conexión de arnés porque la fuente no la define.
- Nivel combustible: conforme; no añadir pinout/calibración.
- CAN/LIN/BCM: conservar como pendiente de aprobación/fuente técnica; no cambiar ni presentar como contenido fuente validado.

### Archivos
- modulos/modulo2.html.
- Auditoría: Auditoria_MAN-CORR-C06.md.
- Plan: Plan_MAN-CORR-C06.md.

### Criterios de aceptación
1. Cada afirmación corregida está trazada a los párrafos fuente indicados.
2. No se modifican asignaciones fuera de las explícitas de fuente ni se inventan procedimientos.
3. El texto de micrófono no introduce requisitos legales/autorizaciones no presentes en fuente.
4. Las 14 figuras y seis galerías siguen presentes, con alt y proporción intactos.
5. El bloque CAN/BCM queda señalado para aprobación y no se edita sin decisión.
6. Diff acotado, respaldo exacto, Code Review y QA responsive M2 PASS.

### Siguiente tarea
MAN-CORR-C07 — rastrear fuente/aprobación del bloque de configuración estándar sin fuente localizada.
