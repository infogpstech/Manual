# Plan UX092 — auditoría complementaria de modelos GPS, etiquetas y pinouts

**Tarea:** MAN-SRC-011-F  
**Fase:** auditoría técnica y trazabilidad OEM  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Commit base:** `a2aef50985f63e8a5c9b74bc944a4e659fc754f1`

## Alcance
Auditar M2, sección de modelos GPS, etiquetas de producto, arneses y asignación de señales. No cambiar código ni pinouts durante la fase de auditoría.

## Evidencia revisada
- `modulos/modulo2.html`, blob `a4b85de49a4edf5442ddbcbd9f71f19bb8aaefd`, líneas 54–312.
- Nueve imágenes publicadas `m1_modelos_de_gps_y_sus_funciones_1–8.png` y `_11.png`.
- Etiquetas `m2_etiqueta_gv300lau.webp` y `m2_etiqueta_gv300w_redacted.webp`.
- SHA de recursos consultables en el inventario de GitHub de la rama.

## Hallazgos y riesgos
1. GV300W/GV300LAU: etiquetas fotografiadas indican 8–32 V; texto fuente contiene 8–36 V. Riesgo de alimentación fuera de especificación si se generaliza.
2. GV300W/GV310LAU: IN/OUT/AD son rótulos de señal; asignar apertura/pánico/bloqueo requiere configuración documentada.
3. GV58LAU: etiqueta asigna naranja IN1/OUT3, amarillo OUT2, verde OUT1; M2 publica funciones fijas no demostradas.
4. GV75W: once conductores en etiqueta frente a cuatro documentados. No inferir los restantes.
5. GV75W: IP67 y supuesto defecto del conector no demostrados por la evidencia revisada; empalme directo puede comprometer sellado/arnés.
6. GV300: MICP/AGND y EARP/EARN requieren nomenclatura exacta; AGND no debe equipararse automáticamente a retorno negativo de micrófono.

## Decisiones
- Mantener M2 sin cambios hasta obtener fichas OEM por SKU, revisión y mercado.
- No extrapolar entre modelos o revisiones.
- No publicar funciones programables como fijas sin evidencia de configuración/firmware.
- No recomendar retirar conectores ni alterar sellos sin procedimiento aprobado.
- No declarar validada IP67 ni un rango de tensión general a partir de una fotografía aislada.

## Investigación externa y limitaciones
El acceso disponible en esta sesión permitió revisar el repositorio y sus recursos, pero no recuperar fichas oficiales OEM verificables para las variantes concretas. La limitación se registra; no se inventan fuentes ni referencias.

## Verificaciones
- Lectura estática de M2 líneas 54–312.
- Inspección visual de nueve imágenes publicadas y dos etiquetas.
- Inventario de assets y SHA.
- Sin modificaciones funcionales; comparación inversa y pruebas de código no aplican.

## Pendientes para desbloqueo
- Manuales OEM de GV300W, GV300LAU, GV310LAU, GV58LAU y GV75W por revisión/mercado.
- Pinouts completos y orientación de conectores.
- Tabla de tensión y límites eléctricos.
- Configuración/firmware de entradas y salidas.
- Definición de señales de audio.
- Certificación IP y procedimiento de reparación de conector.
- Revisión de los 14 medios originales de Parte I, incluyendo los que no están publicados.

## Resultado
Auditoría complementaria estática/visual completada para los recursos publicados. Hallazgos documentados en Auditoría.md y Matriz_trazabilidad_fuentes_web.md. Sin cambios en M2, imágenes ni lógica. La tarea global MAN-SRC-011-F sigue abierta hasta completar evidencia OEM y los medios restantes.
