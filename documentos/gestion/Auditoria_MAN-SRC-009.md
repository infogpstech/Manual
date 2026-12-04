# Auditoría MAN-SRC-009 — diagnóstico de descarga de batería en M8

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Fuentes examinadas

| Fuente | Identificación | Resultado |
|---|---|---|
| Biblioteca `Texto pegado.txt` | 28.244 bytes; SHA-256 `f96628a786c73a87978442685c399811e95d9a10d38ef71551a3719430a19754` | Material complementario; no se demostró que sea copia exacta ni versión oficial del DOCX. |
| `Manual Borrador_parte VII.docx` | Repo blob `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`; extraction run `46878861942`, artifact `15602995648` | Fuente DOCX con secciones 2.5.6–2.5.8, tablas y contenido de diagnóstico. |
| `Manual Borrador.pdf` | Repo blob `2fb4f9e24421a53108803d5e1a4c140c560a8def` | La extracción no contiene el bloque de diagnóstico de batería/consumo de Parte VII; no asignar páginas PDF a este contenido. |
| M8 vigente | `modulos/modulo8.html`, panel 8.4 | Ya contiene subsecciones 8.4.1–8.4.6 y dos tablas. |

## Correspondencia y discrepancias

- Los dos textos comparten gran parte de los conceptos, pero no son idénticos ni existe metadato que pruebe que `Texto pegado.txt` sea una versión aprobada de Parte VII.
- Parte VII DOCX contiene batería interna y capacidades nominales, ejemplo de lectura 0,58 mA, cálculo acumulado, revisión de instalación, comparación de consumo con GPS instalado/desconectado, medición de consumo parasitario, batería automotriz, sistema de carga y otras causas.
- `Texto pegado.txt` añade una lógica de cuatro estados y un umbral de 20 % que no aparece en el DOCX examinado.
- La regla de ±0,60 mA no debe usarse para descartar el GPS. El DOCX dice que no es criterio universal, aunque añade después una frase ambigua sobre que esa diferencia podría considerarse dentro de parámetros; requiere resolución técnica, no publicación como regla.
- El ejemplo 0,58 mA es una lectura puntual, no una especificación continua garantizada. Las capacidades, corrientes y comportamiento de carga requieren ficha vigente por modelo/firmware.
- El DOCX incluye valores orientativos de consumo parasitario y tensión de carga; no son límites universales. M8 los presenta con caveats y remite a especificaciones del fabricante.
- La comparación de medios del DOCX Parte VII (23 archivos) no identificó figura específica para el diagnóstico de batería/consumo.

## Estado de M8

M8 ya contiene el bloque 8.4.1–8.4.6: batería interna, consumo acumulado, revisión de instalación, comparación de consumo, evaluación de batería y sistema de carga. Mantiene el 0,58 mA como ejemplo puntual, y no incorpora el umbral de 20 % ni la regla de descarte ±0,60 mA. La auditoría previa que describía el HTML como solo dos filas de diagnóstico quedó obsoleta.

## Próximas validaciones técnicas

1. Obtener ficha OEM vigente para GV310LAU, GV58LAU y GV75W, por revisión/firmware.
2. Validar capacidad de batería interna, umbral de carga y comportamiento con alimentación externa por modelo.
3. Validar procedimiento de medición de corriente, resolución del instrumento, reposo del vehículo y uso de pinza DC.
4. Validar cualquier prueba temporal bajo ignición y sus efectos sobre rastreo, reporte y funciones contratadas.
5. Resolver la frase ambigua del ±0,60 mA con el responsable técnico; no usarla como criterio universal.

No se modifica M8 en esta actividad. MAN-SRC-009 permanece abierta solo para validación técnica OEM/modelo.
