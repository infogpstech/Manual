# Plan de implementación — MAN-PARTE-VII-FUSE-TEST-001

- Rama: `redesign/manual-ux-2026-11-30`.
- Base protegida: `main` (NO MODIFICAR).
- Fuente: Parte VII, imágenes 20–21.
- Destino: M7, sección de localización documental de fusibles.
- Backup M7: blob `251ffadde407ea560697b24523063f422dd03d8d`.

## Alcance

Migrar la inspección visual y comprobación de un fusible sospechoso, conservando los controles de seguridad y las limitaciones del procedimiento OEM.

## Pasos

1. Confirmar la posición y especificación del fusible en el diagrama exacto.
2. Explicar la inspección visual del elemento fusible, aclarando que una apariencia intacta no garantiza funcionamiento.
3. Indicar el uso de probador/multímetro conforme a las instrucciones del instrumento y del fabricante.
4. Exigir que las pruebas de continuidad se realicen con el circuito desenergizado según el procedimiento OEM.
5. Sustituir solo por el mismo formato y capacidad especificada; prohibir mayor amperaje y puentes.
6. No universalizar posición de llave, tierra de referencia ni señal de un extremo iluminado.
7. Comparar diff, realizar Code Review y actualizar checkpoint, Beta y changelog.

## Criterios de aceptación

- La secuencia de comprobación queda clara y no depende de un modelo específico.
- No se recomienda desconectar la batería como paso general.
- No se realizan pruebas de continuidad con el circuito energizado.
- No se aumenta amperaje ni se puentea el fusible.
- Solo se modifica la sección prevista.

**Estado:** listo para implementación.


## Cierre — 2026-12-06

- Secuencia de inspección y comprobación añadida en M7.
- Se condiciona el uso de instrumentos al procedimiento OEM y se prohíbe la prueba de continuidad con el circuito energizado.
- Se conserva la sustitución por el mismo formato y capacidad, sin puentes ni mayor amperaje.
- Diff aditivo, sin eliminaciones; Code Review focalizado PASS.
- Beta móvil/escritorio pendiente.


## Ampliación del alcance — 2026-12-06

- Apagar el vehículo antes de retirar o sustituir el fusible, según las precauciones OEM.
- Revisar el cableado y las conexiones intervenidas antes de volver a encender.
- Si el fusible nuevo vuelve a fundirse, suspender las pruebas y localizar la causa.
- No recomendar desconexión general de la batería.

- Commits de implementación: `f1374f98d475370a39e2f7f198b66e2e134fc611` y `bfa45b632714221fcd2bbb4db4f44107542c41bf`.
