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
