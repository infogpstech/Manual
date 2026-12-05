# Auditoría — MAN-UX-DASHCAM-ALT-016, textos alternativos restantes de M12

- Fecha: 2026-12-05.
- Repositorio: `infogpstech/Manual`.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `76486046a53bcaee136f020ca1d81ee898e95557`.
- Archivo productivo: `modulos/modulo12.html`, blob exacto `ca4d3f54a7c9c7bfc68d62d8b1e3b081f00bb504`.
- Antecedente: `Auditoria_MAN-UX-DASHCAM-AI-010.md` registró la necesidad de revisar etiquetas genéricas; MAN-UX-DASHCAM-ALT-015 corrigió cinco descripciones, pero quedaron siete alts genéricos fuera de aquel alcance.

## Investigación y método
- Se inspeccionaron visualmente, de forma individual, los siete WebP exactos publicados en la rama, mediante sus blobs de GitHub; se cotejaron con el contexto de cada `figure` en M12.
- La decisión se limita a accesibilidad editorial: describir los elementos visibles, no convertir una imagen en instrucción técnica ni afirmar que un diagrama sea válido para todos los vehículos.
- No se consultó una fuente OEM independiente. Las figuras técnicas conservan las restricciones de la auditoría MAN-UX-DASHCAM-AI-010.
- Se aplicó el criterio ya utilizado en MAN-UX-DASHCAM-ALT-015: alt breve, específico, visual y no redundante con el texto técnico contiguo.

## Hallazgos visuales

| Línea M12 | Asset / blob | Contexto visual observado | Hallazgo |
|---:|---|---|---|
| 33 | `dashcam_f3c5dec7a4dd9960.webp` / `ad4c76bfc8378f54ba51358fa50ec9e28f8b8bde` | Lámina de accesorios: caja, unidad JC371, cámara USB, cámara trasera IP67, botón SOS, herramientas/cubierta, adhesivo y cable de alimentación. | Alt genérico; puede describirse el conjunto sin inferir compatibilidad adicional. |
| 39 | `dashcam_50c1ba8f4a4b8043.webp` / `20024e053b3cff96190a3532ac918f9600c2f0da` | Unidad JC371 con cable, botón SOS, cable de alimentación y accesorios/herramientas separados. | Alt genérico; describir componentes visibles. |
| 40 | `dashcam_d20d1cd430800cda.webp` / `940890788b71f3bbd64e3b15264e2841ccc0dae0` | Accesorios opcionales: cámara de punto ciego, cámara de vista de cabina y cable de extensión. | Alt genérico; nombrar los tres elementos identificables. |
| 51 | `dashcam_554ef4ce0cbce7b7.webp` / `e079f78424eb69d5363c2fbff712a0a818d139d6` | Esquema de habitáculo/parabrisas con zona de cámara, recorridos gráficos, caja de fusibles y advertencia sobre campo visual/airbag. | Alt genérico; describirlo como esquema ilustrado, sin certificar su aplicación OEM. |
| 61 | `dashcam_452938b3841dbf04.webp` / `d10237e0aa19494be4c0e1ae0848191f87061ce4` | Fotografía de una caja de fusibles con fusibles y conductores visibles. | Alt genérico; no asignar función eléctrica a fusibles o conductores por su apariencia. |
| 80 | `dashcam_3b1b2c4f74d94abc.webp` / `96b91d20a37ae5f07755e555368b3a6c2a2d3ea1` | Ilustración lineal de un camión con semirremolque cerrado, vista lateral en tres cuartos. | Alt genérico; describir únicamente el vehículo representado. |
| 115 | `dashcam_82ecc4246868fd65.webp` / `0d23330943dee7484cfd8f91c1118953f6221a20` | Formulario de orden de trabajo con campos rellenados y recuadros rojos que señalan dos campos de serie de Dashcam. | Alt genérico; describir la función visual sin transcribir datos del formulario. |

## Riesgo independiente de privacidad
La figura de línea 115 contiene datos rellenados de apariencia personal, vehicular y de identificadores. Su patrón parece de ejemplo, pero esta inspección no permite confirmar que todos los valores sean ficticios. No se reproducen los valores en esta auditoría ni se modifica el archivo binario. Se debe confirmar su naturaleza con el responsable documental y, si no puede acreditarse que son datos sintéticos, gestionar una versión anonimizada en una tarea separada antes de mantener la imagen pública.

## Requisitos de cambio
1. Actualizar solo los siete atributos `alt` identificados.
2. Mantener todas las rutas `src`, bytes de assets, orden de figuras, textos, estilos, IDs y estructura.
3. No describir conexiones como universales ni asignar función a conductores/fusibles no verificables.
4. No publicar datos que aparecen en el formulario dentro de los textos alternativos.
5. Comparar el archivo contra el blob de respaldo y confirmar que el diff contiene exactamente siete cambios de atributo.
6. Code Review favorable y QA HTML5 puntual; usar QA de accesibilidad/navegación/responsive según la evidencia del workflow y el riesgo, sin repetir suites completas si no hubo cambios relevantes.

## Estado
Auditoría completada. Sin modificaciones productivas en el commit de inicio.


## Implementación (2026-12-05)
- Se sustituyeron los siete alts genéricos de M12 por descripciones visuales breves, sin reproducir los datos visibles en el formulario.
- La comparación normalizada del HTML previo y posterior, ocultando solo los valores de atributos `alt`, resulta idéntica: el único cambio son siete atributos `alt`.
- Los siete assets, sus rutas y sus blobs permanecen intactos. No se alteran estructura, estilos, orden ni texto técnico.
- Code Review y QA HTML5 puntual pendientes.


## Code Review y QA — 2026-12-05
- Code Review interno favorable: los siete alts describen los elementos visibles sin convertir ilustraciones en instrucciones ni transcribir datos del formulario.
- HTML5 run `47523880589`: Nu HTML Checker exit 0, 154 info, 0 errores/0 warnings; JavaScript syntax PASS; CSS tinycss2 0 errores.
- Navegación/teclado run `47523880703`: 230/230 PASS.
- axe-core run `47523880703`: 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios; estado REVIEW, no certificación WCAG global.
- Pages run `47523880259`: build/deploy SUCCESS.
- Responsive Chromium run `47523880703`: pendiente al momento de este registro. No cerrar hasta consultar el resultado final.
- Revisión estática: 28 imágenes con alt, 0 ausentes, 0 alts genéricos; 23 IDs únicos; siete assets con SHA idéntico al respaldo de inicio.
