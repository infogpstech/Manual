# Verificación de imágenes — M2

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Módulo: M2.
- Fase: verificación de imágenes posterior a la migración textual.
- Alcance: recursos de `modulos/modulo2.html`, comparación directa con páginas 9–13 del HTML de referencia y revisión contextual de galerías de periféricos.

## Inventario estático

- 36 elementos `img` en M2.
- 33 rutas de imagen únicas.
- Las 36 referencias apuntan a archivos existentes en `assets/images/`; no se detectaron rutas ausentes.
- Los tres elementos sin texto alternativo son iconos de advertencia con `alt=""`, acompañados por texto que comunica la advertencia; se consideran decorativos.
- No hay elementos `iframe`/`video` ni referencias a QR/YouTube en M2.

## Cotejo de modelos — fuente PDF/HTML páginas 9–13

| Página fuente | Elementos visibles | Destino web | Resultado |
|---|---|---|---|
| 9 | GV55/GV100, GV300, GMT100 y CalAmp | `m1_modelos_de_gps_y_sus_funciones_1.png`, `_2.png` | Correspondencia presente |
| 10 | GV300W, GV310LAU, GV58LAU y GV75W | `_3.png`, `_4.png` | Correspondencia presente |
| 11 | Conector 1–8/9–16, etiqueta/pinout GV310LAU y referencia de tierra | `_5.png`, `_6.png`, `_7.png`, `m2_arnes_gv300_conexiones_fuente.png` | Correspondencia temática presente |
| 12–13 | Etiquetas y arneses GV58LAU/GV75W | `_8.png`, `_11.png` y figuras de arnés | Correspondencia presente |

### Recortes del compuesto de modelos de página 9

La referencia `m1_modelos_de_gps_y_sus_funciones_1.png` aparece dos veces. No es una duplicación accidental: las clases `.m2-model-order-crop--front` y `.m2-model-order-crop--rear` muestran recortes distintos del mismo compuesto. El primero presenta GV55/GV100 y GV300; el segundo, CalAmp. La figura GMT100 usa `_2.png`. Se conservaron ambas apariciones porque reproducen la composición y el orden del documento fuente.

## Periféricos

- Botón de pánico: cuatro imágenes muestran el pulsador, variantes de botón, empalme y ejemplo instalado; los contenidos coinciden con sus textos alternativos.
- Antena GPS: la antena externa y el conector de la unidad están representados; las imágenes coinciden con el contenido descrito.
- Micrófono: accesorio, conductores MICP/AGND, conector, tabla de pines y dos ejemplos de ubicación están presentes.
- Parlante: accesorio, asignación de conductores/pines y ubicación en cabina están representados.
- Buzzer, sensor de temperatura y sensor de nivel de combustible: las figuras corresponden a los periféricos descritos.

## Hallazgo de seguridad pendiente

Las dos imágenes de ubicación del micrófono muestran áreas próximas al pilar A/parabrisas y al conjunto de luz de cabina. Es necesario validar la zona de despliegue de airbags frontales y de cortina para cada vehículo antes de considerar esas ubicaciones como instrucciones universales. No se movieron ni editaron las imágenes; la validación OEM y la política de aviso/consentimiento de audio permanecen como dependencias técnicas y de privacidad.

## Iconografía

Los tres avisos de M2 utilizan el triángulo rojo para precauciones sobre alimentación, identificación de conductores y conectores dañados. La consecuencia potencial de ignorar esas advertencias puede afectar el equipo o el sistema eléctrico; la clasificación es coherente con la regla de iconografía del proyecto. Se mantiene el recurso decorativo con texto alternativo vacío, porque el mensaje está escrito junto al icono.

## Verificación responsive

- El test focalizado `Chromium · QA focalizado de periféricos M2` del workflow `QA visual responsive del manual` concluyó PASS.
- El test valida las galerías y los ocho anchos definidos por el proyecto.
- No se modificó el código productivo de M2 durante esta revisión.

## Resultado y siguiente paso

- Cotejo de imágenes de modelos de páginas 9–13: completado.
- Periféricos y correspondencia con textos alternativos: inspeccionados.
- Recursos ausentes: ninguno.
- Duplicaciones: las dos apariciones del compuesto de modelos y los tres iconos de aviso tienen función contextual; no se eliminan.
- Pendiente: validación OEM de las ubicaciones del micrófono y política de privacidad de audio.
- QR/YouTube: no hay QR en M2.
- Continuar con M3. El fallo del test de secuencia de imágenes de baterías M3 se revisará en esa etapa.
