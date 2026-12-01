# Plan UX039 — evaluación de factibilidad de vehículos especiales en M9

**Tarea:** MAN-UX-EDT-144  
**Checkpoint:** MAN-CP-UX-AUD-155  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 05b46cca11f3b0aeaf87363504b079e0aae31eff

## Fuentes
- Parte V, secciones 6.5.1 (Push Start) y 6.5.2 (corte a bomba de combustible).
- Parte VI, sección 6.5.6 (vehículos no aptos para bloqueo).
- Parte VII, sección 11 (instalaciones en vehículos no convencionales).

## Respaldo y estado actual
- M9 actual: advertencia de alto voltaje y un caso de interferencia por parabrisas térmico.
- Blob original M9: 67a5f7872ec32f4f658a6fb7ea8ab835b10a932a.

## Cambios permitidos
Añadir una sección general de evaluación previa que exija identificar arquitectura y categoría del vehículo, confirmar documentación técnica y procedimiento autorizado, distinguir instalación de ubicación GPS frente a función de bloqueo y detener/escalar si falta información suficiente o existe riesgo de afectar sistemas críticos. Enumerar categorías que requieren revisión adicional, sin prescribir conexiones.

## Exclusiones
No publicar métodos de corte, conexiones Push Start, relés, pines, colores, voltajes, lista de modelos restringidos, corte de bomba, ni procedimientos de alto voltaje. No generalizar por marca/modelo. No afirmar compatibilidad sin documentación OEM específica.

## Verificación
Comparación inversa contra respaldo, IDs únicos, balance de etiquetas, revisión de jerarquía, Code Review de límites técnicos, GitHub Pages y navegador real cuando sea posible.


## Verificación GitHub Pages — MAN-CP-UX-AUD-157
GitHub Actions run 46742798746 concluyó `success` para el commit 61ba35d91de85e16a7cd24e0879c18119f8aeafe. La prueba real responsive/teclado en navegador sigue pendiente.
