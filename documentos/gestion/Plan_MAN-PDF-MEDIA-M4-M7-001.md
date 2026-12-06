# Plan — MAN-PDF-MEDIA-M4-M7-001

- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificar.
- Fuente: `documentos/fuentes/Manual Borrador.pdf`, páginas 41–42 y 67–73.
- Destinos: M4 (tendido del arnés) y M7 (localización de ignición, ejemplo Ford Territory y motocicletas).

## Inventario y primer cotejo
- 14 recursos PDF únicos en las páginas seleccionadas.
- p.41: img001 es completamente negro (314 B); img002 es el icono de advertencia ya representado por `warning_icon1.png`/M7; img003 es un diagrama de localización de puntos de acceso en el vehículo, sin figura equivalente localizada en M7.
- p.42: img001 es una fotografía de ruta del cableado en zona de puerta/estribo; no hay figura equivalente localizada en M4.
- pp.67–68: tablas/diagrama RY02, F29 y foto de fusilera coinciden visualmente con tres assets Ford Territory ya integrados en M7. El diagrama de relé p.68 img003 coincide con `m7_rele_ignicion_bobina_diagrama.png`.
- p.72 img003 coincide visualmente con `m7_moto_kill_switch_arnes.png`; el texto PDF añade el contexto específico Yamaha WR155. p.72 img002 es completamente negro (1585 B).
- p.73 img002 coincide con `m7_moto_cdi_senal_apagado.jpg`; img003 coincide con `m7_rele_interfaz_senal_positiva.png`. img001 es completamente negro (1173 B).
- p.68 img002 también es completamente negro (1109 B).

## Verificación obligatoria de recursos negros
Las cuatro imágenes completamente negras deben contrastarse con el render de página completa del PDF original. Se añadió al workflow la publicación de renders de páginas 41, 42, 67, 68, 72 y 73. No se eliminarán ni sustituirán medios hasta confirmar si el contenido de página está realmente negro o si el extractor no lo representa correctamente.

## Implementación prevista
1. Confirmar con renders la apariencia de los cuatro recursos negros.
2. Incorporar los dos recursos aparentemente nuevos (p.41 img003 y p.42 img001) con bytes originales, proporción y contexto; verificar nuevamente duplicidad antes de publicar.
3. Añadir a la figura ya existente de Kill Switch el contexto Yamaha WR155 que aporta el PDF, sin presentarlo como método universal.
4. Mantener como representados los recursos Ford Territory y los diagramas/fotografías de motocicleta que coinciden con assets actuales; no duplicarlos.
5. Actualizar registros y checkpoint en el commit de cierre.

## Estado
Artefactos selectivos publicados en run `47678069602`; renders de página completa añadidos al siguiente run para verificar los recursos negros. No se declara todavía cierre de este lote.
