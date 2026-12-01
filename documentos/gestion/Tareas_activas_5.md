# Tareas activas — continuación 5

Continúa Tareas_activas.md y sus continuaciones 2, 3 y 4. Se abre este archivo porque Tareas_activas_4.md alcanzó 9,827 caracteres y debe mantenerse por debajo del límite normativo de 10,000.

## MAN-UX-AUD-039 — corregir rutas de imágenes en páginas de presentación
- Archivos: `presentaciones/Capacitacion_Tecnica_GPS.html` (líneas 172, 185, 255, 271, 297, 313, 327, 358, 383, 411 y 426) y `presentaciones/Plantilla.html` (líneas 181 y 192).
- Las etiquetas `img` usan `../images/...`, pero el árbol del repositorio no contiene un directorio `images/` en la raíz. Los recursos correspondientes están en `assets/images/`.
- Acción: cambiar únicamente las rutas afectadas a `../assets/images/...`; no renombrar ni mover imágenes.
- Verificación pendiente: comprobar que cada ruta relativa exista desde `presentaciones/`, revisar que no queden referencias a `../images/` y validar visualmente ambas páginas.
- Estado: hallazgo estático confirmado; pendiente de implementación. No tocar HTML/CSS/JS hasta que termine la auditoría.

## Continuidad de auditoría
- Inventario de las imágenes de M1–M10: 84 archivos bajo `assets/images/`; las rutas de imagen detectadas en los módulos resuelven a archivos versionados.
- Los cuatro recursos no usados directamente por módulos fueron revisados contra portada/presentaciones; el logotipo y la imagen de introducción de la portada tienen referencias en `index.html`. No clasificar recursos como huérfanos solo por ausencia en módulos.
- La revisión de atributos `alt` reconfirmó los casos ya registrados en MAN-UX-AUD-017; no duplicar hallazgos.
- Continúa pendiente recuperar extracción verificable y aprobada de DOCX Partes II–VII.
- Sin cambios funcionales durante auditoría.


## MAN-UX-AUD-040 — normalización del glosario M1
- Revisar acordeón 3 en `modulos/modulo1.html`: numeración omitida/repetida, formato ordinal y errata «aLTErnativo».
- Corregir consecutividad y ortografía/terminología con cotejo a fuente legible; verificar referencias del glosario.
- Estado: pendiente, auditoría estática confirmada. Sin modificación de contenido funcional.
