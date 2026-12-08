# Lista de cambios atómicos por archivo — MAN-QA-CORRECTIVO-001

- **Fecha:** 2026-12-07.
- **Estado:** propuesta de alcance; NO IMPLEMENTAR.
- **Base:** auditoría única QA-VIS-001–089 y matriz `Matriz_backlog_correctivo_M1-M12.md`.
- **Rama autorizada:** `redesign/manual-ux-2026-11-30`.
- **Rama protegida:** `main` — NO MODIFICAR.

La lista descompone los hallazgos en unidades pequeñas para una fase posterior. Los cambios de contenido técnico se mantienen condicionados a la resolución de las decisiones P1. No se incluyen cambios en documentos Word/PDF fuente.

| Archivo | IDs / área | Cambio atómico propuesto | Dependencia/aceptación |
|---|---|---|---|
| `assets/js/navigation.js` | QA-VIS-001 | Sincronizar enlace activo del panel lateral con la sección visible durante scroll manual, sin perder soporte de hash/popstate | Prueba de scroll, enlaces profundos y teclado en móvil/escritorio |
| `assets/css/style.css` | QA-VIS-029, 033, 063, 073–087 | Separar ajustes por componente: alineación de propósito, scroll/anchos de tablas, tamaño de triángulos y offsets sticky; no aplicar una regla global sin comprobar módulos | Mockup/revisión visual focalizada por viewport; verificar que los componentes compartidos no regresen |
| `modulos/modulo1.html` | QA-VIS-002, 003, 004, 023–026, 029, 032–034, 041, 044 | 1) restaurar detalles de competencias; 2) revisar definiciones/términos del glosario; 3) decidir terminología GNSS; 4) resolver contenido añadido sin fuente; 5) ajustar propósito, tabla e iconos; 6) acortar títulos/retirar metatexto innecesario | Precedencia PDF/DOCX y aprobación técnica de contenido añadido; no duplicar hallazgos cerrados |
| `modulos/modulo2.html` | QA-VIS-005–009, 057–069 | 1) revisar condiciones GV58LAU/GV75W; 2) validar pinout/puntos de tierra; 3) decidir el bloque estándar sin fuente; 4) incorporar/reubicar periféricos solo con recursos fuente aprobados; 5) revisar orden de modelos y tablas | Confirmación OEM/técnica; recuperar las figuras fuente exactas; validar el uso del triángulo amarillo |
| `modulos/modulo3.html` | QA-VIS-010–013, 042 | 1) revisar orden de recepción; 2) resolver redacción Smart Key; 3) alinear criterio del probador de línea con M5; 4) confirmar posición/orden de imágenes | Decisión técnica sobre Smart Key y voltaje; QA-VIS-013 no reabrir: la fotografía compuesta fue localizada |
| `modulos/modulo4.html` | QA-VIS-014–016-M4 | 1) resolver advertencia de soldadura frente al procedimiento de micrófono; 2) completar asignación/ubicación de micrófono si se aprueba; 3) revisar la afirmación «Norma Técnica» Western Union | Aprobación técnica del procedimiento y referencia normativa verificable |
| `modulos/modulo5.html` | QA-VIS-016-M5, QA-VIS-017 | 1) validar medidas de herramientas/modelo de vehículo; 2) unificar criterio del probador de línea con M3 | Referencia técnica para herramientas y decisión conjunta M3/M5 |
| `modulos/modulo6.html` | QA-VIS-019–021 | 1) evaluar recuperación del método/figura de botón de pánico; 2) restaurar umbral temporal/condición REC si se confirma la fuente; 3) no retirar procedimientos de desmontaje: QA-VIS-021 quedó respaldado por PDF | Fuente PDF/Word confirmada; preservar QA-VIS-021 como cerrado |
| `modulos/modulo7.html` | QA-VIS-022, QA-VIS-076 | 1) determinar si la figura Lock/Unlock repetida es redundante; 2) revisar espacios de galería; 3) validar reproducción de videos por separado de la captura automatizada | Confirmar propósito de cada figura y prueba real de reproducción |
| `modulos/modulo8.html` | QA-VIS-077 | No se propone cambio de contenido; solo incluir el módulo en la verificación del sticky global si el selector compartido se modifica | Prueba de regresión visual, no reabrir el cierre de contenido |
| `modulos/modulo9.html` | QA-VIS-078 | 1) investigar fuente de 9.2 antes de completar; 2) evaluar el método de botón de pánico y solapamiento con M6 sin borrar detalle específico | No redactar un procedimiento de parabrisas térmico sin fuente/aprobación |
| `modulos/modulo10.html` | QA-VIS-079 | Sin cambio propuesto mientras no exista fuente directa o una aprobación explícita del contenido complementario | Mantener el alcance limitado; no atribuir fuentes contextuales de M7 a M10 |
| `modulos/modulo11.html` | QA-VIS-080 | 1) corregir la etiqueta del pin 87a azul en el diagrama; 2) retirar la secuencia literal `\\n` | Verificar recurso gráfico original y revisar render móvil/escritorio |
| `modulos/modulo12.html` | QA-VIS-081–086 | 1) reagrupar tabla de operación/encabezados; 2) corregir colores LED; 3) eliminar marcadores duplicados; 4) reproducir disposición fuente de pares de fotos; 5) retirar duplicación de captura celular/texto corrupto y recuperar contexto del teléfono; 6) colocar encabezado 4.7 en secuencia | Confirmar figuras originales y contenido; revisión visual a 360/390/768/1366 px |
| `assets/images/` | QA-VIS-057, 060, 066, 068, 080, 084–085 | Verificar existencia y correspondencia de imágenes fuente antes de importar, reemplazar o modificar cualquier recurso; no recrear ni sustituir figuras originales | Inventario por nombre, dimensiones, proporción, página fuente y licencia/procedencia |
| `documentos/gestion/Pruebas_Beta_Manual.md` | QA-VIS-045, 047, 076–088 | Mantener separadas pruebas CI, pruebas manuales de teclado/axe, ampliación, legibilidad y aceptación en hardware | Registrar dispositivo, navegador, viewport, fecha y evidencia real |

## Orden sugerido de ejecución posterior
1. Resolver decisiones técnicas P1 y prevalencia de fuentes.
2. Atender contenido/diagramas de modelos y periféricos (M2–M6) que dependan de esas decisiones.
3. Atender discrepancias de procedimiento y medios en M1, M7, M9, M11 y M12.
4. Atender UX compartida (navegación/sticky/tablas/galerías) en lotes pequeños con regresión.
5. Completar aceptación Beta manual y cerrar únicamente las tareas con evidencia.

## Control
- Ninguna fila autoriza a editar ahora.
- Antes de cada lote: auditoría específica, respaldo exacto, comparación de diff y Code Review.
- Implementar solo después de autorización expresa del responsable.

### Adenda — M12: ubicación final JC371
- **Referencia:** QA-VIS-090; `modulos/modulo12.html`, acordeón 4.4; figuras `dashcam_554ef4ce0cbce7b7.webp` y `dashcam_9c5d15ec16c5277e.webp`.
- **Cambio atómico propuesto:** armonizar el texto de ubicación únicamente después de una decisión técnica/OEM que resuelva «inferior central» frente a «superior central detrás del retrovisor». No cambiar las figuras ni elegir una posición por inferencia.
- **Dependencia:** decisión escrita del responsable técnico; mientras tanto, conservar la discrepancia registrada.
