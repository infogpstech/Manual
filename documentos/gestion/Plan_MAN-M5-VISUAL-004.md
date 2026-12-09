# Plan MAN-M5-VISUAL-004 — implementación y QA M5

## Alcance
Solo M5. Fuente de verdad: `documentos/fuentes/manual/manual.html` páginas 20, 35–36 y 38–39. No tocar `main`, otros módulos, botones, acordeones, panel lateral ni motor global de imágenes.

## Acciones ejecutadas
1. Confirmar la secuencia p.35: foto de arnés antes del diagrama coaxial/fibra. Estado: ya coincide; se conserva.
2. Reordenar p.36 a conector amarillo → cables entrelazados. Estado: aplicado.
3. Cambiar la nota de conectores/cables delicados al triángulo amarillo y rótulo IMPORTANTE. Estado: aplicado.
4. Retirar metatexto y segunda persona sin reducir advertencias ni información técnica. Estado: aplicado.
5. Retirar de M5 la repetición de herramientas plásticas de desmontaje, ya organizada en M6 §6.1. Estado: aplicado; M6 intacto.
6. Sustituir la presentación horizontal desplazable de imágenes por grid responsive aislado a M5. Estado: aplicado.

## Pruebas
- QA estático: PASS (estructura, orden, contenido, iconografía, cuatro acordeones/cuatro paneles).
- QA Chromium 390/1440 px y capturas: pendiente de ejecución e inspección. Criterios: cero scroll horizontal de galería/página, imágenes cargadas, proporciones preservadas, orden y separación fuente, cero errores JS/consola.

## Estado
Implementación aplicada. No cerrar M5 hasta revisar evidencia renderizada y completar code review.


## Continuidad de auditoría — 2026-12-09

- El estado esperado vigente es **tres acordeones y tres paneles** (5.1–5.3), no cuatro; el conteo previo corresponde a la estructura anterior a la retirada del catálogo de herramientas.
- La auditoría estática confirma 17 elementos img/16 rutas existentes, orden de figuras p.35–36 conservado, iconografía diferenciada y CSS grid responsive específico de M5.
- No se cierra el plan: falta cotejar 5.1/5.2 con Word Partes II/III, verificar la explicación de selección de relé de p.35 en M7 y revisar capturas M5 en 320/390/1440 px.
- Hallazgos adicionales: oración de 5.3 interrumpida por tres figuras; título HTML desactualizado; posible solapamiento entre dos avisos de batería.
- La suite general run 48336413942 no incluyó un job focalizado M5; sus fallos no constituyen un resultado de M5.
