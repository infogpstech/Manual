# Auditoría de contenido — MAN-UX-CONT-089 / M6

## Alcance
Cotejo textual de `modulos/modulo6.html` con `documentos/fuentes/manual/manual.html`, páginas 104–108 (desinstalación y reactivación). No incluye auditoría visual ni prueba responsive.

## Respaldo
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD previo: `eec7c049b7ecbe2446d51ff7cfa0bb4ce23e32c9`.
- Blob previo M6: `3e9c7f8578b39520ae9549b24dbc2b00a2aef2c2`.
- Fuente: `documentos/fuentes/manual/manual.html`, páginas 104–108.

## Hallazgos confirmados
1. M6 incluía la preparación/localización general del GPS, pero no desarrollaba el método condicional de usar el botón de pánico instalado como referencia y seguir visualmente su recorrido hasta el arnés principal (p.104).
2. La reactivación web no especificaba el umbral fuente de servicio vencido/suspendido durante un mes o más (p.108).
3. M6 no conservaba la preferencia por unidad REC para reemplazar un equipo descontinuado ni la excepción autorizada para sustituir una unidad vigente por REC cuando no hay tiempo suficiente para reprogramarla y existe unidad compatible (p.108).

## Implementación
- Se añadió el método de localización mediante botón de pánico, condicionado a que esté instalado y su recorrido pueda identificarse; se prohíbe manipular conductores por color/ubicación y se indica escalar ante dudas.
- Se precisó el umbral de un mes o más para reactivación.
- Se incorporó preferencia REC, excepción para unidad nueva y sustitución excepcional de unidad vigente por REC con autorización documentada.

## Elemento gráfico pendiente
La fuente también contiene una figura relacionada con la localización. La matriz de medios de Partes II/III/IV/VI clasifica los recursos de Parte VI image25–42 como candidatos para M6, pero no confirma todavía la identidad exacta, los derechos ni la correspondencia de la figura de botón de pánico. No se insertó una imagen aproximada ni se reutilizó una fotografía de M2 como sustituto.

## Exclusiones
No se añadieron procedimientos de rastreo de conductores, pinouts, puntos de conexión ni reparaciones eléctricas. No se alteró el contenido seguro de desmontaje ampliado (Trim Tools, liberación de clips, protección y almacenamiento), que el registro maestro ordena conservar como ampliación hasta confirmar su origen/aprobación.

## Verificación
Revisión estática de los bloques 6.6 y 6.7 y cotejo textual con páginas 104 y 108. Sin navegador ni QA visual.
