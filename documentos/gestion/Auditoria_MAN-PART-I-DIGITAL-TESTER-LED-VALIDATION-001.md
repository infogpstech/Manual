# Auditoría — MAN-PART-I-DIGITAL-TESTER-LED-VALIDATION-001

Fecha: 2026-12-06  
Fuente: `Manual Borrador_parte I.docx`, bloque 172.  
Destino potencial: M5, sección de probadores digitales.

## Hallazgo

La fuente afirma que los probadores digitales básicos utilizan un diodo LED para polarizar la corriente y evitar retornos eléctricos hacia las líneas del vehículo. M5 ya describe probadores digitales, sus indicadores, limitaciones para detectar pulsos negativos y riesgos de uso en circuitos sensibles, pero no atribuye esa función interna a todos los modelos.

## Decisión

No incorporar la afirmación como característica universal. El circuito interno varía según fabricante y modelo; la presencia de un LED no demuestra por sí sola aislamiento, protección contra retorno ni compatibilidad con módulos electrónicos.

Para validar se requiere:
- Marca y modelo exactos del probador utilizado.
- Ficha técnica o esquema del fabricante que describa el circuito de entrada, polaridad y protección.
- Confirmar si la protección es mediante diodo, resistencia, alta impedancia u otro diseño.

Si no se obtiene esa documentación, mantener M5 con las advertencias funcionales actuales y omitir la explicación interna.

## Evidencia

- M5 ya explica el uso de probadores digitales y sus limitaciones.
- Fuente no identifica marca/modelo del probador.
- No se modifica código ni se añade una instrucción eléctrica.

**Estado:** pendiente de identificación del instrumento y validación OEM.
