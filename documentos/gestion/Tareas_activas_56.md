# Registro de tareas activas — continuación 56

## MAN-CORR-A04 — alineación del propósito y economía editorial de M1

- **Fecha:** 2026-12-07.
- **Fase:** 1 — UX y diseño responsive.
- **Prioridad:** baja-media.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Base protegida:** main — NO MODIFICAR.
- **Estado:** IMPLEMENTACIÓN Y PREVISUALIZACIÓN LOCAL COMPLETADAS; integración del sitio completo pendiente de red.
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

### Resultado de implementación y previsualización
- Respaldos exactos: modulo1.html SHA 7fc4a477d16c1226cf6201041f414b2a82ab8208; style.css SHA 280911fcd324d01654477f3e0ff58c43c55da2fe.
- Cambios: #m1-introduccion pasa a text-align:justify; título 1.3 queda «Conocimientos y habilidades básicas»; se conserva la referencia concreta a los cuatro módulos y se retira solo la segunda oración metatextual; se elimina la frase final genérica de 1.4.
- Comparación: los cuatro párrafos del propósito y las siete competencias permanecen intactos; el título/introducción útil del glosario se conserva.
- Code Review estático: PASS; solo se cambiaron las líneas autorizadas, sin alterar conceptos ni definiciones.
- Mockup Playwright 1.57.0 / Chromium 144.0.7559.96: 390×844 y 1440×1000; alineación computed=justify, cuatro párrafos del propósito, título breve, sin overflow horizontal. Capturas revisadas.
- La página completa del repositorio no pudo cargarse por falta de red; validación integrada pendiente.

### Siguiente tarea
MAN-CORR-A05 — revisar la clasificación visual de avisos amarillos/rojos en M1/M2, respetando la semántica técnica y sin recolorear globalmente.
