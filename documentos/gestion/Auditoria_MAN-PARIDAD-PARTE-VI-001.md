# Auditoría MAN-PARIDAD-PARTE-VI-001 — criterios de viabilidad del bloqueo remoto

Fecha: 2026-12-06  
Fuente: `Manual Borrador_parte VI.docx`, bloques 8–20 del inventario de paridad.

## Omisión confirmada e integración

M4 no contenía un criterio explícito para separar la viabilidad del servicio de ubicación GPS de la viabilidad de aplicar un bloqueo remoto. Se integró una subsección nueva, «Evaluación de viabilidad del bloqueo remoto», que conserva los criterios de la fuente:

- evaluar arquitectura eléctrica/electrónica, encendido, alimentación, método de inmovilización y documentación específica;
- no improvisar cuando no exista un método comprobado;
- no aplicar bloqueo en sistemas auxiliares de vehículos eléctricos por encima de 36 V ni intervenir alta tensión o propulsión;
- permitir evaluar solo ubicación GPS cuando exista una alimentación auxiliar compatible de 12 a 36 V y pueda obtenerse sin afectar sistemas críticos;
- limitar a ubicación los vehículos de arquitectura avanzada sin método de bloqueo validado;
- detener cortes o derivaciones cuando no haya diagramas o antecedentes fiables.

## Ajuste editorial de seguridad

La fuente menciona conectar directamente a batería como ejemplo para vehículos de alta gama. La versión migrada evita convertirlo en instrucción universal: exige una alimentación autorizada, compatible y protegida, conforme a la documentación del vehículo y del dispositivo. También evita presentar marcas comerciales como una categoría técnica cerrada.

## Verificación

- La sección se inserta antes del apartado de identificación de cables especiales y circuitos sensibles.
- No se agregan pinouts, puntos de conexión ni instrucciones específicas de modelos.
- Pendiente: HTML5, Pages y revisión Beta responsive.
