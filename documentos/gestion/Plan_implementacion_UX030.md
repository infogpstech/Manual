
# Plan de implementación UX030 — corrección ordinal del glosario M1

**Tarea:** MAN-UX-EDT-137  
**Hallazgo:** MAN-UX-AUD-040  
**Rama:** redesign/manual-ux-2026-11-30  
**Respaldo:** `modulos/modulo1.html`, blob `4fa1344f4ef3ff9a2d82d9f6158cea9616b3bdfe`.

## Objetivo
Corregir la numeración discontinua y la errata ortográfica del glosario sin reescribir definiciones ni alterar terminología técnica.

## Cambios delimitados
- «16. Pruebas manuales» → «15. Pruebas manuales».
- «17. Pruebas» → «16. Pruebas».
- «17. Orden de Trabajo» se mantiene como 17.
- «18. Datos de Orden de Trabajo» se mantiene como 18.
- «aLTErnativo» → «alternativo».

## Cotejo de fuente
El PDF Parte I, página 8, contiene 14 términos con redacción y orden distintos al glosario HTML de 18 entradas. No se considera fuente suficiente para reescribir los términos añadidos. Se corrige únicamente numeración y errata evidente; definiciones permanecen intactas.

## Pruebas
1. 18 entradas consecutivas 1–18.
2. Errata anterior ausente y forma corregida presente una vez.
3. Texto de definiciones, imágenes, enlaces, IDs y estructura preservados.
4. Diff limitado a tres ordinales/etiquetas y una errata.
5. Code Review y GitHub Pages build/deploy.

## Límites
La consistencia terminológica y la validez técnica de términos adicionales (incluido LBS) requieren revisión editorial/técnica separada.


## Code Review — MAN-138
- Commit revisado: `a5acbcee9ae8ae72e9e6c89b6910c71c4e681da3`.
- Blocking issues: 0; non-blocking de código: 0; nitpicks: 0.
- Dos ordinales corregidos y una errata; definiciones y estructura preservadas.
- Secuencia 1–18 validada; comparación inversa idéntica al respaldo.
- GitHub Pages run 46729186813: build/deploy success.
- Resultado: favorable. El cotejo terminológico de términos adicionales sigue abierto.


## Code Review — MAN-138
- Commit revisado: `a5acbcee9ae8ae72e9e6c89b6910c71c4e681da3`.
- Blocking issues: 0; non-blocking de código: 0; nitpicks: 0.
- Dos ordinales corregidos y una errata; definiciones y estructura preservadas.
- Secuencia 1–18 validada; comparación inversa idéntica al respaldo.
- GitHub Pages run 46729186813: build/deploy success.
- Resultado: favorable. El cotejo terminológico de términos adicionales sigue abierto.


## Actualización de cotejo — MAN-CP-UX-AUD-142
- DOCX Parte I sección 3 y PDF p.8 contienen 14 términos; M1 web contiene 18.
- Se documentan 4 términos suplementarios: Homologación, GSM/LTE, LBS y Plataforma de Monitoreo. GSM/LTE y Plataforma de Monitoreo se explican en la introducción de la fuente; Homologación y LBS no se localizaron en el texto extraído.
- Se documentan tres diferencias de alcance: Ubicación y Telemática vs Ubicación (Pooling); Pruebas vs Pruebas de Plataforma; Datos de Orden de Trabajo vs Datos de instalación.
- No se modifica el glosario. Requiere validación editorial antes de eliminar o reescribir entradas.
