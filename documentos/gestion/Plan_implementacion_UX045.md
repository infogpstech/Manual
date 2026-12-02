# Plan UX045 — completar inspección visual interior y evidencia fotográfica M3

**Tarea:** MAN-UX-AUD-032  
**Checkpoint de inicio:** MAN-CP-UX-AUD-032-START  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** dd6ab4e13642dae368bac3c04609daee5bd2f8ad

## Fuentes
- Manual Borrador.pdf, página impresa 26, sección 4 e infografía.
- Páginas impresas 24–32 para verificar orden entre identidad, aseguramiento del área, inspección visual, encendido, testigos, funciones, inspección física interior/exterior y comunicación al cliente.

## Auditoría y decisión editorial
M3 omite la sección fuente 4. Debe insertarse como sección principal 5 después de «Aproximación Inicial con el Cliente» y antes del procedimiento estándar. La revisión física interior de PDF p.30 es otra etapa y se mantiene separada.

## Alcance
1. Añadir el encabezado «5. Protocolo de Inspección Visual Interior del Vehículo».
2. Incluir los ocho componentes fuente: tablero de instrumentos (cluster); paneles/cubiertas plásticas interiores; empaques de puertas; asientos y alfombrado; consola central y revestimientos; tapicería del techo; palanca de cambios; parabrisas interior.
3. Añadir registro de pertenencias visibles: dispositivos electrónicos/accesorios, carteras/billeteras/objetos personales, herramientas y otros artículos. No sugerir retener ni manipular pertenencias.
4. Indicar que toda anomalía, daño o faltante se documenta claramente en la orden de trabajo y se respalda con evidencia fotográfica.
5. Restituir los encabezados existentes que MAN-UX-EDT-147 había desplazado: procedimiento estándar 6, inspección física interior 7, exterior 8 y comunicación 9. Actualizar sus data-toc-label.

## Exclusiones
No duplicar la identidad del vehículo, aseguramiento del área, encendido, testigos ni verificación de funciones ya existentes. No mezclar la inspección visual inicial con la revisión física posterior. No publicar la infografía image17 hasta confirmar derechos y carga binaria verificable.

## Respaldo
Copia exacta de modulos/modulo3.html en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-032/modulos__modulo3.html. El blob se registra en el checkpoint de inicio.

## Pruebas
Comparación inversa, secuencia h2 1–9, ocho componentes presentes, registro de pertenencias y evidencia fotográfica presentes, IDs únicos, HTML balanceado, data-toc-label alineados y Code Review estático. No declarar QA visual real ni Beta.


## Resultado de implementación
La sección 5 se incorporó en M3; los ordinales principales existentes se restituyeron a 6–9. La comparación inversa y las pruebas estáticas pasan. La infografía image17 permanece pendiente por derechos y transferencia binaria.
