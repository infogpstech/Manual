# Registro de tareas activas — continuación 56

## MAN-CORR-A04 — alineación del propósito y economía editorial de M1

- **Fecha:** 2026-12-07.
- **Fase:** 1 — UX y diseño responsive.
- **Prioridad:** baja-media.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Base protegida:** main — NO MODIFICAR.
- **Estado:** EN IMPLEMENTACIÓN — auditoría completada.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-A04-INICIO-121.

### Requisitos iniciales
- El bloque «Propósito del manual» debe respetar la norma de texto justificado.
- Acortar el título 1.3 sin perder el sentido del título fuente.
- Eliminar metatexto que describe la arquitectura editorial del manual, conservando referencias internas concretas que orientan al técnico.
- Mantener intactos los cuatro párrafos del propósito y las siete competencias técnicas.

### Hallazgos y decisiones
- QA-VIS-029: CSS local aplica text-align:left a #m1-introduccion y contradice la regla general de texto justificado. El changelog indica que la excepción fue registrada como hallazgo pendiente, no aprobada.
- QA-VIS-034: 1.3 es más extenso de lo necesario; 1.4 aporta especificidad útil y se conserva.
- En 1.3 se conserva la oración que refiere a los módulos de herramientas, recepción, instalación y diagnóstico; se elimina solo la segunda oración que explica la estructura/alcance editorial.
- En 1.4 se conserva la explicación inicial del glosario y se elimina la frase final que repite la distribución de procedimientos entre módulos.

### Alcance
- modulos/modulo1.html: título 1.3 y dos párrafos metatextuales indicados.
- assets/css/style.css: alinear #m1-introduccion con text-align:justify.
- No modificar los cuatro párrafos del propósito, el listado de competencias, las definiciones del glosario ni las fuentes Word/PDF.

### Criterios de aceptación
1. Propósito justificado a 390 y 1440 px.
2. Título 1.3 queda «Conocimientos y habilidades básicas».
3. Se conserva la referencia concreta a los módulos que desarrollan competencias.
4. Se elimina el metatexto redundante de 1.3 y 1.4.
5. No se pierde contenido técnico ni se altera el glosario.
6. Respaldo exacto, diff acotado, Code Review y mockup registrados.

### Siguiente tarea
MAN-CORR-A05 — revisar la clasificación visual de avisos amarillos/rojos en M1/M2, respetando la semántica técnica y sin recolorear globalmente.
