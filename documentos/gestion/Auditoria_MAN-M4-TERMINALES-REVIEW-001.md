# Auditoría — MAN-M4-TERMINALES-REVIEW-001

- Fecha: 2026-12-03.
- Rama: `redesign/manual-ux-2026-11-30`.
- Archivo: `modulos/modulo4.html`, sección 4.3 «Uso de Terminales Remachables».
- Fuente primaria: `documentos/fuentes/Manual Borrador_parte IV.docx`, SHA `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`, idéntico en HEAD y commit de extracción `e510c262b85e269b15b4897d55941c81cd39acf3`.

## Cobertura ya presente
M4 4.3 ya contiene selección de terminal por calibre, uso de remachadora, orientación del diente de la tenaza, entrelazado de hebras al unir dos conductores, terminales de anillo/horquilla para chasis, contacto del tornillo con metal y recomendaciones de conexión a batería sin desconectar terminales cuando sea posible.

## Hallazgos
1. La sección está como texto corrido dentro de un único bloque, con subtítulos sin etiquetas semánticas y errores de redacción/ortografía; requiere estructuración en párrafos, listas y encabezados.
2. Parte IV contiene un ejemplo de cable blanco/café hacia pines 85 y 30 de un relé. No identifica de forma suficiente el modelo de GPS, revisión, arnés ni relé específico. No se debe convertir en pinout general ni reutilizar en otros módulos sin validar el modelo, revisión, arnés y relé concretos.
3. Parte IV propone expandir una terminal de unión con un probador de línea para introducir y remachar dos cables de calibre pequeño. La instrucción es ambigua y requiere validar herramienta, terminal y procedimiento.
4. También propone modificar una terminal redonda cortando parte de ella para instalarla sin retirar por completo el tornillo. La modificación puede afectar el área de contacto; no debe promoverse como alternativa general sin aprobación técnica.

## Decisión
- **Aprobado para estructuración posterior:** contenido general de selección y crimpado de terminales, orientación de la tenaza, terminales de anillo/horquilla, conexión al chasis y batería.
- **Bloqueado para publicación:** pinout blanco/café 85/30, expansión de terminal con probador de línea y modificación de terminal redonda, hasta obtener validación técnica específica.
- No se implementan todavía cambios productivos en 4.3. Las indicaciones ambiguas de expansión de terminal y modificación de terminal redonda ya están presentes en el texto actual; se mantienen sin cambios mientras se revisan. No se deben copiar ni generalizar en nuevas secciones hasta obtener validación técnica y decidir formalmente si se conservan, corrigen o retiran.
