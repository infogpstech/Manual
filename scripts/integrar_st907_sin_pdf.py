#!/usr/bin/env python3
"""Integra figuras ST-907 desde medios DOCX independientes, nunca desde páginas PDF."""
from pathlib import Path
from PIL import Image
import re
SOURCE=Path("extraccion/GPS Tracker ST.docx_media");ASSETS=Path("assets/images")
MODULE=Path("modulos/modulo11.html");CSS=Path("assets/css/style.css");ASSETS.mkdir(parents=True,exist_ok=True)
for src_name,out_name in [("image2.jpeg","st907_referencia_arnes.webp"),("image3.png","st907_orden_trabajo.webp")]:
 src=SOURCE/src_name
 if not src.is_file():raise SystemExit("Falta medio DOCX independiente: "+str(src))
 with Image.open(src) as im:im.convert("RGB").save(ASSETS/out_name,"WEBP",quality=94,method=6)
html=MODULE.read_text(encoding="utf-8")
# M11 ya usa una figura de arnés aprobada (imagen st907_referencia_arnes2.png).
# La migración anterior sustituyó el recurso previsto originalmente por el script;
# reconocer ese estado evita fallar al regenerar fuentes sobre el HEAD actual.
current_arnes_figure=bool(re.search(
 r'<figure\\b[^>]*>.*?<img\\b[^>]*src=["\\']../assets/images/imagen(?:%20|\\s)st907_referencia_arnes2\\.png["\\'].*?</figure>',
 html, flags=re.S
))
items=[
(r'<figure class="source-image-figure"><img src="../assets/images/st907_referencia_arnes\.webp".*?</figure>','<figure class="source-image-figure"><img src="../assets/images/st907_referencia_arnes.webp" alt="Unidad GPS ST-907 y arnés eléctrico con sus conductores identificados." loading="lazy"><figcaption>Unidad ST-907 y arnés de conexiones</figcaption></figure>'),
(r'<figure class="source-image-figure"><img src="../assets/images/st907_orden_trabajo\.webp".*?</figure>','<figure class="source-image-figure"><img src="../assets/images/st907_orden_trabajo.webp" alt="Formulario de orden de trabajo con campos de identificación del vehículo y números de serie." loading="lazy"><figcaption>Campos de identificación de la unidad en la orden de trabajo</figcaption></figure>')]
for index,(pattern,replacement) in enumerate(items):
 if index==0 and current_arnes_figure:
  if not (SOURCE/"image2.jpeg").is_file():
   raise SystemExit("Falta medio DOCX independiente: "+str(SOURCE/"image2.jpeg"))
  print("Se conserva la figura de arnés ST-907 ya validada en M11.")
  continue
 html,count=re.subn(pattern,replacement,html,count=1,flags=re.S)
 if count!=1:raise SystemExit("No se encontró figura ST-907 para reemplazo.")
if re.search(r'<iframe[^>]+(?:\.pdf|GPS%20Tracker)|GPS%20Tracker%20ST\.pdf#page=',html,re.I):raise SystemExit("Queda visor/enlace PDF en M11.")
if "Página de referencia" in html or "referencia visual extraída" in html.lower():raise SystemExit("Quedó descripción editorial de procedencia.")
MODULE.write_text(html,encoding="utf-8")
css=CSS.read_text(encoding="utf-8");marker="/* MAN-SOURCE-MIGRATION-NO-PDF-003 — imágenes ST-907 */"
if marker not in css:
 css+="\n\n"+marker+"\n.source-image-figure{margin:16px auto;max-width:100%;text-align:center}.source-image-figure img{display:block;width:100%;max-width:760px;height:auto;max-height:75vh;margin:0 auto;object-fit:contain}.source-image-figure figcaption{margin-top:8px;color:var(--muted);font-size:.85rem;line-height:1.4}\n";CSS.write_text(css,encoding="utf-8")
def append_once(name,addition):
 p=Path("documentos/gestion")/name;c=p.read_text(encoding="utf-8")
 if addition.strip() not in c:p.write_text(c+addition,encoding="utf-8")
append_once("checkpoint.md","\n\n## MAN-SOURCE-MIGRATION-NO-PDF-003 — M11 con medios independientes\n- Las figuras M11 se generan desde image2.jpeg (unidad/arnés) e image3.png (formulario) del DOCX ST-907; el texto operativo permanece como HTML. No se usan páginas PDF renderizadas. QA pendiente.\n")
append_once("CHANGESLOGS.md","\n\n| 2026-12-03 | scripts/integrar_st907_sin_pdf.py, modulos/modulo11.html, assets/images/st907_referencia_arnes.webp, assets/images/st907_orden_trabajo.webp, checkpoint.md | MAN-SOURCE-MIGRATION-NO-PDF-003 | Se reemplazan figuras de página completa por medios DOCX independientes y se conserva el texto operativo en HTML. QA pendiente. |\n")
append_once("Tareas_activas_28.md","\n\n### MAN-SOURCE-MIGRATION-NO-PDF-003 — M11 con medios independientes\n- Estado: implementación actualizada; QA pendiente.\n- M11 usa image2.jpeg para unidad/arnés e image3.png para orden de trabajo; el texto permanece separado en HTML.\n")
print("ST-907 integrado desde medios DOCX independientes.")
