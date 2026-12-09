# Auditoría visual integral — reinicio M1–M12

## Registro de sesión — 2026-12-09
### MAN-M1-IMG-FLOW-001 — figura del multímetro junto al texto

- **Módulo:** 1 — Introducción, §1.4 Herramientas y equipamiento técnico.
- **Archivos inspeccionados:** `modulos/modulo1.html`, `assets/css/style.css`, `assets/js/image-layout.js` y el recurso `assets/images/m5_multimetro_digital.png`.
- **Recurso:** `m5_multimetro_digital.png`; la referencia existe en el repositorio y el HTML apunta a la ruta correcta.
- **Hallazgo:** la figura estaba después del párrafo, en un contenedor independiente marcado `data-image-layout="static"`. La regla editorial común fija una altura de 260 px y no establece una composición conjunta con el texto. El script de disposición omite expresamente las figuras marcadas como estáticas.
- **Composición solicitada:** figura a la izquierda y título/descripción a la derecha, compartiendo el mismo espacio horizontal.
- **Impacto:** la imagen quedaba separada de la explicación y podía ocupar una franja vertical completa en móvil.
- **Corrección definida:** envolver figura y texto introductorio en una cuadrícula CSS específica del módulo 1; reservar una columna proporcional para la imagen y otra flexible para el texto. Mantener ambas columnas en móvil, limitar la altura de la imagen y conservar `object-fit: contain`.
- **Alcance:** solo la introducción de la figura del multímetro y sus estilos específicos. No alterar advertencias, contenido posterior, infografías ni estilos globales.
- **Respaldo previo:** blobs originales conservados por Git antes del cambio: `modulos/modulo1.html` = `eaf4b56db0e97b7f62e925d200eb02f3f20ab8ae`; `assets/css/style.css` = `760a578dc6cf217291652df4cb5c2ff93a3fb23e`.
- **Comparación de fuente:** la instrucción de disposición lateral se toma del criterio explícito de esta sesión. No se ha declarado una verificación de página fuente específica porque aún no se ha identificado la página exacta del multímetro en el documento de origen.
- **Pruebas:** inspección estática del DOM/CSS y comprobación de referencias de imagen. Render real en navegador y comparación visual multi-viewport pendientes; no se declara PASS visual hasta ejecutar esas pruebas.

## Criterios de revisión por módulo
- Comparar texto, imágenes, orden, dimensiones, alineación y relación de cada figura con su párrafo.
- Distinguir fotografías/figuras contextuales de infografías y formularios que deben conservar formato de página.
- Revisar escritorio, tablet y móvil; detectar imágenes rotas, recortes, deformaciones y desbordamiento horizontal.
- No eliminar ni sustituir recursos fuente por recreaciones.


### MAN-M1-IMG-FLOW-002 — probador de línea junto a su descripción

- **Módulo:** 1 — Introducción, §1.4 Herramientas y equipamiento técnico.
- **Recurso:** `assets/images/m1_herramientas_necesarias_1.png`; se conserva el archivo, la ruta y el texto alternativo existentes.
- **Respaldo previo:** `modulos/modulo1.html` blob `dd01b799040052b99269322671f716a30d76dc4d`.
- **Hallazgo:** la imagen estaba al final de la sección, después de los tipos, limitaciones, usos y criterios de seguridad, separada del título y de la descripción inicial del probador.
- **Corrección:** se trasladó la figura a una composición horizontal con la imagen a la izquierda y el título/introducción a la derecha. El texto de usos, tipos, limitaciones, precauciones y suspensión permanece después, en el mismo orden y sin alterar su contenido.
- **Estilos:** se reutiliza `.m1-tool-intro` existente; no se modifica CSS ni JavaScript.
- **Regla contextual:** se creó `documentos/gestion/Regla_visual_imagenes_referencia.md` con la norma permanente VIS-REF-001.
- **Alcance:** HTML del bloque del probador y documentación contextual/de seguimiento. No se tocaron otras herramientas, avisos ni recursos.
- **Validación acordada:** únicamente revisión de sintaxis y diff/alcance; se omiten pruebas locales y visuales por instrucción expresa del usuario.


