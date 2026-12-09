# MAN-M3-TOOLS-MIGRATION-001 — herramientas en el orden fuente

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` (NO MODIFICAR).
- Estado: IMPLEMENTACIÓN APLICADA; QA estático PASS; QA visual renderizado PENDIENTE.

## Requisitos
1. Verificar la ubicación exacta en `documentos/fuentes/manual/manual.html` antes de elegir el módulo.
2. Migrar el contenido de herramientas desde M5 al lugar de la sección III, páginas 14–20, respetando la secuencia anterior al protocolo de trabajo de la sección IV.
3. Mantener en M5 las medidas de seguridad, retirando únicamente el catálogo general y la lista duplicada de materiales.
4. Alinear imágenes, textos y orden con las páginas fuente; conservar proporción y presentación responsive.
5. Mantener controles, navegación, contenido no relacionado y rama protegida intactos.

## Auditoría y plan
- Auditoría: `Auditoria_MAN-M3-TOOLS-MIGRATION-001.md`.
- Plan: `Plan_MAN-M3-TOOLS-MIGRATION-001.md`.
- Fuente visual: `manual014.png`–`manual020.png`; sección III, páginas 14–20.

## Implementación
- M3: nueva sección 3.1 Herramientas y equipamiento técnico; 3.1.1 Preparación logística y materiales; recepción pasa a 3.2; consideraciones de preinstalación pasan a 3.3.
- M5: se retira el antiguo catálogo 5.1; seguridad queda organizada en 5.1–5.3.
- Imágenes en secuencia fuente: multímetro → probador → destornilladores → cúter → pelacables → remachadora → otras herramientas → materiales.
- Se elimina de M5 la lista duplicada de materiales; se conserva la lista logística de M3 y sus tres figuras.
- CSS responsive acotado a las figuras de herramientas de M3.

## Respaldos
- M3: `9b0daea9c45b039db04fe589eea2158aa468ec8b`.
- M5: `3daeecf6974e5588be5de8d0cef1559cd0336098`.
- CSS: `be234fe181fc47c2e59a546f7c08ec252dc4a069`.

## QA ejecutado
- Orden de figuras fuente/web: PASS.
- Rutas de imágenes: PASS, cero ausentes.
- IDs duplicados M3: cero.
- Contenedores DIV balanceados M3/M5: PASS.
- Acordeones/paneles M3 4/4 y M5 3/3: PASS.
- Catálogo e imágenes de herramientas fuera de M5: PASS.
- CSS: llaves balanceadas; selector limitado a M3.
- No se ejecutó navegador/captura web: no declarar QA visual PASS.

## Pendientes
- Capturas renderizadas en escritorio y móvil, comparación directa con páginas 14–20.
- Localizar la figura independiente exacta del relé de p.20; no sustituirla por una imagen de otro apartado.
- Confirmar la discrepancia de la imagen de p.19 (rótulo «Remachadora» frente a apariencia de pinza de corte).
- Prueba de navegación y acordeones M3/M5 en navegador real.

## Continuidad
No modificar `main`. Al completar la revisión visual, cerrar esta tarea y continuar con la siguiente prioridad del registro general.
- Commit de implementación: `c4cb0180e5380a36ac4b0a2759d6d79e9a164c80`.


## Seguimiento de QA renderizado — 2026-12-09

- PASS: `QA focalizado de imágenes M3`, 7 viewports (320–1440 px), sin fallos ni overflow; capturas revisadas a 390 y 1440 px.
- La prueba de baterías detectó únicamente una expectativa obsoleta sobre la imagen de encendido combinada. Se actualizó para validar las dos imágenes separadas ya aprobadas en la tarea anterior.
- Se añadió a la prueba de layout una validación de orden DOM, carga, texto alternativo, proporción y apilado de las siete figuras de herramientas.
- Respaldos exactos de scripts: batería `f3ae326dfadc5aeb2bd8167706843197232cbf83`; layout `c84d7a3eb1902797b1b9cab516213fcbef93ef3f`.
- Reejecución del workflow tras esta corrección: pendiente.

- Accesibilidad: el acordeón 3.1 tiene ID estable y el panel está asociado mediante `aria-labelledby` y `role="region"`.
- Commit de pruebas: `58358d71f2885a6f9cf4daf5fcbc092f579871ac`.
- Backup previo a ajuste de accesibilidad M3: `43fc67a37d4923251b612bd45fa496d416b7f280`.

- Corrección de auto-layout: las siete figuras de herramientas quedan marcadas como estáticas para impedir agrupación automática; el collage se limita a 560 px. Test ampliado para comprobar ancho del contenedor y atributo static.
- Backups previos: M3 `580ba90dec2f62f667ee71e0ad560d62434497a7`; script QA `219b0c47cebac8e315b508462dd536577a455270`.

- Verificador de extracción corregido: ahora valida `m3_giro_llave_y_testigos1.jpg` y `m3_giro_llave_y_testigos2.jpg` en lugar del WebP conjunto ya retirado. Backup: `e5e3fded26e0a5f9e5ae7f77abb954c852a87149`.

- Corregido el integrador heredado que aún esperaba herramientas en M5. Ahora valida las siete figuras en M3 y confirma que M5 conserve solo seguridad.
- Backups: integrador `719c9db8a59dff0376c11345a0708c7ded04a205`; workflow `865ba4a492dc0b0bfb6144f2284b5096c8c8aa61`.

- QA M3: imágenes de herramientas PASS en 7 viewports; orden de baterías PASS. Test de navegación actualizado para abrir 3.1 explícitamente antes de recepción. Backup: `293f19ba0c5414465ef303a78d85a8602004563e`.

- Validador de migración: corregida la lectura de `data-image-layout=static` desde el contenedor `.m3-tool-figure`; Chromium ya había confirmado las siete figuras en modo static. Backup: `92befe8f09679e857fc3ce1139bd1df7b3f006dd`.
