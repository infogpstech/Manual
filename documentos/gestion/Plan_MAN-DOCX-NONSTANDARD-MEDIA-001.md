# Plan — MAN-DOCX-NONSTANDARD-MEDIA-001

## Objetivo
Resolver los 10 medios no estándar extraídos de las siete fuentes Word sin perder figuras, duplicar contenido ni publicar formularios de ejemplo con datos cumplimentados.

## Evidencia disponible
- Artefacto: `docx-media-nonstandard`, run `47685453199`, 10 recursos (8 WDP, 1 WMF, 1 EMF).
- Conversión de inspección: ImageMagick pudo decodificar los 8 WDP y representar WMF/EMF como PNG. No se versionan estas conversiones temporales.
- Nueve recursos tienen correspondencia o justificación documentada; queda un WDP de relé gris de Parte II.

## Siguiente acción
1. Inspeccionar las relaciones OOXML del archivo `Manual Borrador_parte II.docx` para determinar si `hdphoto1.wdp` está referenciado por document.xml, headers, footers u otro part.
2. Si está referenciado, localizar su párrafo/tabla y comparar con M1–M12. Integrarlo en el módulo correspondiente si aporta una figura distinta y vigente.
3. Si no está referenciado, registrar la condición de medio huérfano y no incorporarlo al manual; conservar la justificación en auditoría.
4. Cerrar el inventario de medios no estándar y continuar con la auditoría integral de paridad texto/figuras.


## Paso técnico de auditoría OOXML
- Workflow `.github/workflows/extraccion-fuentes.yml`: se añade un paso Python con stdlib para mapear relaciones de los medios WDP/WMF/EMF contra todas las partes XML del DOCX y contar el uso de cada relationship id.
- Artefacto esperado: `docx-nonstandard-reference-audit` (TSV pequeño); no se descarga ni modifica el DOCX completo.
