# Auditoría — MAN-WORD-MIGRATION-002 lotes Partes V–VI: métodos de apagado remoto

- Fecha: 2026-12-03.
- Rama: `redesign/manual-ux-2026-11-30`.
- Fuentes: `Manual Borrador_parte V.docx` y `Manual Borrador_parte VI.docx` (extracción del workflow 47132772301).
- Archivo productivo comparado: `modulos/modulo7.html`, sección 7.5 «Métodos de Apagado Remoto: Criterios y Restricciones».

## Hallazgos de paridad
- Parte V contiene procedimientos de señal directa al botón Push Start (señal única, doble y positiva), activación mediante relé, y corte a bomba de combustible.
- Parte VI contiene cortes de bobina/CDI en motocicletas y condiciones de vehículos no aptos para bloqueo.
- Los procedimientos dependen de arquitectura eléctrica, año/modelo, tipo de señal, configuración del relay y del circuito de control. La fuente también advierte sobre motores turbodiésel, sistemas LPG, testigos de avería y tiempos variables de apagado.
- M7 §7.5 ya presenta los criterios generales: no existe método universal; no intervenir Push Start, bomba, ignición o motocicletas sin diagrama del fabricante y validación técnica; no detener vehículos en movimiento; detener intervención si no se identifica inequívocamente el circuito o afecta sistemas de seguridad.

## Decisión
No migrar los pasos específicos de corte de combustible, señal positiva/negativa del botón, pines de relay ni corte CDI a un manual general. La fuente no define una configuración universal y los errores pueden producir apagado inesperado, fallas electrónicas o intervención de un circuito no compatible.

La referencia a ZNA Rich 6/Rich 7 y los esquemas de pines solo podrán publicarse en un procedimiento específico si se confirma modelo, año, variante, diagrama y autorización técnica. No convertir el tiempo de apagado de 30 segundos a 3 minutos en una regla general.

## Estado
- M7 §7.5: cobertura general de seguridad PASS por revisión estática; no se añaden pasos de corte.
- Lotes V–VI: auditados y bloqueados para migración general hasta disponer de procedimientos aprobados por modelo.
- No se modificó contenido productivo.
