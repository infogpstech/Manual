# Auditoría MAN-ELECTRICAL-CONTENT-102 — Parte III §2.6–2.8 / configuración de relé (2026-12-05)

- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `15abe160a66fd2fe696dbc106b9c3b9fc254b89e`.
- Fuente: `documentos/fuentes/Manual Borrador_parte III.docx`, párrafos 241–294; artifact de extracción `15933674195`, run `47522657129`.
- Destino revisado: `modulos/modulo7.html`, §7.5 y criterios de intervención documentada.

## Hallazgos de fuente

- La fuente describe un relé de cinco terminales y asigna funciones generales a 30, 87, 87a, 85 y 86.
- En los párrafos 253–261 prescribe una topología concreta: 30/87a en el circuito, puente 30–85, conductor blanco como ignición en 85 y salidas negativas específicas GV300/GV58LAU en 86.
- En los párrafos 268–288 introduce una excepción para Mitsubishi L200 2025 con llave: elimina el puente entre 30 y 85 y requiere alimentación independiente de bobina. El propio texto muestra que la configuración cambia según la arquitectura.
- El bloque no identifica de forma suficiente la revisión exacta del dispositivo/arnés, variante del relé, diagrama OEM del vehículo ni validación del circuito para convertir la topología en instrucción general.

## Contraste con el manual vigente

M7 §7.5 exige seleccionar el método según arquitectura eléctrica, documentación del fabricante y validación técnica específica; establece que no existe procedimiento universal. También prohíbe deducir terminales, polaridad o función por analogía y exige detenerse si el diagrama no identifica inequívocamente el componente.

## Decisión

- No migrar la topología de puente 30–85, asignaciones de conductores ni salida por color/modelo a un procedimiento general.
- No publicar el caso Mitsubishi L200 2025 como ejemplo operativo hasta disponer de documentación OEM exacta y validación técnica de la variante.
- Conservar la explicación documental/no invasiva de M7 §7.5; no duplicar el contenido ni reabrir el trabajo ya cerrado.
- La exclusión es específica del cableado del relé y no bloquea tareas independientes de contenido.

## Verificación

- Cotejo textual de la fuente: completado.
- Contraste con M7 §7.5: completado.
- Cambios productivos: ninguno.
- Pruebas: no aplican; no hubo modificación de código.
- Estado: EXCLUIDO POR DEPENDENCIA OEM/VARIANTE; decisión documentada.


## Auditoría complementaria — discrepancia de publicación en M7 §7.1 (2026-12-06)

- Archivo afectado: `modulos/modulo7.html`, bloque 7.1, líneas aproximadas 88–166 en HEAD auditado.
- Respaldo previo exacto: blob `fe0d8b4822591b8debeb35f95d15a429a4d8b935`.
- Hallazgo: M7 §7.1 mantiene un procedimiento genérico que ordena conectar 30 a ignición, puentear 30–85 y activar por señal negativa en 86. También publica una variante Mitsubishi L200 2025 con instrucciones de inversión de 30/87a y alimentación independiente de bobina, además de figuras asociadas.
- Conflicto: la decisión original LOTE31 excluyó esa topología por falta de identificación suficiente de GPS/arnés/relé y documentación OEM exacta, pero el módulo ya conserva instrucciones equivalentes. §7.5, en cambio, exige validación específica y prohíbe extrapolar terminales o polaridad.
- Riesgo: aplicación de un pinout no verificado, daño eléctrico o activación de bloqueo incompatible con la variante; contradicción editorial dentro del mismo módulo.
- Dependencias: ficha/revisión GPS, arnés, referencia y diagrama del relé, año/motor/versión del vehículo y diagrama de servicio OEM. No disponibles en esta revisión.
- Alcance propuesto: retirar de §7.1 las secuencias de conexión y diagramas operativos no validados; conservar explicación funcional general y remitir a §7.5. No alterar la sección independiente de motocicletas ni los diagramas descriptivos de terminales del relé.
- Calibres/empalmes §2.5: M4 §§4.2–4.3 ya contienen técnicas de empalme, selección de terminal por calibre y criterios de cableado. No trasladar calibre 16/color café ni calibre 22 como asignaciones universales; confirmar especificación de corriente, aislamiento y arnés.
- Estado de auditoría complementaria: hallazgo confirmado; implementación controlada requerida para eliminar la contradicción publicada.


## Resultado de la corrección complementaria (2026-12-06)

- M7 §7.1 commit inicial `a5c148f29a07292711a4c9a4cc9cfae78373017b`; ajuste de enlace a §7.5 commit `7151e761d6c3638423726c67a487f14c15828f8f`.
- Se retiró el pinout operativo genérico, el caso L200 2025 y las figuras de cableado asociadas. Permanecen las definiciones generales de terminales y la sección de motocicletas.
- Revisión focalizada del diff: cambios limitados al bloque de configuración básica y a las figuras operativas del caso no validado.
- Revisión estática del archivo: etiquetas div 32/32, p 63/63, h2 6/6; sin referencias a los tres recursos retirados, sin instrucciones de puente genérico ni menciones L200; anclas internas con destino.
- Registros actualizados: tareas `b56a304afeb94a58ed69b7102f0bbbb210c0d3e4`; Beta `1246c59b6a480df61b292df142bf8d3af0b14cd8`; changelog `84cd373eede5ec125cc858e439e3ebb64ea279c7`.
- **Estado:** corrección documental/estática completada. No equivale a validación OEM, prueba física ni Beta visual desplegada.

## Rectificación de auditoría — preservación de instrucciones fuente (2026-12-06)

La conclusión de excluir y retirar las instrucciones del material publicado fue incorrecta. El cotejo del DOCX fuente completo confirma que los párrafos 250–294 sí contienen la configuración general del relé y la variante Mitsubishi L200 GL 2025, y que incluyen figuras originales asociadas. La auditoría previa identificó correctamente la necesidad de distinguir variantes, pero aplicó una medida editorial equivocada: eliminar contenido fuente en lugar de conservarlo con contexto y advertencias.

La fuente no debe modificarse ni reinterpretarse por una falta de validación externa. La publicación debe preservar el procedimiento que enseña el material original, distinguir el esquema general de la excepción L200 y dejar claro el alcance de cada ejemplo. Las advertencias de seguridad deben añadirse como complemento, sin borrar las instrucciones o sus imágenes.

- Fuente cotejada: documentos/fuentes/Manual Borrador_parte III.docx, párrafos 241–294; texto extraído del DOCX y medios asociados.
- Se confirma la presencia de la secuencia general 30/87a/87/85/86, explicación de funcionamiento, y excepción Mitsubishi L200 GL 2025 con encendido de llave.
- M7 §7.1 restaurado en commit df51741ed3e58fa823e98a2fdeb65ea97b28ed9c.
- Figuras 3–5 referenciadas de nuevo; los recursos ya existían en assets/images/.
- El registro de la tarea queda reabierto para completar el cotejo visual y la migración de otras figuras y procedimientos de M7.
- La revisión de código solo confirma texto, estructura y referencias; no representa validación OEM ni prueba eléctrica.