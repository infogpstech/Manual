# Plan — MAN-M4-VISUAL-002

## Alcance
Corregir en `modulos/modulo4.html` la secuencia de contenido e imágenes de acuerdo con las páginas fuente 37 y 40–52. No modificar otros módulos, CSS global, JavaScript, botones, acordeones ni panel lateral.

## Respaldo
- HEAD de inicio: `98ddacc551f09a8e92b75ee6ad734085481332ee`.
- Blob previo de `modulos/modulo4.html`: `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55`.
- Copia exacta de respaldo: blob `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55`.

## Implementación
1. Cambiar el título 4.4.5 a «Higiene y limpieza»; conservar el texto de organización/recogida de herramientas y el checklist exigido por la fuente.
2. Colocar la advertencia de distribución antes de la extensión del arnés.
3. Ordenar el bloque de extensión, mapa, distribución/tendido y fotografía de ruta antes de la selección de cables.
4. Mover `m4_empalmes_escalonados.png` junto al contenido de calibres y añadir el triángulo amarillo al aviso de calibre 22, sin duplicar texto.
5. Reordenar las figuras de empalmes tipo T y encintado conforme a las páginas 49–50.
6. Mantener abierto el hallazgo de la secuencia fotográfica de la página 51 hasta identificar el medio original exacto; no recrear ni sustituir recursos.
7. Conservar los controles y la navegación existentes.

## Verificación
- Comparar el diff contra el blob de respaldo y confirmar que solo cambia el orden/ubicación de contenido e imágenes y el título/aviso señalados.
- Verificar rutas de imágenes, orden del DOM, conteo, etiquetas y ausencia de duplicados.
- Ejecutar QA focalizado M4 en los viewports disponibles y revisar el resultado. No declarar QA visual renderizado si no hay captura web verificable.
- Code review de alcance, semántica y estructura.

## Estado
Plan registrado antes de implementar. Pendiente de ejecución.
