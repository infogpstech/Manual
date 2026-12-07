# Auditoría MAN-PARIDAD-PARTE-IV-001 — triage de candidatos de posible omisión

- Fecha: 2026-12-07.
- Fuente: Parte IV DOCX, blob Git `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- Evidencia de paridad: `word_html_parity.tsv` del artefacto `fuentes-texto-trazabilidad`, run `47740334163`.
- Destinos revisados: M2, M3, M4 y M7.
- M7 final revisado: blob `07fe776f0c5bdc2c1f19091753150d9ff1a47fec`.

## Resultado del triage de 20 candidatos POSIBLE_OMISION

| Bloque | Clasificación | Resultado |
|---:|---|---|
| 2 | Migrado | Se explicitó el uso del relé de interfaz para aislar la salida GPS y evitar corrientes de retorno en la configuración de pulso negativo de motocicleta. |
| 4 | Migrado | Se aclaró que 87a no se utiliza y que la configuración ilustrada no requiere cortar el conductor original. |
| 6 | Cubierto | M4 contiene el apartado de empalmes y su introducción. |
| 22 | Cubierto | M4 recomienda practicar la técnica de encintado antes de aplicarla. |
| 24 | Cubierto | M4 recomienda cubrir las uniones remachadas para evitar conductores expuestos. |
| 36 | Bloqueado | Pinout blanco/café a 85/30 sin identificación suficiente de GPS, arnés, relé ni variante; no generalizar. |
| 66 | Cubierto | La identificación del conductor de apagado está desarrollada en M7. |
| 67 | Cubierto | M7 explica el sistema de encendido con llave y el circuito correspondiente. |
| 68 | Cubierto | M7 incluye el acceso y la identificación en el interruptor principal. |
| 70 | Obsoleto | Referencia interna a una página de revisión que puede variar entre ediciones; se conserva el concepto en el contenido vigente, no el número de página. |
| 71 | Cubierto | M7 distingue positivo permanente, ACC, IGN y START. |
| 76 | Cubierto | M7 conserva el comportamiento del positivo permanente y su comprobación condicionada. |
| 84 | Excluido | La prueba de corte con el motor encendido puede detenerlo durante la marcha; no se publica como método genérico. M7 exige procedimiento aprobado y prohíbe pruebas exploratorias que puedan apagar el motor. |
| 87 | Cubierto | M7 describe que START entrega 12 V solo mientras se mantiene la posición de arranque. |
| 89 | Migrado | Se incorporó la distancia mínima de 20 cm desde el conector más cercano. |
| 90 | Migrado | Se incorporaron las ubicaciones alternativas de fusilera, clúster, radio y módulo de clima. |
| 93 | Bloqueado | Conexión 30/87a dependiente de un esquema específico; no publicar sin validación del modelo, relé y circuito. |
| 94 | Migrado | Se añadió el caso Ford Escape 2013–2019 con llave y sus ubicaciones específicas. |
| 96 | Cubierto | M7 explica el funcionamiento general de Smart Key/Push Start. |
| 97 | Cubierto | M7 conserva la advertencia de que las configuraciones Push Start varían entre vehículos. |

## Balance
- 20/20 candidatos de posible omisión revisados.
- 11 cubiertos por contenido existente.
- 5 migrados o completados en las subtareas MAN-PARTE-IV-IGNITION-CUT-001 y MAN-PARTE-IV-MOTO-RELAY-001.
- 1 referencia interna obsoleta, sin necesidad de migrar el número de página.
- 3 excluidos/bloqueados por riesgo o falta de contexto técnico suficiente.
- No se identifican otros candidatos de posible omisión que deban incorporarse sin revisión técnica adicional.

## Alcance pendiente
Esta auditoría cierra únicamente los 20 candidatos clasificados como POSIBLE_OMISION. Los bloques restantes marcados REVISAR_PARAFRASIS o PROBABLEMENTE_PRESENTE requieren una pasada editorial independiente; no se declara cerrada toda la paridad textual de Parte IV. La revisión visual global sigue pospuesta hasta completar la migración de las 14 fuentes.
