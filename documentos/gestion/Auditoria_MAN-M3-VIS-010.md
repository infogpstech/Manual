
## Resultado de implementación
Parte II image14 e image15 se recuperan por hash y se integran como WebP independientes en M3 §4 y §6. Los recursos _14/_15 existentes se conservan porque son collages distintos. Comparación inversa HTML/CSS, IDs, referencias, alt text y límites de tamaño pasan. QA visual real pendiente.

### MAN-UX-RECEPTION-IMG-009C — implementación de image14/image15
- M3 líneas 170–187: sección §4 recepción; M3 líneas 206–220: identificación del vehículo. Se audita el contenido y la ubicación de inserción.
- Parte II image14.png (842×1264; SHA-256 28a7d985507adacaa669a43eb303ea7d59d95796bbf2d428f3723e8c208950a0) muestra cuatro pasos de recepción. Parte II image15.png (1047×1203; SHA-256 3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3) muestra seis datos de identidad y regla de cotejo con OT.
- Los recursos web existentes _14 y _15 son collages de controles interiores, no equivalentes a los originales; no se reemplazan.
- Se añaden m3_procedimiento_recepcion_vehiculo.webp y m3_identificacion_vehiculo.webp con alt descriptivos y CSS responsive dedicado.
- Respaldo M3: blob 2b82bb408120abbfb103b0d564bd90bf1bd02cdd. Respaldo CSS: blob 768775763d6f0d1e9dae2d1640388a7f6e4b12bc.
- Comparación inversa exacta HTML/CSS; IDs únicos; una referencia por recurso; assets previos image14/image15/image16/image17 preservados. QA visual desplegado pendiente.
# Auditoría visual M3 — MAN-M3-VIS-010

Fecha: 2026-12-08  
Rama: `redesign/manual-ux-2026-11-30`  
Fuentes visuales: `documentos/fuentes/manual/manual030.png`, `manual031.png`, `manual033.png`, `manual034.png`, `manual035.png`.

## Hallazgos e implementación

### Página 30 — inspección interior
- Fuente: cuatro recursos en orden _16 → _17 → _18 → _19, distribuidos en composición de dos columnas.
- Web antes del cambio: cuatro contenedores independientes apilados.
- Corrección: galería `.m3-interior-gallery` en cuadrícula 2×2; en móvil mantiene dos columnas compactas, sin carrusel ni scroll horizontal.
- Estado: implementado; QA pendiente.

### Página 31 — inspección exterior
- Fuente: vista frontal y vista posterior en secuencia vertical.
- Web antes del cambio: pareja horizontal con hint de desplazamiento.
- Corrección: `.inspection-image-stack` con dos figuras apiladas, sin hint ni scroll.
- Estado: implementado; QA pendiente.

### Página 33 — baterías
- Fuente: diagramas de serie y paralelo juntos; debajo, una composición de dos fotografías reales.
- Web antes del cambio: diagramas apilados y la composición `m1_inspeccion_de_vehiculo_8.png` referenciada dos veces con recortes opuestos.
- Corrección: diagramas en dos columnas de escritorio y una en móvil; foto compuesta _8 referenciada una sola vez, sin recortes ni duplicación.
- Estado: implementado; QA pendiente.

### Página 34 — referencias de voltaje y probador
- Fuente: tablero → adaptador → toma de corriente → probador con luz tenue/intensa.
- Web antes del cambio: el par de probador precedía a las tres figuras y el orden de toma/adaptador estaba invertido.
- Corrección: grupo `.m3-voltage-visuals` con orden DOM tablero → adaptador → toma → pareja de probador. Tablero y probador ocupan fila completa; adaptador/toma comparten fila; en móvil se apilan.
- El relé permanece bajo el encabezado «Selección del relé adecuado».
- Estado: implementado; QA pendiente.

## Cambios de código
- HTML: `modulos/modulo3.html`, commit `0d851abdcddc71ebb08cbee1dd1a6c14b3aee9c2`.
- CSS: `assets/css/style.css`, commit `556a2391b9d6652488d362dd29d193aed8c45874`.
- Extractor: `scripts/integrar_infografia_m3.py`, commit `512203920cf30989f407cbc295bfc3b500a42d7e`; se permite el conteo existente de tres capas CSS (regla base, override móvil y límite global), evitando el bloqueo falso de extracción.

## Pendientes
- QA Chromium responsive en 320/360/390/430/768/850/1024/1440 px y revisión de capturas.
- La pareja de recepción p.23 y la pareja de probador p.34 continúan como SVG recortados de páginas fuente; recuperar medios originales de Word Parte III si el workflow de extracción los publica.
- Cotejar p.35 y confirmar que las figuras de relé quedan en su sección propia.

M3 permanece abierto hasta completar QA y la comprobación de medios originales.


## Refinamiento y bloqueo del extractor
- Las figuras _16–_19 y _21/_22 reciben `loading="lazy"` y `decoding="async"` para reducir carga inicial sin alterar su orden ni proporción; HTML commit `cb917bb8e89a647b91d9a451e2bd77d882866dbd`.
- El extractor se desbloqueó del conteo CSS obsoleto (tres capas legítimas) en `512203920cf30989f407cbc295bfc3b500a42d7e`; luego se sincronizó su ALT17 con el texto accesible vigente en `2260f82018fbce2219a2ac61facd39e2859b4400`.
- Run de extracción anterior `48190565031` falló en la validación del alt de image17, no en la extracción de medios. El nuevo run `48190983497` está pendiente de resultado.


