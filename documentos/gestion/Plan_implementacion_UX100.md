# Plan UX100 — cierre semántico de distribución contextual de imágenes

Fecha: 2026-12-02  
Tarea: MAN-UX-IMG-FLOW-003  
Rama: redesign/manual-ux-2026-11-30

## Objetivo
Evitar que una figura con leyenda adyacente se separe visualmente de ella por la aplicación automática de float, preservando la distribución ya implementada para figuras sin leyenda.

## Evidencia
- Auditoría estática de 97 figuras .img-container en M1–M10.
- 14 figuras son hijas directas de .text-block; seis están anidadas dentro de descendientes de .text-block; 77 están fuera de .text-block.
- Solo una figura cumple actualmente el patrón estricto de float por hermanos P/P: m5_multimetro_digital.svg, cuyo siguiente párrafo contiene una leyenda en cursiva.
- Las figuras que no son hijas directas de .text-block no son procesadas por el script y permanecen en flujo de bloque.

## Fase A — Auditoría y respaldo
1. Confirmar la figura y su párrafo de leyenda en M5.
2. Crear un blob de respaldo exacto de assets/js/image-layout.js y registrar su SHA.
3. No versionar copias temporales.

## Fase B — Cambio mínimo
1. Detectar si el hermano P inmediato anterior o posterior contiene un elemento EM.
2. Si existe leyenda adyacente, no aplicar float; asignar figure-block-context.
3. No mover nodos ni modificar contenido, CSS, rutas, imágenes, orden DOM o breakpoints.

## Fase C — Verificación
- node --check sobre el archivo.
- Harness DOM determinista: figura con párrafo/leyenda EM queda en bloque; figura P/P sin leyenda conserva float; horizontal, desconocida, listas, encabezados y secuencias mantienen el comportamiento anterior.
- Comparar el archivo contra el blob de respaldo; confirmar que el diff contiene solo la guarda y condición.
- Code Review estático; registrar límites.
- QA visual real desktop/tablet/móvil queda pendiente si no hay navegador autorizado.

## Criterios de aceptación
1. La leyenda permanece visualmente asociada a la figura.
2. Los floats existentes sin leyenda no cambian.
3. No se modifica contenido ni orden DOM.
4. Pruebas estáticas y Code Review favorables.
5. No declarar aceptación visual sin navegador real.
