# Auditoría — MAN-ELECTRICAL-CONTENT-102, lote 17: precisión del servicio de micrófono

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`.
- Fuente: Parte VII del manual Word/PDF y criterio operativo vigente registrado en `Normas_repositorio.md`.
- Destino: `modulos/modulo4.html`, sección 4.5 «Periféricos adicionales».

## Hallazgo

M4 ya describe el micrófono como periférico adicional y establece compatibilidad, coordinación de pruebas y registro en la Orden de Trabajo. Sin embargo, la redacción «cuando el cliente la solicite» y «compartirse solo por los canales autorizados» no expresa con precisión el criterio operativo vigente sobre con quién debe coordinarse el servicio ni qué información no debe comunicarse a terceros ajenos al contrato.

## Cambio aprobado

- Coordinar el servicio únicamente con el titular del vehículo/contrato o la persona contratante indicada.
- No comunicar la existencia del micrófono ni los detalles del servicio a conductores, usuarios u otras personas ajenas al contrato.
- Conservar los controles existentes de compatibilidad, coordinación de pruebas con monitoreo y registro en la Orden de Trabajo.
- No añadir explicaciones legales, autorizaciones individuales ni requisitos que no estén establecidos en el manual o en las normas del proyecto.

## Implementación

- Se reemplazó exclusivamente el párrafo bajo el subtítulo «Micrófono» en M4 §4.5.
- No se modificaron pines, colores, imágenes, estructura de otros periféricos, CSS, JavaScript ni otros módulos.
- Revisión manual del fragmento y del diff: el texto mantiene compatibilidad, pruebas y registro OT, y precisa la restricción de comunicación.

## Estado

Implementación completada; revisión estática/manual completada. No se ejecutaron suites automatizadas locales ni GitHub Actions, conforme a la directriz vigente. La validación en campo de los procedimientos permanece sujeta al proceso operativo real.
