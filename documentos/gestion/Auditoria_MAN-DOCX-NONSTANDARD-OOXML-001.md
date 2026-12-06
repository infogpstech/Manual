# Auditoría — MAN-DOCX-NONSTANDARD-OOXML-001

## Alcance
Auditar recursos WDP, WMF y EMF incrustados en los DOCX fuente, confirmar su relación OOXML y comparar los bytes originales con las imágenes ya migradas.

## Resultado del artefacto publicado (run 47687812487)
- El archivo `docx-nonstandard-reference-audit.tsv` enumera 11 relaciones de medios no estándar, todas con estado `REFERENCED`.
- El artefacto `docx-media-nonstandard.zip` contiene 10 archivos, por lo que no es completo: falta `Manual Borrador_parte_II__hdphoto2.wdp`, aunque la auditoría OOXML confirma que el recurso `word/media/hdphoto2.wdp` está relacionado mediante `rId16`.
- La causa está en el paso de selección, que copia desde el inventario de extracción y exige exactamente diez elementos; el inventario no contiene el recurso relacionado hdphoto2.wdp.

## Hallazgos visuales preliminares
- Parte II `hdphoto1.wdp`: fotografía de un relé automotriz gris; contexto candidato: materiales/relés. M7 ya contiene fotografías y diagramas de relé, pero falta cotejar si la imagen es redundante o aporta un tipo de componente distinto.
- Parte II `hdphoto3.wdp`: formulario Tracklink; no duplicar datos reales o manuscritos si el manual ya presenta el formato limpio.
- Parte II WMF/EMF: recursos gráficos pequeños asociados al protocolo de inspección interior (pedales/selector); verificar si aportan información visual adicional y si se pueden reproducir con fidelidad.
- Los demás recursos incluyen logo, formulario de orden con datos manuscritos, símbolo de advertencia y fotografías/diagramas de relés.

## Corrección requerida
La extracción debe recorrer directamente los ZIP OOXML de todos los DOCX, enumerar cada archivo `word/media/*` con extensión WDP/WMF/EMF y copiar los bytes originales. No debe depender de un inventario derivado ni fijar un número esperado. El índice debe incluir bytes, SHA-256 y relaciones.

## Estado
- 10 archivos renderizados para inspección; una relación WDP (Parte II hdphoto2) aún no está publicada.
- Integración de medios no estándar no cerrada hasta extraer y revisar el recurso faltante y resolver el destino de cada uno de los 11 elementos.
- La fase auditor/editor global sigue aplazada hasta completar la migración de las fuentes.
