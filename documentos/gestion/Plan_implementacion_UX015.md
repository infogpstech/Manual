# Plan de implementación UX015 — navegación profunda del módulo 3

**Tarea:** MAN-UX-NAV-092
**Checkpoint de inicio:** MAN-CP-UX-AUD-098
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Añadir navegación directa desde el índice lateral a las subsecciones internas del panel principal de M3, sin dividir el acordeón ni modificar el contenido del manual.

## Auditoría
- M3 tiene un acordeón con el protocolo completo, dos h3 y ocho h4 relevantes.
- El TOC actual se construye únicamente desde .accordion.
- Varios h4 contienen texto explicativo dentro del propio heading; se utilizará data-toc-label para mostrar etiquetas breves sin reescribir el texto.
- navigateToHash debe abrir el panel ancestro de un heading enlazado antes de desplazar la página.
- El CSS del TOC no contiene estilo específico para una lista secundaria.

## Respaldos exactos
- modulo3.html: 697f3098379e6728f5a164221a7ae829cb035a29
- navigation.js: 3503d5013eceb4d0f99fcbaf6fed5a7adb7aaec0
- style.css: 46a4a3aec90c8ac0a37b2c40ec51ba138dafec7c

## Cambios delimitados
1. Añadir IDs únicos y data-toc-label a dos h3 y ocho h4 de M3.
2. Añadir sublista TOC solo al acordeón de M3, con enlaces a esos diez headings.
3. En navigateToHash, detectar .panel ancestro del destino y abrirlo antes del scroll.
4. Añadir estilos de sangría/jerarquía para .toc-sublist.
5. No cambiar texto, numeración, imágenes, orden de contenido ni la estructura principal del acordeón.

## Pruebas
- Verificar que los diez IDs sean únicos en M3 y no colisionen con los IDs existentes.
- Confirmar que el TOC genere diez sublinks y que cada href tenga un destino.
- Confirmar que un hash a cada heading abra el panel contenedor.
- Compilar navigation.js y comprobar llaves CSS balanceadas.
- Revisar diff contra los tres blobs de respaldo.
- Navegador real, teclado y viewports móvil/escritorio siguen pendientes de entorno autorizado.

## Aceptación
Diez subtemas visibles bajo el enlace del protocolo M3; destinos únicos; hash abre el panel antes del scroll; etiquetas breves; no hay cambios de contenido; pruebas estáticas pasan.

## Resultado de implementación — 2026-12-01
- Se asignaron IDs y etiquetas breves a diez headings (2 h3 y 8 h4).
- Se añadió una sublista TOC con diez destinos para M3.
- El hash a un heading interno abre su panel contenedor antes del scroll.
- Se añadieron estilos para sublista.
- Pruebas: IDs únicos, etiquetas presentes, V8 syntax PASS, CSS braces PASS.
- No se ejecutó navegador real; clicks, historial, teclado y responsive quedan pendientes.
- Corrección del conteo inicial: M3 contiene ocho h4, no siete.


## Code Review — 2026-12-01
- Diff funcional revisado: M3, navigation.js y style.css únicamente.
- Confirmados diez IDs/data-toc-label únicos y sub-TOC limitado a M3.
- Corregido el criterio de aceptación a diez subtemas.
- Sin cambios adicionales de código tras revisión.
- Validación de navegador real pendiente.
