# Auditoría — MAN-WORD-MIGRATION-002 revisión focalizada partes II–IV

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `14efefff3ff80f3829b9947a06ea8b4871119875`.
- Alcance: cotejo de las integraciones de partes II, III y IV con M3, M4 y M5, incluidos los medios originales.
- Fuentes: artefacto `fuentes-texto-trazabilidad`, extracción del run 47254852055; DOCX partes II–IV y sus contextos de imagen.
- Restricción: no modificar instrucciones eléctricas, pinouts ni procedimientos dependientes de modelo sin validación técnica/OEM.

## Hallazgos

1. **M4 — desconexión de batería (prioridad alta).** En `modulos/modulo4.html`, la advertencia indica «No desconecte la batería de forma automática» y condiciona la decisión al procedimiento del fabricante. La fuente Parte III, párrafo 56, dice expresamente que el manual no recomienda desconectar la batería durante la instalación. `Normas_repositorio.md` también exige respetar esa recomendación y prohíbe proponer la desconexión como alternativa. La redacción actual es más permisiva que la fuente y la norma; requiere ajuste editorial acotado para expresar claramente la recomendación de no desconectar, conservando las razones técnicas sin convertir el ejemplo Honda en regla universal.
   - Dependencia: procedimiento vigente y criterio normativo de repositorio.
   - Impacto: interpretación operativa inconsistente sobre la batería.

2. **M4 — identificación de voltaje.** La fuente Parte III, párrafos 53–62 y 85–107, incluye inspección de baterías y selección de relé, pero también propone inferir voltaje por brillo del probador de línea y referencias indirectas. El HTML actual prioriza documentación y medición con multímetro y no reproduce esa inferencia por brillo. No se registra como omisión: se conserva la decisión más verificable y no se debe reintroducir el método indirecto sin aprobación técnica.

3. **M4 — motocicletas.** La fuente Parte IV, párrafos 1–13, describe un caso concreto de apagado por pulso negativo, aislamiento mediante relé, uso ilustrado de 87a y una referencia de masa. El HTML limita la aplicación a determinados modelos, exige diagrama del fabricante y evita presentar el esquema como universal. Se confirma que las dos figuras originales están contextualizadas en la sección. Mantener el bloqueo de cualquier ampliación de pinout o compatibilidad sin validación OEM.

4. **M5 — desarmadores y clips.** Parte II, párrafos 1–34, advierte sobre clips ocultos, daños por palanca excesiva y uso de herramientas metálicas. La viñeta contradictoria se corrigió en el HEAD auditado: desarmador plano solo en tapas/puntos diseñados para él; clips de presión y molduras con herramientas plásticas.

5. **M5 — remachadora.** Parte II, párrafos 118–147, documenta crimpeado de terminales, fallas por unión incorrecta y protección frente a vibración/corrosión/humedad. La integración ya incluye falsos contactos, sobrecalentamiento, caídas de voltaje, fallas intermitentes y desconexión por vibración. Mantener la redacción dentro de ese alcance; no añadir calibres ni valores no presentes en la fuente.

6. **M3 — inspección interior.** Parte III, párrafos 1–20, respalda la inspección de tapizados, limpieza y desplazamiento/ajuste de asientos. La integración visible contiene estos criterios. No se identifica omisión material en el fragmento cotejado.

## Medios

- M4 motocicletas: `moto_kill_switch_referencia.webp` y `moto_rele_pulso_negativo.webp`; SHA-256 coinciden con `Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md`.
- No se identificó necesidad de duplicar medios ni de sustituir recursos en el alcance revisado.
- Las figuras deben permanecer junto al apartado que explican; no moverlas a una galería independiente.

## Resultado y acciones

- Auditoría documental: completada para los bloques indicados.
- Sin cambios de código en esta fase.
- Acción inmediata derivada: corregir la redacción de la advertencia de batería en M4, tras respaldo exacto y revisión delimitada.
- Mantener pendientes los detalles técnicos de motocicletas, conexiones y terminales que requieren validación OEM/técnica.
- QA automatizado global previo al inicio: run 47321989608, tres jobs SUCCESS (axe-core, navegación/teclado y responsive); Pages run 47321988054 SUCCESS. Esto valida el HEAD previo a cualquier corrección futura, no la corrección todavía no aplicada.


## Cierre de la corrección M4 (2026-12-04)
- La advertencia vigente indica: «El manual recomienda no desconectar la batería del vehículo durante la instalación», conforme a Parte III, párrafo 56, y `Normas_repositorio.md`.
- La modificación se aplicó en `9c374db1742e09a9b8fa2dcd8e485c520cf1e4c6` y se preservó en `8fa9d91a6a030538d61a99b4e851c278c2f834e1`.
- Code Review estático: favorable; un párrafo modificado, sin cambios de estructura ni de instrucciones técnicas adyacentes.
- QA de regresión `47397117165`: tres jobs SUCCESS (responsive, navegación/teclado y axe-core). Axe: 0 violaciones/0 críticos/serios; incomplete en M2/M7/M8/M10/M12; M4 sin incomplete.
- GitHub Pages `47397382305`: SUCCESS. HEAD actual difiere del commit probado solo en cuatro commits documentales, sin archivos de producción modificados.
- Resultado: corrección cerrada para el alcance editorial y automatizado. La validación OEM de procedimientos de motocicleta/terminales permanece fuera de alcance; Beta manual global no se declara completada.


## Cierre de consistencia M3/M5 con recomendación de batería (2026-12-06)
- La corrección M4 de 2026-12-04 ya indicaba que el manual recomienda no desconectar la batería durante la instalación.
- Se armonizaron M3 y M5: no recomendar desconexión general ni como alternativa para facilitar identificación; solo aislar un circuito cuando el procedimiento OEM específico lo exija. Se conserva el aviso sobre Honda y la prohibición de conducir el vehículo para apagar testigos.
- Respaldo M3 `31a1530b2c68670fc5b420b7687b8fa7fd1432db`; respaldo M5 `d8e01bf6fb5d5a3eb582b9a4c6216fb832903d71`.
- Estado: consistencia textual corregida en los tres módulos; Beta práctica y revisión técnica por modelo siguen pendientes.
