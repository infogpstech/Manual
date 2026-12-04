# Auditoría de migración prioritaria — MAN-ELECTRICAL-CONTENT-102

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main`, sin modificar.
- Fuentes recuperadas: `Manual Borrador_parte I.docx` a `parte VII.docx`, `Manual Borrador.pdf` y sus artefactos de texto/contexto del run 47132772301 (artifact `fuentes-texto-trazabilidad`, ID 15739955147).
- Alcance inicial: fundamentos de electricidad vehicular y cotejo de procedimientos de identificación/corte presentes en la fuente, con prioridad a los apartados que aún no estén representados íntegramente en M3/M4/M5/M7.
- Hallazgo confirmado: Parte I presenta como conocimientos básicos voltaje, corriente y resistencia; batería, caja de fusibles, ignición, multímetro, diagramas y puntos de alimentación. M4 ya contiene una explicación resumida de 12/24 V, baterías en serie/paralelo, medición y selección de relé; M5 explica el multímetro. La cobertura actual es parcial y distribuida.
- Hallazgo confirmado: el índice de Parte I identifica procedimientos específicos sobre cable de apagado, funciones del switch, identificación de extremos, Smart Key, corte a bomba de combustible, motocicletas y otros métodos. Su presencia en el índice no demuestra paridad textual; cada apartado debe cotejarse con los siete DOCX y el PDF.
- Riesgos: duplicar explicaciones ya incorporadas; convertir datos de un vehículo/modelo en regla universal; alterar la recomendación de no desconectar batería; introducir instrucciones de corte que contradigan normas o procedimientos vigentes.
- Respaldo de auditoría: blobs consultados en HEAD para M4 `5a2b3d2fa29c34984ec0b43575afa1af66d344c5`, M5 `b97bd50176a3beedd4f809930229bf61559afde8`, M7 `c0c428d6b84a62a577a96f27d9e8724edb2183a4`; no se modifican en esta fase.
- Resultado: autorizar migración por lotes, primero fundamentos eléctricos faltantes y después procedimientos documentados; cotejo humano obligatorio, sin inserción automática basada en similitud.
