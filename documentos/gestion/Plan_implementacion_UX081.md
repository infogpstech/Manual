# Plan UX081 — completar identidad documental y seguridad de recepción en M3

**Tarea:** MAN-UX-RECEPTION-012  
**Fase:** P1 — cobertura editorial de recepción  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Commit de inicio:** 12549fd117508469a18a56c44f723b220b03a043

## Alcance
Completar tres omisiones verificadas en M3: año/VIN en el cotejo textual de identidad, respuesta ante discrepancias documentales y posición P para transmisión automática.

## Evidencia de auditoría
- Archivo: `modulos/modulo3.html`, secciones 3 y 6.
- `Auditoría.md` líneas 1188, 1637 y 1758: presentación 1 contempla detener/reportar discrepancia de placa; presentación 2 indica neutral o P según transmisión.
- La lista textual actual contiene marca, modelo, placa y color; la infografía ya muestra año/VIN, pero el texto no los enumera.
- La verificación actual contempla neutral en manuales y freno de estacionamiento; falta P en automáticos.

## Implementación mínima
1. Añadir año y VIN a la lista textual que se compara con la orden/documentación del vehículo.
2. Ante datos que no coincidan, indicar detener la recepción y reportar la discrepancia al supervisor para aclaración, según la presentación 1.
3. Precisar neutral para transmisión manual y P para automática; conservar el freno de estacionamiento.
4. No modificar el procedimiento Smart Key, que mantiene una contradicción de origen pendiente de validación OEM.

## Respaldo y límites
- Respaldo exacto M3: blob `8de683ab8aeb659e42b17751678a50761a1ce767`.
- No modificar CSS, JS, imágenes, formularios, IDs ni procedimientos eléctricos.

## Verificación
- Comparación inversa de los fragmentos modificados.
- HTML balanceado, IDs únicos y enlaces/rutas intactos.
- Code Review sin incidencias bloqueantes.
- Build Pages y pruebas estáticas. El deploy no se considera prueba de navegador real.


## Cierre técnico — MAN-UX-RECEPTION-012 (2026-12-02)
- Commit funcional `45ae8d9702acdcc3108cf758a584823679122126` revisado independientemente; diff limitado a tres fragmentos textuales respaldados.
- Comparación inversa exacta contra blob M3 `8de683ab8aeb659e42b17751678a50761a1ce767`: PASS. IDs y estructura preservados; Smart Key y procedimientos eléctricos sin cambios.
- Pages run `46899989411`: build/deploy SUCCESS. Esto confirma publicación, no QA visual.
- Estado: implementación y Code Review estático completados; QA real de navegador/teclado pendiente.
