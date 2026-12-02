# Auditoría UX101 — M2 y M4

**Fecha:** 2026-12-02  
**Rama:** redesign/manual-ux-2026-11-30  
**HEAD auditado:** 876863b47d75767587967b9b0c33860d0fc1c049

## Hallazgos previos a implementación

- modulos/modulo2.html, líneas 390–404: el mockup M2 no representa los apartados 2.3.2 «Antena GPS externa» y 2.3.3 «Servicio de micrófono». El texto fuente exige confirmar compatibilidad por modelo/revisión, usar puerto y arnés previstos, proteger el recorrido y verificar según fabricante. Acción: incorporar ambos apartados en el mockup con resumen fiel, sin inventar pinouts, colores ni compatibilidad universal.
- modulos/modulo4.html, líneas 69–105: el mockup no representa de forma suficiente distribución/tendido/protección, ubicación/fijación y protocolo GV300. El título de producción ya se normalizó a «Evidencia fotográfica de la instalación». El mockup resume el checklist y no muestra la estructura de 4.4.1–4.4.5 ni el detalle de higiene/limpieza. Acción: ampliar la maqueta; el protocolo GV300 se presentará como referencia a la ficha oficial, sin reproducir asignaciones de pines.

## Restricciones
No modificar pinouts, tensiones, señales, relés, cableado, métodos de corte ni instrucciones OEM. La prueba invasiva de corte de M7 permanece bloqueada P0. M9 «Caso 1» sigue sin desarrollo verificable y no se inventa.

## Criterios de aceptación
1. M2 mockup contiene 2.3.2 y 2.3.3 fieles a la fuente.
2. M4 mockup contiene tendido, ubicación, referencia GV300, evidencia y los cinco bloques de verificación.
3. Respaldos exactos conservados como blobs no referenciados; comparación inversa demuestra solo cambios autorizados.
4. Rutas, alt, IDs, encabezados y media query responsive estáticamente correctos.
5. Code Review sin bloqueantes. QA navegador real permanece pendiente por restricción de entorno.
