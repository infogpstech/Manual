# Auditoría — MAN-BETA-TESTS-M11-001

- Fecha: 2026-12-03.
- Rama: `redesign/manual-ux-2026-11-30`.
- Archivo: `documentos/gestion/Pruebas_Beta_Manual.md`.
- Respaldo exacto previo (blob no versionado): `f6560e1978748031d5b281462180d6c62a2cab0d`.

## Hallazgo
La lista Beta sigue delimitando la revisión de escritorio a M1–M10, aunque el manual ya contiene M11 (instalación GPS de respaldo ST-907). No existe una comprobación Beta explícita de las dos vistas PDF fuente enlazadas desde M11. Esto puede dejar sin cobertura la presentación responsive y la navegación del documento original en el entorno desplegado.

## Cambio delimitado
Actualizar el rango de escritorio a M1–M11 y añadir comprobaciones de la previsualización PDF en móvil/escritorio, enlaces a páginas correctas, carga y overflow. No modificar criterios de Beta ajenos a M11.


## Reconciliación de alcance — 2026-12-05
- La hipótesis de dos vistas PDF ya no coincide con el código vigente. Historial de `modulos/modulo11.html`: commit `4063dceb7fcea7e2af7fe5077b604acb8c37a153`, mensaje «docs(manual): retirar visor PDF del ST-907» (2026-12-03).
- Inspección actual del HTML: cero etiquetas `iframe`, cero referencias `.pdf`; el medio de referencia activo es una figura local `../assets/images/imagen%20st907_referencia_arnes2.png` con alt y figcaption.
- La auditoría original queda corregida: la Beta ya no debe evaluar visores PDF retirados; debe comprobar en navegador/dispositivo real la carga, legibilidad y responsive de la figura, la tabla y el contenido del módulo.
- No se modificó producción. La aceptación Beta manual permanece pendiente.
