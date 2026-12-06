# Auditoría — MAN-PARTE-VII-GPS-STARTUP-001

Fecha: 2026-12-06  
Rama: `redesign/manual-ux-2026-11-30`  
Fuente: `Manual Borrador_parte VII.docx`, párrafos 264–279 (conexión y puesta en marcha del dispositivo GPS).  
Destino: `modulos/modulo4.html`, §4.4.2 «Dispositivo y componentes».

## Hallazgo

La fuente describe la conexión del arnés al GPS, la inserción completa del conector, el proceso de inicio y la espera hasta que el dispositivo complete la comunicación. También indica que, si el indicador azul continúa parpadeando, debe consultarse el diagnóstico antes de continuar.

M4 ya exige que el arnés quede conectado y asegurado, que los indicadores se verifiquen según la documentación exacta del modelo y servicio, y que no se asuma una secuencia universal de luces. M4 §4.4.1 también exige comprobar la comunicación y derivar fallas al diagnóstico correspondiente. Sin embargo, no expresa el orden operativo de esperar a que la unidad complete su inicio y comunicación antes de seguir con las pruebas.

## Clasificación

- Estado: **COBERTURA PARCIAL; OMISIÓN DE SECUENCIA OPERATIVA CONFIRMADA**.
- Tipo: puesta en marcha del dispositivo después de conectar el arnés.
- La secuencia de colores/estados LED descrita en la fuente no identifica un modelo ni una revisión concreta; no se debe presentar como universal.
- La instrucción de no encender el vehículo hasta que la luz azul cambie de estado queda excluida como regla general hasta validación por modelo/servicio.
- No se recomienda desconectar la batería como paso general; se conserva el criterio vigente del manual.
- El diagnóstico de fallas de comunicación se remite a M8 y a Monitoreo, sin duplicar procedimientos.

## Decisión de migración

Añadir un párrafo breve en M4 §4.4.2 que indique:

1. Confirmar que el conector del arnés esté completamente insertado y asegurado.
2. Esperar a que la unidad complete el inicio y establezca comunicación antes de continuar con las pruebas.
3. Verificar los indicadores según la documentación del modelo y servicio; no aplicar secuencias de colores universales.
4. Si el estado esperado no se alcanza, registrar la incidencia y consultar el diagnóstico de M8/Monitoreo antes de continuar.

La conexión con el vehículo apagado se expresará únicamente como condición cuando así lo indique el procedimiento del modelo.

## Evidencia y respaldo

- HEAD al iniciar: `03a4fd57398948f9e80a6e35375fdfddea5ebb83`.
- `main` protegida: `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Respaldo exacto previo de `modulos/modulo4.html` (blob): `ecf9d1bebfe1d6174adccc27e981295a891fc3d3`.
- M4 §4.4.2 ya verifica los indicadores según el modelo, pero no establece explícitamente la espera de inicio y comunicación antes de continuar con las pruebas.
- Se revisaron M1–M12: no existe otra secuencia de puesta en marcha que cubra este orden operativo.
- La fuente Word original no se modifica.

## Verificación prevista

1. Insertar el párrafo en M4 §4.4.2, junto a la verificación del dispositivo y sus indicadores.
2. Comparar el diff contra el respaldo y confirmar que no se altere ningún otro procedimiento.
3. Code Review focalizado para evitar que la secuencia LED se generalice o que se recomiende desconectar la batería.
4. Añadir prueba Beta de lectura y comprensión en móvil/escritorio.

**Estado:** auditoría y plan completados; implementación pendiente.


## Cierre de implementación — 2026-12-06

- M4 §4.4.2 incorpora la secuencia de conexión asegurada, espera de inicio/comunicación y derivación de estados anormales a M8/Monitoreo.
- La conexión con el vehículo apagado queda condicionada al procedimiento del modelo.
- No se copiaron los estados verde/rojo/azul como secuencia universal ni se añadió desconexión de batería.
- Diff contra el backup `ecf9d1bebfe1d6174adccc27e981295a891fc3d3`: un párrafo agregado, cero eliminaciones.
- Code Review focalizado: **PASS**; el texto respeta la verificación de indicadores ya existente y no duplica el diagnóstico de M8.
- Pendiente: validación Beta visual y lectura en móvil/escritorio.
- Commit de implementación: `967e12dcde21b4acd4ab3d4726b74efcef181ae0`.

**Estado:** migración textual implementada; Beta pendiente.

- Workflow HTML5 conformance: run `47707652312`, conclusión **success**.
- QA visual responsive: run `47707652342`, en ejecución al registrar esta auditoría.
