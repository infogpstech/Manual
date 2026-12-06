# Auditoría — MAN-PARTE-VII-PARKING-AREA-CLEANUP-001

Fecha: 2026-12-06  
Rama: `redesign/manual-ux-2026-11-30`  
Fuente: `Manual Borrador_parte VII.docx`, párrafos 536–539 (bloque de limpieza y presentación).  
Destino: `modulos/modulo4.html`, §4.4.5 «Higiene, herramientas y limpieza».

## Hallazgo

La fuente exige que el área donde estuvo estacionado el vehículo quede libre de restos de cables de la instalación (párrafo 539). M4 ya exige retirar residuos de cable, cinta, plástico y otros materiales del interior del vehículo, limpiar las superficies intervenidas y entregar el vehículo libre de residuos; sin embargo, no identifica expresamente el área exterior de estacionamiento como parte de la limpieza final.

## Clasificación

- Estado: **OMISIÓN CONFIRMADA, DE ALCANCE ACOTADO**.
- Tipo: requisito de limpieza del área de trabajo.
- No es una instrucción eléctrica ni requiere parámetros, herramientas o procedimientos adicionales.
- No contradice la fuente Word vigente ni las normas del manual.
- No se debe extender a una limpieza general del plantel ni añadir obligaciones ajenas al trabajo de instalación.

## Decisión de migración

Añadir un único punto de verificación en la lista «Limpieza al finalizar el trabajo» de M4 §4.4.5: revisar el área donde estuvo estacionado el vehículo y retirar los recortes o restos de cable generados durante la instalación.

Conservar los puntos existentes sobre limpieza interior, herramientas, tornillos, clips, materiales y superficies. No duplicar el requisito en otras secciones.

## Evidencia y respaldo

- HEAD al iniciar: `f2c1c3874c930ff040231f0fc58c83685516b2e5`.
- Rama base protegida `main`: `9371492ebe968f9b4f6913d1d6f5e319c5e063e9` (sin modificaciones).
- Respaldo exacto previo de `modulos/modulo4.html` (blob): `fbe99e9e3eb87f7a5a662ad5a803ae8bd4cbf1c2`.
- Comparación del destino: M4 §4.4.5 contempla residuos dentro del vehículo, pero no nombra el área exterior de estacionamiento.
- La fuente original no se modifica.

## Verificación prevista

1. Insertar el punto en la lista de limpieza final, sin alterar el resto del apartado.
2. Revisar el diff contra el blob de respaldo y confirmar que el cambio sea exclusivamente aditivo.
3. Realizar Code Review focalizado de ubicación, redacción y ausencia de duplicación.
4. Registrar la comprobación en Beta; no declarar validación visual o de campo hasta realizarla.

**Estado:** auditoría y plan completados; implementación pendiente.
