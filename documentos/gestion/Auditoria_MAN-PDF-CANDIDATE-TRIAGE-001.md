# Auditoría — MAN-PDF-CANDIDATE-TRIAGE-001

Fecha: 2026-12-06  
Fuente: `Manual Borrador.pdf`, 288 filas clasificadas como `POSIBLE_OMISION` en el cotejo Word/PDF frente a M1–M12.  
Destino: M1–M12.

## Resultado de primera pasada

Se revisaron los 288 candidatos en cinco lotes ordenados por puntuación de similitud. La mayoría corresponde a encabezados, ejemplos, instrucciones o criterios ya cubiertos por los módulos actuales y por migraciones recientes.

Se identificó un candidato que requiere decisión independiente:
- Bloques 54–56: modelo GV50LAU, con advertencia sobre ausencia de fusible aéreo en una variante, orden de conexión y pinout por color.
- El modelo no aparece en M1–M12 ni en el catálogo de modelos descritos en M2.
- Se abrió `MAN-PDF-GV50LAU-VALIDATION-001`; no se migra hasta confirmar vigencia, variante y ficha OEM.

Otros contenidos de los lotes se contrastaron con M2–M9: calibres y código de colores de arnés, antena, parlante, buzzer, botón de pánico, relés, inmovilización, consumo parasitario, batería, diagnóstico, desinstalación y formularios. No se identificó otra omisión segura nueva en esta primera pasada.

## Límites

- Esta revisión es un cribado contextual, no sustituye la validación OEM de cada pinout o ejemplo de vehículo.
- Las instrucciones de micrófono oculto permanecen sujetas a revisión de privacidad/aviso.
- Los valores de corriente, voltaje y secuencias LED no se generalizan fuera de modelo/condiciones documentadas.

**Estado:** primera pasada de 288/288 candidatos completada; una validación de modelo pendiente. La migración integral sigue abierta.
