# Registro de tareas activas — continuación 57

## MAN-CORR-A05 — clasificación semántica y escala de iconos de aviso M1/M2

- **Fecha:** 2026-12-07.
- **Fase:** 1 — UX y diseño responsive.
- **Prioridad:** media.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Base protegida:** main — NO MODIFICAR.
- **Estado:** EN IMPLEMENTACIÓN — auditoría semántica completada.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-A05-INICIO-123.

### Clasificación por consecuencia
- M1 «Importante: la ubicación no es universal»: ROJO. Omitir la confirmación en el diagrama antes de intervenir puede causar daño eléctrico; cambiar warning_icon.png por warning_icon1.png.
- M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse»: SIN CLASIFICACIÓN FINAL. La recomendación universal no está validada por QA-VIS-024; conservar texto e icono actuales, no inferir que amarillo significa aprobación.
- M2 GV300 «PRECAUCIÓN SOBRE LA ALIMENTACIÓN»: ROJO. Aplicar un rango de voltaje incorrecto puede dañar el equipo.
- M2 GV58LAU «PRECAUCIÓN» sobre identificación y secuencia de conexión: ROJO. Conectar por suposición o fuera de la secuencia exacta puede dañar equipo/circuito.
- M2 GV75W «PRECAUCIÓN» sobre conector dañado: ROJO. Eliminar conector o empalmar sin procedimiento puede provocar fallas eléctricas/daño.
- M2 ya usa warning_icon1.png (rojo); conservar color. Corregir escala para acercarla a la proporción fuente.

### Alcance
- modulos/modulo1.html: cambiar únicamente el icono del aviso «Importante: la ubicación no es universal» a warning_icon1.png. No cambiar icono/texto Add-a-Fuse.
- modulos/modulo2.html: añadir modifier warning-icon--m2 a los tres iconos rojos ya existentes.
- assets/css/style.css: regla responsive exclusiva .warning-icon--m2 con clamp(34px, 8vw, 80px), sin cambiar el tamaño global de warning-icon.
- No modificar el marco, el texto técnico, ni otros módulos.

### Criterios de aceptación
1. M1 ubicación usa triángulo rojo; Add-a-Fuse permanece intacto y pendiente.
2. M2 tres advertencias mantienen rojo.
3. M2 iconos escalan proporcionalmente: mínimo 34 px, máximo 80 px.
4. En 390 px no se comprime el texto ni aparece overflow; en 768/1366 la escala se aproxima a la fuente.
5. No se altera el estilo global de iconos ni otros módulos.
6. Respaldos exactos, diff, Code Review y mockup responsive registrados.

### Siguiente tarea
MAN-CORR-A06 — revisar galerías y video M7, sin alterar el contenido ni las figuras fuente.
