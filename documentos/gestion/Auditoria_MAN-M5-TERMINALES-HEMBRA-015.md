# Auditoría — MAN-M5-TERMINALES-HEMBRA-015

- Fecha: 2026-12-15.
- Repositorio: infogpstech/Manual.
- Rama de trabajo: redesign/manual-ux-2026-11-30.
- Rama protegida: main (sin modificaciones).
- Alcance: únicamente el bloque «Terminales hembra» de §5.3, su composición visual y el registro de cambios.

## Estado auditado

- Archivo productivo: `modulos/modulo5.html`.
- Estilos compartidos: `assets/css/style.css`; las composiciones existentes de M5 usan Grid y reglas locales bajo `.m5-module`, con breakpoint móvil en 700 px.
- La imagen `assets/images/m2_uso_de_terminales_remachables_1.png` existe en la rama.
- El título `<h3>Terminales hembra</h3>` está presente y debe conservarse literalmente.
- Debajo del título aparecen tres conceptos como texto suelto, sin lista semántica ni negrita; después aparece «Técnicas para remachar» como texto plano.
- La imagen solicitada se encuentra en un contenedor independiente después de ese texto, no comparte fila con los conceptos.

## Hallazgos

| ID | Ubicación | Hallazgo | Impacto |
|---|---|---|---|
| M5-TH-01 | `modulos/modulo5.html`, §5.3, «Terminales hembra» | Los tres conceptos no están estructurados como lista no ordenada y sus nombres no tienen énfasis semántico. | Lectura y accesibilidad inconsistentes. |
| M5-TH-02 | Mismo bloque | La imagen solicitada está separada del contenido y aparece después del texto. | No cumple la composición horizontal solicitada. |
| M5-TH-03 | `assets/css/style.css` | No existe una regla específica para esta composición. | Se requiere una regla local M5, sin alterar estilos globales ni otros módulos. |

## Plan ejecutable

1. Crear respaldo íntegro de `modulos/modulo5.html`.
2. Mantener sin cambios el título «Terminales hembra».
3. Convertir los tres conceptos existentes en elementos de una lista no ordenada; aplicar `<strong>` únicamente a cada nombre de concepto y conservar sus explicaciones.
4. Colocar la figura `m2_uso_de_terminales_remachables_1.png` a la izquierda de la lista dentro de una composición Grid local a M5.
5. Dar formato de subtítulo a «Técnicas para remachar» y conservar íntegros sus dos párrafos explicativos.
6. Añadir reglas CSS específicas y responsivas para esta composición, sin JavaScript ni estilos en línea.
7. Comparar los archivos con el respaldo, validar estructura HTML, referencias de imagen y alcance del diff; ejecutar Code Review estático.
8. Registrar el cambio en `CHANGESLOGS.md` y retirar el respaldo temporal tras completar la comparación.

## Restricciones

- No modificar `main`.
- No modificar otros módulos, navegación, JavaScript ni el contenido de las secciones posteriores.
- No eliminar ni sustituir contenido técnico ni recursos gráficos.
- No modificar este documento normativo.
- La prueba visual real en navegador solo se declarará si se ejecuta.
