# Auditoría — MAN-BETA-TESTS-M11-001

- Fecha: 2026-12-03.
- Rama: `redesign/manual-ux-2026-11-30`.
- Archivo: `documentos/gestion/Pruebas_Beta_Manual.md`.
- Respaldo exacto previo (blob no versionado): `f6560e1978748031d5b281462180d6c62a2cab0d`.

## Hallazgo
La lista Beta sigue delimitando la revisión de escritorio a M1–M10, aunque el manual ya contiene M11 (instalación GPS de respaldo ST-907). No existe una comprobación Beta explícita de las dos vistas PDF fuente enlazadas desde M11. Esto puede dejar sin cobertura la presentación responsive y la navegación del documento original en el entorno desplegado.

## Cambio delimitado
Actualizar el rango de escritorio a M1–M11 y añadir comprobaciones de la previsualización PDF en móvil/escritorio, enlaces a páginas correctas, carga y overflow. No modificar criterios de Beta ajenos a M11.
