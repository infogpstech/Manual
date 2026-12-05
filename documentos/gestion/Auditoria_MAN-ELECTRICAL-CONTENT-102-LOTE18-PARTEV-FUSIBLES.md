# Auditoría MAN-ELECTRICAL-CONTENT-102 — lote 18 / Parte V: localización documental de fusibles (2026-12-05)

## Alcance
Cotejo de la Parte V del Word y las páginas 63–68 del PDF fuente con el módulo 7, especialmente §7.5.

## Hallazgo
M7 ya contenía criterios generales de identificación y restricciones de intervención, pero faltaba desarrollar el recorrido documental para localizar la caja correcta, leer la orientación/posición del esquema y distinguir fusible, relé y módulo electrónico. La Parte V también contiene ejemplos visuales de la leyenda de bomba y del Ford Territory 2025.

## Implementación
- Se amplió M7 §7.5 con pasos de consulta del manual del propietario y correspondencia entre esquema y caja física.
- Se añadió una distinción conceptual entre fusible, relé y control electrónico, y aclaración de etiquetas Fuel Pump, IG1/IG2/IGN y Main Relay.
- Se incorporó el alcance limitado del ejemplo Ford Territory 2025.
- Se conservaron las restricciones OEM y no se agregaron colores, pinouts ni instrucciones universales de corte.

## Medios
El inventario de fuentes confirma las imágenes originales de Parte V: image5.png, image15.png, image16.png e image17.png. Sus archivos binarios no están presentes en los medios desplegados de la rama ni en el artefacto de extracción textual disponible. No se inventaron imágenes ni rutas; recuperar e integrar esos originales queda pendiente.

## Revisión
Inspección estática del fragmento y del diff de M7. No se ejecutaron suites automatizadas locales ni GitHub Actions, conforme a la prioridad vigente. No se declara validación visual de imágenes porque los originales no están disponibles.

## Estado
IMPLEMENTADO PARCIALMENTE: ampliación textual integrada; incorporación de imágenes originales pendiente por disponibilidad de archivos.


## Cierre de medios y ampliación didáctica — 2026-12-05
- Binarios integrados: `ford-territory-2025-rele-encendido-ry02.webp` y `ford-territory-2025-fusible-encendido-f29.webp`; Honda Africa Twin 2022 `FUEL PUMP 10 A` se integra en el mismo bloque de ejemplos.
- M7 añade una secuencia de lectura: confirmar encabezado/modelo de tabla, buscar RY02 en tabla de relés, localizar F29 y su amperaje en el esquema de fusibles, y cotejar la caja física con el manual OEM.
- Para Honda se explica la lectura de la etiqueta FUEL PUMP y la comprobación de posición/valor en el diagrama de la variante exacta.
- No se publica image17 ni se añaden instrucciones de extracción, puentes, cortes o pinouts. La revisión visual Beta sigue pendiente.
- Estado: IMPLEMENTACIÓN TEXTUAL Y BINARIA COMPLETADA; aceptación visual manual pendiente.


## Seguimiento de image17.png — extracción selectiva (2026-12-05)

- Matriz de Parte V: image17.png, párrafo/índice de fuente 151, fotografía de caja de fusibles en el contexto Ford Territory 2025; tamaño 1,105,773 bytes, SHA-256 `f1c89c5d4dc981ccd2d375139a0dacc01bce748d80de321da736fad4d3ecd131`.
- Se habilita extracción selectiva del miembro `word/media/image17.png` desde `Manual Borrador_parte V.docx` y artifact dedicado `parte-v-image17-selectiva`. Se omite el ZIP general y se ejecuta en `[parity-only]` para no activar integradores productivos.
- La extracción y revisión visual quedan pendientes. No publicar ni asignar la foto a la tabla/diagrama Ford hasta comprobar que muestra la misma variante y que su contexto visual no induce a una correspondencia no demostrada.


## Resultado de inspección visual image17.png (2026-12-05)

- Workflow de extracción: run `47562251079` SUCCESS; artifact `parte-v-image17-selectiva`, ID `15951310143`.
- Integridad: 1,105,773 bytes; 755 × 947 px; SHA-256 `f1c89c5d4dc981ccd2d375139a0dacc01bce748d80de321da736fad4d3ecd131`, coincidente con el inventario de la fuente.
- La imagen muestra una fotografía cercana de una caja de fusibles/relés, con una flecha naranja que señala un componente y cableado visible. No se distinguen una etiqueta de vehículo, referencia de caja ni datos que permitan identificar de forma independiente el modelo, año, motor o variante.
- Aunque el texto contiguo la sitúa bajo el encabezado de información del Ford Territory 2025, la fotografía por sí sola no demuestra que la caja fotografiada corresponda exactamente a la variante de la tabla image15 y el esquema image16.
- **Decisión:** mantener image17 excluida de M7. La extracción y revisión visual quedan completadas; la correspondencia OEM permanece no demostrada. No añadir flechas, pines, ubicaciones o procedimientos derivados de inferencia.
- Sin cambios en HTML, CSS ni assets productivos.
