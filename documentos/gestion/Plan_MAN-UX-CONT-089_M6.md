# Plan de implementación — MAN-UX-CONT-089 / M6

## Objetivo
Completar en M6 el método de localización documentado y las condiciones de reactivación de las páginas fuente 104 y 108.

## Cambios
1. Añadir el método condicional de localizar el GPS mediante el botón de pánico instalado y el recorrido visible de su cableado hasta el arnés.
2. Precisar que la reactivación aplica a servicios vencidos o suspendidos durante un mes o más.
3. Incorporar preferencia REC para equipos descontinuados, excepciones para unidad nueva y reemplazo autorizado de unidad vigente por REC cuando no haya tiempo suficiente para reprogramar.
4. Registrar la autorización y mantener compatibilidad por modelo/servicio.

## Archivos
- Producción: `modulos/modulo6.html`.
- Evidencia: `documentos/gestion/Auditoria_MAN-UX-CONT-089_M6.md`.
- Continuidad: `documentos/gestion/checkpoint.md`.
- Registro: `documentos/gestion/CHANGESLOGS.md`.

## Respaldo
Blob previo M6: `3e9c7f8578b39520ae9549b24dbc2b00a2aef2c2`. La edición se limita a los bloques 6.6 y 6.7.

## Aceptación
- El método de localización se condiciona a la presencia del botón y a poder identificar el recorrido sin manipulación exploratoria.
- Se preservan umbral de un mes, preferencia REC y excepción autorizada de la fuente.
- No se inventa ni se sustituye la figura de localización; su extracción y correspondencia exacta permanecen pendientes.
- Auditoría, plan, changelog y checkpoint quedan en el mismo commit de producción.

## Pruebas
Revisión estática del HTML y del diff. La revisión de la figura y la auditoría visual quedan pospuestas para la etapa correspondiente.


## MAN-M6-VISUAL-001 — figura de localización del botón de pánico

1. Reutilizar `m2_boton_de_panico_5.png`, verificada visualmente contra `manual104.png`.
2. Colocarla después del texto que explica cómo seguir el cableado del botón hacia el arnés GPS.
3. Añadir alt y pie descriptivos, sin introducir texto redundante sobre el diseño del manual.
4. Ejecutar Chromium en siete viewports: inventario de siete imágenes, carga, alt, ubicación semántica, warning icon natural y ausencia de overflow.
5. Revisar capturas móvil/escritorio y registrar resultados.

Criterios: figura de fuente presente una vez y en el bloque correcto; cero imágenes rotas/alt ausentes/overflow; triángulo sin deformación.

## Resultado MAN-M6-VISUAL-001 — 2026-12-08

- QA Chromium PASS en 320/360/390/430/768/1024/1440 px; run `48131318690`, artifact `16199247726`.
- Siete imágenes presentes, seis recursos esperados únicos y cargados; cero rotas, alt ausentes, overflow o errores JS/consola.
- Figura del botón de pánico única, cargada, con alt y en el bloque contextual correcto (151 × 260 px).
- Icono de advertencia sin deformación (34 × 37.1 px); capturas 390 y 1440 px revisadas.
- Se cierra el alcance de recuperación de la figura. La auditoría general de M6 permanece abierta para cotejo integral de contenido e imágenes.


## Resultado — PASS (2026-12-08)

- Chromium PASS en siete viewports; artifact `qa-m6-visual-430`, ID `16199247726`.
- Siete imágenes cargadas, sin rotas/alt ausentes/overflow; figura del botón de pánico en el bloque correcto.
- Icono de advertencia sin deformación; capturas 390 px y 1440 px revisadas.
- Criterios de aceptación cumplidos; tarea cerrada.
