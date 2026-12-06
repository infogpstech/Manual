# Auditoría MAN-PARIDAD-PARTE-I-001 — candidatos de migración de la Parte I

Fecha: 2026-12-06  
Fuente: `Manual Borrador_parte I.docx`  
Módulos contrastados: M1, M2, M3, M4, M5 y M10.  
Informe base: `word_html_parity.tsv` del artefacto `fuentes-texto-trazabilidad`.

## Resultado del cotejo dirigido

El artefacto vigente `word_html_parity.tsv` marca 52 bloques de Parte I como `POSIBLE_OMISION`; el total de 53 citado en una versión anterior de esta auditoría corresponde a una extracción previa y queda corregido. Esa etiqueta representa candidatos de similitud, no omisiones confirmadas. El contraste manual de los grupos de contenido revisados arroja:

| Grupo de fuente | Estado en el manual | Decisión |
|---|---|---|
| Definiciones de instalación, desinstalación, reinstalación y traspaso | M1/M10 contienen definiciones equivalentes | No duplicar |
| Revisión por falla y vocabulario operativo | M1/M10 contienen conceptos equivalentes | No duplicar |
| Selección y funciones generales de GPS | M2 ya explica la arquitectura y las funciones | No duplicar |
| Serie GV300 y asignación de pines | M2 contiene la referencia de conexión y advertencias de verificación por modelo | No duplicar tablas |
| GV58LAU y arnés de seis conductores | M2 ya incluye la sección, los seis colores y la figura de referencia | No duplicar |
| GV75W | M2 ya incluye IP67, aplicación en motocicletas y la asignación de conductores | No duplicar |
| Multímetro: voltaje, resistencia, continuidad, consumo y puntas | M5 contiene el procedimiento y advertencias de medición | No duplicar |
| Probadores digitales e incandescentes | M5 ya explica tipos, limitaciones, referencia visual de brillo y riesgos de carga | No duplicar la explicación |
| Introducción y selección de herramientas | M5 contiene las herramientas y su uso | No duplicar |
| Datos de instalación | No había término específico en el glosario M10; solo existía «Datos de Orden de Trabajo» | **Omisión confirmada; incorporada como término 19 en M10** |

## Incorporación realizada

Se añadió a M10 el término **19. Datos de instalación**, que conserva el alcance de la fuente: expediente técnico y logístico con datos del vehículo, contacto, ubicación, horario y tipo de servicio, utilizado para validar la identidad de la unidad y la compatibilidad de componentes antes de iniciar la intervención.

## Diferencias que requieren validación técnica

1. **GV50Lau:** la Parte I incluye una tabla de seis conductores bajo el rótulo «GV50Lau», mientras que M2 documenta un arnés de seis conductores bajo «GV58LAU». La tabla de colores es coincidente, pero la fuente no aporta ficha oficial que permita confirmar si GV50Lau es un modelo distinto, un alias o un error de rotulación. No se incorpora como modelo independiente hasta confirmar la referencia.
2. **GV58LAU:** la fuente también incluye una tabla de pines del conector de la serie GV300 antes de la sección GV58LAU. Se conserva la separación actual de M2; no se debe trasladar esa tabla al GV58LAU.
3. **Probador digital LED:** la fuente atribuye a un diodo LED una función de polarización y prevención de retorno de corriente. M5 ya explica los tipos de probador y sus limitaciones, pero no reproduce esa explicación interna como regla general. Se reserva para validación técnica del tipo exacto de probador antes de incorporarla.
4. **Probador incandescente:** el concepto de brillo como referencia aproximada ya aparece en M5, acompañado de advertencias sobre la carga que introduce. La afirmación no debe utilizarse como medición cuantitativa ni como criterio único para elegir un relé.

## Elementos sin contenido migrable

El encabezado «1.2. Protocolo ante Unidades Obsoletas» aparece como bloque aislado sin desarrollo textual asociado en esta fuente; no se inventa un procedimiento para completarlo.

## Estado y límites

- 1 omisión textual confirmada e incorporada en M10.
- Los grupos de herramientas, multímetro, probadores y modelos GPS revisados cuentan con contenido equivalente en M2/M5.
- Las diferencias GV50Lau/GV58LAU y la explicación del diodo LED quedan abiertas para validación con documentación técnica primaria.
- No se declara terminada la paridad de los 53 candidatos automatizados; esta auditoría registra los grupos revisados y las decisiones verificables. Continúa el cotejo de los demás candidatos y de las otras fuentes.


## Cierre del triage de candidatos — 2026-12-06

- Candidatos vigentes en `word_html_parity.tsv`: **52/52 revisados**.
- **1 omisión confirmada ya migrada:** término «Datos de instalación» en M10.
- **48 candidatos cubiertos** por M1/M2/M3/M4/M5/M7/M8/M10 o correspondientes a encabezados, dedicatorias, direcciones y elementos sin desarrollo técnico.
- **2 validaciones técnicas pendientes:**
  1. GV50Lau/GV50LAU: determinar si es un modelo distinto, alias o error de rotulación frente a GV58LAU; se agrupa con `MAN-PDF-GV50LAU-VALIDATION-001`.
  2. Explicación interna del diodo LED en probadores digitales: no migrar como función universal sin ficha del probador exacto.
- El encabezado «Protocolo ante Unidades Obsoletas» no tiene desarrollo asociado; no se inventa procedimiento.
- M1 ya cubre sincronización de tiempo y trilateración con terminología corregida; M2 cubre los modelos/pinouts vigentes; M5 cubre las limitaciones y riesgos de probadores.

**Estado:** triage de Parte I completado; dos validaciones técnicas permanecen abiertas, sin bloquear el triage de otras partes.

- La validación GV50Lau/GV50LAU queda agrupada con `MAN-PDF-GV50LAU-VALIDATION-001`, que ahora incluye también los bloques 54–56 del PDF consolidado.
