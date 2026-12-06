# Auditoría MAN-PARTE-VII-RELAY-CHATTER-001 — diagnóstico de zumbido del relé

Fecha: 2026-12-06
Rama: `redesign/manual-ux-2026-11-30`
Módulo destino: `modulos/modulo7.html`
Fuente primaria: `Manual Borrador_parte VII.docx`, bloques de paridad 509–521.

## Hallazgo

La fuente describe una falla que no está documentada en M7: el relé produce zumbido o vibración por activación y desactivación repetitiva. La secuencia explicada es: el GPS activa la bobina, el relé interrumpe el circuito del que depende la alimentación de la propia bobina, esta se desactiva y restablece el circuito, y el ciclo vuelve a comenzar.

La inspección de M7 confirma que el módulo explica los terminales y las configuraciones de relé, pero no contiene los términos ni el diagnóstico de zumbido, vibración o ciclo repetitivo. La omisión es real y no está cubierta por equivalencia.

## Alcance de la fuente

- Bloques 509–514: síntoma, relación con la conexión del circuito de corte y explicación del ciclo de activación/desactivación.
- Bloques 515–521: revisión de los extremos del conductor, corrección de acuerdo con la configuración utilizada y pruebas posteriores; no dejar el relé vibrando ni con calentamiento anormal.
- La instrucción de invertir extremos no debe presentarse como regla universal: la topología depende del esquema real y de la configuración de bloqueo. M7 ya exige confirmar el diagrama del fabricante y la configuración exacta.

## Riesgos y dependencias

- Una corrección de terminales aplicada a una topología distinta puede alterar el funcionamiento del circuito intervenido.
- La vibración repetitiva o el calentamiento anormal no deben aceptarse como condición normal de funcionamiento.
- La prueba debe detenerse ante comportamiento inesperado; cualquier modificación debe realizarse con el sistema apagado y con referencia al diagrama correspondiente.
- No cambiar pinout, colores, topología ni procedimientos de corte existentes.

## Requisitos verificables

1. Incorporar en M7 un apartado breve de diagnóstico del zumbido/vibración del relé.
2. Explicar el ciclo repetitivo cuando la alimentación de la bobina depende del circuito que el propio relé interrumpe.
3. Mantener la corrección condicionada al diagrama y configuración del vehículo, sin ordenar invertir terminales de forma universal.
4. Incluir comprobación posterior de activación/desactivación, ausencia de vibración y calentamiento anormal, y recuperación del funcionamiento normal al desactivar el bloqueo.
5. No alterar otros apartados ni imágenes de M7.

## Respaldo y evidencia

- Blob exacto previo de M7: `26dad755f40d03a6dba967e23123c6d09deea433`.
- La comparación de contenido se realizó sobre M7 completo y los bloques fuente 509–521.
- No se ha modificado el módulo durante esta auditoría.


## Cierre de implementación — 2026-12-06

- Implementación: commit `63973e5c3e0af8fa024ff0a49a2a563cb90ac96a`; archivo `modulos/modulo7.html`.
- Se añadió diagnóstico del zumbido/vibración por ciclo repetitivo de la bobina, revisión con sistema apagado y verificación de conmutación estable, ausencia de vibración/calentamiento y recuperación del circuito al desactivar el bloqueo.
- La corrección quedó condicionada al diagrama del fabricante, esquema del relé y configuración real; no se trasladó como regla universal la inversión de extremos de la fuente.
- Comparación contra el respaldo blob `26dad755f40d03a6dba967e23123c6d09deea433`: PASS. Al retirar el bloque añadido, el archivo resultante coincide exactamente con el contenido previo; no hay cambios fuera de alcance.
- Code Review focalizado: PASS, sin bloqueantes. Se verificó ubicación dentro de §7.1, coherencia con las advertencias de M7 y ausencia de cambios en diagramas, pines o configuraciones existentes.
- Validación Beta visual/práctica: pendiente. No se declara prueba física ni QA de navegador.
- **Estado:** migración textual implementada; revisión estática completada.
