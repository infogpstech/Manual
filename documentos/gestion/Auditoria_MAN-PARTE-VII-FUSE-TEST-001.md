# Auditoría — MAN-PARTE-VII-FUSE-TEST-001

Fecha: 2026-12-06  
Rama: `redesign/manual-ux-2026-11-30`  
Fuente: `Manual Borrador_parte VII.docx`, imágenes 20–21 y párrafos 821–830, apartado de comprobación visual y prueba de fusibles.  
Destino: `modulos/modulo7.html`, sección de localización documental de fusibles, junto a los formatos físicos.

## Hallazgo

Las imágenes fuente describen una secuencia para localizar la caja, comprobar un fusible sospechoso, reconocer visualmente un elemento fusible abierto/quemado y sustituirlo por otro de la misma capacidad. M7 actualmente enseña a localizar la caja y leer la leyenda, pero no reúne el procedimiento de inspección y comprobación del fusible.

## Clasificación

- Estado: **OMISIÓN CONFIRMADA DE PROCEDIMIENTO DE COMPROBACIÓN**.
- Tipo: inspección visual y verificación de un fusible sospechoso.
- Algunos detalles de las imágenes no deben copiarse como reglas universales:
  - La posición de llave/ignición depende del circuito y del procedimiento OEM.
  - El punto de referencia a tierra depende del instrumento y del vehículo.
  - La indicación «solo un extremo se ilumina» no aplica a todos los instrumentos ni a todos los estados del circuito.
- No se recomienda desconectar la batería como paso general. Si se requiere una prueba de continuidad, el circuito debe estar desenergizado según el procedimiento OEM.
- La sustitución debe respetar formato, capacidad y especificación OEM; no aumentar amperaje ni puentear.

## Decisión de migración

Añadir una subsección en M7 para comprobar un fusible sospechoso:

1. Confirmar posición y especificación en el diagrama exacto del vehículo.
2. Revisar el elemento fusible; si está abierto o quemado, no reutilizarlo. Una apariencia intacta no confirma por sí sola que funcione.
3. Cuando la inspección visual no sea concluyente, utilizar un probador o multímetro adecuado siguiendo las instrucciones del instrumento y del fabricante del vehículo. Para continuidad, desenergizar el circuito según el procedimiento OEM.
4. Si se confirma el daño, sustituir por un fusible del mismo formato y capacidad especificada; no usar uno de mayor amperaje ni puentear la posición.

No se fijará una posición de llave, tierra de referencia o patrón de luces como regla universal.

## Evidencia y respaldo

- HEAD al iniciar: `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220`.
- `main` protegida: `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Respaldo exacto previo de `modulos/modulo7.html` (blob): `251ffadde407ea560697b24523063f422dd03d8d`.
- M7 ya cubre localización, lectura de leyenda y formatos físicos, pero no presenta esta secuencia de inspección y comprobación.
- La fuente original no se modifica.

## Verificación prevista

1. Insertar la subsección junto a la lista de formatos físicos de fusibles.
2. Comparar el diff contra el backup y confirmar que solo se agregue el procedimiento.
3. Code Review focalizado para evitar instrucciones universales de llave/tierra y pruebas de continuidad energizadas.
4. Añadir prueba Beta de lectura en móvil/escritorio.

**Estado:** auditoría y plan completados; implementación pendiente.


## Cierre de implementación — 2026-12-06

- M7 incorpora una secuencia de comprobación visual e instrumental de un fusible sospechoso.
- La inspección visual no se considera concluyente por sí sola; el uso del probador/multímetro queda sujeto a las instrucciones del instrumento y del fabricante.
- La continuidad se mide solo con el circuito desenergizado según el procedimiento OEM.
- La sustitución exige el mismo formato y capacidad; no se permite aumentar amperaje, adaptar formatos ni puentear.
- No se universalizaron la posición de llave, la tierra de referencia ni el patrón de iluminación de un extremo.
- Diff contra backup `251ffadde407ea560697b24523063f422dd03d8d`: una subsección nueva, sin eliminaciones.
- Code Review focalizado: **PASS**.
- Pendiente: validación Beta de lectura en móvil/escritorio.
- Commit de implementación: se registrará en el checkpoint de cierre.

**Estado:** migración textual implementada; Beta pendiente.


## Ampliación de verificación — 2026-12-06

Se incorpora también el requisito de los párrafos 821, 825 y 826: apagar el vehículo antes de retirar o sustituir el fusible, revisar las conexiones de instalación antes de volver a encender y suspender las pruebas si el fusible nuevo vuelve a fundirse. No se recomienda desconectar la batería como paso general.

- Commits de implementación: `f1374f98d475370a39e2f7f198b66e2e134fc611` (procedimiento inicial) y `bfa45b632714221fcd2bbb4db4f44107542c41bf` (precisión de seguridad y reinicio).
