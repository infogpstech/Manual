# Auditoría de contenido — MAN-SRC-097 / checklist 8.8 en M4

## Alcance
Verificar la presencia del checklist post-instalación de Parte VII §8.8 en el HTML vigente de M4 y cotejarlo con el DOCX fuente exacto. Esta actividad es de cobertura textual, no de auditoría visual.

## Respaldo y fuente
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD previo: `f73ecfc7a7e6a435aefaf0ea26d4b93a0b583922`.
- Blob previo M4: `5eca4e2c90b586d40a24008db90d7becca17d042`.
- Fuente: `documentos/fuentes/Manual Borrador_parte VII.docx`, blob SHA `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`.
- Se extrajo `word/document.xml` y se localizó §8.8 «Verificación Post Instalación», entre §8.8 y §8.9. La fuente enumera cinco bloques con 27 puntos (6 + 6 + 5 + 5 + 5).

## Hallazgo
El M4 vigente tenía tres elementos de evidencia fotográfica y subsecciones explicativas de verificación, pero no contenía el checklist fuente 8.8 completo de 27 puntos. La afirmación histórica en `Consolidacion_prioridades_UX.md` que lo daba por incorporado no coincidía con el HTML vigente; la matriz UX035 también registraba la brecha.

## Implementación
Se incorporó una sola lista de verificación en M4, inmediatamente después de las tres fotos de certificación y antes de las orientaciones de verificación final. Se conservaron los cinco bloques y los 27 puntos de Parte VII §8.8.

Ajustes editoriales de seguridad:
- «Unidad GPS correctamente oculta» se adaptó a «ubicada conforme al procedimiento aprobado y firmemente asegurada», evitando convertir el ocultamiento en recomendación universal.
- «Relés y componentes adicionales ocultos» se adaptó a «correctamente instalados, protegidos y asegurados».
- Las funciones opcionales mantienen «cuando aplique».
- Se añadió el criterio de registrar no aplicable/pendiente y no aceptar una instalación con una prueba obligatoria fallida o pendiente.

## No duplicación
El checklist se incorpora solo en M4. M3 conserva recepción/registro; M6 conserva el desarrollo de desmontaje y limpieza; M8 conserva diagnóstico. No se copió el checklist a esos módulos.

## Verificación
Conteo estático: 27 elementos, distribuidos 6/6/5/5/5. Revisión del HTML y del punto de inserción. Sin navegador ni QA visual en esta fase.
