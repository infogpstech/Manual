# Auditoría MAN-SRC-011 — preinstalación, cables sensibles y limpieza

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Verificación del HEAD

| Área | Evidencia actual | Resultado |
|---|---|---|
| M3 — verificación de voltaje | §3.1.6 indica no determinar voltaje por brillo del probador; usar multímetro DC y documentación del vehículo. | Cubierto editorialmente. |
| M5 — cables sensibles | Figura fuente coaxial/fibra en `m5_cable_coaxial_fibra_optica.webp`; advertencias sobre CAN, fibra y coaxial. | Prevención visual presente. |
| M7 — identificación de cables | Lista coaxial, par trenzado, fibra óptica y CAN como conductores que no deben intervenirse. | Complementa M5 sin duplicar su función. |
| M6 — higiene final | §6.4.5 cubre limpieza; §6.5 almacena piezas temporalmente en bandejas/recipientes. | Cubierto; no dejar piezas ni herramientas dentro del vehículo. |
| M7 §7.3 — identificación IGN | Instruye «puntee el cable sospechoso» y comparar ON/START. | Pendiente de validación OEM/modelo; no declarar universal. |
| M1 — aislamiento de batería | No se encontró una instrucción expresa de desconexión en el HEAD. | Confirmar criterio de aislamiento con OEM antes de añadirlo. |

## Decisión

- No se requieren cambios en M3, M5 o M6 para los puntos revisados.
- No se modifica M7 §7.3 en esta actividad, porque falta el procedimiento OEM específico. La prueba de punteo/ON/START permanece como hallazgo para revisión técnica y no debe ampliarse ni presentarse como universal.
- Cualquier instrucción sobre aislamiento de batería, SRS o circuitos de comunicación debe basarse en documentación del fabricante para el modelo exacto.
- La revisión de 23 medios Parte VII y la fuente de figuras existentes queda registrada en las auditorías visuales previas.

MAN-SRC-011 continúa abierta para validación técnica y cierre de trazabilidad restante.
