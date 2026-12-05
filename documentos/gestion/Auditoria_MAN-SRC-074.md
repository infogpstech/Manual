# Auditoría de correspondencia — MAN-SRC-074

- Fecha: 2026-12-04.
- Rama: redesign/manual-ux-2026-11-30; HEAD auditado: f767fc7dbf974493f7c6466b8d7fa5b666c750eb.
- Fuente: Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx, diapositivas 5–13, recuperada desde Library y renderizada para inspección visual.
- Destino correcto: modulos/modulo3.html (M3 «Preparación/Recepción»). modulos/modulo2.html es «Sistemas GPS» y no es el destino de este flujo; la referencia anterior a M2 en la auditoría preliminar era una asignación equivocada.
- M3 SHA: 7604d76307f9be1e535455397e0528713b431339.

## Cotejo fuente → M3

| Fuente PPTX | Contenido confirmado | M3 actual | Estado |
|---|---|---|---|
| Diap. 5 — Paso 3, asegurar área | Vehículo estacionado; puertas abren completamente; sin tránsito de personas; sin reparación/lavado/instalación simultánea; capacidad de encendido | Líneas 161–170: preparación del área y cinco verificaciones enumeradas | COMPLETO 5/5 |
| Diap. 6 — Paso 4, inspección interior | Tablero, paneles/cubiertas, empaques de puertas, asientos/alfombrado, consola, tapicería del techo, palanca de cambios y parabrisas interior | Líneas 193–206: lista con los ocho elementos; añade comprobación de limpieza/movimiento/ajuste de asientos | COMPLETO 8/8 |
| Diap. 7 — pertenencias/evidencia | Pertenencias visibles; daños/faltantes; documentar anomalías y conservar evidencia | Líneas 207–214: pertenencias visibles, registro obligatorio en orden y evidencia fotográfica | COMPLETO |
| Diap. 8 — procedimiento de encendido | Freno de parking; transmisión neutral o P; freno/embrague cuando corresponda; encendido; observar testigos | Líneas 232–267: preparación, parking, P/neutral, freno/embrague, llave mecánica/Smart Key y registro de testigos | COMPLETO en estructura |
| Diap. 9 — testigos | Registrar los testigos que permanecen encendidos | M3 incluye paso de observación y registro de testigos | PRESENTE |
| Diap. 10 — funciones eléctricas | Revisar funciones disponibles y registrar anomalías | M3 conserva el apartado de funciones e imágenes correspondientes | PRESENTE |
| Diap. 11–12 — inspección física | Interior/exterior y condición inicial | M3 contiene inspección interior/exterior y registro de daños/faltantes | PRESENTE |
| Diap. 13 — comunicación/firma | Informar observaciones, contacto, firma y autorización para iniciar | M3 contiene comunicación, contacto, firma e inicio | PRESENTE |

## Revisión Smart Key

- La presentación PPTX, diapositiva 8, indica una pulsación del botón de arranque manteniendo el freno y el embrague si corresponde.
- El PDF fuente de recepción describe además la activación del modo de ignición mediante dos pulsaciones sin pisar pedales antes de revisar testigos.
- M3 distingue ambas acciones: activar modo de ignición para revisar testigos y luego arrancar con freno/embrague. No se detecta una instrucción inventada por el HTML, pero los pasos exactos pueden variar según el sistema Smart Key.
- **No se declara validación OEM.** Mantener la advertencia de seguir el procedimiento del fabricante y solicitar confirmación técnica para el modelo concreto antes de usar la secuencia como instrucción universal.

## Decisión

1. No añadir contenido duplicado a M2; el destino correcto es M3.
2. No modificar HTML: todos los puntos editoriales de diapositivas 5–13 ya están representados en M3.
3. Corregir la asignación histórica M2→M3 en el registro.
4. Cerrar la correspondencia editorial de MAN-SRC-074; mantener abierta únicamente la confirmación OEM/autoridad técnica de Smart Key, coordinada con MAN-SRC-079.


## Cierre editorial (2026-12-04)

- Se verificó la correspondencia de las diapositivas 5–13 de la presentación de recepción con M3. El destino correcto es M3, no M2; M2 no debe recibir contenido duplicado.
- M3 contiene los cinco criterios de preparación del área, ocho componentes interiores (incluidos empaques de puertas, techo y palanca), registro de pertenencias visibles, daños/faltantes y evidencia fotográfica previa a la intervención, verificación de P/neutral, funciones eléctricas, inspección exterior y comunicación/firma.
- Se actualizó la redacción Smart Key para retirar la secuencia fija de dos pulsaciones y el supuesto de una pulsación universal para arrancar. Ahora remite al procedimiento del fabricante y aclara que la secuencia varía por modelo.
- No se añadieron pines, conexiones ni pasos eléctricos. No se cambió CSS, JavaScript, imágenes ni navegación.
- La validación OEM específica de Smart Key sigue separada y se coordina con MAN-SRC-079; el manual no presenta una secuencia universal.
- Respaldo M3 previo: blob `7604d76307f9be1e535455397e0528713b431339`, guardado en `documentos/gestion/respaldo/2026-12-04_MAN-SRC-074/modulos__modulo3.html`.


## QA final (2026-12-04)
- Run `47391789303`: M3 a 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; responsive global 84/84 PASS, 0 incidencias.
- Navegación/teclado 156/156 PASS.
- Axe-core: 0 violaciones y 0 críticos/serios; M3 0 incomplete en 390/1366.
- Pages run `47391786791` SUCCESS.
- MAN-SRC-074 COMPLETADA para cobertura editorial y QA automatizado. La validación OEM específica de Smart Key sigue en MAN-SRC-079.
