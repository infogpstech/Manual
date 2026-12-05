# Auditoría de seguridad — MAN-UX-IGN-SAFE-012

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `b247a8d5a89d1bf99cf2d1e2d16d937b083487d1`.
- Archivo: `modulos/modulo7.html`, SHA `4a3abcb81295cce9766b35cacae744a30a800c8d`.
- Alcance: revisar la comprobación de señales de encendido en M7 §7.2.3 y su correspondencia con DOCX Parte IV, §6.2, párrafos 214–219.
- Respaldo exacto del HTML: blob Git no referenciado `4a3abcb81295cce9766b35cacae744a30a800c8d`.

## Hallazgo confirmado

En M7, líneas 348–353, aparece el bloque «Prueba de confirmación de Ignición» que recomienda realizar una prueba de corte: con el vehículo apagado, cortar el cable sospechoso e intentar encenderlo para identificar el conductor de corte.

La fuente DOCX Parte IV contiene una instrucción distinta y más riesgosa:
- Párrafo 217: si hay varias señales de ignición, interrumpir el conductor con el vehículo encendido y comprobar si el motor se apaga.
- Párrafo 219: separa los extremos del conductor cortado y propone volver a unirlos si el conductor no corresponde.

El HTML modifica el estado del vehículo y el resultado esperado respecto de la fuente, pero conserva la intervención invasiva. La recomendación es inadecuada como método genérico: implica cortar un circuito del vehículo solo para identificar una señal, sin una validación de modelo, diagrama OEM ni procedimiento autorizado. Puede causar pérdida de alimentación, fallas electrónicas o daño al arnés.

## Contexto técnico y límites

- M7 §7.2.3 ya explica diferencias entre alimentación permanente, accesorios, ignición y arranque.
- M7 §7.5 establece que no existe método universal, prohíbe cortar/empalmar conductores Push Start sin diagrama y exige validación técnica específica.
- El texto de §7.2.3 contradice ese criterio seguro y el resumen de §7.5.
- No se revisará ni reescribirá el esquema de relé de §7.1 en esta subfase; el registro MAN-UX-CUT-METHODS-005 conserva por separado los límites de ese contenido.
- La corrección debe retirar únicamente la «prueba de corte» y sustituirla por una condición no invasiva: verificar con documentación del fabricante y métodos de medición autorizados para la configuración exacta; si la señal no puede identificarse con certeza, detener y escalar.
- No se añadirán colores, pines, tensiones, puntos de prueba ni pasos de cableado nuevos.

## Impacto y aceptación

1. Eliminar la instrucción de cortar un conductor como prueba de identificación.
2. Mantener el resto de §7.2.3 y el contenido anterior intactos.
3. Alinear el texto con las condiciones de detención de §7.5.
4. IDs únicos, HTML balanceado y comparación exacta contra el respaldo; diff limitado al párrafo objetivo.
5. QA Chromium responsive, navegación/teclado y axe-core; Pages build.


## Resultado de corrección y QA — 2026-12-04
- Commit funcional: `832edeab89d2b82f771c017c545e39cb31ce4016`; solo cambia `modulos/modulo7.html` (+2/-2 líneas).
- Se elimina la prueba de corte del conductor sospechoso y se sustituye por consulta del diagrama/documentación OEM de la configuración exacta, métodos de medición no invasivos autorizados y detención/escalamiento.
- Comparación del diff: un único párrafo; 9 IDs únicos, un `main` de apertura/cierre y etiquetas balanceadas (144/144); no queda la frase «prueba de corte» ni «corte el cable sospechoso».
- QA run `47349228619` SUCCESS: responsive 84 ejecuciones PASS, 0 incidencias; navegación/teclado SUCCESS; axe-core SUCCESS con 0 violaciones y 0 hallazgos críticos/serios.
- M7 conserva 1 nodo `incomplete` en axe en 390/1366 por iframe externo; el informe global queda REVIEW. No atribuirlo a esta corrección ni afirmar accesibilidad global cerrada.
- Pages build/deployment `47349227199` SUCCESS.
- Revisión estática del diff: solo el párrafo auditado cambia; el resto de M7 permanece idéntico al respaldo. MAN-UX-IGN-SAFE-012 queda completada. MAN-UX-CUT-METHODS-005 sigue abierta para otros procedimientos específicos pendientes de OEM/aprobación.
