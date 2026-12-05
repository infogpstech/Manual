# Auditoría e implementación — MAN-WORD-MIGRATION-002 lote 2D: desarmadores

- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Archivo: `modulos/modulo5.html`, sección 5.1 «Desarmadores».
- Fuente: Parte II de `Manual Borrador_parte II.docx`, apartado de desarmadores y desmontaje de paneles.
- Respaldo exacto previo M5 (blob no versionado): `f420377cf4962b0d22358b8f4df87c23e12fad28`.

## Hallazgo
M5 ya recomendaba identificar tornillos ocultos, aplicar fuerza controlada y usar herramientas plásticas. Sin embargo, el párrafo también sugería utilizar un desarmador plano para hacer palanca sobre seguros plásticos. La fuente advierte que muchos paneles modernos utilizan clips ocultos o sistemas de presión y que deben liberarse con cuidado para evitar daños.

## Cambio
Se aclara que el desarmador plano se usa para tapas o puntos de fijación cuando el diseño lo permite; para clips de presión se prefieren herramientas plásticas. La lista de uso correcto ahora incluye tornillos ocultos y clips de presión.

## Pruebas
Diff acotado a dos frases de la subsección Desarmadores. QA responsive, navegación y axe pendientes.


## Revisión editorial posterior — coherencia de indicaciones
- Se detectó una contradicción residual en la lista «Uso correcto»: permitía usar desarmador plano para liberar seguros o grapas, aunque el texto principal recomendaba herramientas plásticas para clips de presión.
- Corrección aplicada en M5: el desarmador plano se limita a tapas y puntos de fijación diseñados para esa herramienta; los clips de presión y molduras se liberan con herramientas plásticas.
- Alcance: una viñeta, sin alterar otras recomendaciones ni introducir instrucciones no respaldadas.
- Estado: corrección aplicada; QA de regresión pendiente.
