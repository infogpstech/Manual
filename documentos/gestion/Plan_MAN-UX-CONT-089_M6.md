# Plan de implementación — MAN-UX-CONT-089 / M6

## Objetivo
Completar en M6 el método de localización documentado y las condiciones de reactivación de las páginas fuente 104 y 108.

## Cambios
1. Añadir el método condicional de localizar el GPS mediante el botón de pánico instalado y el recorrido visible de su cableado hasta el arnés.
2. Precisar que la reactivación aplica a servicios vencidos o suspendidos durante un mes o más.
3. Incorporar preferencia REC para equipos descontinuados, excepciones para unidad nueva y reemplazo autorizado de unidad vigente por REC cuando no haya tiempo suficiente para reprogramar.
4. Registrar la autorización y mantener compatibilidad por modelo/servicio.

## Archivos
- Producción: `modulos/modulo6.html`.
- Evidencia: `documentos/gestion/Auditoria_MAN-UX-CONT-089_M6.md`.
- Continuidad: `documentos/gestion/checkpoint.md`.
- Registro: `documentos/gestion/CHANGESLOGS.md`.

## Respaldo
Blob previo M6: `3e9c7f8578b39520ae9549b24dbc2b00a2aef2c2`. La edición se limita a los bloques 6.6 y 6.7.

## Aceptación
- El método de localización se condiciona a la presencia del botón y a poder identificar el recorrido sin manipulación exploratoria.
- Se preservan umbral de un mes, preferencia REC y excepción autorizada de la fuente.
- No se inventa ni se sustituye la figura de localización; su extracción y correspondencia exacta permanecen pendientes.
- Auditoría, plan, changelog y checkpoint quedan en el mismo commit de producción.

## Pruebas
Revisión estática del HTML y del diff. La revisión de la figura y la auditoría visual quedan pospuestas para la etapa correspondiente.
