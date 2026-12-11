# Auditoría — MAN-M4-CHECKLIST-POSTINSTALL-001

## Alcance
- Rama: `redesign/manual-ux-2026-11-30`
- Archivo: `modulos/modulo4.html`
- Sección: `4.3.1. Checklist único de verificación post-instalación`
- Restricción: no modificar otros módulos ni la rama protegida `main`.

## Estado auditado
La sección está dentro de `#m4-verificacion-entrega` y contiene cinco grupos: pruebas manuales; dispositivo, componentes y puesta en marcha; recorrido y protección del arnés; reinstalación e inspección de paneles; orden e higiene. La estructura utiliza listas `ul.post-install-checklist` y no requiere cambios de estilos ni JavaScript para esta tarea.

## Hallazgos

| ID | Ubicación | Hallazgo | Dependencia / impacto |
|---|---|---|---|
| H-01 | Pruebas manuales | «documentación del modelo» no identifica el punto de alimentación ni el método de comprobación. | Puede producir verificaciones inconsistentes; debe referirse al catálogo de cortes de GPSpedia y al probador o multímetro. |
| H-02 | Pruebas manuales | «personal o plataforma autorizada» y «servicio correcto» no identifican al responsable ni los datos que deben coincidir. | Debe nombrar a la Central de Monitoreo y la asociación con cliente y vehículo de la Orden de Trabajo. |
| H-03 | Pruebas manuales | Bloqueo condicionado a un «procedimiento específico autorizado» sin indicar una comprobación concreta. | La prueba debe realizarse con el vehículo completamente estacionado y coordinada con el oficial de la Central de Monitoreo; nunca en movimiento. |
| H-04 | Dispositivo | «procedimiento aprobado» es una autorreferencia sin criterio observable. | Sustituir por criterios físicos de ubicación: zona oculta, fijación firme y acceso para mantenimiento. |
| H-05 | Dispositivo | La protección de paneles no explicita la separación de airbags, módulos de seguridad y elementos móviles. | Riesgo de interferencia con sistemas de seguridad. |
| H-06 | Dispositivo | «cuando el procedimiento del modelo lo indique» no permite identificar el caso de aplicación. | Expresar directamente el criterio de conexión segura y la condición específica de vehículos con electrónica sensible. |
| H-07 | Arnés | «cuando el diseño lo permite» introduce una condición subjetiva para el tendido. | Definir un resultado verificable: seguir rutas de ramales originales sin forzar el cableado ni interferir con mecanismos. |
| H-08 | Paneles | Se solapan los puntos sobre encaje, separaciones, piezas flojas, movimientos, ruidos y vibraciones. | Consolidar criterios de ajuste y ausencia de ruidos sin perder la inspección estética ni la comprobación de recorridos. |
| H-09 | Paneles | Reconexión de conectores y operatividad de componentes desconectados describen parcialmente la misma comprobación. | Unificar en un solo punto que exija reconectar y comprobar los sistemas afectados. |
| H-10 | Orden e higiene | La comprobación remite a «sección 4.2» en lugar de describir el resultado final. | Redactar el criterio directamente, sin referencia circular. |

## Criterios de implementación
1. Mantener los cinco grupos del checklist y los controles técnicos que no sean redundantes.
2. Conservar la comprobación GNSS existente: es distinta de confirmar que el equipo transmite datos.
3. Usar «Central de Monitoreo», «Orden de Trabajo» y «catálogo de cortes de GPSpedia».
4. Aplicar condiciones de aplicabilidad solo a funciones incluidas en la Orden de Trabajo; no utilizar expresiones abiertas como «cuando exista un procedimiento».
5. No modificar el contenido de 4.3.2–4.3.5, estilos globales, scripts ni otros módulos.
6. Comparar el archivo final con el respaldo y revisar estructura HTML, contenido de 4.3.1 y conservación íntegra del contenido fuera del bloque objetivo.

## Tarea ejecutable
Actualizar únicamente el bloque identificado por `id="m4-checklist-postinstalacion"` en `modulos/modulo4.html`, consolidando redundancias y haciendo observables todos los criterios. Registrar respaldo, validación y commit en `CHANGESLOGS.md`.

## Cotejo con la fuente original
Se revisó el apartado 8.8 «Verificación Post Instalación» de `documentos/fuentes/manual/manual.html` (páginas 101–102 del manual fuente). Se conservaron sus criterios de instalación oculta y asegurada, protección de componentes, sujeción del cableado, fijaciones, integridad de paneles, ausencia de vibraciones, funcionamiento de componentes reconectados y limpieza. Los puntos coincidentes se consolidaron sin eliminar sus comprobaciones. La verificación GNSS que ya existía en la versión web se mantuvo como control adicional, pues no duplica la comprobación de transmisión de datos.
