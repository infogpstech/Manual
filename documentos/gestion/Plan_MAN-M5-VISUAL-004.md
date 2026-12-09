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


## MAN-M5-CLOSE-001 — cierre de pendientes (inicio 2026-12-09)

### Fase 1 — correcciones de contenido y presentación
- Corregir la oración partida de 5.3 y mover el grupo de imágenes 1–3 después de la oración completa.
- Agrupar los conectores amarillos y cables entrelazados en dos columnas en escritorio y una columna en móvil, respetando el orden de la página fuente 36.
- Consolidar la advertencia de batería en 5.2; conservar la recomendación de mantener conectada la batería, las consecuencias de desconexión y el caso Honda indicado en las normas del repositorio. Eliminar el aviso duplicado que actualmente está fuera de los paneles.
- Actualizar el `<title>` de M5.

### Fase 2 — integridad entre módulos
- Incorporar en M7 el criterio fuente de selección del relé por voltaje (12 V/24 V), junto a su contenido actual de relés.
- Corregir H1/`<title>` de M3 para que describan recepción y preparación, no el catálogo de herramientas trasladado a M1.
- Actualizar `integrar_herramientas_m5.py` para comprobar IDs, imágenes y encabezado esperado; evitar falso positivo por frases citadas en el cuerpo.

### Fase 3 — QA y cierre
- Añadir prueba Chromium focalizada de M5 a 320, 360, 390, 430, 768, 1024 y 1440 px; capturas a 390 y 1440 px.
- Verificar 3 acordeones/3 paneles, 17 imágenes, rutas y carga, alt, proporciones, dos warnings, orden de figuras, galería de dos columnas/escalonada, continuidad de texto y cero overflow.
- Ejecutar extracción de fuentes y conformance HTML/CSS; revisar Code Review y diferencias contra respaldos.
- Cerrar solo cuando la evidencia focalizada esté aprobada y los hallazgos Word 5.1/5.2 estén clasificados con fuente exacta. No marcar como verificado lo que no esté disponible.

**No modificar:** `main`; no alterar lógica global, otros módulos salvo M7/M3 por la relación de trazabilidad descrita, ni imágenes originales.


## Fase de contenido — MAN-M5-SRC-003

- Recuperar en M5 §5.3 los criterios de suspensión ya aprobados en MAN-SRC-097: circuito/señal no identificados, documentación insuficiente, método no autorizado, posible afectación de sistemas críticos/redes y acceso a alta tensión en híbridos/eléctricos.
- Presentar como advertencia roja; detener y derivar a personal autorizado. No añadir procedimientos, valores ni pinouts universales.


## Cierre final — 2026-12-09

**Estado: COMPLETADO.** M5 quedó verificado con 3 acordeones/paneles, 17 imágenes/16 rutas, iconografía diferenciada, texto estructurado y grupos responsive 3/2/1 y 2/1. La oración partida de 5.3, el título desactualizado, la advertencia duplicada de batería y los grupos con scroll quedaron corregidos. La matriz refleja herramientas en M1 §1.4 y selección de relé en M7.

QA Chromium M5 run 48349571762: PASS en 7 viewports, 0 incidencias; capturas 390/1440 inspeccionadas. HTML5 48347387579 PASS, CSS 48347387512 PASS, Pages build 48349569224 PASS y navegación/teclado 48349571762 PASS. Los hallazgos Word de 5.1 se clasifican como complemento web; 5.2/5.3 y la selección de relé se trazan a Partes II/III. Los fallos externos M7/Dashcam quedan documentados en la auditoría y no bloquean el cierre de M5.