## MAN-M3-VIS-011 — actualización de QA y accesibilidad
- QA focalizado de imágenes M3 PASS en run `48190983531`; QA baterías FAIL por aserciones antiguas que esperaban una sola columna, dos imágenes recortadas _8 y dos captions separados. La fuente PDF p.33 muestra diagramas en conjunto y un solo compuesto fotográfico, por lo que se actualizó el test en vez de revertir el layout correcto.
- Script QA actualizado en commit `08bae8a9f5649037e8b2d9a4a4b725374ac988a0` para validar la fuente p.30–34 y la foto _8 una sola vez.
- Se añadió etiqueta accesible al compuesto y se corrigió el alt del relé para reflejar que las dos unidades tienen tensiones nominales distintas: HTML `8f82e7d129a699e98399cb4e97ef592c2ff436b9`, `5a4c958809926e00476c360d0ad75d3c04771be7`.
- Extractor actualizado a validación semántica de alt, commit `a116844a166a14973a5fad72e90e921b6a5f4e78`; nuevos QA/extracción pendientes.


## MAN-M3-VIS-012 — ajuste horizontal responsive
- La fuente p.33 presenta los diagramas de baterías en paralelo; p.34 presenta adaptador/toma y probadores en pares. Se ajustó el CSS para mantener dos columnas también en móvil, con gaps compactos y sin scroll horizontal.
- CSS `5525587bd8dc6d1caf256a46012e44fd4a6f35cf`; script QA `a6d5580077aaf2117c4f4da16a2c9e1d22f2c773`; HTML aria-label `afdc38c16526434859a9e29e3ade3b9b87ee66f7`.
- Pendiente: QA Chromium posterior y revisión de legibilidad en 320/390 px.


## MAN-M3-VIS-013 — extractor idempotente
- El workflow `48191917665` falló en integración de image17 por duplicación inducida por la comparación literal de la etiqueta completa: el atributo `loading="lazy"` hacía que el script no reconociera el recurso ya presente.
- Se corrigió `scripts/integrar_infografia_m3.py` para reconocer las imágenes por ruta `src` y validar que exista una sola referencia, sin depender de otros atributos: commit `5a9070e7933e57700e714b47d046ca07f442e8db`.
- HTML commit `47b539609cc717948aaad59426d01cc7141a5ffa` agrega etiqueta accesible al contenedor de la infografía de aseguramiento y dispara nueva validación.
- Pendiente nuevo run de extracción/QA.

- QA de imágenes M3 actualizado para validar la pareja de probadores en dos columnas también en móvil; commit `9403388e7e98dcd01c5554ebcc4c39080e25f73f`. Contenedor del par etiquetado accesiblemente en HTML commit `38317466bdf1db3191e305ea18b39ef86bc3b721`. Pendiente nuevo render.


## MAN-M3-VIS-014 — corrección de anclas de recepción e identidad
- La integración de image16/17 ya pasa y omite commit duplicado. La siguiente etapa falló porque `integrar_imagenes_recepcion_m3.py` esperaba una estructura anterior del HTML para insertar image14.
- Se actualizó el script para insertar image14 tras la lista de recepción, reconocer image15 existente por src y validar el alt vigente: commit `9f9f51cf60f0e6704546343d7c1f9d3cb789f9a6`.
- HTML agrega aria-label al contenedor de identidad: `f585cfe28a2848dd8da02814c66deba50a33994a`. Nuevo workflow pendiente.


## MAN-M3-ORIGINAL-TESTER-001 — medios originales Word Parte III
- Artifact `parte-iii-media-selective` confirma image19.png (796×325, SHA-256 cc6f9355…75a1cb) para luz tenue e image18.png (1607×656, SHA-256 6dca5536…c8cb8e9) para luz intensa.
- Se creó el integrador `scripts/integrar_probador_original_m3.py` para sustituir los dos recortes SVG de p.34 por PNG originales en el orden tenue → intensa; verifica integridad, dimensiones y alt/caption. Commit `a1b2b0c9525645bfb99d8bbf4a988de983eacb7c`.
- Workflow aislado M3 para aplicar el cambio sin modificar M4/M7: `599e8a37b848d16cc339a256736d51243fe79cb0`; activación `9e901124293d55f81774e1bb4db2155da167865f`.
- QA actualizado para comprobar los originales, commit `8710043396435d925cc5ae397d9eb100b43970bd`. Resultado pendiente.


## MAN-M3-ORIGINAL-TESTER-002 — integración aplicada
- Workflow `48195018781` integró las dos fotografías originales de Word Parte III en la pareja del probador, reemplazando los SVG de página 34. Orden HTML: image19 (luz tenue) → image18 (luz intensa).
- Assets verificados en rama: `m3_probador_luz_tenue_fuente.png` y `m3_probador_luz_intensa_fuente.png`; blobs `718db5d2b7ee8c56851086a07c0836124656233d` / `31b736f81c47c7cf89495bba79455f5c1972cd07`.
- El workflow falló después en la integración de recepción/identidad por rutas de registro obsoletas; se corrigieron a los documentos vigentes en commit `4ff4e51f777c9d0a7d07765cf629ad166668a042`. Reintento `888878fee71d7d47ba1e01e9c227937e765641aa` pendiente.
- QA responsive de los PNG originales pendiente.
