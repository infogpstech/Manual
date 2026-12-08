# Auditoría focalizada — MAN-CORR-A05: iconos de advertencia M1/M2

- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint:** MAN-CP-MAN-CORR-A05-INICIO-123.
- **Hallazgos base:** QA-VIS-032, 041, 044, 063; criterio semántico QA-VIS-036.

## Clasificación contextual

| Módulo/aviso | Evidencia textual | Consecuencia de incumplimiento | Clasificación y acción |
|---|---|---|---|
| M1 «REGLA DE FUSIBLES / Use siempre Add-a-Fuse» | Recomendación universal sobre accesorio; QA-VIS-024 cuestiona su validez y alcance. | No está documentado qué daño produciría omitirla ni cuándo aplica el accesorio. | Pendiente. No cambiar texto ni icono hasta validar el contenido técnico. |
| M1 «Importante: la ubicación no es universal» | Ordena confirmar función del circuito en el diagrama antes de conectar o modificar. | Intervenir el circuito equivocado puede dañar el sistema eléctrico. | Rojo. Cambiar warning_icon.png por warning_icon1.png. |
| M2 GV300 — rango de alimentación | Advierte diferencia 8–36 V textual vs 8–32 V en etiquetas GV300LAU/GV300W y exige ficha/etiqueta de variante exacta. | Aplicar tensión/rango incorrecto puede dañar el equipo. | Rojo. Mantener warning_icon1.png. |
| M2 GV58LAU — secuencia de conexión | Exige identificar conductores por etiqueta/ficha de revisión y seguir secuencia del fabricante; no asumir reglas por color. | Una conexión incorrecta puede dañar el equipo/circuito. | Rojo. Mantener warning_icon1.png. |
| M2 GV75W — conector dañado | Prohíbe eliminar el conector o hacer empalmes directos como solución general; pide suspender y confirmar reemplazo compatible. | Una intervención improvisada puede provocar cortocircuito, falso contacto o daño. | Rojo. Mantener warning_icon1.png. |

## Norma semántica aplicada
- Amarillo: nota que requiere atención, pero cuya omisión no produce por sí misma daño al sistema eléctrico.
- Rojo: advertencia cuyo incumplimiento puede ocasionar daño al sistema eléctrico/equipo.
- La etiqueta «Importante», «Precaución» o «Advertencia» no determina por sí sola el color; se evalúa el efecto del incumplimiento.
- La recomendación Add-a-Fuse permanece sin clasificación por falta de validación técnica; no convertir una incertidumbre en decisión visual.

## Escala M2 (QA-VIS-063)
- Fuente PDF pp.12–13: triángulo amarillo de aproximadamente 75–80 px en página de 918 px.
- Web: warning_icon1.png con 34×34 px fijos, sin escalar con el viewport.
- Se propone modifier exclusivo M2: .warning-icon--m2 con ancho y flex-basis clamp(34px, 8vw, 80px), altura automática y object-fit:contain.
- No modificar el tamaño global .warning-icon porque los avisos de otros módulos no tienen esta misma evidencia dimensional.

## Archivos y alcance

| Archivo | Ubicación | Cambio previsto |
|---|---|---|
| modulos/modulo1.html | aviso «Importante: la ubicación no es universal» | cambiar src al recurso rojo warning_icon1.png; no tocar Add-a-Fuse. |
| modulos/modulo2.html | avisos de GV300, GV58LAU y GV75W | añadir clase warning-icon--m2 a los tres iconos rojos existentes. |
| assets/css/style.css | después de reglas globales de iconos | añadir regla modifier M2; no cambiar warning-box ni .warning-icon global. |

## Estado
Auditoría semántica completada; implementación autorizada. Ningún archivo productivo fue modificado durante esta auditoría.


## Resultado de implementación y previsualización — 2026-12-07

- **Respaldos exactos:** modulo1.html SHA `524820ae2892b78d71907f0699289ae87252eb54`; modulo2.html SHA `1a394d6806492ef0d2af3e1de8a9593eabf4a647`; style.css SHA `7187a219134437cd6afdc7ff4a1f1eb8d37e9bec`.
- **M1:** el aviso «Importante: la ubicación no es universal» cambia a warning_icon1.png (rojo). El aviso Add-a-Fuse permanece con warning_icon.png (amarillo), sin clasificación final ni cambio de contenido.
- **M2:** los tres avisos de GV300, GV58LAU y GV75W conservan el icono rojo warning_icon1.png y reciben la clase warning-icon--m2.
- **CSS:** modifier exclusivo M2 con width/flex-basis `clamp(34px,8vw,80px)`, height:auto; el tamaño global de .warning-icon no cambia.
- **Code Review estático:** PASS; una sustitución de recurso, tres clases modifier y una regla CSS. Sin cambios en textos, marco warning-box ni otros módulos.
- **Previsualización:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844, 768×1024 y 1366×900. Ancho calculado de iconos M2: 34 px, 61.44 px y 80 px respectivamente. documentElement.scrollWidth coincide con viewport en todos los tamaños.
- **Inspección visual:** capturas mockup de 390 y 1366 px revisadas; los textos no se comprimen ni se desbordan y la escala de iconos se aproxima a la proporción fuente en escritorio.
- **Limitación:** el mockup no es render del sitio completo; validación integrada pendiente por falta de red en el navegador local.
