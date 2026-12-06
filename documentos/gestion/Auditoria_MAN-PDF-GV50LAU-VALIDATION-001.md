# Auditoría — MAN-PDF-GV50LAU-VALIDATION-001

Fecha: 2026-12-06  
Rama: `redesign/manual-ux-2026-11-30`  
Fuente: `Manual Borrador.pdf`, bloques 54–56.  
Destino potencial: `modulos/modulo2.html`.

## Hallazgo

La fuente incluye contenido para el modelo GV50LAU:
- Precaución: la unidad no cuenta con fusible aéreo.
- En versiones sin conector, la fuente indica conectar primero la terminal negativa del GPS.
- Pinout por color: naranja (pánico), blanco (ignición), amarillo (salida 2/apertura), negro (negativo), verde (salida 1/bloqueo) y rojo (positivo de 8–32 V).

El modelo no aparece en M1–M12; M2 tampoco lo incluye entre los modelos descritos. Los modelos actualmente documentados incluyen GV300W, GV310LAU, GV58LAU y GV75W. No hay en el repositorio una decisión que confirme que GV50LAU siga vigente o que se mantenga en inventario/servicio.

## Riesgo y decisión

**No migrar todavía el pinout ni la secuencia de conexión.** Son instrucciones específicas de modelo y versión; agregarlas sin confirmar vigencia puede inducir a conectar un equipo distinto con un orden o cableado incorrectos.

Se requiere confirmar:
1. Si GV50LAU sigue en uso, mantenimiento o inventario.
2. Si el equipo corresponde exactamente a la versión descrita en la fuente y si existen variantes con/sin conector.
3. Si el pinout y la ausencia de fusible aéreo coinciden con la ficha técnica vigente del fabricante.

Si está vigente, crear una subsección propia en M2 con pinout y advertencia condicionados a la versión exacta. Si está descontinuado, registrar el modelo en la sección de unidades obsoletas o justificar su exclusión de la guía operativa.

## Evidencia y respaldo

- HEAD al iniciar: `abf9779a9b51d9be6d32a3ded98e265d8261477e`.
- `main` protegida: `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Backup M2: blob `37059a661acf464fc40e4b36cdc355880615243a`.
- Búsqueda de texto en M1–M12: no se encontraron referencias a GV50LAU.
- No se modifica ningún módulo en esta etapa.

**Estado:** omisión fuente detectada; migración bloqueada únicamente por validación de vigencia y versión del modelo.


## Fuente adicional de Parte I

La auditoría de Parte I confirma una tabla de seis conductores bajo el rótulo «GV50Lau» (bloque 147), además de los bloques 54–56 del PDF consolidado bajo «GV50LAU». La coincidencia de colores con GV58LAU no demuestra que sean el mismo modelo. Se mantiene la validación pendiente hasta obtener inventario y ficha técnica del equipo exacto.
