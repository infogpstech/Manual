# Auditoría — MAN-PARIDAD-PARTE-III-001

Fecha: 2026-12-06  
Fuente: `documentos/fuentes/Manual Borrador_parte III.docx`  
SHA del DOCX en la rama: `3d1e74284d2afffedefe45fd91a540a8b7f69047`  
Extracción: workflow `47674695819`, commit fuente `656fe4793ac435fc7cd7e5742e19dc05b8a57caf`; el SHA del DOCX coincide con el árbol actual.  
Destino: M2–M7.

## Resultado del triage textual

El informe `word_html_parity.tsv` contiene 152 bloques para Parte III:
- 20 `EXACTO`.
- 41 `PROBABLEMENTE_PRESENTE`.
- 46 `REVISAR_PARAFRASIS`.
- 45 `POSIBLE_OMISION`.

Se revisaron los **91 candidatos** de las dos últimas categorías: **85** cuentan con cobertura equivalente o son encabezados/elementos sin desarrollo técnico independiente; **4** se migraron mediante ampliaciones puntuales; **2** se retuvieron por conflicto con precauciones técnicas vigentes.

## Cobertura y migraciones

- **M3:** inspección física interior/exterior, asientos, parabrisas, faros, retrovisores, insignias, neumáticos/llanta de repuesto, contacto del cliente y verificación de voltaje. Se añadió la referencia al tacómetro como posible ubicación del indicador (candidato 38), siempre confirmando con multímetro. Commit: `6e989bece93d5dfbfe91ddaf8a43e2e7a8f086fb`.
- **M4:** configuración del arnés según modelo y funciones, puntos de conexión, distribución diferenciada de unidad/GPS/relé/botón de pánico, longitud, recorrido, sujeción, calibres de referencia 16/22 y código de colores. El candidato 114 está cubierto en M4 §4.1; no duplicar.
- **M5:** descripción y precauciones para cables coaxiales, fibra óptica y conductores eléctricos; protección de líneas CAN/LIN, SRS/airbag y circuitos sensibles. No identificar ni intervenir cables solo por color o apariencia.
- **M6:** desmontaje gradual, localización de fijaciones, desconexión de conectores, almacenamiento y cuidado de piezas. Se completaron los candidatos 92–94: localización alrededor de manijas/portavasos y registro de orientación/posición/fotografías. Commit: `e067166158c9dc9b4aa1af0107749590048b843c`.
- **M7:** funcionamiento y pines de relés, configuraciones de ignición, caso específico Mitsubishi L200 GL 2025 y señalización de conductores de entrada/salida. El candidato 152 está cubierto en M7 §7.1; no duplicar.
- **M2/M7:** botón de pánico y apertura de seguros cubiertos en sus secciones de periféricos y señales.

## Candidatos retenidos

1. **Candidato 40 — brillo del probador de línea.** La fuente propone usar la intensidad luminosa como estimación del voltaje y para seleccionar el relé. M3 indica expresamente que no se determine el voltaje por el brillo; exige multímetro. Se conserva la referencia visual fuente en M7, pero no se publica el brillo como método de medición.
2. **Candidato 89 — lubricante en aerosol para clips rígidos.** La fuente lo sugiere como ayuda para liberar clips. M5 §6.2 mantiene la indicación de no aplicar lubricantes genéricos y consultar el método OEM; no se recomienda un producto sin identificar su compatibilidad con plásticos y acabados.

Las dos decisiones son limitaciones de publicación por seguridad/compatibilidad; no implican alterar ni eliminar los documentos fuente.

## Alcance no cerrado

Este resultado cierra el **triage textual** de Parte III, no la paridad visual. La auditoría global de medios registra 13 candidatos de Parte III sin coincidencia perceptual cercana. Deben cotejarse individualmente con los assets y su contexto antes de declarar la migración de imágenes completa. La migración integral de las 14 fuentes sigue abierta.

**Estado:** triage textual 91/91 completado; medios originales de Parte III y QA Beta pendientes.
