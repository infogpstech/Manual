# Registro de tareas activas — continuación 58

## MAN-CORR-A06 — galerías, figura duplicada y videos M7

- **Fecha:** 2026-12-07.
- **Fase:** 1 — UX y diseño responsive.
- **Prioridad:** media.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Base protegida:** main — NO MODIFICAR.
- **Estado:** IMPLEMENTACIÓN Y MOCKUP LOCAL COMPLETADOS; reproducción real de video e integración del sitio completo pendientes.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-A06-INICIO-125.

### Hallazgos y decisiones

**QA-VIS-022 — figura Lock/Unlock duplicada**
- m7_bloqueo_seguros_iconos.png aparece dos veces en el mismo bloque, con alt y pies equivalentes.
- Word Parte VI p.8 y PDF p.81–82 muestran una figura de puerta/seguros; el recurso compuesto web es complementario y no debe repetirse.
- Retirar la segunda figura y conservar una sola. No eliminar m7_sleep_mode_locks.png ni m7_sleep_mode_unlocks.png de sus contextos individuales.

**QA-VIS-076 — galerías**
- image-layout.js agrupa elementos img-container consecutivos dentro de text-block/panel.
- Ford Territory agrupa imágenes 745×232, 1581×946 y 755×947; BCM agrupa imágenes 4096×2761 y 4096×4096. La altura del recurso mayor deja áreas vacías bajo imágenes más bajas en móvil.
- Añadir clase image-sequence--m7 cuando todos los elementos de una secuencia sean m7-source-figure.
- En viewports ≤850 px, convertir esas secuencias a disposición vertical; mantener horizontal en escritorio. Las imágenes deben mantener proporción, usar max-width:100%, max-height:40vh y object-fit:contain, sin recorte ni deformación. Ocultar el hint horizontal en móvil para estas secuencias.

**QA-VIS-076 — videos**
- Seis iframes, cuatro IDs únicos; las repeticiones de qtF-RcteLsk e IfSSr1jprfs corresponden a procedimientos diferentes y se conservan.
- Los seis iframes usan youtube-nocookie, title, loading=lazy, referrerpolicy, allow y allowfullscreen.
- El primer iframe Sleep Mode (qtF-RcteLsk) carece de enlace alternativo. Añadir fallback YouTube; los otros cinco ya tienen.
- Reproducción real pendiente de prueba con conexión externa; no declarar PASS de reproducción a partir de las capturas negras.

### Archivos
- modulos/modulo7.html: eliminar la segunda figura duplicada y añadir fallback al primer video.
- assets/js/image-layout.js: marcar secuencias formadas exclusivamente por figuras m7-source-figure con image-sequence--m7.
- assets/css/style.css: apilar secuencias M7 en móvil/tablet, preservar proporciones y ocultar hint horizontal; escritorio sin cambios.

### Criterios de aceptación
1. Una sola figura compuesta Lock/Unlock en el bloque; iconos individuales conservados.
2. Ford Territory y BCM se apilan en móvil/tablet sin espacios vacíos por altura de fila.
3. Imágenes completas, proporción intacta, sin recorte ni deformación.
4. Galerías horizontales se conservan en escritorio.
5. Seis iframes y seis fallback links; IDs repetidos no se eliminan.
6. Reproducción real queda pendiente hasta probar con red; fallback visible.
7. Respaldos exactos, diff, Code Review y mockup responsive registrados.

### Nota de dependencia
El solapamiento sticky de M7 a 360/390/768 px permanece en MAN-CORR-A02; A06 no lo reabre ni lo da por corregido.

### Resultado de implementación y previsualización
- Respaldos exactos: modulo7.html SHA 337fb01e4a7752602aed660ff2178c0f8ba6f0e1; style.css SHA 756bc8018217b265f1bde4e6722e504e0f0f0331; image-layout.js SHA e3ab9c3baa9cec1187c6ce1a79aa16f8603625ca.
- HTML: figura compuesta Lock/Unlock reducida de dos copias a una; se conservan iconos individuales; se añade fallback al primer video. Resultado: 6 iframes, 4 IDs únicos, 6 enlaces fallback.
- JS: image-layout.js asigna image-sequence--m7 solo a grupos formados exclusivamente por m7-source-figure; aria-label actualizado para no prometer scroll horizontal en móvil.
- CSS: secuencias M7 verticales en ≤850 px; imágenes max-width 100%, max-height 40vh, object-fit contain. En escritorio siguen horizontales con max-width 80vw y max-height 40vh.
- Mockup Playwright 1.57.0 / Chromium 144.0.7559.96 con proporciones reales de las cinco imágenes: 390/768/1366 px. Secuencia Ford 854/1209/416 px; BCM 624/934/416 px; documentElement.scrollWidth igual al viewport. Capturas móvil/escritorio revisadas.
- Video: 6 iframes, 4 IDs únicos, 6 fallbacks. El artefacto original registró 0 solicitudes fallidas y 0 errores JS/consola, pero reproductores negros; reproducción real no validada.
- El solapamiento sticky M7 permanece bajo A02.

### Siguiente tarea
MAN-CORR-B01 — restituir las competencias de instalación de M1 con trazabilidad de la fuente.
