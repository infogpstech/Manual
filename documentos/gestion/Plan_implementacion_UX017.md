# Plan de implementación UX017 — enlaces de retorno al inicio del módulo

**Tarea:** MAN-UX-NAV-078
**Checkpoint de inicio:** MAN-CP-UX-AUD-103
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Corregir 16 enlaces de retorno rotos y estandarizar los tres enlaces válidos de M1 para que todos vuelvan al inicio de su módulo.

## Decisión semántica
- Los enlaces están en bloques back-to-top y llevan flecha ascendente: deben regresar al inicio del módulo.
- Destino canónico: #inicio-modulo, asignado al header de cada módulo.
- Etiqueta: ↑ Volver al inicio del módulo.
- El enlace de cabecera ← Volver al Índice Principal mantiene ../index.html para regresar al portal.

## Alcance
- Añadir id="inicio-modulo" al header de M1–M10.
- Actualizar los 19 enlaces back-to-top en M1–M9 (16 rotos y 3 válidos de M1).
- No modificar enlaces del portal, TOC, acordeones ni texto técnico.

## Respaldos
- M1: 51446f4188d0d9e626b831a55058bad96f0f7aa4
- M2: d3acf55dfe4ea8251b3b6b25ecfb6e8ca290bd32
- M3: e2d8fe8b445c7eeeb23d45dc4a074ed7e7010d6d
- M4: 8c90cdbe299b30d57b2770b34f26e6d1f03f50c3
- M5: 5b6f1db4d4b1f0edb8f27c985e194a2535e05f7e
- M6: 354a8466a28de07ab83b97fcf60440199f6efbf0
- M7: c3b0133cbba949a228151b8864bd3707105a7296
- M8: 25476828928eac614a90b8e045059f59a9bb9b60
- M9: e235a5298bce7586a6b067bdb007c2046e1f3178
- M10: caf65ced21aa8950f2bff0695bd1b6483aa4e6ea

## Pruebas
1. 10/10 headers contienen id="inicio-modulo".
2. 19/19 enlaces back-to-top apuntan a #inicio-modulo y muestran la etiqueta acordada.
3. Los diez enlaces de cabecera al portal permanecen ../index.html.
4. Cero fragmentos internos rotos para los enlaces de retorno.
5. Revisar diff para confirmar que no cambió contenido técnico.
6. Browser test real pendiente de entorno autorizado.

## Aceptación
Los enlaces de retorno llevan al inicio del módulo de forma uniforme; el enlace de cabecera sigue llevando al portal; 19/19 destinos existen; no se altera contenido.

## Code Review — 2026-12-01
- Diff revisado: M1–M10 únicamente para cambios de destino/etiqueta y ancla del header.
- 10/10 headers contienen el destino; 19/19 enlaces inferiores apuntan a él; 10/10 enlaces superiores al portal permanecen intactos.
- M1 se estandarizó junto con los módulos que tenían fragmentos rotos.
- Sin cambios en contenido técnico.
- Code Review favorable. Browser test real pendiente.
