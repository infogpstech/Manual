# Auditoría MAN-M2-SPK-001 — fijación estructural del parlante

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `aa113a9d3fccd86fac908297ea0243e706e18d2e`.
- Fuente primaria: `documentos/fuentes/Manual Borrador_parte VII.docx`, párrafos 81–89.
- Destino: `modulos/modulo2.html`, sección 2.3.4 «Servicio de parlante».
- Respaldo exacto: `documentos/gestion/respaldo_MAN-M2-SPK-001/modulo2.html`, copia íntegra del blob `a56008b09d2fad56e9d96b68a7bc11328bc30f7e`.

## Hallazgo

M2 §2.3.4 ya exige ubicación protegida detrás del tablero, fijación a una estructura firme, propagación adecuada del sonido, evitar paneles móviles/desmontables e interferencias con mantenimiento y sistemas del vehículo. La fuente especifica que el soporte debe ser el bastidor o tubo metálico que sostiene el tablero. Esa característica del punto de fijación no está expresada en M2.

## Riesgo y dependencias

La omisión puede dejar ambiguo qué se considera una estructura firme y permitir fijar el parlante a un panel plástico que transmite vibraciones. La fuente también prohíbe paneles móviles/desmontables; M2 ya contiene esa restricción. No se debe recomendar desmontaje, perforación ni fijación en un punto sin comprobar la estructura y los sistemas próximos.

## Alcance mínimo

Añadir al párrafo de ubicación que, cuando la configuración del vehículo lo permita, el parlante se fije al bastidor o soporte metálico fijo que sostiene el tablero, no a paneles plásticos móviles/desmontables. Conservar el requisito de propagación del sonido y los límites de seguridad existentes. No modificar pinouts, imágenes, IDs, CSS, JS ni otros apartados.

## Verificación

- Cotejo directo con los párrafos 81–89 de Parte VII.
- Comparación contra respaldo exacto y Code Review focalizado.
- Inspección estática del fragmento; sin suites automatizadas locales ni dependencia de GitHub Actions.

## Estado

AUDITORÍA COMPLETADA; implementación pendiente.


## Implementación y Code Review — 2026-12-06
- M2 §2.3.4 actualiza únicamente el párrafo de ubicación: precisa la fijación al bastidor principal o al tubo/soporte metálico fijo que sostiene el tablero, cuando el diseño del vehículo lo permita.
- Se mantiene la propagación del sonido y se prohíbe fijar el parlante a paneles plásticos móviles o desmontables. No se indican puntos universales, perforaciones ni instrucciones de desmontaje.
- Diff productivo: un párrafo sustituido; cero bloques eliminados; sin cambios de imágenes, IDs, enlaces, CSS, JavaScript ni otras secciones.
- Code Review focalizado: PASS. Al revertir únicamente el párrafo nuevo se recupera exactamente el contenido del respaldo.
- Inspección estática del bloque y su contexto: PASS. No se ejecutaron pruebas de navegador, físicas ni Beta.

**Estado:** MIGRACIÓN TEXTUAL COMPLETADA; validación visual/Beta pendiente.
