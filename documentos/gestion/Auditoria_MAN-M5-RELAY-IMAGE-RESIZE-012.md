# Auditoría — MAN-M5-RELAY-IMAGE-RESIZE-012

## Estado inicial
- Repositorio: `infogpstech/Manual`.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; rama protegida `main` no se modifica.
- Se leyó `documentos/gestion/NORMAS_DESARROLLO.md` íntegramente y se revisaron el checkpoint, el HTML M5, las reglas CSS específicas y el changelog.
- Archivos actuales: `modulos/modulo5.html` (SHA `f10532359290728a2c027ca7dc0f13ac03c11153`), `assets/css/style.css` (SHA `4d6adf10a364ba917697b0ec629ebc4516930ec4`), `documentos/gestion/Checkpoint.md` (SHA `82cb0766d60289b90838bb29e061d2c489c5b490`), `CHANGESLOGS.md` (SHA `3aab7ae0152671331c941d0ae8bb116ca2e217d4`).

## Hallazgos
1. `m2_empalmes_2.png` aparece una sola vez en `modulos/modulo5.html`, en la sección de relé para motocicletas, como fotografía del botón rojo de corte de motor.
2. La misma fotografía aparece en la página 47 del manual fuente, junto al tema «Configuración de Relay para algunos modelos de motocicletas». Por tanto, es un recurso fuente original y no se ha comprobado que sea duplicado u obsoleto. La norma de conservación prohíbe retirarlo sin esa justificación. La retirada solicitada queda pendiente de una excepción explícita a esa norma; el archivo fuente no se borrará.
3. Las cuatro imágenes ProLink/GV58LAU comparten reglas de altura responsiva en el bloque `MAN-M5-RELAY-ALIGN-FIX-011`: escritorio `clamp(72px,23vw,250px)`, tablet `clamp(72px,15vw,160px)` y móvil `clamp(72px,23vw,160px)`. La regla usa `width:100%`, que puede hacer que la imagen se ajuste al ancho de su contenedor antes de alcanzar la altura visual solicitada.

## Cambios ejecutables
- Reducir exactamente un 10 % los tres valores de cada `clamp()`: escritorio `clamp(64.8px,20.7vw,225px)`, tablet `clamp(64.8px,13.5vw,144px)` y móvil `clamp(64.8px,20.7vw,144px)`.
- Cambiar `width:100%` por `width:auto` y mantener `max-width:100%`, `height` común y `object-fit:contain`; así se conserva la proporción y la altura de caja idéntica. Los layouts tablet/móvil ya amplían o apilan las figuras para disponer del ancho necesario.
- No modificar captions, textos, imágenes fuente ni estructura HTML mientras se espera autorización para exceptuar la regla de conservación de la imagen de página 47.

## Respaldos
Copias íntegras de CSS, HTML, checkpoint y changelog creadas antes de la modificación en `documentos/gestion/respaldos/MAN-M5-RELAY-IMAGE-RESIZE-012/`.

## Verificación prevista
Comparar el CSS con su respaldo; comprobar las tres alturas responsive y el mismo selector común para las cuatro figuras; confirmar las cuatro referencias y que `m2_empalmes_2.png` permanezca intacta hasta obtener autorización; validar balance CSS/HTML y revisar el diff. QA visual de navegador solo se declarará si se ejecuta.


## Implementación y verificación
- `assets/css/style.css`: reducción exacta del 10 % en cada límite de altura responsiva: escritorio 72/23vw/250 px → 64.8/20.7vw/225 px; tablet 72/15vw/160 px → 64.8/13.5vw/144 px; móvil 72/23vw/160 px → 64.8/20.7vw/144 px.
- Se cambió `width:100%` a `width:auto`, conservando `max-width:100%`, altura explícita compartida y `object-fit:contain`. De este modo la imagen conserva su proporción y la caja de imagen utiliza la misma altura CSS para las cuatro figuras.
- No se modificó el HTML: el respaldo y el archivo actual son idénticos; se mantienen las cuatro referencias, captions y el orden de presentación.
- La fotografía `m2_empalmes_2.png` no se retiró: se confirmó que aparece en la página 47 del manual fuente, en el tema de relé para motocicletas. No se ha demostrado que sea duplicada u obsoleta. Su retirada queda pendiente de autorización expresa como excepción a la norma de conservación.
- Validación estática: cssBraces=PASS; desktopHeight=PASS; tabletHeight=PASS; mobileHeight=PASS; autoWidth=PASS; objectFit=PASS; allFourReferences=PASS; motorcyclePhotoSingleReference=PASS; htmlUnchanged=PASS; cssDifferent=PASS.
- Diff CSS contra respaldo: únicamente reemplazo del bloque final de dimensiones para las cuatro imágenes; no se modificaron reglas ajenas al alcance.
- Code Review estático: PASS, sin deformación por escalado no proporcional y con altura CSS compartida en los tres breakpoints.
- QA visual real en navegador: pendiente/no disponible; no se afirma inspección visual.
- Respaldos se conservarán hasta completar la decisión pendiente sobre la fotografía y después se limpiarán.
- `main` permanece sin cambios.

- Limpieza: los cuatro respaldos temporales se compararon y eliminaron después de la revisión estática y Code Review.
- Estado final de esta ejecución: reducción de tamaño aplicada y registrada; la retirada de `m2_empalmes_2.png` permanece pendiente de autorización como excepción, porque es una imagen fuente original.


## Ajuste complementario — igualdad de contenedores
- Se ajustaron los contenedores figure de las cuatro imágenes para compartir exactamente la misma altura dentro de cada breakpoint, además de mantener una altura de imagen común.
- La altura de imagen se controla mediante una variable CSS responsiva compartida. Cada contenedor reserva además 4rem para el pie de foto.
- Las alturas de imagen se mantienen: escritorio clamp(64.8px,20.7vw,225px); tablet clamp(64.8px,13.5vw,144px); móvil clamp(64.8px,20.7vw,144px). La altura total del contenedor es la altura de imagen más 4rem.
- Se conserva la proporción mediante width:auto, max-width:100% y object-fit:contain. No se modifica el HTML ni se eliminan recursos. QA visual en navegador pendiente.


## Retirada solicitada — MAN-M5-REMOVE-MOTO-IMAGE-014 (2026-12-11)
- El usuario reiteró expresamente que la imagen `m2_empalmes_2.png` debía retirarse del manual web.
- Se eliminó únicamente el bloque `figure` que mostraba esa fotografía en `modulos/modulo5.html` (antes líneas 304–307).
- Se conserva intacto el archivo original `assets/images/m2_empalmes_2.png` y la fuente documental. La imagen deja de mostrarse en el módulo web, sin borrar el recurso fuente.
- Se mantiene el diagrama `m2_empalmes_1.png` y el resto del contenido de la sección.
- Esta retirada se registra como excepción solicitada expresamente por el usuario a la regla de conservación de imágenes originales. La autorización no implica borrar el recurso del repositorio.
- Validación posterior: comprobar ausencia de la referencia en el HTML, integridad de las etiquetas y que las imágenes/diagramas restantes sigan presentes. QA visual en navegador pendiente.
