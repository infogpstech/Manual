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


## Implementación C2 — mockups M2/M4 (2026-12-02)
- Commit de implementación: 16ab40a7516e67136a3d979403034139d103afb5. M2 añade 2.3.2 Antena GPS externa y 2.3.3 Servicio de micrófono; M4 añade distribución/tendido/protección, ubicación/fijación, referencia GV300 sin pinouts, evidencia fotográfica y los cinco bloques 4.4.1–4.4.5.
- Commit de jerarquía M2: 18ac1b565cfc5a942e412960a128ef3ded229b95. Se agrupa 2.3 bajo H2, 2.3.1–2.3.3 como H3 y los subtítulos internos como H4, siguiendo el HTML fuente.
- QA estática: M2 15/15 imágenes informativas; M4 15/15; faltantes/extras 0; alt incorrectos/ausentes 0; rutas inexistentes 0; IDs duplicados 0; viewport y media query móvil presentes; balance de etiquetas section/div/article/figure/p/list/table correcto.
- Code Review: solo mockups; módulos productivos, pinouts, tensiones, cableado, relés y procedimientos OEM sin cambios. No se detectan bloqueantes estáticos.
- QA de navegador real, teclado y lector de pantalla pendiente por restricción del entorno.


## Revisión independiente posterior — C2 (68861c3dc4afe69e4123b5bd779a0fe9db2dc008)
- Se verificaron nuevamente ambos mockups y se resolvieron todas las rutas de imágenes contra el árbol Git de la rama.
- M2: 15/15 imágenes con alt no vacío y ruta existente; 0 IDs duplicados; balance de etiquetas comprobadas 0; media query móvil y secciones 2.3.2/2.3.3 presentes.
- M4: 17/17 imágenes con alt no vacío y ruta existente (incluye dos iconos lock/unlock); 0 IDs duplicados; balance de etiquetas comprobadas 0; media query móvil y secciones requeridas presentes.
- Hallazgos bloqueantes: 0 en la revisión estática ejecutada. No se modifican archivos funcionales en esta revisión.
- Limitación: no se ejecutó parser HTML5 ni navegador real. Responsive visual, teclado y lector de pantalla permanecen pendientes.
