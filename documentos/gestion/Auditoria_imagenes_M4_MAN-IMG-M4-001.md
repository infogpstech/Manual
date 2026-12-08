# Verificación de imágenes — M4

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Módulo: M4.
- Fuentes visuales cotejadas: PDF/HTML de referencia, páginas 36 y 40–52.
- Estado: **REVISIÓN COMPLETADA** para los recursos asignados a M4.

## Inventario y carga

- 24 elementos `img`, 21 rutas únicas.
- Todas las rutas están presentes en `assets/images/`.
- Las cuatro apariciones de `warning_icon1.png` son iconos rojos decorativos acompañados por texto.
- No se identificaron QR, enlaces YouTube, `iframe` ni reproductores en M4.
- Las imágenes se muestran con proporción automática en los contenedores; no se encontraron reglas de tamaño fijo cuadrado ni deformaciones evidentes.

## Correspondencia con las fuentes

| Fuente | Figura/contenido | Destino M4 | Resultado |
|---|---|---|---|
| PDF pág. 40–42 | Puntos de conexión y recorrido del arnés por el vehículo | `m4_puntos_conexion_arnes.jpg`, `m4_ruta_cableado_puerta_estribo.jpg` | Correspondencia visual y de ubicación |
| PDF pág. 43 | Cable café calibre 16 y cables de extensión calibre 22 | `m4_calibres_cableado_referencia.png` | Correspondencia directa |
| PDF pág. 47 | Kill switch de motocicleta y esquema de relé de pulso negativo | `moto_kill_switch_referencia.webp`, `moto_rele_pulso_negativo.webp` | Correspondencia directa |
| PDF pág. 48 | Secuencia del empalme Wester corto | `m2_empalmes_3.png` | Correspondencia directa |
| PDF págs. 49–50 | Empalmes, escalonamiento, protección y encintado | `m2_empalmes_4.png`, `m2_empalmes_6.png`, `m2_empalmes_7.png`, `m4_empalmes_escalonados.png`, `m2_empalmes_8.png`, `m2_empalmes_9.png`, `m2_empalmes_10.png` | Correspondencia visual |
| PDF pág. 51–52 | Aplicación de cinta y terminales remachables | `m2_uso_de_terminales_remachables_1.png`, `_3.png`, `_4.png`, `_5.png`, `_6.png`, `_7.png` | Correspondencia visual |

## Correspondencia entre módulos

- La figura de cable coaxial/fibra óptica de la página 36 se encuentra en M5 como `m5_cable_coaxial_fibra_optica.webp`, dentro de «Otros materiales utilizados». M4 conserva la explicación de cableado especial; la figura se revisará en M5, donde está colocada.
- Los diagramas de relé cortacorriente y terminales de las páginas 44–46 se encuentran en M7, junto con el procedimiento de bloqueo. No se consideran imágenes faltantes de M4 porque pertenecen a la explicación específica del sistema de bloqueo.
- El botón de pánico oculto `m2_boton_de_panico_5.png` aparece después de la asignación del pin 13 (naranja) al botón de pánico en el arnés GV300; su posición es coherente con el texto.

## Iconografía y seguridad

Las advertencias rojas de voltaje, selección de relé y conexiones se conservan porque la omisión de las precauciones puede afectar el equipo o el sistema eléctrico. Las imágenes de aviso tienen `alt=""` y texto adyacente; no son imágenes informativas independientes.

## Resultado

- Correspondencia de imágenes asignadas a M4: verificada.
- Recursos ausentes o rutas rotas: ninguno.
- Desproporciones/recortes incorrectos: no detectados en la revisión estática.
- QR/YouTube: no aplica.
- Sin cambios productivos de imágenes en M4; los recursos existentes coinciden con las fuentes.
- Continuar con M5 y revisar allí el diagrama coaxial/fibra óptica y el inventario de herramientas/materiales.


## MAN-M4-VISUAL-001 — cotejo adicional de página 40 (2026-12-08)

- La inspección directa de `manual040.png` revela dos fotografías del arnés GV58LAU y un diagrama de conexiones del arnés GV300, dispuestos como dos imágenes en la fila superior y el diagrama debajo.
- En `modulos/modulo4.html` no estaban presentes esas tres referencias; la auditoría previa de 24 imágenes/21 rutas no las había contado. Los recursos correspondientes ya existen en `assets/images/` y también se utilizan en M2: `m2_arnes_gv58lau_conector_fuente.jpeg`, `m2_arnes_gv58lau_fusible_fuente.png`, `m2_arnes_gv300_conexiones_fuente.png`.
- Corrección: se añadieron las dos fotografías como secuencia horizontal accesible y el diagrama como figura independiente a ancho completo, antes de «Selección de cables y terminales». Se conserva el uso en M2; no se mueven ni eliminan recursos.
- Inventario actualizado esperado: 27 elementos `img`, 24 rutas únicas en M4 (tres recursos compartidos con M2).
- Se detectó además que `.warning-icon` fijaba ancho y alto en 34 px, deformando la relación natural (1798×1963). Se cambió a ancho de 34 px y alto automático para preservar proporción.
- QA Chromium focalizado de M4 pendiente; el reporte general anterior mostraba cero imágenes rotas y cero overflow en M4, pero cuatro iconos con relación de aspecto incorrecta.


