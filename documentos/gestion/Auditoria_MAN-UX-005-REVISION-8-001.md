# Auditoría visual — MAN-UX-005, ocho figuras pendientes

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD revisado: `8fa9d91a6a030538d61a99b4e851c278c2f834e1`.
- Evidencia: artefacto QA visual run 47325866054, capturas Chromium M3/M4/M7 a 1366 px y 390 px; inspección de HTML y hashes de blobs.
- Alcance: ocho imágenes pendientes de inspección binaria en el registro MAN-UX-005.

## Resultado por imagen

| Archivo | Módulo/sección | Observación visual y contextual | Resultado |
|---|---|---|---|
| `m1_inspeccion_de_vehiculo_21.png` | M3, inspección exterior | Vista frontal/lateral con etiquetas de parabrisas, VIN, faros, defensas, retrovisores, paneles, guardafango, neumáticos y copas. | PASS; ubicación y alt coherentes |
| `m1_inspeccion_de_vehiculo_22.png` | M3, inspección exterior | Vista posterior/lateral con etiquetas de parabrisas trasero, insignia, faro de freno, defensa y luz de reversa. | PASS; ubicación y alt coherentes |
| `m2_empalmes_3.png` | M4 §4.2, Wester Short | Secuencia fotográfica paso a paso del empalme; se presenta junto a su explicación. | PASS; contexto correcto |
| `m2_empalmes_6.png` | M4 §4.2, derivación/encintado | Fotografía de cableado/empalme en arnés, junto al bloque de protección y encintado. | PASS; contexto correcto |
| `m2_uso_de_terminales_remachables_2.png` | M4 §4.3 | Conector azul con cableado y nota de bloqueo específica de L200; el mismo blob está publicado en M7 como `m2_configuracion_del_relee_4.png`. | Duplicado contextual; se retira solo de M4 y se conserva en M7 |
| `m2_uso_de_terminales_remachables_4.png` | M4 §4.3 | Primer plano de conexión/terminal bajo tablero. | PASS; contexto correcto |
| `m2_uso_de_terminales_remachables_7.png` | M4 §4.3 | Conexión de terminal en zona de batería/chasis. | PASS; contexto correcto |
| `m2_configuracion_del_relee_4.png` | M7, configuración L200 | El alt identifica el conector como ejemplo de bloqueo L200; el texto precedente describe expresamente el caso Mitsubishi L200 2025. | PASS; conservar solo en este contexto específico |

## Verificación de la duplicación
- Blob M4 `m2_uso_de_terminales_remachables_2.png`: `5a9a5f992da4bab600eced5a6e48d886cb6a952b`.
- Blob M7 `m2_configuracion_del_relee_4.png`: mismo SHA de Git blob `5a9a5f992da4bab600eced5a6e48d886cb6a952b`.
- La imagen describe una conexión específica L200, no un terminal genérico. En M7 está precedida por el contexto L200 2025; en M4 aparecía dentro de una secuencia genérica de terminales remachables.
- Decisión: eliminar únicamente el contenedor duplicado de M4. Mantener el archivo y la referencia M7, sin alterar el asset ni su contenido.
- Las otras seis figuras mantienen su ubicación y alt text.

## Responsive y accesibilidad
- M3 muestra las dos vistas exteriores en paralelo en escritorio. En móvil usa un contenedor horizontal con foco de teclado y una indicación visible para deslizar y consultar la segunda imagen; ambas referencias y alt existen.
- M4 §4.2 y §4.3 apilan las secuencias e imágenes en móvil sin overflow horizontal de página; los pasos permanecen junto al texto.
- M7 conserva el ejemplo L200 junto al diagrama y al texto específico del modelo.
- El QA del commit `8fa9d91a6a030538d61a99b4e851c278c2f834e1` registró cero violaciones axe y M3/M4/M7 sin resultados incomplete; los artefactos se enlazan en checkpoint.

## Acción aplicada
- Se elimina de `modulos/modulo4.html` una sola referencia al blob duplicado L200; no se borra el archivo porque M7 lo utiliza.
- No se modifican imágenes, alt, CSS, JS, diagramas ni instrucciones técnicas.
- Comparación inversa: insertar el bloque eliminado en su posición original debe reconstruir M4 byte por byte.
