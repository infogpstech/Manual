# Plan de implementación UX015 — navegación profunda del módulo 3

**Tarea:** MAN-UX-NAV-092
**Checkpoint de inicio:** MAN-CP-UX-AUD-098
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Añadir navegación directa desde el índice lateral a las subsecciones internas del panel principal de M3, sin dividir el acordeón ni modificar el contenido del manual.

## Auditoría
- M3 tiene un acordeón con el protocolo completo, dos h3 y siete h4 relevantes.
- El TOC actual se construye únicamente desde .accordion.
- Varios h4 contienen texto explicativo dentro del propio heading; se utilizará data-toc-label para mostrar etiquetas breves sin reescribir el texto.
- navigateToHash debe abrir el panel ancestro de un heading enlazado antes de desplazar la página.
- El CSS del TOC no contiene estilo específico para una lista secundaria.

## Respaldos exactos
- modulo3.html: 697f3098379e6728f5a164221a7ae829cb035a29
- navigation.js: 3503d5013eceb4d0f99fcbaf6fed5a7adb7aaec0
- style.css: 46a4a3aec90c8ac0a37b2c40ec51ba138dafec7c

## Cambios delimitados
1. Añadir IDs únicos y data-toc-label a dos h3 y siete h4 de M3.
2. Añadir sublista TOC solo al acordeón de M3, con enlaces a esos nueve headings.
3. En navigateToHash, detectar .panel ancestro del destino y abrirlo antes del scroll.
4. Añadir estilos de sangría/jerarquía para .toc-sublist.
5. No cambiar texto, numeración, imágenes, orden de contenido ni la estructura principal del acordeón.

## Pruebas
- Verificar que los nueve IDs sean únicos en M3 y no colisionen con los IDs existentes.
- Confirmar que el TOC genere nueve sublinks y que cada href tenga un destino.
- Confirmar que un hash a cada heading abra el panel contenedor.
- Compilar navigation.js y comprobar llaves CSS balanceadas.
- Revisar diff contra los tres blobs de respaldo.
- Navegador real, teclado y viewports móvil/escritorio siguen pendientes de entorno autorizado.

## Aceptación
Nueve subtemas visibles bajo el enlace del protocolo M3; destinos únicos; hash abre el panel antes del scroll; etiquetas breves; no hay cambios de contenido; pruebas estáticas pasan.