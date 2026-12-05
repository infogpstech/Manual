# Plan UX041 — precisión del desmontaje y almacenamiento de piezas en M6

**Tarea:** MAN-UX-EDT-146  
**Checkpoint:** MAN-CP-UX-AUD-160  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** aa3c1c0a4d2d9bd5b599d1b285cb39f771ddb24b

## Fuente
- Parte II: «Durante el desmontaje» y «Precaución de uso».
- Parte III: §1.4 «Aplica Fuerza Uniforme», §1.5 «Desarma con Cuidado las Conexiones Eléctricas», §1.6 «Retirar las Piezas con Cuidado y Almacenarlas en un Lugar Seguro».

## Respaldo
M6 original blob SHA ea5f17faaf0a8752d6092e9fdc2f385e300fa42e.

## Cambios delimitados
1. Sustituir «fuerza firme y constante» por presión suave y uniforme, comenzar por una esquina/borde y avanzar alrededor del panel; si no cede, revisar fijaciones sin aumentar la fuerza.
2. En conectores periféricos: apagar el vehículo, revisar orientación y seguros, no tirar de los cables y tomar referencia visual/fotográfica para el armado.
3. Añadir acordeón 6.5 de almacenamiento ordenado de paneles, tornillos y clips, y comunicación inmediata de daños accidentales al superior.

## Exclusiones
No recomendar desconectar la batería; no agregar métodos de medición ni intervención eléctrica. No modificar CSS, JS, imágenes, navegación ni IDs existentes.

## Verificación
Comparación inversa, IDs únicos, balance de etiquetas, jerarquía de acordeones y Code Review; Pages y navegador real cuando sea posible.


## Resultado de implementación — MAN-CP-UX-AUD-161
M6 §6.2 ahora indica presión suave, uniforme y gradual, liberando clips alrededor del panel y revisando fijaciones ocultas si no cede. El manejo de conectores incluye apagar el vehículo, revisar orientación/seguro, usar referencia fotográfica y no tirar de los cables. Se añadió acordeón 6.5 para almacenamiento ordenado y reporte de daños.

Comparación inversa PASS; 9 IDs, 0 duplicados, 0 desbalances de etiquetas. No se añadió desconexión de batería ni instrucciones eléctricas. Pages pendiente.


## Verificación GitHub Pages — MAN-CP-UX-AUD-163
GitHub Actions run 46744136947 concluyó `success` para el commit 61588526cfedc667cd3fcfbe404b8b47a175eb61. La prueba real responsive/teclado en navegador sigue pendiente.


## Precisión de despliegue
El run 46744136947 concluyó SUCCESS para el commit desplegado b059ea0bcc2106bfc318d85a73fd99bde8a0d518, que incluye el cambio funcional M6 61588526cfedc667cd3fcfbe404b8b47a175eb61. El run directo del commit de código fue cancelado; el build exitoso corresponde al commit descendiente.
