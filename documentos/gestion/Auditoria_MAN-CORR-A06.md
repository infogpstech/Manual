# Auditoría focalizada — MAN-CORR-A06: galerías, figura duplicada y videos M7

- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint:** MAN-CP-MAN-CORR-A06-INICIO-125.
- **Hallazgos base:** QA-VIS-022 y QA-VIS-076.

## 1. Figura Lock/Unlock

En modulos/modulo7.html las líneas 594 y 596 usan exactamente m7_bloqueo_seguros_iconos.png, el mismo alt y pies de figura equivalentes. La segunda figura no aporta un estado distinto. El cotejo del Word Parte VI p.8 y PDF p.81–82 muestra una ilustración de puerta/seguros en el procedimiento fuente, no dos repeticiones del recurso compuesto web. Decisión: mantener una sola figura suplementaria y retirar la segunda repetición. Conservar los recursos individuales m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png donde se explican sus funciones.

## 2. Galerías M7

### Evidencia de estructura
assets/js/image-layout.js agrupa nodos img-container consecutivos dentro de text-block/panel. En M7 se detectan, entre otras, estas secuencias:
- Ford Territory: líneas 503, 506 y 508, todas m7-source-figure.
- Ejemplos BCM Toyota/Buick: líneas 638 y 639, ambas m7-source-figure.

### Dimensiones de las fuentes
Artefacto QA web M7 16113249254:
- Ford Territory RY02: 745×232 px.
- Ford Territory F29: 1581×946 px.
- Ford Territory fusilera física: 755×947 px.
- BCM Toyota Tacoma: 4096×2761 px.
- BCM Buick Envision: 4096×4096 px.

La fila horizontal adopta la altura de la imagen más alta. La captura móvil 390 muestra un espacio vertical grande debajo de la primera imagen del grupo Ford Territory. La galería BCM presenta el mismo problema potencial por la diferencia entre relación 1.48:1 y 1:1.

### Cotejo con fuente
- Word Parte V p.8: el ejemplo Ford Territory se presenta como una composición vertical/mixta de tablas, esquema y fotografía.
- Word Parte V p.10: los dos ejemplos BCM se muestran lado a lado en escritorio.
- Decisión responsive: en viewports ≤850 px, apilar verticalmente las secuencias formadas exclusivamente por m7-source-figure; en escritorio conservar la disposición horizontal. Esto elimina la altura compartida por imágenes con proporciones distintas sin recortar ni deformar.
- Las imágenes se muestran con max-width:100%, max-height:55vh y object-fit:contain. El hint de desplazamiento horizontal se oculta para la variante apilada.

## 3. Videos

- HTML: seis iframes YouTube privacy-enhanced, cuatro IDs únicos. qtF-RcteLsk se reutiliza para Sleep Mode y alimentación temporizada; IfSSr1jprfs se reutiliza en dos contextos de apagado de motocicletas. No son duplicados sin función y se conservan.
- Todos tienen title, loading=lazy, referrerpolicy, allow y allowfullscreen.
- Cinco iframes tienen enlace alternativo; el primero (qtF-RcteLsk, Sleep Mode) no lo tiene. Se añadirá fallback.
- Artefacto web QA: 6 iframes, 0 solicitudes fallidas, 0 errores JavaScript/consola; las capturas muestran rectángulos negros. La reproducción real no se puede confirmar desde esta evidencia; queda pendiente de prueba con conexión externa.

## 4. Dependencia sticky
QA-VIS-076 registra solapamiento del botón sticky «Contenido» con encabezados M7 a 360/390/768 px. Este punto pertenece a MAN-CORR-A02 y permanece pendiente de validación integrada; no se modifica en A06.

## Estado
Auditoría y cotejo Word/PDF/web completados. Implementación autorizada; ningún archivo productivo modificado en este documento.
