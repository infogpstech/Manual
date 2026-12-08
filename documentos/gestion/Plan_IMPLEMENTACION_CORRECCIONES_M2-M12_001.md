# Plan de implementación — correcciones M2–M12

- Fecha: 2026-12-08.
- Fase: implementación.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main` (no modificar).
- HEAD de inicio: `4081b2173a6ef62b69996bc0fb11afa302b8dc04`.
- Prioridad: M2 → M3 → M4 → M5 → M6 → M7 → M8 → M9 → M10 → M11 → M12.
- Regla visual obligatoria: el orden de lectura, secuencia y posición relativa de cada imagen/diagrama debe reproducir la fuente PDF/Word o `manual.html`. En móvil puede adaptarse el tamaño y el apilado, pero no invertir ni alterar el orden fuente.
- Verificación: inspección manual del HTML/CSS/JS y recursos afectados, comparación del diff con el respaldo exacto y revisión visual focalizada cuando el entorno lo permita. No ejecutar suites largas ni depender de GitHub Actions para continuar.

## Criterios comunes por corrección

1. Identificar el hallazgo/tarea y la ubicación exacta en el módulo.
2. Cotejar texto, pasos, imágenes, captions y orden visual con la fuente aprobada antes de editar.
3. Obtener y conservar el contenido exacto previo de cada archivo como respaldo de comparación; no versionar respaldos temporales.
4. Limitar la edición al archivo/bloque necesario y preservar el resto del módulo.
5. Comparar manualmente antes/después: cambios agregados, eliminados, orden de elementos, referencias de imágenes, atributos alt y dependencias CSS/JS.
6. Realizar Code Review manual de sintaxis, estructura, dependencias, lógica y regresiones.
7. Registrar resultado, archivos, secciones, respaldo, diff y commit en auditoría/tareas/checkpoint/changelog.
8. No marcar tareas cerradas si queda una validación de fuente o una decisión técnica pendiente.

## Fase 1 — M2 y M3 (bloque prioritario)

### M2 — MAN-M2-PERIF-QA-001 / seguridad de ubicación del micrófono
- Estado previo verificado: 36 imágenes, 33 rutas únicas; siete galerías y 18 figuras de periféricos; las ubicaciones de micrófono están presentes y el QA responsive focalizado previo pasó.
- Hallazgo pendiente: las dos figuras de ubicación muestran áreas próximas al pilar A/parabrisas y al conjunto de luz de cabina. No existe validación OEM que permita afirmar que esas posiciones son seguras en todos los vehículos; falta definir el alcance de la advertencia y la política de privacidad/aviso del audio.
- Implementación permitida ahora: ninguna modificación de ubicación, figura ni instrucción técnica sin fuente OEM aplicable. No universalizar una ubicación ni inferir zonas de despliegue de airbags por modelo.
- Requisito para desbloquear: identificar modelos/variantes cubiertos y aportar la instrucción OEM o criterio técnico aprobado para instalación del micrófono, además de la redacción aprobada sobre audio/privacidad. Una vez disponible, corregir el texto y/o las figuras manteniendo el orden de la fuente.
- Verificación manual prevista: cotejar las figuras de ubicación y el texto contiguo en su orden fuente; revisar referencias de imagen y estilos de la galería sin alterar las siete galerías.

### M3 — MAN-M3-VIS-005 / composición de recepción
- Estado previo: hallazgos visuales MAN-M3-VIS-001–004 ya implementados; las siete figuras de encendido están presentes y ordenadas; bloque de preinstalación reubicado; numeración corregida. QA y Code Review anteriores están documentados.
- Pendiente: contraste de la infografía de recepción `m3_procedimiento_recepcion_vehiculo.webp` con Word Parte III. La página 23 del PDF muestra dos fotografías independientes; no se sustituirá ni eliminará la infografía hasta confirmar si Word conserva o amplía la composición.
- Implementación: después del cotejo Word, ajustar únicamente la composición/recursos necesarios para que el orden visual sea fiel a la fuente. Mantener todos los elementos válidos.
- MAN-M3-VIS-009 / probador de línea: bloqueado por contradicción técnica entre el criterio de M3 y la interpretación del brillo en M5. No añadir las dos fotos ni modificar el criterio hasta recibir una decisión técnica aprobada.
- Verificación manual: revisar la secuencia de recepción, siete imágenes de encendido, orden de baterías serie/paralelo y ubicación del bloque de preinstalación; comparar la composición de p.23 con Word Parte III.

## Fases siguientes

- M4: corregir MAN-M4-EDIT-001 y cualquier brecha técnica/visual confirmada; conservar la posición y secuencia de las 27 imágenes según fuente.
- M5: resolver duplicación de contenido de desmontaje con M6 solo tras confirmar la versión editorial; corregir metatexto y revisar las 29 imágenes manteniendo orden fuente.
- M6: restaurar triángulo amarillo en la nota de daños accidentales de §6.5 y ajustar composición de figuras de p.38–39; mantener el triángulo rojo de riesgo eléctrico en §6.6.
- M7: reordenar las tres vistas GV58LAU a conjunto → lateral → inferior y agruparlas como secuencia accesible; corregir captions metatextuales sin alterar otras secuencias.
- M8: reformular referencias editoriales manteniendo las limitaciones técnicas.
- M9: retirar metatexto y conservar criterios técnicos validados.
- M10: conciliar glosario y ampliaciones; mover el historial documental fuera del contenido formativo solo después de confirmar el destino de gestión.
- M11: localizar fuente aprobada del ST-907 antes de modificar contenido técnico o imágenes; después corregir metatexto.
- M12: corregir alt descriptivos individualizados; la equivalencia y el orden visual de las 28 imágenes requieren cotejo con la guía OEM JC371.

## Estado de arranque
- Revisión manual del código actual M2/M3 realizada sobre `modulos/modulo2.html` y `modulos/modulo3.html`, junto con las auditorías y tareas relacionadas.
- M2: no se detecta un defecto de orden de imágenes que justifique reordenar las galerías; el bloqueo actual es la validación OEM de las ubicaciones del micrófono.
- M3: los defectos implementables principales ya están resueltos en commits anteriores. Los dos pendientes actuales dependen de Word Parte III y de una decisión técnica del probador.
- No se introdujeron cambios productivos en este arranque porque los cambios posibles sin resolver esas dependencias implicarían inventar o alterar instrucciones técnicas.
- Siguiente acción: obtener/confirmar la fuente OEM y la decisión técnica para cerrar M2/M3; continuar en el orden indicado en cuanto estén desbloqueados.
