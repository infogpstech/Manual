# Plan UX079 — decodificación y trazabilidad de QR de Parte V

**Tarea:** MAN-UX-PARTV-QR-010  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Alcance:** extraer los destinos codificados en image10, image11, image12 e image29 de Parte V, cotejarlos con su contexto DOCX y registrar la validación alcanzada sin publicar enlaces no verificados.

## Fuente y evidencia
Artifact 15596249451, run 46871152142; `Manual Borrador_parte V.docx_media/` y `docx_image_context.tsv`. Se decodificaron los cuatro QR desde los PNG originales y se confirmó que los cuatro producen URL HTTPS de YouTube.

| Medio | Párrafo | URL decodificada | Contexto DOCX |
|---|---:|---|---|
| image10.png | 69 | https://www.youtube.com/watch?v=gukqmK_ywoU&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=6 | Comportamiento de la alimentación de bomba tradicional: voltaje constante con motor en marcha y desaparición al apagarlo. |
| image11.png | 78 | https://youtu.be/Cn7qpCiL9WU?si=B57HKXcJMvaLt-jK | El texto pide escanear el QR para ver el video; inmediatamente después comienza «Bomba de combustible tipo ignición». |
| image12.png | 96 | https://www.youtube.com/watch?v=qtF-RcteLsk&list=PL_WdHAZ-tPPBbJ4qfnJ1VIa6ctnNPfBoc&index=2 | Aparece tras «Para identificar esta línea...» y un procedimiento de identificación de conductores con multímetro y puertas cerradas. La sección exacta requiere cotejo del documento completo antes de rotular el enlace. |
| image29.png | 253 | https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6 | Se ubica en «Consideraciones» de un apartado sobre métodos de apagado en motocicletas y botón de apagado del manubrio. |

## Resultado de validación
- Decodificación de 4/4 QR: PASS.
- Formato y sintaxis de destino HTTPS/YouTube: PASS.
- Contexto de origen recuperado para 4/4: PASS.
- Disponibilidad actual, título, contenido real del video, correspondencia audiovisual y permiso de redistribución: NO VERIFICADOS; la sesión no dispone de un navegador externo/YouTube conectado para abrir los destinos.
- No se afirma que los videos estén activos ni que su contenido coincida solo por la posición del QR.
- No se modifican HTML, CSS, JavaScript ni assets. No se convierten los QR en enlaces clicables hasta completar la verificación externa.

## Decisión
Mantener los cuatro QR fuera de publicación como enlaces activos. La subfase de extracción queda completada; la autorización de publicación permanece bloqueada por verificación externa y derechos. Solicitar revisión/confirmación del propietario del contenido si no puede establecerse una autorización explícita.

## Aceptación
- Cuatro destinos exactos registrados con contexto y SHA-256.
- No se inventan títulos ni descripciones.
- Bloqueos de disponibilidad/contenido/derechos explícitos.
- Auditoría, tareas, matriz y checkpoint sincronizados.
