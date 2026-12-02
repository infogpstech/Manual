# Plan UX084 — privacidad, consentimiento y confidencialidad del micrófono

**Tarea:** MAN-SRC-011-D-PRIVACY  
**Fase:** P0 — privacidad y gobernanza de audio  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit de inicio:** fa3abb932d964c790f79fef9fc66c601dab25fdc

## Fuente y evidencia
- Parte VII: «Consideraciones de Instalación», «Ubicación del micrófono» y «Consideraciones del Servicio».
- Parte VI §6.10: «Servicio de Micrófono».
- Artifact 15602995648; SHA-256 ZIP a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4.
- M2: pines generales de micrófono/audio. M4: referencia breve a micrófonos en integración del arnés.

## Hallazgo
La fuente dice que el servicio se instala a solicitud del cliente y exige confidencialidad/discreción, pero no define consentimiento o aviso a conductores/ocupantes, finalidad, activación, quién puede escuchar, acceso, retención, eliminación ni gestión de solicitudes. M2/M4 tampoco contienen esos controles.

## Decisión
No añadir procedimientos de captación, ocultamiento ni comunicación de audio hasta disponer de una política corporativa aprobada. La confidencialidad del instalador no sustituye el consentimiento informado de las personas captadas. No inventar una política ni afirmar cumplimiento legal.

## Información requerida para desbloquear
1. Qué persona autoriza el servicio y cómo se registra esa autorización.
2. Qué aviso/consentimiento se entrega a conductor y ocupantes.
3. Finalidad y condiciones de activación del audio.
4. Roles autorizados para acceder/escuchar.
5. Plazo de retención, eliminación y gestión de solicitudes/incidentes.

## Verificación
- Comparar la política aprobada con M2/M4 y fuente.
- Redacción mínima y no ambigua, aprobación interna antes de publicar.
- Code Review y pruebas estáticas; QA visual/browser cuando exista entorno autorizado.

## Resultado
- Se actualiza la matriz con la brecha P0 de privacidad/gobernanza de audio.
- Se diferencia cableado/pinout de autorización y tratamiento de audio.
- No se modifica código ni se publican instrucciones de captación u ocultamiento.
- La implementación queda bloqueada hasta política corporativa aprobada.
