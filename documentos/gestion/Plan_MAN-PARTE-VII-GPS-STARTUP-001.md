# Plan de implementación — MAN-PARTE-VII-GPS-STARTUP-001

- Rama: `redesign/manual-ux-2026-11-30`.
- Base protegida: `main` (NO MODIFICAR).
- Fuente: Parte VII, párrafos 264–279.
- Destino: M4 §4.4.2 «Dispositivo y componentes».
- Backup M4: blob `ecf9d1bebfe1d6174adccc27e981295a891fc3d3`.

## Alcance

Añadir el orden de puesta en marcha posterior a la conexión del arnés. La secuencia exacta de luces de la fuente no se incorpora como universal porque no identifica modelo/revisión y los indicadores varían según dispositivo y servicio.

## Pasos

1. Confirmar el conector completamente insertado y asegurado.
2. Indicar que se espere a que la unidad complete el inicio y establezca comunicación antes de continuar con las pruebas.
3. Condicionar la conexión con vehículo apagado al procedimiento del modelo.
4. Remitir fallas de inicialización/comunicación al diagnóstico M8 y a Monitoreo.
5. No recomendar desconexión de batería ni reproducir secuencias LED universales.
6. Comparar el diff contra el backup y realizar Code Review focalizado.
7. Actualizar checkpoint, changelog, tareas y Beta en el commit de implementación.

## Criterios de aceptación

- Se conserva el orden conectar → asegurar conector → esperar inicio/comunicación → continuar pruebas.
- Los indicadores se verifican según documentación exacta del modelo y servicio.
- No se presenta el patrón verde/rojo/azul como universal.
- No se añaden instrucciones de desconexión de batería.
- No se duplica el diagnóstico existente en M8.

**Estado:** listo para implementación.


## Cierre — 2026-12-06

- Párrafo de puesta en marcha añadido en M4 §4.4.2.
- Se conserva el criterio de indicadores por modelo y servicio; no se generaliza la secuencia LED.
- No se recomienda desconectar la batería.
- Diff contra backup: un párrafo agregado y ninguna eliminación; Code Review focalizado PASS.
- Beta visual pendiente.

- Commit de implementación: `967e12dcde21b4acd4ab3d4726b74efcef181ae0`.
- HTML5 conformance run `47707652312`: success; QA visual responsive run `47707652342`: in progress.
