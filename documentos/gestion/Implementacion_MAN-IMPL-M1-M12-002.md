# Implementación MAN-IMPL-M1-M12-002

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main` (sin modificaciones).
- Fase: implementación, continuidad módulo por módulo.
- Fuentes: `documentos/fuentes/manual/manual.html`, páginas renderizadas 5–8 para M1 y 38–39 para M6.
- Checkpoint: `MAN-IMPL-M1-M12-002`.

## M1 — cotejo de fuente y estado actual

Se comparó la introducción y el contenido de M1 con las páginas 5–8 de la fuente.

- La introducción se conserva.
- Los temas originales 1.1–1.4 aparecen reorganizados en los subapartados 1.1.1–1.1.5.
- Las siete competencias de la página 7 están presentes.
- Los 14 términos originales del glosario de la página 8 están presentes en el glosario web, junto con ampliaciones.
- No se detectaron figuras técnicas independientes omitidas en las páginas fuente revisadas.
- Se verificó la iconografía: dos triángulos amarillos y uno rojo, con texto explicativo.
- La frase «Use siempre Add-a-Fuse» no aparece en ninguno de los módulos M1–M12 actuales; el pendiente antiguo no se reproduce.

**Resultado:** no se modificó `modulos/modulo1.html`; no se identificó una omisión o alteración fuente→web que justificara una corrección productiva. No se eliminaron ampliaciones por inferencia.

## M6 — fidelidad de composición de figuras

**Fuentes visuales:** páginas renderizadas 38 y 39 de `documentos/fuentes/manual/manual.html`.

**Archivos modificados:**
- `modulos/modulo6.html`
- `assets/css/style.css`

**Respaldo exacto:**
- Módulo 6: `e9a976a3c1331ac5fe1627dcb175caff5ddb2ca7`.
- CSS: `28e127eac429437d2aac311391b0f278874a5e47`.

**Cambios aplicados:**
1. `m2_prevencion_de_corto_circuito_11.png`: figura de herramientas alineada a la derecha, en el apartado de herramientas.
2. `m2_prevencion_de_corto_circuito_12.png`: trasladada junto al paso de inspección visual y alineada a la izquierda.
3. `m2_prevencion_de_corto_circuito_13.png`: secuencia colocada después del paso de aplicación de fuerza.
4. `m2_prevencion_de_corto_circuito_15.png`: figura de fusibles/conectores colocada junto al paso de desconexión de periféricos.
5. `m2_prevencion_de_corto_circuito_16.png`: secuencia colocada junto al almacenamiento de piezas.
6. La advertencia amarilla permanece después del procedimiento y no se modifica la advertencia roja de riesgo eléctrico.

Se añadieron reglas CSS específicas para conservar la composición relativa en escritorio y apilar las figuras flotantes en móvil. Las figuras se mantienen independientes; no se convierten en galería ni carrusel.

**Commits productivos:**
- HTML M6: `15d3ddaf359050a45ba05ab781d3b416eb61d022`.
- CSS: `cbeae0058ccb6a57c0b8cf8010a696c0d51c2db6`.

**Comparación y revisión estática:**
- Ocho elementos `img` antes y después.
- Cada una de las cinco rutas intervenidas aparece una vez.
- 54 etiquetas `li` abiertas/cerradas.
- 25 etiquetas `div` abiertas/cerradas.
- Los contenedores marcados `data-image-layout="static"` evitan que el script automático reagrupe las figuras independientes.
- Las reglas de escritorio conservan flotación y alineación; las reglas hasta 850 px eliminan flotación y permiten apilado sin desbordamiento.

**Limitación de QA:** se inspeccionaron directamente las páginas fuente y el código/CSS; no se obtuvo una captura renderizada del módulo web después del cambio. Por tanto, la equivalencia visual renderizada y la revisión final en móvil/escritorio permanecen pendientes. No se declara PASS visual ni se ejecutaron suites automatizadas.

## Estado de continuidad M1–M12

| Módulo | Estado |
|---|---|
| M1 | Cotejo fuente completado; sin cambio necesario |
| M2 | Implementación previa; ubicación del micrófono pendiente de validación OEM |
| M3 | Implementación previa; composición de recepción y probador de línea pendientes de evidencia/decisión |
| M4 | Correcciones previas implementadas |
| M5 | Duplicación procedimental retirada |
| M6 | Composición de figuras implementada; revisión renderizada pendiente |
| M7 | Orden GV58LAU y captions corregidos |
| M8 | Metatexto corregido |
| M9 | Estructura de acordeones y metatexto corregidos |
| M10 | Historial editorial retirado; conciliación de glosario/ampliaciones pendiente |
| M11 | Metatexto corregido; fuente aprobada ST-907 pendiente |
| M12 | Alt del logotipo corregido; guía OEM JC371 y alt restantes pendientes |

## Pendientes y siguiente paso

- M2: no modificar ubicaciones concretas del micrófono sin fuente OEM y criterio operativo aprobados.
- M3: resolver la composición con la fuente equivalente y la contradicción del probador solo con evidencia técnica suficiente.
- M6: generar/revisar la previsualización real en escritorio y móvil.
- M10–M12: continuar las tareas de conciliación de fuente, procedencia OEM y atributos alternativos registradas en `Tareas_activas.md` y `Tareas_activas_2.md`.

No se modificó `main`; no se realizaron merge ni rebase.


## Continuación de implementación — M3, M10 y M12 — 2026-12-08

### M3 — recepción y fotografías fuente (VIS-005)
- Se comparó con la página 23 del PDF renderizado en `manual.html`; la fuente contiene dos fotos independientes (saludo y entrega de llaves).
- Se sustituyó la infografía compuesta por dos recortes SVG independientes del PNG fuente `manual023.png`, con viewBox separados. El recurso original se conserva y solo se muestran las regiones de las fotografías.
- Se alineó el texto a los dos pasos fuente; se retiraron explicaciones adicionales y la solicitud de acompañamiento/documentos duplicada.
- HTML commit `93201e0b078f20527d7f69f38d84ac078b19ef91`; CSS commit `c4cd2a860d40a3814eef9276d5ba5083796aa22e`.
- Revisión estática: 2 SVG, 2 referencias al PNG, 54 li y 64 div balanceados. QA visual del recorte y responsive pendiente. El probador de línea (VIS-009) sigue abierto.

### M10 — glosario duplicado
- Se retiró el acordeón 10.4 de glosario (19 entradas) porque los 14 términos originales, incluida «Pruebas de Plataforma», ya están en el glosario de M1.
- Se conservaron los tres apartados de fabricantes; su correspondencia con la fuente continúa abierta.
- Commit `7fa73d98fc333d155f296b3704acb4fa1fe92aae`; respaldo `2bc6680574dc878af4beffc4f1864d78f3f9c341`.
- Verificación: 3 acordeones, 3 paneles, 9 div abiertos/cerrados.

### M12 — descripciones alternativas y advertencia de modelo
- Se actualizaron 18 alt después de inspeccionar los recursos; los alt genéricos, duplicados y párrafos de instrucciones se sustituyeron por descripciones visuales.
- El diagrama 4.3 está rotulado como referencia JC450 dentro de la guía JC371. Se añadió advertencia roja para impedir su aplicación a JC371 sin validación OEM; se conservó el diagrama.
- Se detectó que una figura junto al paso de montaje muestra un conjunto de limpiaparabrisas, no una ubicación de cámara; se corrigió el alt y se abrió tarea para validar su ubicación.
- Se detectó una orden de trabajo con campos personales/vehiculares rellenados; se abrió revisión de privacidad para confirmar datos de prueba o anonimizar.
- Commit `8b9a0288e5332da11c6daa9f2929ba06dbf64a62`; respaldo `f8cf0886b59e3bf969e145576e80bf36fbb1421e`.
- Verificación: 29 img/29 alt, cero duplicados no vacíos, cero patrones genéricos revisados, 57 div balanceados.

### M7 — cotejo adicional
- Página fuente 45 confirma el orden conjunto → lateral → inferior del relé GV58LAU; la corrección anterior coincide.
- La comparación Ford PNG/WEBP continúa abierta. Se inspeccionó el WebP, pero el PNG no pudo reconstruirse desde la descarga segmentada del conector. No se reemplazó ni modificó ninguno de los dos archivos.

## Pendientes vigentes
- M2: ubicación de micrófono pendiente de validación OEM.
- M3: QA renderizado de los recortes y decisión técnica del probador de línea.
- M6: QA renderizado escritorio/móvil.
- M7: cotejo de imagen Ford PNG/WEBP y auditoría integral.
- M10: trazabilidad de los apartados de fabricantes.
- M11: fuente aprobada ST-907.
- M12: fuente OEM JC371, compatibilidad del diagrama JC450, ubicación de figura de limpiaparabrisas y revisión de privacidad del formulario.


## Continuación de implementación — fuentes OEM M2/M11/M12 y resolución M3 — 2026-12-08

### M2 — ubicación del micrófono (fuente Part VII)
- Se revisaron Part VI y Part VII de `Manual Borrador`.
- Part VI confirma compatibilidad GV300W/GV310LAU y conexión: rojo a MICP, dorado a AGND.
- Part VII confirma las ubicaciones de referencia (esquina superior izquierda del parabrisas y panel central de la luz de cabina), criterios de fijación/ocultamiento, instalación a solicitud del cliente y confidencialidad.
- Las dos imágenes web coinciden con las imágenes originales image1/image2 de Part VII; no se requirieron cambios en el módulo.
- Auditoría creada: `Auditoria_MAN-M2-PERIF-001.md`. Tarea cerrada.

### M3 — brillo del probador de línea (VIS-009)
- PDF p.34 y Word Part III confirman que una luz más tenue podría indicar menor voltaje y una más intensa mayor voltaje, como referencia para seleccionar el relé.
- Se retiró la prohibición absoluta del brillo, se mantuvo la medición/verificación con multímetro y se recuperaron las dos fotografías fuente mediante SVG recortados de `manual034.png`.
- HTML commit `896eef681d7eb57bce037af85e8b7c3d8c945c2a`; CSS commit `c175b59325192a674cf1c9d27d1147dd5caaa003`.
- VIS-009 queda completado. QA renderizado de los cuatro recortes SVG (p.23 y p.34) pendiente.

### M11 — pinout ST-907 corregido
- Fuente OEM ST-907 confirma pin 86 rojo +12 V constante; pin 85 negro GND no utilizado; pines 30 verde y 87a azul identificados por color, sin función especificada en el texto.
- La tabla web se corrigió; se retiró del HTML el diagrama que asignaba incorrectamente «no se utiliza» a 30/87a. El archivo gráfico permanece en assets.
- Se añadió advertencia roja para no asignar funciones por suposición.
- Commit de trazabilidad en HTML `862825e693a95e9bb1eacc6d380212f6c3bb0d39`.
- La fotografía frontal/posterior del dispositivo presente en Word no está integrada; tarea visual parcial.

### M12 — cotejo OEM JC371
- Se verificó `Dashcam_JC371_Manual_v2.pdf/.docx` y sus medios: el diagrama JC450 y la figura de limpiaparabrisas pertenecen a la propia fuente JC371. La figura de limpiaparabrisas está correctamente ubicada; se cerró MAN-M12-VISUAL-002.
- Se precisó la advertencia del diagrama: la guía JC371 incluye una figura rotulada JC450; confirmar correspondencia del arnés/variante y no conectar solo por color.
- La ubicación de la unidad presenta dos indicaciones en la fuente; la web mantiene la advertencia sin elegir por suposición.
- SIM/IMEI, escenarios y prefijo Dash cotejados; privacidad de la orden de trabajo rellenada sigue pendiente.

### M10 — trazabilidad parcial
- Parte V menciona Audi, Volkswagen, Mercedes-Benz y BMW para alimentación temporizada; Parte VI menciona BMW, Mercedes-Benz y Porsche en restricciones de bloqueo.
- Toyota/Lexus y Mini no aparecen en el texto extraído de las partes I–VII. Sus apartados M10 se mantienen como advertencias generales, sin instrucciones específicas, pendientes de confirmación.

### Estado actualizado
- M2: fuente verificada; cerrado.
- M3: VIS-005 y VIS-009 implementados; QA render pendiente.
- M11: pinout corregido; fuente verificada; foto frontal/posterior pendiente.
- M12: fuente OEM cotejada; alts y advertencias completados; privacidad pendiente.
- M7: comparación Ford PNG/WEBP pendiente.
- M10: trazabilidad parcial de fabricantes.


### M7 — nuevo intento de recuperación del PNG Ford
- Se recuperó el PNG completo en base64 (5.48 MB; 1068×1658), pero el visor rechaza el data URI completo por límite RPC y no existe materialización local. El WebP mide 755×947; no se puede asumir equivalencia.
- No se obtuvo cotejo visual ni se modificó/sustituyó ningún recurso.
- Evidencia: `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`, BLK-017.


### M12 — mitigación de privacidad del formulario
- Como no se pudo confirmar que los valores fueran ficticios, se añadió un SVG superpuesto que oculta identidad, contacto, dirección, datos del vehículo, seriales y SIM/IMEI; se conservan las etiquetas y los recuadros de registro.
- Se eliminó el texto duplicado de «Consideraciones finales» del panel de registro y se trasladó el logotipo al acordeón final.
- HTML commits `de3077661876f0669c2fef7c8e2c2376a5bc22d4` y `92ff112ceea10c1243088cf091c48d1282003ca4`; CSS `10eaa60f4a96f77a4fe44345513c0315e21e283d`.
- Límite residual: el WebP original permanece accesible en assets; el SVG protege la vista del manual, pero no elimina la exposición del archivo directo. MAN-M12-PRIVACY-001 sigue parcial hasta reemplazo/retirada binaria segura o confirmación de que los datos son ficticios.


### M6 — validación estática de recursos e iconografía
- Se comprobaron los ocho recursos referenciados por el módulo; todos existen.
- `warning_icon.png` (amarillo) acompaña «Importante» y `warning_icon1.png` (rojo) acompaña «PRECAUCIÓN». Ambos mantienen `alt=""` intencional porque el texto adyacente comunica el significado.
- La secuencia de figuras 11 → 12 → 13 → 15 → 16 se mantiene. QA de render escritorio/móvil sigue pendiente.

### M10 — alcance de notas por fabricante
- Se cambió la introducción para aclarar que son precauciones generales, no procedimientos por marca/modelo ni sustitutos de documentación OEM.
- Toyota/Lexus y Mini no aparecen en el texto de Partes I–VII; la trazabilidad sigue parcial hasta confirmar si son ampliaciones aprobadas.
- Commit HTML: `35f2699a5cabd420101d40821574b56b69ce6aee`.
