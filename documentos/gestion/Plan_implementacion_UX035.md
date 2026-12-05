# Plan UX035 — matriz de cobertura de requisitos generales de instalación

**Tarea:** MAN-SRC-097  
**Checkpoint de inicio:** MAN-CP-UX-AUD-145  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 61e044a6d996bdbc9e180cd4f7169448138fdc69  
**Estado:** auditoría estructural completada; matriz y propuesta editorial en elaboración.

## Objetivo
Mapear los 13 grupos de requisitos de la Parte VII, sección 7, contra los módulos actuales M1–M10. Diferenciar la enseñanza técnica que corresponde a cada módulo del control de aceptación al finalizar el servicio. Evitar un segundo checklist que duplique el apartado 8.8 «Verificación Post Instalación».

## Alcance de auditoría
- Fuente: Manual Borrador_parte VII.docx, sección 7, sección 8.8 y sección 8.9.
- Web: modulos/modulo1.html a modulos/modulo10.html; encabezados H1–H4 y acordeones.
- Archivos de registro: Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_3.md, checkpoint.md, CHANGESLOGS.md y Consolidacion_prioridades_UX.md.

## Criterios
1. La cobertura se clasifica como completa, parcial o ausente según exista contenido identificable y suficiente, no por la mera presencia de una palabra clave.
2. El contenido didáctico se mantiene en el módulo temático correspondiente.
3. El 8.8 permanece como checklist operativo final, sin copiar sus casillas a cada módulo.
4. El 8.9 se trata como criterio general de aceptación que complementa la cobertura temática; se debe evitar reproducirlo como una segunda lista de control.
5. Todo contenido dependiente de pinout, OEM, privacidad, bloqueo o arquitectura especial requiere aprobación correspondiente.

## Restricciones
No modificar HTML en esta fase. No publicar nuevos procedimientos técnicos ni crear listas redundantes. La matriz y propuesta editorial se documentarán primero para revisión.


## Resultado de la matriz (MAN-CP-UX-AUD-146)
La matriz completa está en `documentos/gestion/Matriz_requisitos_instalacion_UX035.md`. Se mapearon los 13 grupos de la sección 7 a M1–M10: 11 parciales, 2 insuficientes (instalación GPS y antena); relés/bloqueo tiene contenido específico, sujeto a validación técnica/OEM.

### Decisión sobre checklist
La fuente 8.8 tiene cinco bloques y no existe una copia completa equivalente en los módulos. M4 sección 20 actualmente contiene únicamente tres fotografías de certificación. Se recomienda incorporar 8.8 una sola vez en M4 sección 20, conservando sus cinco bloques; no copiar casillas a M3/M6/M8. La sección 8.9 se utilizará como fuente de criterios para completar contenido temático, no como segunda lista de control. M3 conserva documentación; M6 limpieza; M8 diagnóstico; M5 seguridad; M7 señales/relés; M9/M10 casos especiales.

### Estado
- Auditoría y matriz documental: completadas.
- Cambios HTML: ninguno.
- Pendiente: aprobación editorial del emplazamiento del checklist y validaciones técnicas/OEM para antenas, periféricos, relés/bloqueos y vehículos especiales.
- Limitación: no se realizó inspección visual exhaustiva de todos los medios ni validación OEM.
