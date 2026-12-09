# Plan MAN-M3-TOOLS-MIGRATION-001

## Objetivo
Reubicar el catálogo general de herramientas en la posición correspondiente a la sección III del manual fuente y conservar M5 como módulo de seguridad.

## Fases ejecutadas

1. **Verificar la fuente:** revisar `manual.html` y las páginas renderizadas 14–20; confirmar que la sección III precede a la sección IV.
2. **Auditar el contenido web:** localizar el catálogo en M5 §5.1 y el checklist logístico ya existente en M3.
3. **Respaldar:** conservar los blobs originales de M3, M5 y CSS antes de editar.
4. **Migrar:** incorporar las herramientas en M3 §3.1, conservar el checklist como §3.1.1 y desplazar la recepción a §3.2 y la preinstalación a §3.3.
5. **Ordenar imágenes:** alinear multímetro, probador, destornilladores, cúter, pelacables, remachadora y otras herramientas con las páginas 14–20; mantener figuras independientes y proporcionadas.
6. **Limpiar M5:** retirar el catálogo y la lista duplicada de materiales; conservar únicamente los procedimientos de seguridad y renumerarlos 5.1–5.3.
7. **Code review y QA:** comparar con respaldos, comprobar IDs, contenedores, paneles, rutas de imágenes y orden DOM.

## Resultado

Fases 1–7 implementadas. Los resultados estáticos están registrados en `Auditoria_MAN-M3-TOOLS-MIGRATION-001.md`. No se modificaron `main`, JavaScript, los archivos fuente ni los recursos originales.

## Presentación

Las figuras de herramientas son independientes, centradas, con proporción preservada y límite responsive de 560 px de ancho/420 px de alto. No se usa una galería horizontal. La disposición final renderizada en navegador debe revisarse en móvil y escritorio antes de declarar paridad visual.

## Pendientes

- Capturas reales del módulo web en móvil y escritorio.
- Localizar la imagen independiente exacta del relé de página 20.
- Confirmar la discrepancia de la ilustración de página 19, titulada «Remachadora» en la fuente.

## Criterio de cierre

Cerrar cuando las capturas web se hayan comparado con las páginas fuente, las dos discrepancias gráficas se hayan resuelto o formalmente aceptado y la navegación entre M3/M5 se haya probado.

- Commit de implementación aplicado: `c4cb0180e5380a36ac4b0a2759d6d79e9a164c80`.


## QA renderizado

- PASS: captura real de M3 en Chromium en siete anchos; sin overflow horizontal ni imágenes rotas.
- PASS: revisión visual de capturas a 390 y 1440 px; secuencia de herramientas legible y vertical.
- Corrección de prueba: la expectativa antigua de una imagen de encendido combinada se reemplazó por las dos imágenes vigentes; se añadieron aserciones específicas para las siete imágenes de herramientas.
- Pendiente: reejecutar el workflow después del cambio de pruebas y cerrar sus resultados.

- Añadida asociación accesible entre el botón 3.1 y su región de contenido; el workflow se reejecutará al publicarse el cambio.

- Ajuste responsive adicional: las siete figuras tienen `data-image-layout="static"`; el test verifica contenedor ≤560 px, imagen ≤560 px/420 px, object-fit contain y secuencia vertical.

- Se actualizó el verificador de extracción vectorial para validar las dos imágenes JPEG separadas del paso 4, conservando la validación del vector fuente y del diagrama de cambios.

- Integración automatizada M5→M3 alineada: el script heredado ahora valida la ubicación nueva y no reinserta contenido en M5; el workflow identifica el paso como validación de migración.

- QA navegación: el test ahora verifica apertura del panel 3.1 y selecciona recepción por ID, sin asumir que recepción sigue siendo el primer acordeón.

- Corregido el parser del integrador: la condición static y la pertenencia al panel se derivan del stack de contenedores, no de atributos inexistentes en la etiqueta img.
