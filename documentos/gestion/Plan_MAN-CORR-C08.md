# Plan — MAN-CORR-C08
- Fecha: 2026-12-08.
- Fase: 3 — M2.
- Rama: `redesign/manual-ux-2026-11-30`.
- Auditoría: `Auditoria_MAN-CORR-C08.md`.
- Checkpoint de inicio: MAN-CP-MAN-CORR-C08-INICIO-153.

## Objetivo
Evitar que el botón sticky «Contenido» tape el encabezado 2.3.6 en dispositivos móviles/tablet.

## Secuencia
1. Respaldar HTML M2, CSS y script QA mediante sus blob SHA registrados en la auditoría.
2. Añadir un ID único al encabezado 2.3.6.
3. Añadir scroll-margin-top específico de 4.5rem al ID dentro del breakpoint móvil (≤850 px), sin cambiar reglas generales.
4. Extender el test focalizado para medir la separación real entre encabezado y botón sticky en seis anchos móviles/tablet.
5. Ejecutar `node --check`, revisar diff y obtener QA Chromium posterior al commit.
6. Inspeccionar capturas móvil/escritorio y comprobar que los demás criterios M2 continúan aprobados.
7. Actualizar auditoría, Beta, tarea, backlog, changelog y checkpoint.

## Aceptación
- En 320/360/390/430/768/850 px, el encabezado 2.3.6 queda al menos 8 px por debajo del botón sticky al navegar a él.
- En 1024/1440 px el control móvil permanece oculto y no se introduce desplazamiento innecesario.
- M2 mantiene seis galerías, 14 figuras, 14 imágenes cargadas, alt completo, cero overflow y cero errores JS/consola.
- No se altera el contenido técnico ni la navegación de otros módulos.


## Cierre — 2026-12-08
QA Chromium PASS 8/8, cero incidencias. Gap medido 31–32 px en los seis viewports con control sticky visible. HTML5, CSS y navegación PASS. MAN-CORR-C08 COMPLETADA.
