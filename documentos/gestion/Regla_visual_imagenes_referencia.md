# Regla visual — imágenes de referencia junto al texto

**Identificador:** VIS-REF-001  
**Estado:** Regla editorial vigente para futuras iteraciones del Manual.

## Principio

Cuando una fotografía, ilustración o imagen de referencia explica una herramienta, componente o elemento mencionado en un texto, debe presentarse junto a su explicación y no aislada en una fila o bloque vertical independiente, siempre que la composición resultante sea legible.

## Composición preferida

- Ubicar la imagen a la **izquierda** y el título con su descripción a la **derecha**.
- Agrupar en una misma composición únicamente la imagen y el encabezado/descripción introductoria a los que corresponde.
- Mantener los párrafos de procedimiento, listas, precauciones y advertencias después de esa composición, en el orden editorial original.
- Reutilizar el patrón CSS existente `.m1-tool-intro`, `.m1-tool-figure` y `.m1-tool-copy` cuando corresponda, en lugar de crear reglas particulares duplicadas.
- Mantener una columna proporcional para la imagen y otra flexible para el texto. Como referencia inicial, la imagen puede ocupar alrededor del 30 % del ancho, con un mínimo legible cercano a 104 px y separación adaptable.
- Conservar siempre la proporción original: usar dimensiones automáticas y `object-fit: contain`; no estirar, deformar ni recortar la imagen.
- La composición debe seguir siendo horizontal en móvil cuando ambos elementos continúen legibles. Si un caso excepcional no permite lectura clara, documentar la razón antes de cambiar la disposición.

## Límites y excepciones

- Esta regla aplica a **imágenes de referencia asociadas a una explicación**, como herramientas y componentes.
- No convertir infografías, formularios, órdenes de trabajo ni documentos escaneados en imágenes pequeñas junto a texto. Estos recursos deben conservar su presentación amplia, similar a una hoja de papel, para facilitar su lectura.
- No mover ni reordenar advertencias, notas de seguridad, pasos, listas o contenido técnico para acomodar una imagen.
- Mantener la ruta del recurso, el texto alternativo y la identidad del archivo original.
- Si el motor automático de distribución omite una figura marcada como estática, resolver la composición mediante un contenedor específico y estilos acotados, sin modificar globalmente el motor salvo que exista una necesidad independiente documentada.

## Criterio de aprobación solicitado

Para cambios de esta clase, la revisión se limita a:
1. comprobar la sintaxis de los archivos modificados;
2. revisar el diff para confirmar que solo cambió el fragmento y los registros relacionados con la tarea;
3. confirmar que no se eliminó ni alteró código ajeno al objetivo.

No ejecutar pruebas locales ni pruebas visuales como requisito de aprobación cuando el usuario haya indicado expresamente este criterio.
