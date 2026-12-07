# Auditoría MAN-PARTE-IV-MOTO-RELAY-001 — configuración de pulso negativo en motocicletas

- Fecha: 2026-12-07.
- Fuente: Parte IV, sección 2.9, párrafos 3, 10–13; DOCX blob Git `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- Destino: M7, subsección «Señal de ahogador (Shock)», junto al diagrama original de relé de pulso negativo.
- M7 previo: blob `97ea05ac10a4156426e05a70968cf5dbf42a8c90`.

## Hallazgo
M7 ya advierte que la salida GPS no debe conectarse directamente a la señal CDI y exige un relé de interfaz. También conserva los diagramas de pulso negativo y la advertencia de no cortar el conductor en la configuración ilustrada. Sin embargo, no explicitaba tres datos de la configuración fuente: el terminal 87a queda sin uso, la conexión original no requiere cortar el conductor de apagado y la referencia negativa recomendada es el borne negativo de la batería.

## Decisión técnica
Se conserva el contexto de una configuración específica, no una regla universal. El texto añadido exige confirmar polaridad, función de terminales y compatibilidad con el diagrama exacto de la motocicleta y del GPS. No se publican asignaciones universales ni se sustituye la validación del fabricante.

## Alcance
Solo se modifica el párrafo que acompaña al diagrama original de pulso negativo. No se alteran las imágenes, el orden de los diagramas ni otros procedimientos. La prueba de identificación exploratoria sobre CDI permanece excluida.

## Estado
Migración textual implementada; revisión editorial/Beta pendiente.
