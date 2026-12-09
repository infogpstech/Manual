# Auditoría de alcance — M2 y ubicación de imagen M3

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`.
- Alcance autorizado: verificar contenido faltante en M2 (sección 2.0 hasta antes de 3.0) y mover una imagen de M3 de 3.1.11 a 3.1.10.

## M2 — cotejo de integridad de contenido

- Fuente consultada: `documentos/fuentes/manual/manual.html`, páginas 9–13, que contienen la sección II «Modelos de GPS y sus funciones» y terminan antes de la sección III.
- Destino: `modulos/modulo2.html`, blob revisado `f116cd096ed3a88038644889e9a2a0575f162099`.
- Se verificó la presencia de los bloques fuente: clasificación y capacidades; unidades descontinuadas y protocolo de reemplazo; unidades actualmente en uso; funcionalidades de la serie GV300; guía de conexión rápida; pinout/tabla de pines comunes; GV58LAU; GV75W.
- La guía y la tabla GV300, los pines y colores, las precauciones de GV58LAU y GV75W, y los modelos de las páginas 9–10 tienen contenido correspondiente en el módulo web.
- Resultado de la comprobación de omisiones: **no se detectó un tema o bloque de información fuente ausente que deba migrarse desde M2 hacia M3 ni desde la fuente hacia M2**. No se modifica `modulos/modulo2.html`.
- Observación no bloqueante: hay diferencias de rotulación/numeración en la subsección de unidades descontinuadas respecto de la fuente; no constituyen ausencia de contenido y quedan fuera del alcance solicitado.
- Método/limitación: cotejo de contenido textual extraído de las páginas fuente con el texto y encabezados HTML del módulo. No se declara una nueva inspección visual renderizada en navegador.

## M3 — hallazgo e implementación de ubicación

- Archivo: `modulos/modulo3.html`.
- Respaldo previo exacto: blob `26c94f02a4b305f84cb2bbf4fe77ce1cfbb28693`.
- Recurso: `assets/images/m1_inspeccion_de_vehiculo_23.png`.
- Alt conservado: «Técnico que explica información al cliente utilizando una tableta dentro de un taller automotriz.»
- Hallazgo: la imagen estaba después del encabezado «3.1.11. Inicio de la instalación», fuera del tema que describe la comunicación de resultados al cliente.
- Corrección: mover el contenedor de imagen al cierre de «3.1.10. Comunicación de resultados al cliente», después de «Confirmación y firma del cliente» y antes del encabezado 3.1.11.
- No se alteran recurso, alt, texto, clases, dimensiones declaradas ni otras imágenes.
- Revisión estática: se confirma una sola referencia al recurso y su ubicación dentro del límite 3.1.10/3.1.11.
- Inspección renderizada responsive: no ejecutada en esta operación; no se declara PASS visual.

## Resultado

- M2: sin omisiones de contenido detectadas; sin cambios productivos.
- M3: movimiento de una imagen implementado conforme a la ubicación indicada.
