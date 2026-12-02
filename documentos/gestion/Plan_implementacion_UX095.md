# Plan UX095 — trazabilidad de contenido M1 sin fuente localizada

**Tarea:** MAN-SRC-011-E-PRESABERES  
**Fase:** auditoría documental y procedencia técnica  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Commit base:** `2433ef58b6b5534cc9d2ec3aef7d8c1eed177106`

## Fuentes y evidencia
Artifact 15602995648; ZIP SHA-256 `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`. Se inspeccionaron los textos extraídos de siete DOCX y del PDF. M1 blob `6930f0d7d15e40e23e0407bec4931270306ec667`.

## Método
Búsqueda literal de AT+APN, AT+SERVER, AT+REPORT, A-GPS, LBS, GLONASS, ICCID, PWM, Micro2, Add-a-Fuse, Triangulación y Trilateración en los ocho textos extraídos.

## Resultado
- No hay coincidencias literales para AT+APN, AT+SERVER, AT+REPORT, A-GPS, LBS, GLONASS, ICCID, PWM, Micro2 ni Add-a-Fuse.
- «Triangulación» sí aparece en Parte I y PDF; «Trilateración» no.
- El resultado cero no prueba que no existan fuentes externas ni descarta equivalentes semánticos.
- La regla «Use siempre Add-a-Fuse» carece de respaldo en el corpus y no debe tratarse como universal.
- Los comandos SMS no identifican fabricante/modelo/firmware y no deben presentarse como comandos universales.

## Decisión
Mantener los contenidos como «sin fuente localizada en el corpus» y sujetos a revisión técnica/editorial. No corregir «Triangulación» ni modificar M1 sin resolver jerarquía de fuentes y aprobación.

## Verificaciones
Búsqueda literal en ocho textos extraídos; se registran hashes y líneas de M1. Sin cambios HTML/CSS/JS/assets. No aplica Code Review funcional.

## Pendientes
- Obtener fichas/manuales oficiales para cualquier comando o especificación que se decida conservar.
- Resolver la terminología GNSS con fuente técnica aprobada.
- Confirmar jerarquía y versión maestra PDF/DOCX.
- Completar cotejo editorial del resto de Parte I.

## Resultado
Procedencia literal revisada; M1 sin cambios. Hallazgos y limitaciones documentados.
