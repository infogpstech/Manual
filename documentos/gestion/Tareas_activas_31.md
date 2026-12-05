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


## MAN-UX-005 — inspección final de ocho figuras pendientes
- **Estado:** inspección visual completada; una duplicación contextual retirada de M4.
- **Evidencia:** capturas Chromium run 47325866054, M3/M4/M7 en 1366/390 px.
- M3 exterior _21/_22: correctas; en móvil el segundo recurso se alcanza mediante scroll horizontal anunciado y región enfocable.
- M4 empalmes _3/_6 y terminales _4/_7: correctas y en contexto.
- M4 terminales _2 y M7 relé _4 son el mismo blob; la imagen es un ejemplo de conexión L200 2025. Se elimina la referencia genérica en M4 y se conserva en M7.
- **Siguiente:** confirmar diff inverso, QA de regresión y cierre de 79/79 figuras técnicas.


## MAN-UX-PERIPHERALS-PARTVII-001 — cierre QA
- **Estado:** implementación, Code Review estático y QA automatizado completados.
- Auditoría: `Auditoria_MAN-UX-PERIPHERALS-PARTVII-001-QA.md`.
- Run 47332026121 SUCCESS: visual responsive 83/83 PASS; M4 productivo a 390/768/1366 px sin overflow, imágenes rotas, alt ausentes ni errores JS; navegación/teclado PASS.
- axe-core: cero violaciones; M4 sin incomplete. Resultado global REVIEW por incomplete externos en otros módulos; accesibilidad global no se cierra.
- Pages run 47332023819 SUCCESS.
- Siguiente: continuar MAN-UX-INTRO-IMG-001, iniciando cotejo de la introducción y figuras de Parte I con DOCX/PDF y M1; no repetir las subtareas de presaberes ya completadas.


## MAN-UX-M6-VISUAL-003 — inspección de figuras Parte III para M6
- **Estado:** auditoría preliminar; incorporación bloqueada por verificación de derechos/procedencia y contexto individual.
- M6 contiene una imagen informativa (herramientas plásticas para desmontaje) y un icono decorativo de advertencia.
- Parte III image25–42 se describe en la matriz como conectores, herramientas plásticas, paneles, arneses y secuencias de desmontaje; es candidata a cubrir una brecha visual, pero la matriz no asigna cada archivo a un subtítulo exacto de M6.
- Próximo: recuperar originales y mapa DOCX, inspeccionar uno por uno, confirmar licencia/autoría y correspondencia técnica. Excluir diagramas de circuitos/cableado sin aprobación OEM.
- No se modificó HTML ni assets. Auditoría: `Auditoria_MAN-UX-M6-VISUAL-003.md`.
