# Plan — MAN-CORR-C10
- Fecha: 2026-12-08.
- Fase: 3 — M11.
- Rama: `redesign/manual-ux-2026-11-30`.
- Auditoría: `Auditoria_MAN-CORR-C10.md`.
- Checkpoint de inicio: MAN-CP-MAN-CORR-C10-INICIO-161.

## Objetivo
Completar la etiqueta visual del pin 87a con información fuente, retirar el literal `\n` y evitar validar sin respaldo la condición de uso del pin.

## Secuencia
1. Respaldar `modulos/modulo11.html` mediante blob SHA `102de920e77de9aaf2f8d8b8c334008a4b89b14d`.
2. Añadir «Pin 87a: cable azul» al alt y pie de figura; no atribuir función ni estado de uso.
3. Reemplazar el literal `\n` por separación HTML normal.
4. Mantener la tabla y advertencia de uso sin cambios hasta aprobación técnica.
5. Extender QA M11 para verificar caption, fila 87a azul y ausencia del literal.
6. Ejecutar HTML5, Chromium responsive, revisar diff y capturas.
7. Solicitar ficha OEM/aprobación escrita para confirmar si el pin 87a debe permanecer sin uso.
8. Actualizar Beta, auditoría, backlog, changelog, bloqueo y checkpoint.

## Aceptación
- El diagrama web identifica el pin 87a como cable azul de acuerdo con el PDF fuente.
- No existe secuencia literal barra inversa+n entre el párrafo y la figura.
- La fila 87a conserva color azul; no se altera su estado de uso sin respaldo técnico.
- QA M11 sin errores nuevos, cero overflow y recursos accesibles.


## Hallazgo externo al alcance C10
El render M11 detectó solapamiento del h1 con el botón sticky; queda asignado a MAN-CORR-C09. La corrección de pin 87a y literal `\n` se mantiene separada.


## Cierre parcial verificable — 2026-12-08
- Alt/caption, literal `\n` y responsive M11: PASS; cuatro viewports, tres imágenes, cero overflow/errores.
- El color azul de pin87a coincide con PDF p.1.
- No se confirma ni cambia la condición «No se utiliza» de pin87a; BLK-006 sigue abierta hasta aprobación técnica. C10 se cierra solo en su parte descriptiva/HTML, no en la decisión eléctrica.
