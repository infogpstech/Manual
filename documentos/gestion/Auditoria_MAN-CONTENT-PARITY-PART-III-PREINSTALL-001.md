# Auditoría — MAN-CONTENT-PARITY-PART-III-PREINSTALL-001

- Fecha: 2026-12-05.
- Fuente primaria: `Manual Borrador_parte III.docx`, sección VI, párrafos 50–121; texto extraído desde artifact `15933803623`.
- Destinos: `modulos/modulo3.html` (voltaje, baterías, medición y relé) y `modulos/modulo5.html` (herramientas y precauciones de cableado).
- Respaldos previos: M3 blob `5973ec12135cc5ed603680f1ee6393ad7cf44d41`; M5 blob `94901a907a0986001a7b9e0efb8d795a68903040`. Los blobs son inmutables y permiten recuperar exactamente los contenidos originales.

## Hallazgos

1. **Voltaje 12/24 V y baterías:** M3 identifica ambos sistemas y explica correctamente la suma de tensión en serie y el aumento de capacidad Ah en paralelo. Esto mejora la redacción fuente, que confunde «amperaje» con capacidad; no revertir.
2. **Métodos de verificación:** M3 reemplaza la estimación por brillo del probador de línea por medición de tensión continua con multímetro y documentación del vehículo. Conserva el indicador de tablero y la toma de encendedor como referencias, con la advertencia de que esta última puede estar conmutada. Mantener el criterio seguro; no reintroducir el método de brillo.
3. **Selección de relé:** M3 indica seleccionar la bobina del relé para el voltaje identificado (12 V/24 V). Cobertura presente.
4. **Desconexión de batería:** M3 contiene una instrucción absoluta («No desconecte la batería durante la instalación»), mientras M5 establece que no debe aplicarse como regla automática y que debe consultarse el procedimiento del fabricante; si una tarea exige aislar el circuito, se siguen sus instrucciones. Es una contradicción entre módulos y una regla demasiado absoluta. Corregir M3 para unificar el criterio OEM: no desconectar automáticamente; determinar si la tarea requiere alimentación activa o aislamiento; seguir el procedimiento específico; no intervenir energizado en SRS/airbag o líneas sensibles con herramientas no autorizadas. Conservar la advertencia específica sobre testigos Honda y escalar, sin conducir el vehículo.
5. **Coaxial/fibra óptica/CAN:** la fuente ofrece criterios generales de aspecto/color/conector que no deben convertirse en reglas universales de identificación. M5 ya advierte evitar daños; falta instrucción explícita de no identificarlos solo por color/grosor y confirmar con etiquetas/diagrama OEM. Añadir una precaución breve, sin promover cortes, pruebas o empalmes.
6. **Alcance:** dos cambios textuales puntuales, uno en M3 y otro en M5. No modificar imágenes, estilos ni cableados específicos.

## Riesgos y pruebas
- Riesgo principal: interpretaciones contradictorias sobre desconectar batería y manipular redes SRS/CAN.
- Verificación: diff limitado a dos párrafos; HTML parse/estructura, revisión de anclas y Code Review focalizado. Beta física queda fuera de esta revisión.
