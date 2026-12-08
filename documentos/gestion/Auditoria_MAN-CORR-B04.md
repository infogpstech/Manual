# Auditoría — MAN-CORR-B04: trazabilidad del apartado M1 1.2

- **Fecha:** 2026-12-07.
- **Hallazgos:** QA-VIS-023, 024, 026, 040, 050, 054.
- **Archivo:** modulos/modulo1.html, bloque m1_fundamentos_electronica.
- **Fuentes:** PDF consolidado y DOCX Partes I–VII; extracción verificable artifact 16070121595.
- **Matriz detallada:** Matriz_trazabilidad_M1_1.2.md.

## Resultado
Se cotejaron las diez subsecciones del apartado 1.2 con las siete partes DOCX y el PDF consolidado. El contenido no es una sección íntegra de Parte I: reúne correspondencias distribuidas entre las partes y ampliaciones didácticas que no se localizaron literalmente.

### Hallazgos principales
- **Respaldado:** voltajes 12/24V y configuración de baterías (Parte III ¶54/59–62); alimentación constante BAT+ (Parte VI ¶108–116); ignición (Parte VI ¶147–170); alternador/regulador/correa/carga inteligente (Parte VII ¶1266–1291); fusibles/fusileras (Parte III ¶217 y Parte VII ¶797–840); conexión a masa (Parte VII ¶159–163); relés/selección por voltaje y pines (Parte III ¶106–107/¶246–251).
- **No localizado en las fuentes principales:** Ley de Ohm, P=V×I, PWM, rango analógico 0–12V, clasificación de señales del vehículo digitales 0/1, sentido convencional y movimiento de electrones, Add-a-Fuse, Micro2/Mini/JCASE.
- La palabra analógico/digital sí aparece en la fuente para describir tipos de probadores, no como regla general de señales eléctricas del vehículo.
- La explicación de alternador tiene correspondencia sustantiva en DOCX Parte VII; el PDF consolidado no contiene esa sección.
- La tabla de ubicación es orientativa; no todas las ubicaciones de alternador, relés y módulos tienen respaldo exacto para cada vehículo.
- Inventario: dentro de 1.2 hay una tabla y dos avisos; la segunda tabla de M1 es el glosario 1.4, fuera de 1.2.

## Riesgo prioritario
El aviso «Use siempre Add-a-Fuse» no aparece en ninguna de las siete fuentes y formula una regla universal de conexión. Queda pendiente de aprobación técnica y no debe interpretarse como una instrucción validada.

## Decisión
La matriz se completa, pero no se modifica el contenido 1.2 ni se eliminan ampliaciones. Las afirmaciones sin fuente directa quedan pendientes de aprobación. Se mantiene la sección provisional hasta definir si es síntesis complementaria autorizada o si duplica desarrollos canónicos.

## Estado
Auditoría y matriz completadas; aprobación técnica pendiente. No se modificó HTML, CSS ni JS.
