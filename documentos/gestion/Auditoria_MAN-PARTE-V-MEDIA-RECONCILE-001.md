# Auditoría MAN-PARTE-V-MEDIA-RECONCILE-001 — exclusión de imágenes con marca de agua

- Fecha: 2026-12-07.
- Rama: `redesign/manual-ux-2026-11-30`.
- Destino: M7 §7.5, subsección de identificación de fusibles/relés de bomba.
- Backup exacto de M7 previo: blob `59eefb9a024e21ba8092c8e12cc2d1bfc503caed`.
- Assets previos: image5 `m7_bomba_fusible_diagrama_manual.png`, blob `3647a3ea64e9765ac189b8060e4425b4deb60c80`; image6 `m7_bomba_fusible_referencia_caja.png`, blob `7d98f97b4c7a85e40d9bf4020ff9048c0368f224`.

## Hallazgo
La inspección directa confirmó:
- **image5:** diagrama de caja de fusibles con marca de agua visible «ManualsLib.com».
- **image6:** fotografía de fusilera Volvo con marca de agua «RustyAutos.com».
- Ambos assets estaban referenciados en M7. La matriz anterior decía que image6 no tenía referencia; esa nota se corrige. La presencia de la imagen en el repositorio no acredita permiso de publicación.

## Decisión
- Retirar ambas figuras de M7 y eliminar sus archivos de `assets/images/` para que no se publiquen desde Pages.
- Conservar el contenido textual de identificación de fusible/relé y documentación OEM.
- Mantener image7 como ejemplo de lectura de la etiqueta «FUEL PUMP», con advertencia explícita de que el año/versión Kia no están identificados y que no sirve para seleccionar circuitos de otro vehículo.
- No reconstruir ni sustituir las imágenes por diagramas aproximados.

## Verificación
- Los dos nombres de archivo solo aparecían en M7 entre los módulos 1–12.
- La eliminación de figuras no cambia instrucciones eléctricas ni introduce pinouts.
- Pendiente: diff, HTML5, QA responsive y Beta visual después del commit.

**Estado:** corrección preparada; implementación pendiente de commit y pruebas.
