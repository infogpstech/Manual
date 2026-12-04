# Tareas activas — continuación 31

Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
Base protegida: main (NO MODIFICAR).  
Fecha: 2026-12-04.

## MAN-UX-RECEPTION-IMG-009 — matriz visual de Parte II
- **Estado:** matriz de 33 medios inspeccionada y mapeada; privacidad de image11 pendiente.
- **Auditoría:** `Auditoria_MAN-UX-RECEPTION-IMG-009-MATRIZ-002.md`.
- **Plan:** `Plan_MAN-UX-RECEPTION-IMG-009-CIERRE-002.md`.
- Correspondencias principales: herramientas M5; recepción, formularios, inspección y funciones M3; relé M7.
- Duplicados exactos: image12/image13, image27/image29 e image28/image30.
- WMF/EMF/WDP convertidos solo en copias de trabajo; no se versionan conversiones.
- **Bloqueo:** image11.jpeg y `m1_inspeccion_de_vehiculo_4.png` muestran nombre, identificación, teléfonos y dirección. Los valores parecen ficticios, pero no hay confirmación del responsable. No redistribuir ni cerrar la privacidad hasta confirmación o anonimización autorizada.
- No se identificó necesidad de insertar medios adicionales ni de duplicar recursos.

## MAN-BETA-M3-RECEPCION-001
- Checklist específico añadido en `Pruebas_Beta_Manual.md`.
- QA automatizado del código M3: run 47323769935 SUCCESS; responsive 71/71, navegación/teclado 129/129, axe 0 violaciones y M3 sin incomplete en 390/1366.
- Pages para commit documental actual `d8eec85cc569cca07ae164ae1212b079be44ee7c`: run 47324221952 SUCCESS.
- **Beta física/lector de pantalla:** pendiente; no simulada.

## Próximo trabajo de implementación
- Continuar con `MAN-UX-INTRO-IMG-001` y sus dependencias de cobertura global de medios, evitando repetir la matriz de Parte II.
- Mantener las pruebas Beta físicas para después de agotar tareas de implementación, según el registro global.


## MAN-CP-MAN-REPAIR-TREE-001
- **Estado:** restauración aplicada; QA de regresión pendiente.
- Se restauran los dos cambios funcionales que el árbol de los commits documentales había omitido: `role="group"` en M3 y recomendación de batería en M4.
- La rama queda preservada en HEAD actual; el siguiente commit debe basarse en el árbol del padre inmediato.
