# Auditoría — MAN-M5-TERMINALES-REDONDAS-GALERIA-028

Fecha: 2026-12-16
Rama: `redesign/manual-ux-2026-11-30`
Base protegida: `main` (no modificar).

## Alcance y hallazgos
- En `modulos/modulo5.html`, el apartado 5.5 «Uso de Terminales Remachables» termina después del párrafo «También seleccione el tipo de terminal adecuado...».
- Las imágenes `assets/images/m5_terminales_redondas3.jpg` y `assets/images/m5_terminales_redondas4.jpg` existen en la rama y actualmente no están incorporadas en el HTML.
- La galería debe quedar después de ese último párrafo y antes del cierre del panel 5.5 / acordeón 5.6.
- `assets/css/style.css` contiene bloques CSS específicos de M5; se añadirá un bloque aislado para una galería de dos columnas, sin tocar reglas existentes ni JavaScript.
- Riesgo: que el grupo se interprete como parte del apartado siguiente o se apile verticalmente en móvil. Control: insertar antes del cierre del panel 5.5 y mantener dos columnas explícitas en escritorio y móvil.

## Plan
1. Respaldar íntegramente HTML y CSS.
2. Insertar las dos imágenes después del último párrafo de 5.5 en una galería de dos columnas.
3. Añadir estilos aislados y responsivos; conservar las dos columnas también en móvil, con imágenes adaptadas al ancho disponible.
4. Comparar con respaldos, validar orden, referencias únicas, estructura HTML/CSS y registrar auditoría, changelog y checkpoint.
5. Eliminar respaldos temporales tras Code Review estático.

## Límites
No se modifica el texto existente, JavaScript, otros apartados ni la rama protegida `main`.
