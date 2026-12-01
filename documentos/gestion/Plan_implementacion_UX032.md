# Plan de implementación UX032 — higiene y limpieza final de la Unidad VI

**Tarea:** MAN-UX-EDT-140  
**Checkpoint de inicio:** MAN-CP-UX-AUD-140  
**Rama:** redesign/manual-ux-2026-11-30  
**Estado:** implementación estática completada; Code Review favorable; navegador real pendiente.

## Objetivo
Completar el contenido de cierre de la Unidad VI incorporando el apartado de higiene y limpieza durante y después de la instalación, sin alterar procedimientos eléctricos ni introducir imágenes de terceros sin licencia confirmada.

## Fuente y correspondencia
- Fuente primaria: `documentos/fuentes/Manual Borrador_parte III.docx`, sección 4.4.
- Cotejo visual: `Manual Borrador.pdf`, página impresa 37.
- Referencia cruzada: `Manual Borrador_parte VII.docx` cita la «Unidad VI, sección 4.4».
- Destino: `modulos/modulo6.html`, cuyo título y contenido corresponden a Desmontaje.

## Auditoría
- M6 contiene tres acordeones 6.1–6.3, cada uno con un panel e ID estable.
- Se añadirá un cuarto acordeón 6.4 dentro de la sección existente, conservando el orden y los paneles previos.
- No se requieren cambios de CSS o JavaScript.
- Respaldo exacto previo de M6: blob SHA `3e1cb5c85845d0cb7c74ae3f41ec55d654949a52`.

## Alcance de implementación
Añadir en 6.4:
1. Higiene personal y uso de guantes cuando corresponda.
2. Protección de asientos, alfombras, paneles y superficies delicadas.
3. Organización de herramientas y piezas; evitar colocar elementos sobre superficies que puedan dañarse.
4. Evitar alimentos/bebidas y retirar residuos durante el trabajo.
5. Inspección y limpieza final antes de la entrega, incluyendo tablero, puertas, asientos, alfombras, consola y zonas desmontadas.
6. Retirar cintas, adhesivos y protectores temporales; usar productos adecuados y entregar el vehículo limpio y ordenado.

## Restricciones
- No inventar instrucciones de limpieza no contenidas en la fuente.
- No añadir productos químicos específicos ni métodos que puedan dañar acabados.
- No reutilizar la imagen comparativa coaxial/fibra con marca de agua Teachoo sin licencia confirmada.
- No modificar otros módulos, CSS o JavaScript.

## Pruebas y aceptación
- Parseo HTML sin errores.
- Cuatro acordeones y cuatro paneles; IDs únicos y asociación correcta.
- Se conservan los tres paneles existentes y el resto del documento.
- Diff limitado al nuevo apartado y documentación de gestión.
- Code Review favorable; prueba de navegador real queda declarada por separado si no puede ejecutarse.


## Resultado de implementación — MAN-CP-UX-AUD-141
- Se añadió el acordeón 6.4 con el contenido de fuente, sin imágenes ni productos de limpieza específicos.
- Pruebas estáticas: {"accordionCount":4,"panelCount":4,"ids":["m6-herramientas-desmontaje","m6-procedimiento-general-desmonte","m6-prevencion-danos-esteticos","m6-higiene-limpieza"],"mainCount":1,"closingMainCount":1,"insertedOnce":true,"priorContentPreserved":true,"requiredPhrases":true}.
- Code Review: favorable; diff funcional limitado a 6.4.
- Comparación con respaldo exacto: 6.1–6.3 y contenido restante preservados.
- Pendiente: prueba real en navegador, teclado y viewport móvil cuando exista entorno autorizado.
