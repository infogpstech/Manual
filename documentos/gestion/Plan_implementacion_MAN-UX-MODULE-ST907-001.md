# Plan de implementación — M11: unidad GPS de respaldo ST-907
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30

## Objetivo
Crear un módulo específico para instalar una segunda unidad GPS ST-907 a bordo junto con el GPS principal, sin convertir comandos o procedimientos particulares en instrucciones generales de GPS.

## Fuentes y método
- Fuente primaria: `documentos/fuentes/GPS Tracker ST.docx`.
- Cotejo: `GPS Tracker ST.pdf` (2 páginas).
- Usar DOCX image2.jpeg como recurso compuesto de unidad/arnés e image3.png como ejemplo de orden de trabajo. No duplicar recortes PDF que muestran los mismos elementos.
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
