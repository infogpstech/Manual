
## Resultado de implementación
Se integra una sola copia de image12/image13, duplicadas exactamente, como WebP optimizado en M3 §4. La comparación inversa HTML/CSS, IDs, alt, referencia y tamaño pasan. Pendiente QA de legibilidad de campos pequeños en móvil.
# Plan UX061 — integrar formato de orden de trabajo en M3 §4

**Tarea:** MAN-UX-RECEPTION-IMG-009F  
**Rama:** redesign/manual-ux-2026-11-30

## Fuente
Parte II image12.png e image13.png son duplicados exactos (1294×1112; SHA-256 97e8f40d7ff0be8aa553656f4145e8e87608e668c43591ab0e348457a64d68e8). Se usa una sola copia.

## Ubicación
M3 §4, después de la infografía de recepción y antes de §5. La imagen muestra el formato anotado de orden de trabajo con datos de instalación, cliente, vehículo, servicio, inventario, firmas y observaciones.

## Optimización
WebP, máximo 1200×1200, calidad 88; CSS dedicado, ancho fluido, máximo 760px y altura natural.

## Respaldos
- M3: blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5.
- CSS: blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.

## Aceptación
Hash fuente, WebP válido <250 KB, comparación inversa HTML/CSS, IDs únicos, alt/ref únicos, recursos anteriores preservados. QA de legibilidad móvil pendiente.


## Cierre de implementación
Commit funcional 4233a598943d819bf6a2fbb687e594784abff682; GitHub Actions 46796496850 SUCCESS. Una copia del formato anotado queda publicada en M3 §4 como WebP. QA de legibilidad móvil pendiente.


## Revalidación de idempotencia (2026-12-03)
La imagen única del formulario y el enlace «Ver formulario ampliado» ya están publicados y probados. Se actualiza el integrador para reconocer ese estado extendido y validar imagen, fuente duplicada, alt, enlace seguro y CSS, sin reinsertar ni modificar el formulario.
