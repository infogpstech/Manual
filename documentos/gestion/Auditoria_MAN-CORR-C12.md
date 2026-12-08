# Auditoría — MAN-CORR-C12
- Fecha: 2026-12-08. Fase 3 — M3, verificación del sistema de baterías.
- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida, NO MODIFICAR.
- Archivo: `modulos/modulo3.html`; CSS `assets/css/style.css`.
- Respaldo HTML previo: blob SHA `8579c5ca9149eea07ce1cdef1e3ea93278f5a9f0`.
- Fuente PDF consolidado p.33 y DOCX Parte III p.4; render artifact `16094590575`.

## Hallazgo QA-VIS-042
La fuente presenta primero los diagramas (serie a la izquierda, paralelo a la derecha) y después las fotografías reales (serie izquierda, paralelo derecha). En M3 web estaban primero las fotografías compuestas y después los diagramas, además en orden paralelo→serie. El contenido de las cuatro figuras existe; no debe duplicarse ni eliminarse.

## Corrección
- Ordenar diagramas serie→paralelo en una fila de dos columnas desde 641 px y una columna en móvil.
- Colocar el compuesto fotográfico después de los diagramas; conservar orden serie izquierda/paralelo derecha.
- Mantener proporciones originales (altura automática, sin recorte ni altura forzada) y añadir pies/alt descriptivos.
- No duplicar las fotografías ni moverlas a M1; corresponden al apartado operativo M3.

## QA
Chromium 390/768/1366 verifica orden, agrupación, captions, carga/alt, overflow y errores JS/consola.
