# Pruebas Beta — adenda MAN-M11-LAYOUT-005

Fecha: 2026-12-08  
Rama: `redesign/manual-ux-2026-11-30`  
Base auditada: `b358f0354809364ba13e4d6968cb2b957048deec`

## M11 — composición de dispositivo y arnés

- [ ] Comparar PDF p.1 y Word p.1 renderizados con web a 390, 768 y 1366 px.
- [ ] Confirmar que la vista del dispositivo acompaña al texto introductorio/recomendaciones.
- [ ] Confirmar que el diagrama del arnés aparece debajo del bloque anterior, centrado, con llamadas y etiquetas legibles.
- [ ] Confirmar orden natural en móvil, sin anteponer el arnés al texto.
- [ ] Verificar proporción intrínseca, tamaño relativo, recorte, alineación, pies y alt.
- [ ] Confirmar carga única de ambas imágenes, cero overflow, cero errores JS/consola.
- [ ] Inspeccionar manualmente las capturas; el PASS técnico no sustituye el PASS de composición.
- [ ] Ejecutar Code Review y actualizar auditoría/checkpoint tras la corrección.

## M11 — privacidad de orden de trabajo (pendiente independiente)

- [ ] Confirmar si los datos visibles en `st907_orden_trabajo.webp` son ficticios.
- [ ] Si no son ficticios, preparar una copia anonimizada y resolver el acceso público al original sin alterar la fuente OEM.
