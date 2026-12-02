# Plan de implementación UX096 — nuevas tareas de contenido, imágenes y navegación

**Repositorio:** infogpstech/Manual  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Base documental:** normas del repositorio y estado del checkpoint consultados el 2026-12-02.  
**Estado:** plan inicial; no autoriza cambios funcionales antes de auditoría específica.

## Objetivo
Registrar y organizar ocho nuevas tareas solicitadas por el usuario, respetando su numeración original (1–6 y 8–9). La implementación se realizará por subtareas verificables, con respaldo, auditoría, comparación inversa, Code Review y pruebas.

## Paquetes de trabajo y dependencias

### UX096-A — imágenes y composición editorial
1. MAN-UX-IMG-HEIGHT-002: inventario global de imágenes, reglas de altura/ancho y excepciones de warning/nota.
2. MAN-UX-IMG-FLOW-003: inspección de orientación, párrafo, orden DOM y colocación lateral o posterior.
3. MAN-UX-IMG-GAPS-001: lista priorizada de recursos visuales faltantes.

Dependencia: completar inventario visual/DOM antes de modificar CSS o mover figuras. No alterar assets ni contenido técnico como parte de una corrección de layout.

### UX096-B — estructura y navegación
4. MAN-UX-STRUCTURE-004: mapa de estructura pedagógica; introducción al principio y glosario al final.
5. MAN-UX-NAV-INDEX-001: mantener sidebar visible en escritorio al volver al índice.

Dependencia: auditar primero el shell global, anchors, estado del sidebar, rutas y TOC. Resolver navegación sin cambiar la estructura hasta tener mapa de impacto.

### UX096-C — presaberes y electrónica automotriz
6. MAN-UX-PRESABERES-BUSCAM-001: conceptos BUS/CAN, HighCam y LowCam.
7. MAN-UX-ELEC-VEHICLE-001: gestión de energía, sensor del polo negativo, IPDM E/R y particularidades por fabricante/modelo.

Dependencia: investigación de documentación oficial y precisión de nomenclatura. «CAM» debe confirmarse frente a «CAN»; HighCam/LowCam no se tratarán como términos universales. Los conceptos se explicarán sin pinouts ni procedimientos de intervención.

### UX096-D — herramientas de diagnóstico
8. MAN-UX-OBD2-TOOLS-001: módulo de multímetro y escáneres OBD-II, Steren SCAN-03/variantes, Torque y EOBD Facile.

Dependencia: verificar variante de adaptador, protocolo, tipo de radio, sistema operativo y documentación de apps antes de escribir pasos de emparejamiento. Separar lectura, registro y borrado de DTC; explicar límites de OBD-II genérico y que borrar códigos no repara averías.

## Secuencia de ejecución
1. Registrar tareas y plan (este documento).
2. Continuar la siguiente tarea previa abierta según checkpoint: revisión cruzada MAN-SRC-011-P / P0 de seguridad y cobertura, sin desbloquear procedimientos OEM no aprobados.
3. Ejecutar auditoría específica de las tareas UX096 por paquete.
4. Investigar fuentes oficiales y registrar fecha, enlace, modelo/año/mercado y alcance.
5. Diseñar propuestas y criterios verificables antes de editar.
6. Crear respaldos exactos de los archivos afectados.
7. Implementar cambios mínimos por paquete; no mezclar tareas.
8. Comparar contra respaldos, Code Review y pruebas estáticas/locales/Pages cuando aplique.
9. Actualizar tareas, Auditoría.md, CHANGESLOGS.md y checkpoint.md después de cada fase/commit.

## Riesgos y controles
- Diagramas eléctricos, BUS/CAN, HighCam/LowCam, IPDM y sensores de batería dependen de fabricante, plataforma, año y mercado. No inferir pines, colores, tensiones o procedimientos.
- El borrado de DTC puede eliminar información diagnóstica y readiness; registrar códigos/datos antes y explicar que no corrige la causa.
- Las reglas globales de imagen pueden romper iconos, logos, QR, reproductores, formularios y diagramas horizontales; mantener excepciones por semántica.
- Reordenar módulos puede romper enlaces profundos, navegación lateral, historial, referencias cruzadas y URLs compartidas.
- La petición de «CAM» se conserva literalmente como término pendiente de aclaración técnica; no corregirla silenciosamente a CAN.

## Criterios globales de aceptación
- Cada tarea tiene auditoría y fuentes trazables.
- Ningún procedimiento eléctrico se publica como universal.
- Todas las imágenes mantienen proporción y contexto; el texto no queda interrumpido.
- Índice, sidebar, enlaces y anchors funcionan en escritorio y móvil.
- Los conceptos técnicos son sencillos pero exactos, con fuente oficial por afirmación.
- Se documentan limitaciones de navegador real, despliegue o compatibilidad cuando no puedan probarse.
