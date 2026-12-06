# Auditoría MAN-PARTE-VII-BATTERY-IGN-TRIAL-001 — prueba temporal de alimentación por ignición

Fecha: 2026-12-06
Fuente: Parte VII, bloques de paridad 706–720.
Destino revisado: `modulos/modulo8.html`, §8.4.4.

## Hallazgo

M8 §8.4 ya desarrolla la comparación del consumo parasitario, la evaluación de la batería y el sistema de carga. También advierte que la comparación con el GPS conectado/desconectado requiere autorización y que no se debe desconectar la batería o el GPS sin verificar las consecuencias.

No se encontró, en M1–M10, una explicación de la prueba temporal descrita en la fuente: alimentar el GPS únicamente mediante una línea de ignición verificada para observar si el problema de descarga durante el estacionamiento se modifica. Tampoco se encontró la coordinación expresa con Monitoreo para aplicar comandos de ahorro energético cuando corresponda ni la evaluación posterior de las funciones que requieren alimentación permanente.

## Alcance de la fuente

- Bloques 706–710: prueba temporal, limitación por modelo/configuración, posibles efectos sobre reportes durante estacionamiento y alertas de desconexión, coordinación con Monitoreo y posible suspensión temporal de funciones adicionales solo cuando sea compatible.
- Bloques 712–720: interpretar el resultado sin declarar automáticamente defectuoso el GPS; decidir cualquier cambio permanente según compatibilidad, servicio contratado y autorización; revisar batería interna; restaurar las funciones y comprobar el servicio antes del cierre.

## Riesgos y límites

- No convertir la alimentación por ignición en una configuración permanente ni en una solución universal.
- No todas las unidades están diseñadas para funcionar sin alimentación constante; pueden perder reportes en estacionamiento o alertas por desconexión de batería.
- La línea de ignición debe estar identificada y verificada para el vehículo; no se añaden instrucciones de corte o conexión.
- Cualquier cambio de parámetros o comandos debe coordinarse con Monitoreo y el responsable técnico.
- Al terminar, restaurar la configuración y comprobar todas las funciones contratadas.
- No recomendar desconexión de batería; se conserva la advertencia vigente de M8.

## Requisitos verificables

1. Añadir en M8 §8.4.4 un apartado de prueba temporal, opcional y autorizada.
2. Condicionar la prueba al modelo, firmware, configuración y procedimiento técnico autorizado.
3. Explicar sus posibles efectos sobre reportes de estacionamiento y alertas de desconexión.
4. Incluir coordinación con Monitoreo para los comandos de ahorro energético cuando corresponda.
5. Indicar que cualquier configuración diferente debe ser compatible con el servicio contratado y que se deben restaurar y verificar las funciones al finalizar.
6. No alterar la comparación de consumo ni las precauciones de medición existentes.

## Respaldo

- Blob previo de M8: `8e2760edec760546ff3ef772affdaad57bae9bb1`.
- Se inspeccionaron los módulos M1–M10 para descartar cobertura equivalente.
- No se ha modificado M8 durante esta auditoría.


## Cierre de implementación — 2026-12-06

- Implementación: commit `0d635eb5bc6bc2b39f7637848b1aecda61611eb4`; archivo `modulos/modulo8.html`, §8.4.4.
- Se incorporó la prueba temporal de alimentación por ignición verificada, condicionada al modelo/firmware y al procedimiento autorizado; incluye coordinación con Monitoreo, efectos posibles sobre funciones de estacionamiento y alertas, restauración y comprobación final.
- No se añadieron instrucciones de cableado, pines ni cortes. No se convirtió la prueba en una configuración permanente ni universal.
- Comparación contra el respaldo blob `8e2760edec760546ff3ef772affdaad57bae9bb1`: PASS. Al retirar el bloque nuevo, el archivo coincide exactamente con el contenido previo.
- Code Review focalizado: PASS, sin bloqueantes. Se verificó coherencia con la advertencia existente sobre no desconectar batería/GPS sin autorización y con el alcance de §8.4.
- Beta visual/práctica pendiente; no se declara prueba física ni QA de navegador.
- **Estado:** migración textual implementada; revisión estática completada.
