# Plan de implementación — MAN-M2-M3-IMG-001

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD de inicio: `50e40ad8f08aae5533a5a9ace938948f220a0117`.
- Auditoría: `Auditoria_MAN-M2-M3-IMG-001.md`.
- Alcance: correcciones de presentación de imágenes en M3 y protección de la presentación actual de M2.

## Fases

1. Aplicar clases específicas a las imágenes M3 de materiales (1–3) y funciones/controles (14–15); no modificar sus fuentes ni su orden.
2. Convertir EPC_CHECK.png en imagen inline dentro del párrafo «Indicador EPC», sin contenedor independiente.
3. Añadir reglas CSS específicas, centralizadas y sin duplicados: materiales con altura compacta/ancho automático; figuras 14–15 a ancho disponible; EPC inline con altura ligada a la línea.
4. Comparar HTML/CSS contra los blobs de respaldo; revisar diff y dependencias para confirmar que no se modificaron reglas globales ni M2.
5. Verificación focalizada del HTML: referencias de imágenes conservadas, un solo EPC en su contexto, filas independientes para 14/15, sin wrappers de galería horizontal ni estilos de overflow-x.
6. Inspección visual disponible y registro transparente. La captura real Chromium en móvil/escritorio queda pendiente si el entorno de navegador no está disponible; no declararla ejecutada.

## Criterios de aceptación

- Imágenes 1–3 en una columna, con altura reducida, ancho automático y proporción intacta.
- EPC_CHECK.png integrado en el texto, sin contenedor que ocupe una columna o fila independiente y sin superar la altura de línea.
- Imágenes 14 y 15 en filas separadas, cada una a ancho disponible, sin scroll horizontal.
- M2 sin cambios productivos y sin regresión en sus siete galerías/18 figuras.
- Diff limitado a M3 y CSS específico; contenido e imágenes fuente intactos.

## Exclusiones

- No modificar `main`, los documentos fuente, los textos técnicos ni la estructura de navegación.
- No cambiar estilos globales ni galería de periféricos M2.
- No declarar QA Chromium ni inspección de capturas como realizados si no se ejecutan.


## Implementación — 2026-12-08

- Aplicadas las fases 1–3: imágenes 1–3 con altura máxima 140 px y ancho automático; imágenes 14–15 en filas independientes a ancho completo; EPC inline con altura de 1em.
- Revisión estructural completada. Comparación final del diff y captura Chromium responsive pendientes.


## Corrección QA — 2026-12-08

- Corregidas comillas de cierre en cinco atributos `class` detectados por Chromium.
- Repetir job focalizado y confirmar todas las aserciones antes de cerrar.


## Corrección de causa raíz — 2026-12-08

- Añadida exclusión `data-image-layout="static"` en los cinco contenedores objetivo y en el algoritmo de agrupamiento de `image-layout.js`.
- La secuencia de materiales y las figuras 14–15 quedan fuera de `.image-sequence`; re-test pendiente.


## Cierre — 2026-12-08

- Implementación, revisión estructural, causa raíz y verificación visual responsive completadas.
- Chromium M3 PASS en siete anchos; Chromium M2 PASS en ocho anchos.
- Capturas 390 px y 1440 px inspeccionadas; HTML5 y despliegue PASS.
- Criterios de aceptación cumplidos. MAN-M2-M3-IMG-001 cerrada.


## Addendum MAN-M2-M3-IMG-002 — imagen de comunicación con el cliente (2026-12-09)

- Alcance: mover únicamente `m1_inspeccion_de_vehiculo_23.png` en `modulos/modulo3.html`.
- Posición anterior: después del encabezado y párrafo de «3.1.11. Inicio de la instalación».
- Posición nueva: inmediatamente después de «Confirmación y firma del cliente», dentro del bloque «3.1.10. Comunicación de resultados al cliente» y antes del encabezado 3.1.11.
- No se cambia el archivo, alt, tamaño, clases, texto ni ninguna otra referencia de imagen.
- Respaldo exacto previo: blob `26c94f02a4b305f84cb2bbf4fe77ce1cfbb28693`.
- Verificación: la referencia permanece una sola vez; el bloque queda entre los límites 3.1.10/3.1.11; el diff debe mostrar únicamente el traslado del contenedor.
