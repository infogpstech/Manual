# Plan de implementación — MAN-SRC-097 / antena GPS M2

## Objetivo
Corregir las afirmaciones no respaldadas sobre antenas externas y separar recepción GNSS de comunicación móvil.

## Cambios
1. Condicionar necesidad y compatibilidad de antena externa a ficha OEM de la variante/revisión exactas.
2. Eliminar la asociación entre baja cobertura 2G y necesidad de antena GPS.
3. Retirar el tipo de conector no verificado y remitir al conector oficial del modelo.
4. Mantener criterios generales de recepción, obstáculos metálicos, fijación y preservación del cable.

## Archivos
- Producción: `modulos/modulo2.html`.
- Auditoría: `Auditoria_MAN-SRC-097_M2-ANTENA.md`.
- Matriz UX035, registro maestro, changelog y checkpoint.

## Aceptación
- No hay afirmaciones universales de antena necesaria por familia de modelo.
- GNSS y red móvil quedan diferenciados.
- No se especifica un conector sin respaldo OEM.
- Las configuraciones concretas quedan condicionadas a documentación oficial.

## Pruebas
Revisión estática de texto y enlaces; sin navegador ni QA visual.
