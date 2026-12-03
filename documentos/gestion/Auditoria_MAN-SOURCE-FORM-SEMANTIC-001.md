# Auditoría correctiva — MAN-SOURCE-FORM-SEMANTIC-001

- Fecha: 2026-12-03.
- Rama: redesign/manual-ux-2026-11-30.
- Commit base: fab589011a5bfebf2df473bc9dedb4e034938c93.
- Evidencia: GitHub Actions run 47208977504, job extract.

## Hallazgo
La extracción y los integradores M3 anteriores superaron sus pasos. El run 49 se detuvo en scripts/integrar_formato_orden_trabajo_m3.py con «BLOCKING: imagen de formulario fuera de su contenedor semántico».

La inspección directa de modulos/modulo3.html muestra que la imagen y su enlace ampliado están dentro de un contenedor válido: div.img-container.img-formulario-orden. El auditor solo reconocía la clase alternativa img-formato-orden-trabajo y decrementaba el contador ante cualquier div de cierre, aunque fuera un div anidado no relacionado.

## Corrección
- Reconocer ambas clases válidas: img-formulario-orden e img-formato-orden-trabajo.
- Mantener una pila de divs para decrementar el nivel solo cuando se cierre el contenedor objetivo.
- Aceptar la regla CSS correspondiente a cualquiera de las dos clases.
- Mantener hashes de fuentes, tamaño/formato WebP, alt, enlace ampliado seguro, IDs únicos, presencia de las cuatro infografías y balance de llaves CSS.

## Resultado esperado
El integrador reconoce el formulario ya publicado, valida su semántica real y continúa sin alterar el HTML ni duplicar el recurso.
