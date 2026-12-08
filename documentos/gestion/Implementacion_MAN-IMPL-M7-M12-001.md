# Implementación MAN-IMPL-M7-M12-001

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Alcance: correcciones productivas M7–M12.
- Método: inspección manual del HTML y cotejo con los hallazgos/fuentes ya documentados. Se preservó el número de imágenes y se comprobó el orden de las secuencias intervenidas. No se ejecutaron suites largas.

## M7 — secuencia GV58LAU y captions

**Archivo:** `modulos/modulo7.html`.  
**Fuente:** `documentos/fuentes/manual/manual045.png` y páginas 44–46.

- Se reordenaron las tres fotografías a conjunto → vista lateral → vista inferior, conforme a la composición fuente.
- Las tres figuras se agruparon en una secuencia accesible `image-sequence--m7`, con etiqueta descriptiva.
- Se actualizaron captions/alt para describir el componente y su vista, retirando frases editoriales como «incluido en la fuente» y «referencia visual».
- Se mantuvieron las advertencias de compatibilidad y la remisión al diagrama específico.

Verificación: 59 imágenes antes/después; índices de las tres figuras confirman conjunto < lateral < inferior. Commit `20c3d95ef7651d9a2c0868ee0277187040d26b6f`.

## M8 — lectura de consumo registrada

**Archivo:** `modulos/modulo8.html`, §8.4.2.

- «La fuente documenta una lectura puntual…» se sustituyó por «En una medición registrada de una unidad GV310LAU se obtuvo…».
- Se conserva el valor 0,58 mA y su limitación como ejemplo, no especificación universal.

Verificación: sustitución localizada; no se movieron tablas ni figuras. Commit `0e8131e23dc947ebc54bcccb323e4a87427f019d`.

## M9 — estructura de acordeones y metatexto

**Archivo:** `modulos/modulo9.html`.

- Se cerró el panel 9.3 antes del botón 9.4 para impedir que el siguiente acordeón quedara anidado dentro del panel anterior.
- Se retiró un cierre adicional al final del contenido, restableciendo la estructura de los contenedores principales.
- Se sustituyó «La fuente establece preferencia…» por instrucción directa sobre unidades REC y procedimiento de reemplazo.
- Se sustituyó la referencia «normas del manual» por criterios técnicos y de seguridad aplicables.

Verificación manual: 24 `div` abiertos y 24 cerrados; análisis de pila sin cierres excedentes ni contenedores abiertos. Commit final `f464b2630bbd595e2eaf4b57cc10efb9410fdd9e`.

## M10 — historial editorial fuera del contenido técnico

**Archivo:** `modulos/modulo10.html`; nuevo registro `documentos/gestion/Historial_versiones_manual.md`.

- Se trasladó la tabla 1.0/1.5/1.6/1.7 al registro de gestión.
- Se retiró el acordeón 10.5 «Control documental y versiones» del módulo formativo.
- Se preservaron los cuatro apartados formativos restantes y el glosario de 19 términos.

Verificación: el módulo mantiene 4 acordeones; ya no contiene el título 10.5; estructura de div balanceada (12/12). Commits: historial `f149e3a7e01555f565c3baa65a1133977ad6f651`; M10 `9fad5aca2d5ed5e15ec29ffed88ba2530cb26bad`.

## M11 — alcance de instalación y prueba ST-907

**Archivo:** `modulos/modulo11.html`.

- Se eliminó el metatexto «Este módulo reúne…» y se sustituyó por una indicación directa del alcance ST-907.
- La verificación con Monitoreo se expresó directamente como «solo la ubicación»; se conserva la prohibición de asumir bloqueo/apertura u otras funciones.
- Se corrigió la tilde de «aquí».

Verificación: 3 imágenes y 3 acordeones conservados; no se alteraron las figuras. Commit `a400b39a451a3c0868d189e1b40d6c3a6ddcf711`.

## M12 — alt del logotipo y metatexto final

**Archivo:** `modulos/modulo12.html`.

- El alt erróneo del recurso `dashcam_f13fc07518582860.webp` se sustituyó por «Logotipo de Tracklink.».
- Se corrigió la comilla duplicada del atributo alt.
- Se reformuló el párrafo «Este manual constituye una guía…» como instrucción directa para configuraciones no contempladas, conservando la remisión a documentación OEM.

Verificación: 28 imágenes antes/después; alt exacto y atributo bien formado. Commit final `3dc231551c52e43ebcf60f9a709eaa3aba0d4fb2`.

## Resultado y límites

- M7–M12 tienen cambios productivos aplicados y registrados.
- No se modificaron fuentes originales ni `main`.
- La verificación fue manual/estática; no se declara PASS automatizado nuevo.
- Pendientes no resueltos por falta de fuente/decisión: cotejo OEM de contenido JC371 en M12, y validaciones editoriales/técnicas residuales indicadas en las auditorías de cada módulo.


## Continuidad MAN-M7-IMG-011 — retirar figura duplicada/mal asignada (2026-12-08)

- Archivo: modulos/modulo7.html.
- Respaldo: blob previo da8eebd36b427b050ce3e15d2f68ea89674e37a7.
- Se retiraron del bloque posterior Honda la repetición textual sobre la fusilera y la figura Ford WEBP mal asignada. La figura Honda correcta permanece en el paso Sistema EFI; la fotografía PNG Ford permanece en el ejemplo Ford Territory.
- Se conservó el texto técnico «Relé frente a fusible». No se eliminó ningún archivo de assets ni se modificó CSS.
- Verificación estática: una referencia a la imagen Honda correcta, cero referencias al WEBP Ford incorrecto, una referencia al PNG Ford y texto técnico conservado. No se ejecutó QA de navegador posterior; pendiente.
