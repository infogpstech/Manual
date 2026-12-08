# Auditoría — MAN-CORR-C10
- Fecha: 2026-12-08.
- Fase: 3 — M11: GPS Tracker ST-907.
- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida, NO MODIFICAR.
- Archivo evaluado: `modulos/modulo11.html`.
- Respaldo HTML previo: blob SHA `102de920e77de9aaf2f8d8b8c334008a4b89b14d`.
- Fuentes: `GPS Tracker ST.pdf` (página 1, capa de texto) y `GPS Tracker ST.docx` (párrafos 1–38, extracción `fuentes-texto-trazabilidad`, run 47971849430).

## 1. Hallazgos
### C10-01 — etiqueta del pin 87a ausente en el diagrama web
- El recurso `imagen st907_referencia_arnes2.png` muestra etiquetas para pin 85 (cable negro/GND), pin 86 (cable rojo/+12 V) y pin 30 (cable verde/no se utiliza).
- La capa de texto de `GPS Tracker ST.pdf`, página 1, incluye además «Pin 87a Cable azul». El rótulo no aparece en la imagen web.
- El DOCX no incluye un pinout adicional; sus imágenes son del dispositivo y del arnés.
- Corrección segura: complementar el alt y el pie de figura con «Pin 87a: cable azul», sin afirmar su función ni uso.

### C10-02 — secuencia literal `\n` en HTML
- Tras el párrafo introductorio de 11.1 había dos caracteres literales barra inversa+n antes de la figura del dispositivo.
- No aporta contenido y rompe la separación HTML prevista.
- Corrección segura: sustituirlos por un salto de línea real, sin modificar el texto.

### C10-03 — uso del pin 87a no confirmado por la fuente
- La página 1 del PDF marca «No se utiliza» junto al pin 30 (cable verde) y después identifica «Pin 87a Cable azul».
- El HTML actual también clasifica el pin 87a como «No se utiliza» y ordena no usarlo, pero la fuente revisada no confirma esa condición.
- Riesgo: convertir una etiqueta de color en una instrucción eléctrica no respaldada.
- Decisión: no cambiar la tabla ni la advertencia de uso por iniciativa propia. Requiere ficha OEM o aprobación escrita del responsable técnico.

## 2. Cambios acotados
- Complementar el alt y figcaption del diagrama para identificar pin 87a como cable azul.
- Eliminar el literal `\n` entre párrafo y figura.
- Mantener sin cambios la tabla y la advertencia sobre uso de pin 87a hasta validación técnica.

## 3. Verificación
- QA script `sticky-heading-offset.cjs` añade para M11 una comprobación de figcaption, color azul en la fila 87a y ausencia del literal `\n`.
- QA Chromium posterior al commit pendiente.
- HTML5 conformance y Code Review pendientes tras el commit.

## 4. Estado
La corrección descriptiva y de marcado se autoriza por respaldo directo de fuente. La afirmación de que pin 87a no se utiliza queda BLOQUEADA hasta recibir validación técnica; no se considera resuelta por el cambio de caption.


## 5. Hallazgo relacionado, asignado a MAN-CORR-C09
La inspección visual renderizada de M11 (run 47983357341) detectó además solapamiento entre el botón sticky y el h1 del título del módulo en 360/390/768 px. No es un problema del pinout ni del alt/caption; se asignó a MAN-CORR-C09 para ampliar el offset de navegación a h1. El workflow visual M11 anterior registró `focus.overlap=true` aunque no lo trató como fallo; el test se corrige para que sea bloqueante.


## 6. Resultado QA M11 — 2026-12-08
- Run visual M11 `47983841371`, job `147199319559`: PASS, cuatro viewports (360/390/768/1366), artifact `16134895107`.
- Tres imágenes cargadas, cero rotas, cero alt ausentes/vacíos, cero overflow, cero errores JS/consola.
- El pie de figura incluye «Pin 87a: cable azul» y el alt refleja el color; sticky overlap=false en todos los viewports.
- QA sticky integrado run `47983841176`, job `147199318625`: PASS; comprobación de pin87aColor=Azul y hasLiteralSlashN=false a 390/768.
- Corrección descriptiva y de marcado C10 completada. BLK-006 permanece abierta para validar el estado de uso del pin 87a.