### MAN-M1-IMG-FLOW-003 — cuatro imágenes de herramientas junto a sus descripciones

- **Módulo:** 1 — Introducción, §1.4 Herramientas y equipamiento técnico.
- **Respaldo previo:** `modulos/modulo1.html` blob `eefd3d7601175f80422c78bc3451ed6bbf87bd4a`.
- **Regla aplicada:** VIS-REF-001, definida en `documentos/gestion/Regla_visual_imagenes_referencia.md`.
- **Alcance exclusivo:** se modificó la ubicación de estas cuatro imágenes y ninguna otra:
  1. `assets/images/m1_herramientas_necesarias_2.png` — sección «Destornilladores».
  2. `assets/images/m1_herramientas_necesarias_4.png` — sección «Navaja o cúter».
  3. `assets/images/m1_herramientas_necesarias_5.png` — sección «Pelacables».
  4. `assets/images/m1_herramientas_necesarias_6.png` — se conserva dentro del apartado «Remachadora», donde estaba ubicada.
- **Corrección:** cada imagen se integró a la composición horizontal `.m1-tool-intro`, con la imagen a la izquierda y el título/descripción inicial a la derecha. Se retiró únicamente su figura antigua del final de cada sección.
- **Integridad de recursos:** se conserva cada nombre, ruta y texto alternativo. Cada una de las cuatro referencias aparece exactamente una vez después del cambio.
- **Contenido preservado:** se mantienen sin reescritura los párrafos introductorios, procedimientos, listas de uso y precauciones. No se movieron ni modificaron otras imágenes, advertencias o secciones.
- **Estilos y scripts:** no se modifican CSS ni JavaScript; se reutiliza el patrón ya existente.
- **Validación acordada:** revisión de sintaxis HTML del bloque y comparación del diff para confirmar que solo se movieron las cuatro imágenes indicadas. Sin pruebas locales ni visuales por instrucción expresa del usuario.


### MAN-M1-STRUCT-001 — reubicación y numeración del apartado CAN Bus

- **Módulo:** 1 — §1.2 Fundamentos de Electrónica Vehicular.
- **Hallazgo:** «Redes de comunicación vehicular: CAN Bus» estaba ubicado dentro del panel §1.1 Presaberes, después del contenido sobre GPS Tracker. No formaba parte de la secuencia numerada de fundamentos electrónicos.
- **Ubicación solicitada:** después de §1.2.7 «Tipos de alimentación y señales habituales» y antes del apartado de ubicación de componentes.
- **Corrección:** se trasladó el bloque CAN completo al panel de §1.2, se numeró como **1.2.8** y se renumeró «Ubicación orientativa de los componentes eléctricos» de **1.2.8** a **1.2.9**.
- **Contenido preservado:** definición CAN, descripción del intercambio de mensajes, explicación contextual del BCM y advertencia de seguridad se mantienen sin reescritura. Se conserva la referencia original del icono y el texto alternativo.
- **Alcance:** únicamente `modulos/modulo1.html` y los registros de gestión. No se modificaron otros temas de §1.1, estilos, scripts, imágenes ni navegación global.
- **Respaldo previo:** `modulos/modulo1.html` blob `de2a3e22a0fef58f314f24506ff92617ae4f4121`.
- **Dependencias revisadas:** el nuevo título permanece como encabezado `h3` dentro del panel §1.2, con ID único `m1-can-bus`. No se encontraron referencias cruzadas al antiguo título CAN.
- **Límite de cotejo:** la rama contiene `NORMAS_DESARROLLO.md`, pero no contiene `Normas_repositorio.md` ni un registro de tareas/Beta con esos nombres. La modificación es estructural y conserva íntegro el bloque CAN existente; no se declara un cotejo de contenido con una fuente Word/PDF en esta tarea.
- **Verificación estática:** bloque CAN único; ubicación dentro de `#m1_fundamentos_electronica`; secuencia 1.2.7 → 1.2.8 → 1.2.9; advertencia y contenido conservados; diff restringido al traslado y numeración indicados. Revisión visual en navegador pendiente.
