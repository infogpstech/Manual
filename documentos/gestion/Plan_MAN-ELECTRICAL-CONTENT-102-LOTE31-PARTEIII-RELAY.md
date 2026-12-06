# Plan MAN-ELECTRICAL-CONTENT-102 — Parte III §2.6–2.8 / configuración de relé

1. Mantener el bloque de fuente fuera del procedimiento general mientras no exista ficha técnica del GPS/arnés y diagrama OEM de la variante del vehículo.
2. Solicitar para una futura validación: modelo y revisión GPS, arnés exacto, referencia del relé, año/motor/versión del vehículo y esquema de servicio oficial.
3. Revisar conjuntamente las asignaciones de 30/87/87a/85/86 y la topología de activación; no validar un terminal por color o por ejemplo de otro vehículo.
4. Si se recibe evidencia suficiente, crear tarea atómica con responsable técnico y revisión de seguridad antes de redactar un procedimiento específico.
5. Mientras tanto, conservar M7 §7.5 como criterio vigente y continuar con contenido independiente no condicionado por OEM.

Estado: decisión de exclusión completada; no se requieren cambios productivos.


## Complemento de implementación — coherencia M7 §7.1/§7.5 (2026-12-06)

1. Respaldar M7 mediante su blob previo `fe0d8b4822591b8debeb35f95d15a429a4d8b935`.
2. Sustituir en §7.1 el procedimiento de conexión genérico (30/85/86/87/87a) por una explicación funcional no operativa y remisión a §7.5.
3. Retirar las instrucciones particulares de Mitsubishi L200 2025 y las figuras 3–5 que muestran cableado/configuración no validada; conservar imágenes descriptivas del relé/terminales y el contenido independiente de motocicletas.
4. No modificar asignaciones de calibres o colores: M4 §4.2–4.3 cubre el criterio general de empalmes/terminales; calibre 16/color café y calibre 22 permanecen ejemplos de la fuente, no reglas universales.
5. Comparar el diff con el respaldo; revisar estructura HTML del bloque y verificar que no queden referencias huérfanas a figuras retiradas.
6. Code Review estático focalizado. No declarar validación OEM, prueba física ni Beta real.
7. Estado complementario: implementación y revisión local pendientes; la exclusión original del caso L200 se mantiene.

## Cierre de implementación complementaria (2026-12-06)

1. Respaldo M7 previo: `fe0d8b4822591b8debeb35f95d15a429a4d8b935` — registrado.
2. Sustitución del procedimiento genérico por explicación funcional y remisión a §7.5: completada.
3. Retiro del caso L200 2025 y figuras de cableado no validadas: completado.
4. Conservación de descripción general de terminales y apartado independiente de motocicletas: verificada.
5. Diff focalizado y revisión estática de estructura/anclas/recursos: PASS.
6. Registros de tareas, Beta, changelog, auditoría y checkpoints: actualizados.
7. **Estado:** COMPLETADA la corrección documental. Validación OEM, Beta visual desplegada y prueba física no realizadas y no declaradas.

## Rectificación por cotejo obligatorio con fuente primaria (2026-12-06)

La decisión de retirar el procedimiento general, la variante Mitsubishi L200 GL 2025 y las figuras 3–5 fue incorrecta. La fuente primaria documentos/fuentes/Manual Borrador_parte III.docx contiene expresamente los párrafos 250–294 y las figuras asociadas (image47, image51 y image52 en el DOCX). La presencia de esas instrucciones en la fuente es motivo para conservarlas y migrarlas; no corresponde suprimirlas por una decisión editorial unilateral.

- Corrección productiva: M7 §7.1 restituido en commit df51741ed3e58fa823e98a2fdeb65ea97b28ed9c.
- Se repuso la configuración general con sus cinco terminales, la explicación del cambio 30–87a / 30–87 y la variante especial de Mitsubishi L200 GL 2025 con encendido de llave.
- Se reinsertaron las referencias a m2_configuracion_del_relee_3.png, _4.png y _5.png; los tres recursos existen en assets/images/ y no se recrearon.
- Se conserva la advertencia de no extrapolar la configuración particular a otras versiones y de no activar cortes con el vehículo en movimiento. Las advertencias complementan el contenido fuente; no sustituyen ni eliminan sus instrucciones.
- Estado: restitución del contenido y de las tres referencias visuales completada. La tarea global de imágenes y procedimientos visuales de M7 continúa ABIERTA. Pendiente cotejar e incorporar las figuras fuente faltantes sobre relés/fusibles de bomba, ignición, señales de botones, Kill Switch/ahogador, corte de arranque, BCM y demás métodos de corte; cada figura debe conservar su contexto de modelo/variante y pie explicativo.
- No declarar validación eléctrica/OEM ni prueba Beta física.