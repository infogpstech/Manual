# Auditoría visual M9 — MAN-M9-VISUAL-001

## Alcance
Cotejo de las páginas fuente 075–076 (`manual075.png`, `manual076.png`) con `modulos/modulo9.html`, centrado en figuras, iconos y presentación responsive.

## Hallazgos
- Las dos páginas fuente renderizadas no muestran diagramas, fotografías ni figuras técnicas; ambas aparecen en blanco.
- M9 contiene tres bloques de advertencia y tres iconos `warning_icon1.png`. Las advertencias se refieren a límites de bloqueo, restauración segura y reprogramación autorizada.
- Los tres iconos rojos se mantienen por el criterio del proyecto: advertencia roja cuando ignorarla puede provocar daño al sistema eléctrico o al equipo.
- No se añade material visual inexistente en las fuentes.

## QA
- Chromium focalizado en siete viewports (320, 360, 390, 430, 768, 1024 y 1440 px).
- Criterios: tres bloques/iconos, cinco acordeones expandidos, iconos cargados y con proporción natural, cero alt ausentes, cero overflow y errores JS/consola.
- Resultado pendiente de workflow.


## Resultado QA — PASS (2026-12-08)

- Artifact: `qa-m9-visual-436`, ID `16199049382`, run `48134449441`.
- Chromium PASS en siete viewports, cinco acordeones expandidos.
- Tres iconos rojos visibles de 34×37.11 px, proporción natural preservada; cero imágenes rotas/alt ausentes, cero overflow y cero errores JS/consola.
- MAN-M9-VISUAL-001 completada.

## MAN-M9-EDIT-001 — referencias a la fuente y al manual (2026-12-08)

- HTML actual: `modulos/modulo9.html`, blob `f884c1531583441a0eedf3d30440c64ae74ab9e2`.
- Línea 145 aprox.: «la fuente disponible no define una…»; el lector no necesita una explicación sobre las limitaciones de la fuente. Debe indicarse directamente qué datos o pasos requiere el procedimiento interno, sin inventar datos ausentes.
- Línea 164 aprox.: «La fuente establece preferencia por unidades REC…»; mantener el criterio técnico únicamente si está validado por el procedimiento vigente, pero eliminar la mención a la fuente.
- Línea 169 aprox.: «cumpla las normas del manual»; reemplazar por el nombre de la norma o procedimiento operativo aplicable, o una instrucción directa.
- Las referencias al manual del vehículo, documentación OEM, procedimiento interno vigente y Centro de Monitoreo son referencias operativas necesarias; no se consideran metatexto sobre la estructura del manual web.
- Estado: ABIERTO para fase de corrección autorizada. Sin cambios productivos.

## QA visual vigente
- MAN-M9-VISUAL-001 PASS en siete viewports; cinco acordeones expandidos, tres iconos rojos visibles a 34×37.11 px, cero imágenes rotas/alt ausentes, cero overflow y cero errores JS/consola.
- Las páginas fuente 75–76 no aportan figuras técnicas; no se añadieron imágenes sin respaldo.

## Implementación estructural/editorial M9 — 2026-12-08

- En `modulos/modulo9.html` se cerró el panel 9.3 antes del acordeón 9.4, evitando anidamiento accidental.
- Se retiró un cierre excedente al final del contenido.
- Verificación manual de estructura: 24 etiquetas `div` de apertura y 24 de cierre; pila de elementos sin cierres excedentes ni contenedores abiertos.
- Se reformuló el texto de reactivación REC y el criterio de cumplimiento sin referencias metatextuales a la fuente o al manual.
- Commit final: `f464b2630bbd595e2eaf4b57cc10efb9410fdd9e`.


## MAN-M9-EDIT-002 — referencia residual a la fuente (2026-12-08)

- HTML vigente `modulos/modulo9.html`, §9.4 aprox., línea 146: «la fuente disponible no define un formato completo de mensaje».
- La frase explica al lector una limitación editorial del documento fuente, no un requisito operativo. No aparece en el Word de fuente consultado.
- Recomendación: sustituir por una instrucción directa sobre el formato que debe seguirse según el procedimiento interno vigente, sin inventar un formato no documentado.
- Estado: ABIERTO para fase de corrección autorizada. Las demás menciones a manual del vehículo, documentación OEM, procedimiento interno y Centro de Monitoreo son referencias operativas legítimas.
