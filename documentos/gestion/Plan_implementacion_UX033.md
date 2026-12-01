# Plan de implementación UX033 — cobertura editorial M6/M8/M9/M10

**Tarea:** MAN-UX-CONT-089  
**Checkpoint:** MAN-CP-UX-AUD-143  
**Rama:** redesign/manual-ux-2026-11-30  
**Estado:** auditoría completada; implementación pendiente de aprobación editorial/técnica.

## Objetivo
Resolver las diferencias de densidad de M6, M8, M9 y M10 mediante cotejo con las fuentes de capacitación y validación OEM cuando el contenido afecte procedimientos eléctricos, inmovilización o seguridad.

## Fuentes cotejadas
- M6: DOCX Parte II «Durante el desmontaje» y «Precaución de uso»; Parte III 1.2–1.6; Parte VII 8.8.
- M8: DOCX Parte VII «2. Fallas comunes de la instalación» y procedimientos de diagnóstico asociados.
- M9: DOCX Parte V (Push Start/bombas), Parte VI 6.5.6 y Parte VII 11.
- M10: menciones puntuales en Partes V–VI; no se localizó respaldo OEM específico para todas las afirmaciones actuales.

## Fases
1. M6: estructurar herramientas, clips/tornillos ocultos, liberación gradual, conectores, almacenamiento y verificación post-instalación. Evitar duplicar checklist.
2. M8: organizar diagnóstico por síntoma, causa, verificación y solución; separar diagnóstico no invasivo de intervención eléctrica.
3. M9: definir matriz de factibilidad por tipo de vehículo y riesgos HV/Smart Key; conservar restricciones de seguridad.
4. M10: cotejar cada afirmación con manual/boletín OEM específico por modelo, año, versión y mercado.
5. Probar parser HTML, estructura de acordeones/IDs, enlaces/hash, diff contra respaldo, Code Review, build Pages y navegador responsive autorizado.

## Restricciones
- No inventar procedimientos ni trasladar automáticamente pasos de relay/corte/fusibles.
- No generalizar una característica de marca a todos sus modelos.
- No usar tiempos de reposo/temporización sin fuente OEM específica.
- No alterar pinouts, colores, pines de relay, circuitos de ignición ni procedimientos HV sin aprobación técnica.
- No cerrar la tarea por el cotejo solamente; se requieren implementación y pruebas.

## Aceptación
Trazabilidad fuente→contenido; aprobación técnica para contenido sensible; ausencia de duplicados/contradicciones; IDs y navegación válidos; pruebas reproducibles; diff acotado y Code Review favorable.
