# Plan UX075 — reutilización única del icono de advertencia

**Tarea:** MAN-UX-IMG-WARNING-ICON-001  
**Rama:** `redesign/manual-ux-2026-11-30`

## Objetivo
Garantizar que las notas de advertencia reutilicen el único recurso maestro `assets/images/warning_icon.png`, sin duplicar el archivo por módulo o mensaje.

## Auditoría
- Se revisaron los diez módulos HTML, `index.html`, CSS y JavaScript compartidos, además del inventario completo de `assets/images/`.
- Se localizaron 11 cuadros `.warning-box` en los módulos 1, 2, 3, 4, 5 y 9. Los 11 ya referencian exactamente `../assets/images/warning_icon.png`.
- El directorio contiene 101 recursos y solo un archivo con nombre asociado a warning/advertencia: `warning_icon.png`.
- La hoja de estilos define una única clase `.warning-icon` (24×24 px, flex-shrink 0) y `.warning-box` usa disposición flex responsive; no se requieren cambios CSS.
- Parte V image24 fue identificada previamente como duplicado píxel a píxel de `warning_icon.png`; no está publicada como asset independiente.
- Hallazgo puntual: M7 contiene una «Advertencia técnica» explícita fuera del componente `.warning-box`, por lo que no mostraba el icono común.

## Implementación de alcance mínimo
1. Respaldar `modulos/modulo7.html` sin modificar el original durante la auditoría.
2. Convertir únicamente el párrafo independiente «Advertencia técnica» en el componente `.warning-box`, agregando la referencia al icono maestro.
3. Preservar íntegramente el texto de la advertencia, el resto del módulo, CSS y assets.
4. No copiar ni recrear el PNG.

## Validación
- Comparación exacta contra el respaldo: solo debe cambiar el bloque de la advertencia M7.
- Conteo final: 12 cuadros de advertencia en siete módulos; todos con el mismo src canónico.
- Verificar que exista un solo archivo `warning_icon.png` en `assets/images/`.
- Revisar HTML balanceado, clase CSS existente, ruta relativa correcta, alt vacío por ser icono decorativo acompañado de texto accesible y ausencia de cambios en el CSS.
- Ejecutar revisión estática y workflow de validación disponible.

## Restricciones
No cambiar el dibujo, dimensiones, colores, texto técnico, estilos globales ni otras notas informativas. No modificar fuentes DOCX/PDF ni la rama protegida `main`.

## Resultado
Pendiente de implementación y validación.
