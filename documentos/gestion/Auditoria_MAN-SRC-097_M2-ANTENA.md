# Auditoría de contenido — MAN-SRC-097 / antena GPS en M2

## Alcance
Revisión textual de M2 §2.3.2 «Antena GPS externa» y de la cobertura de antena indicada en la matriz UX035. No incluye inspección visual de las figuras.

## Respaldo
- HEAD previo: `6160a979b1187a5fa788bf25e8dc0fab3ccc908a`.
- Blob previo M2: `b3cda1f84c8dbd3c00d5376c61b79c0ceb164cac`.
- Fuente de cobertura: `Matriz_requisitos_instalacion_UX035.md` y sección vigente M2 §2.3.2.

## Hallazgos
1. El texto afirmaba que la antena externa era necesaria para GV310LAU y recomendada para GV300W cuando la red disponible fuera 2G, sin presentar una ficha OEM específica que respaldara la obligatoriedad o el criterio por red móvil.
2. La red móvil transporta datos; no determina por sí sola la recepción de señales GNSS. Asociar 2G con necesidad de antena GPS confundía dos subsistemas.
3. El texto prescribía un conector tipo F sin una fuente OEM visible para cada variante.
4. M2 ya contenía criterios generales útiles de ubicación, obstáculos metálicos, fijación y preservación del cable, por lo que no era necesario crear un procedimiento genérico nuevo.

## Implementación
- Se condicionó la necesidad/compatibilidad de antena externa a la ficha oficial de la variante y revisión exactas.
- Se separó explícitamente recepción GNSS de comunicación móvil.
- Se retiró el tipo de conector no verificado y se exige el conector especificado por el fabricante.
- Se mantuvieron los criterios generales de recepción y cuidado del cable sin añadir longitudes ni ubicaciones universales.

## Pendiente
Agregar modelos, conectores o configuraciones concretas solo cuando se disponga de documentación OEM verificable. Las imágenes de antena se mantienen como referencia visual, no como prueba de compatibilidad.

## Verificación
Revisión estática de M2 §2.3.2 y actualización de la matriz. Sin navegador ni QA visual.
