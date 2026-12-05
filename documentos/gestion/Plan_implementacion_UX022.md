# Plan de implementación UX022 — texto alternativo de imágenes

**Tarea:** MAN-UX-IMG-073
**Checkpoint de inicio:** MAN-CP-UX-AUD-116
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Añadir alt descriptivo a ocho imágenes informativas de M3, M4 y M7, basado en inspección visual real.

## Evidencia
- Workflow run 46716821513: success.
- Artifact descargado y ocho imágenes extraídas; manifiesto SHA-256 disponible.
- Duplicado exacto: M4 m2_uso_de_terminales_remachables_2.png y M7 m2_configuracion_del_relee_4.png.

## Alt propuestos
1. M3 m1_inspeccion_de_vehiculo_21.png — Vista frontal de una camioneta con etiquetas que señalan las partes exteriores que deben revisarse durante la inspección del vehículo.
2. M3 m1_inspeccion_de_vehiculo_22.png — Vista posterior de una camioneta con etiquetas que identifican los componentes y paneles que deben revisarse durante la inspección exterior.
3. M4 m2_empalmes_3.png — Secuencia ilustrada del empalme Wester corto: se pelan los extremos de dos cables, se cruzan y se enrollan los conductores hasta formar la unión.
4. M4 m2_empalmes_6.png — Caja de fusibles bajo el tablero; una flecha verde señala un empalme expuesto en uno de los cables del arnés.
5. M4 m2_uso_de_terminales_remachables_2.png — Conector azul de un relé con cables de varios colores y una nota manuscrita sobre las conexiones de bloqueo de una L200.
6. M4 m2_uso_de_terminales_remachables_4.png — Detalle de un conector de empalme prensado que une dos conductores del arnés debajo del tablero.
7. M4 m2_uso_de_terminales_remachables_7.png — Vista superior de la batería del vehículo, con los bornes positivo y negativo conectados y el arnés de cables junto a ella.
8. M7 m2_configuracion_del_relee_4.png — Mismo alt que el elemento 5 porque los archivos son idénticos.

## Cambio delimitado
Añadir únicamente el atributo alt a los ocho elementos img. No cambiar src, orden, tamaño, clases ni contenido técnico.

## Pruebas
- Confirmar 8/8 imágenes con alt no vacío.
- Confirmar 0 imágenes objetivo sin alt.
- Verificar diff sin cambios a src ni al resto de atributos.
- Confirmar que los dos duplicados reciben alt idéntico.

## Aceptación
Ocho imágenes informativas con alt concreto, fiel a su contenido visual y coherente con el contexto.

## Resultado de implementación — 2026-12-01
- Se añadieron los ocho alt propuestos tras inspección visual.
- Verificación: M3 2/2, M4 5/5, M7 1/1; total 8/8.
- Todos los alt son no vacíos; src y demás atributos se conservaron.
- Duplicado M4/M7 conserva alt idéntico.
- Lector de pantalla/navegador real pendiente.


## Code Review — 2026-12-01
- Diff revisado: solo ocho atributos alt y registros asociados.
- Los textos describen las imágenes observadas; no se cambiaron rutas ni atributos adicionales.
- Duplicado M4/M7 conserva texto idéntico.
- Code Review favorable. Lector de pantalla/navegador real pendiente.
