#!/usr/bin/env python3
"""Integra figuras ST-907 desde medios DOCX y medios PDF incrustados; nunca desde capturas de página completa."""
from pathlib import Path
from PIL import Image
import re,hashlib,shutil
SOURCE=Path("extraccion/GPS Tracker ST.docx_media");ASSETS=Path("assets/images")
MODULE=Path("modulos/modulo11.html");CSS=Path("assets/css/style.css");ASSETS.mkdir(parents=True,exist_ok=True)
PDF_DEVICE=Path("extraccion/pdf_media/GPS_Tracker_ST.pdf/p001_img001_xref35.jpeg")
PDF_DEVICE_SHA256="a8101bdd233c87bfbb40dcd78e097a94d3822a21c8c8bc729d40f56fd1af7b61"
PDF_DEVICE_OUT=ASSETS/"st907_dispositivo_interno.jpeg"
for src_name,out_name in [("image2.jpeg","st907_referencia_arnes.webp"),("image3.png","st907_orden_trabajo.webp")]:
 src=SOURCE/src_name
 if not src.is_file():raise SystemExit("Falta medio DOCX independiente: "+str(src))
 with Image.open(src) as im:im.convert("RGB").save(ASSETS/out_name,"WEBP",quality=94,method=6)
html=MODULE.read_text(encoding="utf-8")
if not PDF_DEVICE.is_file(): raise SystemExit("Falta imagen incrustada PDF ST-907: "+str(PDF_DEVICE))
if hashlib.sha256(PDF_DEVICE.read_bytes()).hexdigest()!=PDF_DEVICE_SHA256: raise SystemExit("SHA256 inesperado para la imagen PDF ST-907")
if not PDF_DEVICE_OUT.is_file() or hashlib.sha256(PDF_DEVICE_OUT.read_bytes()).hexdigest()!=PDF_DEVICE_SHA256:
 shutil.copy2(PDF_DEVICE,PDF_DEVICE_OUT)
device_figure='<figure class="source-image-figure"><img src="../assets/images/st907_dispositivo_interno.jpeg" alt="Vista del interior del dispositivo GPS ST-907 con su placa electrónica y carcasa." loading="lazy"><figcaption>Vista interna del equipo ST-907</figcaption></figure>'
if device_figure not in html and not re.search(r'st907_dispositivo_interno(?:\\.png|\\.jpeg)', html):
 intro='<p>El ST-907 debe instalarse exclusivamente en vehículos financiados por <strong>CrediQ</strong>, como complemento de una unidad GPS principal de los modelos <strong>GV58LAU</strong> o <strong>GV310LAU</strong>. No sustituye la unidad principal.</p>'
 if intro not in html: raise SystemExit("No se encontró el párrafo de alcance para insertar la figura del equipo")
 html=html.replace(intro,intro+'\\n'+device_figure,1)
# M11 ya usa una figura de arnés aprobada (imagen st907_referencia_arnes2.png).
# La migración anterior sustituyó el recurso previsto originalmente por el script;
# reconocer ese estado evita fallar al regenerar fuentes sobre el HEAD actual.
current_arnes_figure=bool(re.search(
 r"<figure\b[^>]*>.*?<img\b[^>]*src=['\"]../assets/images/imagen(?:%20|\s)st907_referencia_arnes2\.png['\"].*?</figure>",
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
 if index==1 and re.search(r"""<figure\\b[^>]*>.*?src=["']../assets/images/st907_orden_trabajo\\.webp["'].*?</figure>""", html, flags=re.S):
  print("Se conserva el formulario de orden de trabajo ST-907 ya integrado en M11.")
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
 p=Path("documentos/gestion")/name
 if not p.is_file() and name=="Tareas_activas_36.md":
  p=Path("documentos/gestion/Registro_maestro_tareas_planes.md")
 c=p.read_text(encoding="utf-8")
 if addition.strip() not in c:p.write_text(c+addition,encoding="utf-8")
append_once("checkpoint.md","\n\n## MAN-SOURCE-MIGRATION-NO-PDF-003 — M11 con medios independientes\n- Las figuras M11 se generan desde image2.jpeg (unidad/arnés) e image3.png (formulario) del DOCX ST-907; el texto operativo permanece como HTML. No se usan páginas PDF renderizadas. QA pendiente.\n")
append_once("CHANGESLOGS.md","\n\n| 2026-12-03 | scripts/integrar_st907_sin_pdf.py, modulos/modulo11.html, assets/images/st907_referencia_arnes.webp, assets/images/st907_orden_trabajo.webp, checkpoint.md | MAN-SOURCE-MIGRATION-NO-PDF-003 | Se reemplazan figuras de página completa por medios DOCX independientes y se conserva el texto operativo en HTML. QA pendiente. |\n")
append_once("Tareas_activas_36.md","\n\n### MAN-SOURCE-MIGRATION-NO-PDF-003 — M11 con medios PDF independientes\n- Estado: imagen interna del ST-907 incorporada desde un recurso incrustado independiente del PDF; QA visual pendiente.\n- M11 conserva el diagrama de arnés y el formulario de orden de trabajo; la imagen de unidad interna se verifica por SHA-256.\n")
append_once("Pruebas_Beta_Manual.md","\n\n### M11 — imagen interna ST-907 desde PDF\n- [ ] Confirmar que la imagen interna del equipo corresponde al recurso PDF original y se muestra correctamente.\n- [ ] Verificar que el diagrama de arnés y el formulario siguen presentes sin visor PDF.\n")
append_once("Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md","\n\n## Medio PDF independiente ST-907 incorporado (2026-12-06)\n- Se incorpora únicamente la imagen incrustada individual del equipo, no una captura de página PDF.\n- Recurso fuente: `p001_img001_xref35.jpeg`, 8,924 bytes, SHA-256 `a8101bdd233c87bfbb40dcd78e097a94d3822a21c8c8bc729d40f56fd1af7b61`.\n- La imagen del arnés ya está representada en M11; el logotipo es decorativo; la imagen negra de página 2 no aporta contenido; el formulario lleno se considera representado por el formulario de trabajo sin datos manuscritos.\n- La inspección visual final se mantiene pendiente.\n")
print("ST-907 integrado desde medios DOCX independientes.")