## Resultado QA MAN-M4-VISUAL-001 — PASS

- Commit probado: `bbec1dd14b71df3ab49025508f8add45483c4ebd`.
- Artifact: `qa-m4-visual-429`, ID `16198098516`.
- Chromium PASS en 320, 360, 390, 430, 768, 1024 y 1440 px.
- Inventario: 27 imágenes; las tres referencias recuperadas aparecen una vez y cargan. Cero imágenes rotas, cero alt ausentes, cero overflow horizontal.
- Las dos fotos del arnés están en una secuencia horizontal accesible; el diagrama GV300 se muestra debajo y ocupa el ancho del contenedor.
- Cuatro iconos de advertencia conservan la proporción natural: 34×37.1 px para la relación de origen 1798×1963.
- Capturas móvil 390 px y escritorio 1440 px revisadas; se confirma el orden de dos fotos y diagrama.
- Estado: MAN-M4-VISUAL-001 completada.


## Alineación con QA general — 2026-12-08

- Las tres figuras recuperadas de página 40 (dos fotos de arnés y diagrama GV300) tienen escalas propias por proporción y no deben cumplir el valor genérico de 260 px. Se añadieron como excepciones explícitas al inventario de imágenes generales, manteniendo la validación específica del trabajo MAN-M4-VISUAL-001.

## MAN-M4-EDIT-001 — metatexto y referencias editoriales en M4 (2026-12-08)

- Rama auditada: `redesign/manual-ux-2026-11-30`; HEAD de referencia al inicio de esta continuidad: `f01f9d3fd830340b3cfa6e40c36ca2d4a75c17cb`.
- Archivo web: `modulos/modulo4.html`, blob `a3eb08b526d073d9cf6ee148c36ef1afae4e52c3`.
- Tipo: texto editorial / metatexto.
- Hallazgos confirmados:
  - Línea 81: «Como referencia del procedimiento documentado»; la figura siguiente se presenta como «Referencia visual de calibres citados en la fuente» y el texto alternativo indica «identificados en la fuente». Son menciones al proceso/documento de origen, no al contenido técnico de la figura.
  - Línea 138: «El manual recomienda no desconectar la batería…». La instrucción técnica debe conservarse, pero la referencia al propio manual es metatexto.
  - Línea 495: «Como referencia, los requisitos de la fuente técnica se diferencian de la siguiente manera».
  - Líneas 542 y 548: «La fuente técnica contempla…» al describir compatibilidad del parlante y del sensor de nivel de combustible.
  - Línea 591: «la fuente contempla…» al explicar el procedimiento de micrófono; el párrafo también contiene una referencia cruzada a M2 §2.3.3.
- Impacto: el lector recibe comentarios sobre la procedencia o redacción del contenido en lugar de una instrucción directa. Las referencias genéricas a la fuente/manual no cumplen la norma de pureza del contenido.
- Clasificación: metatexto / redundancia editorial.
- Recomendación para fase posterior: redactar directamente las condiciones técnicas y mantener las restricciones de seguridad, compatibilidad y coordinación; no eliminar el contenido operativo. Evaluar por separado si la referencia cruzada a M2 aporta utilidad real.
- Dimensiones, relación de aspecto, alineación y viewport: no aplicables al hallazgo textual; no se registran medidas visuales no disponibles.
- Estado: ABIERTO para fase de corrección autorizada. No se modificó HTML, CSS, JavaScript, imágenes ni recursos durante esta auditoría.
- Evidencia de M4 conservada: 27 elementos `img`; QA Chromium PASS en 320/360/390/430/768/1024/1440 px, artifact `qa-m4-visual-429` (ID `16198098516`), capturas 390 y 1440 px revisadas. El HTML M4 y `assets/css/style.css` no figuran entre los cambios de los 14 commits posteriores al commit probado `bbec1dd14b71df3ab49025508f8add45483c4ebd`; por tanto, la evidencia focalizada sigue correspondiendo al código actual.


## Revalidación Chromium MAN-M4-VISUAL-001 — 2026-12-08

- Run `48162724041`, artifact `qa-m4-visual-477`, ID `16218935612`: PASS en 320/360/390/430/768/1024/1440 px.
- 27 imágenes cargadas, cero rotas, alt ausentes, overflow o errores JS/consola. Las tres figuras recuperadas de la página fuente 40 (dos fotografías del arnés GV58LAU y diagrama de conexiones GV300) permanecen una vez cada una y en el orden esperado; los cuatro iconos de advertencia conservan su proporción natural.
- Este resultado revalida la presentación responsive. MAN-M4-EDIT-001 ya fue implementada y no se reabre.
