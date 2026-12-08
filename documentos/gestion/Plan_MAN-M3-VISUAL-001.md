# Plan de implementación — MAN-M3-VISUAL-001

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `66e819c8e68b8b9f6cb3708359120e4475781fae`.
- Alcance autorizado: correcciones de M3 derivadas de la auditoría visual; no modificar `main` ni las fuentes originales.

## Fases

1. **Mapa conceptual:** reemplazar las seis tarjetas aisladas por un flujo ordenado con Inicio, etapas numeradas, conectores y Cierre/Fin; adaptar escritorio, tablet y móvil.
2. **Encendido:** incorporar las seis imágenes de pasos ya existentes y la figura combinada de posiciones de llave/tabla C1; ordenar cuatro pasos conforme a la página 27 y mantener la advertencia OEM sobre Smart Key.
3. **Orden pedagógico:** mover el bloque de identificación de voltaje, baterías y selección de relé detrás de «3.1.11. Inicio de la instalación», bajo un encabezado de consideraciones de preinstalación.
4. **Numeración:** corregir los subtítulos internos de carrocería e informe de observaciones.
5. **Prueba focalizada:** ampliar `scripts/qa/m3-battery-sequence.cjs` para verificar el mapa, las siete figuras de encendido, el orden de preinstalación y la composición de baterías en 390/768/1366 px.
6. **Revisión de respaldo y Code Review:** comparar los archivos contra sus blobs originales, revisar solo los cambios relacionados y corregir cualquier regresión.
7. **Evidencia visual:** ejecutar el test focalizado; inspeccionar capturas que correspondan al HTML productivo del commit probado. Si el artefacto no coincide con el DOM, registrar la causa y no declarar paridad visual.

## Exclusiones

- No cambiar el criterio sobre brillo del probador de línea ni añadir las figuras de página 34 hasta resolver la contradicción técnica registrada.
- No duplicar el diagrama coaxial/fibra de M5 ni mover contenido entre módulos sin decisión editorial.
- No modificar módulos 1 y 2, documentos fuente, iconografía general, navegación global ni ramas protegidas.
- La regresión del índice lateral permanece como tarea independiente, salvo que el cambio de M3 revele una causa directa.

## Criterios de aceptación

- El mapa presenta inicio, progresión y cierre con conectores; la secuencia se conserva en todos los viewports.
- Las siete figuras de página 27 aparecen una sola vez, con alt descriptivo, en orden y asociadas al paso correcto.
- Las consideraciones de preinstalación aparecen después del inicio de instalación; testigos/funciones permanecen en la secuencia previa de recepción.
- Los subtítulos internos siguen numeración coherente.
- Cero imágenes rotas, cero alt ausentes, cero overflow y cero errores JS en los viewports probados.
- El diff no altera contenido ajeno al alcance.
- La discrepancia de brillo del probador y el estado de QA visual global permanecen explícitos si no se resuelven.


## Estado de implementación — 2026-12-08

- Fases 1–4 implementadas en HTML/CSS: flujo progresivo, figuras de encendido y tabla C1, bloque de preinstalación reubicado y numeración corregida.
- Fase 5: script Chromium ampliado; ejecución pendiente tras el commit.
- Fases 6–7: revisión de diff y evidencia visual productiva pendientes.


## Revisión visual y refinamiento responsive — 2026-12-08

- Run inicial 48122172036: PASS automatizado en 390/768/1366; la inspección de las capturas detectó wrap en badge INICIO y dos columnas en tarjetas de encendido a 390 px.
- Corregidos ambos defectos y ampliadas las aserciones para detectar regresiones. Re-test pendiente.


## Re-test y Code Review — 2026-12-08

- QA Chromium de batería/flujo: PASS en 390/768/1366; 39 imágenes, cero rotas/alt ausentes/overflow/errores.
- Capturas del commit productivo revisadas; se reconcilia la procedencia de las figuras.
- Code Review del alcance implementado: PASS; no se alteraron HTML de M1/M2 ni documentos fuente. La exclusión `data-image-layout="static"` se comprobó sin regresión en M2 (8 viewports).
- Pendientes fuera del alcance implementado: MAN-M3-VIS-005 (contraste Word Parte III) y MAN-M3-VIS-009 (decisión técnica probador de línea).
