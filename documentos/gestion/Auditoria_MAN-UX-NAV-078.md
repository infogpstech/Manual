# Auditoría MAN-UX-NAV-078 — destino canónico de «Volver al Índice»

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Revisión estática
- M1–M12 tienen un enlace de retorno por módulo, 12 en total.
- Todos usan `href="../index.html"` sin fragmento y etiqueta «Volver al Índice Principal».
- M1 mantiene tres anclas `href="#inicio-modulo"` para regresar al inicio del propio módulo. Se preservan.
- No aparecen enlaces activos con `#contenido-manual` ni con el fragmento antiguo `#intro_manual_borrador_i` en los enlaces de retorno.
- La cifra histórica de 16 enlaces en M2/M3/M4/M5/M7/M8/M9 no corresponde al HTML vigente.

## QA añadido
El script `scripts/qa/navigation-manual.cjs` recorre M1–M12, comprueba respuesta HTTP, destino relativo, texto, visibilidad, clic y retorno al portal con TOC listo; valida también las tres anclas de M1.

No se modifica CSS ni se crea un ID ficticio. QA pendiente.
