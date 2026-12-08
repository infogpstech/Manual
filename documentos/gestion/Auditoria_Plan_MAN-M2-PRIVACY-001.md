# MAN-M2-PRIVACY-001 — auditoría y plan

## Auditoría

### Alcance
Cotejar el texto de privacidad/confidencialidad del servicio de micrófono en M2 §2.3.3 contra la fuente documental HTML y corregir únicamente afirmaciones ampliadas sin respaldo.

### Fuente
`documentos/fuentes/manual/manual.html`, página fuente 87 (página impresa 12), apartado «Consideraciones del Servicio». La fuente indica que el técnico no debe comentar ni proporcionar información de la instalación del micrófono a terceros o personas ajenas al servicio; cualquier comunicación relacionada debe realizarse únicamente con la persona identificada como titular del contrato, de forma privada y sin terceros.

### Hallazgo
El HTML M2 vigente utiliza la frase «a conductores, usuarios, terceros o personas ajenas al contrato» y «información sobre el servicio». La fuente delimita la restricción a terceros/personas ajenas al servicio y a información sobre la instalación del micrófono. La inclusión general de «conductores, usuarios» amplía la restricción sin respaldo literal y puede incluir personas vinculadas al servicio.

### Requisito
- No comentar ni proporcionar información sobre la instalación del micrófono a terceros o personas ajenas al servicio.
- Cualquier comunicación sobre la funcionalidad debe dirigirse únicamente al titular del contrato, de forma privada y sin terceros.
- Evitar divulgar detalles innecesarios del procedimiento, recorrido del cableado o ubicación exacta.
- No añadir representantes autorizados, referencias normativas ni interpretaciones legales no presentes en la fuente.

## Plan de implementación

### Cambio
En el párrafo «Consideraciones del Servicio» de M2 §2.3.3, sustituir la frase amplia por la formulación limitada a terceros/personas ajenas al servicio y a la instalación del micrófono. Mantener la comunicación exclusiva con el titular del contrato, en privado y sin terceros.

### Verificación
- Comparación estática contra la fuente HTML p.87.
- QA focalizado M2 después del cambio para confirmar que el nuevo flujo de texto no produce overflow ni errores responsive.

### Exclusiones
No cambiar imágenes, pinouts, compatibilidades ni agregar normas legales o representantes autorizados. Las ubicaciones del micrófono continúan condicionadas a validación de vehículo/OEM.
