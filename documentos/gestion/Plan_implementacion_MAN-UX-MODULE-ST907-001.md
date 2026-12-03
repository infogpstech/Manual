# Plan de implementación — M11: unidad GPS de respaldo ST-907
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30

## Objetivo
Crear un módulo específico para instalar una segunda unidad GPS ST-907 a bordo junto con el GPS principal, sin convertir comandos o procedimientos particulares en instrucciones generales de GPS.

## Fuentes y método
- Fuente primaria: `documentos/fuentes/GPS Tracker ST.docx`.
- Cotejo: `GPS Tracker ST.pdf` (2 páginas).
- La vista de referencia del módulo usa directamente las páginas 1 y 2 del PDF original, que reproducen la unidad/arnés y el ejemplo de orden de trabajo del DOCX. Así se conserva el material de origen sin generar copias raster duplicadas.
- Auditoría detallada: `documentos/gestion/Auditoria_MAN-UX-ST907-JC371-SOURCES-001.md`.

## Contenido previsto
1. Alcance: uso exclusivo en vehículos financiados por CrediQ; unidad complementaria de GV58LAU o GV310LAU.
2. Separación: no instalar cerca de la unidad GPS principal; ocultar en una ubicación física diferente para reducir la posibilidad de identificación o desactivación simultánea.
3. Alimentación: fuente constante +12 V segura e independiente; tomar +12 V y GND de puntos distintos y alejados de la unidad principal. Diagrama: pin 86 rojo = +12 V constante; pin 85 negro = GND; pin 30 verde y pin 87a azul = no utilizar.
4. Orden de trabajo: prefijo R2 antes de IMEI y SIM; campos Número de serie 1 y Número de serie 2.
5. Pruebas: con monitoreo, verificar solo ubicación.

## Límites
- La fuente no define distancia mínima, amperaje/fusible, calibre, recorrido ni secuencia de desmontaje. No inventar esos datos.
- Si se requiere un detalle de protección eléctrica adicional, pedir validación técnica antes de incorporarlo.
- No incluir configuración SMS, APN, servidor, frecuencia, comandos AT ni consultas internas.

## Pruebas de aceptación
- Revisión técnica de cada afirmación frente a la fuente.
- Verificar que el módulo indique explícitamente ubicación separada y alimentación constante/segura.
- Comprobar que no repita el procedimiento general de instalación principal.
- Revisar figuras, alt, hash y enlaces.
- HTML/IDs, navegación, responsive 390 px y escritorio, teclado, axe y Pages.

## Dependencia pendiente
La información fuente respalda la separación física y eléctrica, pero no especifica una distancia cuantificada. Confirmar con responsable técnico si se requiere una medida mínima; de lo contrario mantener la indicación cualitativa «en una ubicación diferente y alejada de la unidad principal».


## Implementación inicial en rama (2026-12-03)
- Se crea `modulos/modulo11.html` con las cinco condiciones técnicas de alcance, separación física, alimentación, pines, registro R2 y prueba de ubicación.
- Las vistas de páginas 1 y 2 del PDF se muestran en `iframe` accesibles con título y enlace alternativo; CSS responsivo limita el ancho y adapta la altura.
- `assets/js/navigation.js` incorpora M11 en el índice y la paginación; `README.txt` refleja once módulos.
- Se amplía QA responsive a M1–M11, QA de navegación a 11 módulos y axe-core a M1–M11.
- Pendiente: ejecutar Actions, revisar capturas, confirmar PDF en Pages, corregir hallazgos y completar revisión técnica.


## Cierre de implementación y QA
- M11, navegación/paginación, índice y QA M1–M11: completados.
- Run `47200306280`: responsive, navegación/teclado y axe-core PASS 69/69.
- Pages build `47201395343` sobre HEAD `f6d02b5`: SUCCESS.
- Decisión de medios: conservar PDF original y enlaces directos, sin duplicar image2.jpeg/image3.png.
- **Pendiente de Beta:** confirmar que los dos iframes PDF se visualizan en un navegador real. Las capturas headless no muestran su contenido; si falla también en navegador real, reemplazar los iframes por las imágenes DOCX originales verificadas.
