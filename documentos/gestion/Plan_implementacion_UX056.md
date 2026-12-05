

## Resultado de integración
- Imagen original recuperada y cotejada con PDF p.25; fuente SHA-256 61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad.
- WebP generado (163410 bytes; SHA-256 c2e9c2c1fbafffafeaf2a20bde0c33879429b3ce042443ec21c9acb83389da13), referencia única insertada en M3 y CSS responsive dedicado.
- Comparación inversa exacta, IDs únicos, alt text, llaves CSS y formato WebP validados.
- QA de navegador desplegado pendiente.
# Plan UX056 — publicación de infografía original image16 en M3

**Tarea:** MAN-UX-IMG-MATRIX-004  
**Subfase:** MAN-UX-IMG-MATRIX-004C  
**Rama:** redesign/manual-ux-2026-11-30

## Fuente verificada
Parte II image16.png, extraída del DOCX por el workflow existente; 1090×1042 px. Cotejada visualmente con PDF p.25. Contiene cinco verificaciones: vehículo estacionado, apertura de puertas, ausencia de tránsito de personas, inactividad de trabajos simultáneos y capacidad de encendido.

## Cambios previstos
- Publicar WebP optimizado en assets/images/m3_aseguramiento_area_trabajo.webp.
- Insertarlo en M3 tras «Verificaciones previas del área de trabajo» y antes de la sección 4.
- Añadir clase CSS dedicada, fluida, máximo 680px, altura automática y sin recorte.
- Mantener intacta la lista textual ya existente.

## Respaldos exactos
- M3: blob 899e6b1fb98ed8cb58c0d14ccda40a0b711ce74a.
- CSS: blob bf8eb8f4fe04647f4f2c3749b1a40df9fe5783e9.

## Pruebas y aceptación
- Cotejo visual con PDF p.25.
- Hash del medio original y del WebP.
- Comparación inversa byte por byte de HTML y CSS.
- IDs únicos, una imagen, alt descriptivo, CSS balanceado y WebP válido.
- QA desplegado móvil/escritorio y teclado pendiente.

## Resultado
La extracción y cotejo del recurso fuente están completados. La integración y las verificaciones estáticas se ejecutan en GitHub Actions; el resultado y hashes se incorporan al checkpoint generado por el script.


## Incidencia de ejecución
Run 46790857886: extracción PASS; integración detenida antes de modificar archivos por ausencia de Pillow. Se añade Pillow a dependencias y se reintenta; no se relajaron pruebas ni criterios de aceptación.


## Incidencia de comparación inversa
Run 46790984562: extracción PASS y Pillow disponible. La validación detectó que el bloque insertado incluía el cierre UL preexistente. Se ajusta el bloque para que solo contenga el div nuevo y se preserve el HTML original al retirar la inserción.


## Incidencia de salto de línea
Run 46791139797: extracción y Pillow PASS; el script detectó que la reconstrucción de la lista usaba un literal de barra invertida+n. Se cambia a chr(10) y se protege la reejecución para no duplicar el recurso.


## Persistencia Git
Se incorpora commit y push explícito en el script automatizado; el commit funcional incluirá M3, CSS, WebP y todos los registros de gestión. Se verificará la existencia del commit en la rama tras la ejecución.


## Cierre de implementación
Commit funcional b92122d4f21f9e8a18b24aae8fb183c7765a3a4e; workflow 46791508512 SUCCESS. El asset y la referencia única en M3 se verifican desde GitHub. Quedan pendientes despliegue Pages y QA visual real responsive/teclado.
