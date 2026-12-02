# Plan UX099 — resolución de secuencia pedagógica MAN-UX-STRUCTURE-004

**Fecha:** 2026-12-02  
**Tarea:** MAN-UX-STRUCTURE-004  
**Rama:** `redesign/manual-ux-2026-11-30`

## Objetivo
Resolver la secuencia didáctica sin romper los identificadores públicos de M1–M10, los enlaces profundos, el índice ni las referencias cruzadas.

## Evidencia auditada
- M1: introducción y presaberes.
- M2: sistemas GPS, equipos y periféricos.
- M3: preparación, herramientas/materiales, recepción, inspección y orden de trabajo.
- M4: arnés, tendido, fijación, instalación, verificación y reinstalación de paneles.
- M5: seguridad y herramientas, con fichas de uso/precauciones.
- M6: desmontaje/desinstalación y reactivación.
- M7: señales y relés; contiene una referencia explícita a M9 para vehículos no convencionales.
- M8: configuración, diagnóstico y reclamos.
- M9: casos especiales y factibilidad.
- M10: fabricantes, glosario y control documental.
- `navigation.js` genera el índice en orden numérico M1–M10 y asigna anchors dinámicos a los acordeones.

## Evaluación pedagógica
La secuencia existente es funcionalmente coherente en sus dependencias principales: presaberes → equipos → preparación/recepción → instalación y cableado → referencia ampliada de seguridad/herramientas → desmontaje/reactivación → señales/relés → diagnóstico → casos especiales → fabricantes/glosario. M3 ya introduce preparación de herramientas antes de M4; M5 funciona como referencia ampliada, por lo que su posición posterior no demuestra por sí sola una dependencia rota.

## Decisión de alcance
No renumerar ni mover físicamente M1–M10 en esta fase. Los nombres de archivo, encabezados numerados, enlaces de retorno, anchors generados, referencias cruzadas y enlaces externos pueden depender de los números actuales. Un cambio de orden requeriría migración coordinada y validación de todos esos identificadores; la auditoría disponible no demuestra que sea necesario.

Se mantiene el glosario en M10 §10.4 antes del control documental §10.5. La introducción permanece en M1 al inicio del recorrido. La referencia M7→M9 se conserva.

## Requisitos para la siguiente fase
1. Mantener M1–M10 como identificadores estables.
2. Si se aprueba una reorganización, definir primero un mapa de equivalencias archivo antiguo/nuevo, número, título, anchors y enlaces.
3. Ejecutar pruebas automáticas de enlaces internos, IDs, anchors, retorno al índice y TOC antes y después.
4. Probar navegación directa, sidebar, teclado, hash y viewport real.
5. No alterar procedimientos técnicos ni el orden interno de pasos operativos por motivos puramente editoriales.

## Resultado de esta fase
Auditoría estructural y dependencias estáticas revisadas. Se propone conservar la secuencia numerada actual y no realizar una migración destructiva sin una decisión editorial explícita. QA de navegador real permanece pendiente.
