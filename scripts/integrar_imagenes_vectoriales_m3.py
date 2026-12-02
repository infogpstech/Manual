from pathlib import Path
from html.parser import HTMLParser
from PIL import Image, ImageChops
import fitz, hashlib, subprocess, tempfile, os

ROOT=Path(".")
NL=chr(10)
HTML=ROOT/"modulos/modulo3.html"
CSS=ROOT/"assets/css/style.css"
items=[
    ("image18.wmf","eb367414c3b65a8a695abbd4725ce5fe6cd461d87530aee4369fcece2e44ff52",
     "m3_giro_llave_y_testigos.webp",
     "Fotografías del giro de la llave de encendido y del tablero con testigos iluminados durante el arranque del vehículo."),
    ("image21.emf","5ec2c1aecd8210204db816b8fddec8d3cfe8ff2ad7ee92dccfbedaf56aa92540",
     "m3_cambio_manual_velocidades.webp",
     "Vista de una mano accionando la palanca de cambios de una transmisión manual.")
]
blocks=[]
results={}
with tempfile.TemporaryDirectory(prefix="manual-vector-") as tmp:
    tmp=Path(tmp)
    for filename,expected_sha,outname,alt in items:
        source=ROOT/"extraccion/Manual Borrador_parte II.docx_media"/filename
        if not source.is_file():
            raise SystemExit("BLOCKING: falta fuente vectorial "+filename)
        raw=source.read_bytes()
        source_sha=hashlib.sha256(raw).hexdigest()
        if source_sha!=expected_sha:
            raise SystemExit("BLOCKING: hash vectorial incorrecto "+filename)
        command=["libreoffice","--headless","--convert-to","pdf","--outdir",str(tmp),str(source)]
        subprocess.run(command,check=True,capture_output=True,text=True)
        pdf=tmp/(source.stem+".pdf")
        if not pdf.is_file():
            raise SystemExit("BLOCKING: LibreOffice no generó PDF para "+filename)
        doc=fitz.open(pdf)
        if len(doc)<1:
            raise SystemExit("BLOCKING: PDF vectorial sin páginas "+filename)
        pix=doc[0].get_pixmap(matrix=fitz.Matrix(3,3),alpha=False)
        raster=tmp/(source.stem+".png")
        pix.save(raster)
        im=Image.open(raster).convert("RGB")
        diff=ImageChops.difference(im,Image.new("RGB",im.size,"white")).convert("L")
        mask=diff.point(lambda p:255 if p>8 else 0)
        bbox=mask.getbbox()
        if not bbox:
            raise SystemExit("BLOCKING: conversión vectorial vacía "+filename)
        x0,y0,x1,y1=bbox
        pad=24
        bbox=(max(0,x0-pad),max(0,y0-pad),min(im.width,x1+pad),min(im.height,y1+pad))
        im=im.crop(bbox)
        asset=ROOT/"assets/images"/outname
        im.save(asset,"WEBP",quality=88,method=6)
        data=asset.read_bytes()
        if not data.startswith(b"RIFF") or data[8:12]!=b"WEBP" or len(data)>300_000:
            raise SystemExit("BLOCKING: WebP vectorial inválido o demasiado pesado "+outname)
        results[outname]=(im.size,len(data),hashlib.sha256(data).hexdigest())
        blocks.append('  <div class="img-container"><img src="../assets/images/'+outname+'" alt="'+alt+'"/></div>')
        print("VECTOR",filename,source_sha,"->",outname,results[outname])

GRID=NL.join([
    '      <h3>Referencias visuales adicionales</h3>',
    '      <div class="img-grid-ignition">',
    *blocks,
    '      </div>',
    ''
])
ANCHOR=NL.join([
    '      </div>',
    '      <div class="img-container">',
    '       <img src="../assets/images/m1_inspeccion_de_vehiculo_7.png"'
])

def git_show(path):
    return subprocess.run(["git","show","HEAD:"+path],check=True,capture_output=True,text=True).stdout

def record(path,text):
    p=ROOT/path
    p.write_text(text+p.read_text(encoding="utf-8"),encoding="utf-8")

original_html=git_show("modulos/modulo3.html")
if GRID in original_html and all((ROOT/"assets/images"/name).is_file() for name in (
        "m3_giro_llave_y_testigos.webp","m3_cambio_manual_velocidades.webp")):
    print("image18/image21 ya están integradas; se omite commit duplicado.")
    raise SystemExit(0)
html=original_html
if GRID not in html:
    if html.count(ANCHOR)!=1:
        raise SystemExit("BLOCKING: ancla de inserción WMF/EMF ausente o duplicada")
    replacement='      </div>'+NL+GRID+'      <div class="img-container">'+NL+'       <img src="../assets/images/m1_inspeccion_de_vehiculo_7.png"'
    html=html.replace(ANCHOR,replacement,1)
    if html.replace(GRID,"")!=original_html:
        raise SystemExit("BLOCKING: comparación inversa HTML WMF/EMF no coincide")
elif html.count(GRID)!=1:
    raise SystemExit("BLOCKING: grid WMF/EMF duplicado")

original_css=git_show("assets/css/style.css")
if ".img-grid-ignition{" not in original_css:
    raise SystemExit("BLOCKING: falta CSS grid responsive existente")
class Audit(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=[];self.images={}
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if "id" in d:self.ids.append(d["id"])
        if tag=="img" and d.get("src"):self.images.setdefault(d["src"],[]).append(d)
parser=Audit();parser.feed(html)
if len(parser.ids)!=len(set(parser.ids)):
    raise SystemExit("BLOCKING: IDs duplicados en M3")
for _,_,outname,alt in items:
    src="../assets/images/"+outname
    if len(parser.images.get(src,[]))!=1 or parser.images[src][0].get("alt")!=alt:
        raise SystemExit("BLOCKING: referencia o alt incorrecto "+src)
for existing in ("m3_freno_estacionamiento.webp","m3_pedal_freno_arranque.webp",
                 "m3_selector_cambios.webp","m3_boton_start_stop.webp",
                 "m1_inspeccion_de_vehiculo_7.png","m1_inspeccion_de_vehiculo_11.png"):
    if html.count(existing)!=1:
        raise SystemExit("BLOCKING: recurso anterior alterado o duplicado "+existing)

HTML.write_text(html,encoding="utf-8")
result=f"""### MAN-CP-UX-RECEPTION-IMG-009E — WMF/EMF convertidos e integrados
- Fecha: 2026-12-02. GitHub Actions run: {os.environ.get('GITHUB_RUN_ID','n/d')}.
- image18.wmf (SHA-256 eb367414c3b65a8a695abbd4725ce5fe6cd461d87530aee4369fcece2e44ff52) contiene giro de llave y testigos del tablero; convertido mediante LibreOffice/PyMuPDF, recortando solo márgenes blancos.
- image21.emf (SHA-256 5ec2c1aecd8210204db816b8fddec8d3cfe8ff2ad7ee92dccfbedaf56aa92540) contiene operación de palanca de cambios manual; convertido mediante LibreOffice/PyMuPDF, recortando solo márgenes blancos.
- Se publican {results}; se agregan como grid complementario en M3 §6 tras el grid de seguridad/encendido y antes del diagrama del interruptor.
- Comparación inversa HTML exacta; IDs únicos; referencias únicas y alt text descriptivos; CSS existente .img-grid-ignition reutilizado sin cambios.
- Pendiente: QA visual desplegado móvil/escritorio y teclado/navegador real.
"""
record("documentos/gestion/checkpoint.md",result+"\n")
record("documentos/gestion/Auditoría.md","\n### MAN-UX-RECEPTION-IMG-009E — conversión WMF/EMF\n- Parte II image18.wmf (SHA-256 eb367414c3b65a8a695abbd4725ce5fe6cd461d87530aee4369fcece2e44ff52) contiene dos fotografías: giro de llave y tablero con testigos. image21.emf (SHA-256 5ec2c1aecd8210204db816b8fddec8d3cfe8ff2ad7ee92dccfbedaf56aa92540) muestra operación de palanca manual.\n- Se convierten con LibreOffice Draw a PDF, rasterizan con PyMuPDF y se recortan únicamente márgenes blancos. Se generan WebP optimizados e insertan en M3 §6 en grid complementario.\n- Respaldo M3: blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5; CSS blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589. Se reutiliza .img-grid-ignition sin cambio CSS.\n- Comparación inversa exacta, IDs únicos, referencias/alt únicos, recursos de seguridad previos preservados. QA visual real pendiente.\n")
record("documentos/gestion/Tareas_activas_6.md","\n\n### Resultado MAN-UX-RECEPTION-IMG-009E — image18/image21 vectoriales\n- **Estado:** conversión e integración estática completadas; QA visual desplegado pendiente.\n- **image18 WMF:** fotos de giro de llave y testigos de tablero.\n- **image21 EMF:** operación de palanca de cambios manual.\n- **Conversión:** LibreOffice Draw → PDF → PyMuPDF → WebP; recorte exclusivo de márgenes blancos.\n- **Ubicación:** M3 §6, grid complementario después de las cuatro imágenes de seguridad/encendido.\n- **Pruebas:** hashes fuente, WebP válidos <300 KB, comparación inversa HTML, IDs, referencias y alt text; CSS responsive reutilizado.\n- **Pendiente:** QA visual real; multímetro image13 sin licencia, image26 y image23/25/27–30 ya cotejadas como assets existentes.\n")
record("documentos/gestion/CHANGESLOGS.md","\n| 2026-12-02 | modulos/modulo3.html, assets/images/m3_giro_llave_y_testigos.webp, assets/images/m3_cambio_manual_velocidades.webp, Auditoría.md, Tareas_activas_6.md, checkpoint.md | MAN-UX-RECEPTION-IMG-009E | Se convierten image18 WMF e image21 EMF a WebP mediante LibreOffice/PyMuPDF y se agregan a M3 §6; se reutiliza el grid responsive existente sin modificar CSS. |\n")
record("documentos/gestion/Plan_implementacion_UX060.md","\n## Resultado de implementación\nSe convierten image18 WMF e image21 EMF mediante LibreOffice Draw y PyMuPDF, se recortan márgenes blancos y se publican como WebP complementarios en M3 §6. Se reutiliza el grid responsive existente. Hashes, comparación inversa, IDs y alt quedan registrados. QA visual real pendiente.\n")

subprocess.run(["git","config","user.name","github-actions[bot]"],check=True)
subprocess.run(["git","config","user.email","41898282+github-actions[bot]@users.noreply.github.com"],check=True)
subprocess.run(["git","add","assets/images/m3_giro_llave_y_testigos.webp","assets/images/m3_cambio_manual_velocidades.webp",
    "modulos/modulo3.html","documentos/gestion/checkpoint.md","documentos/gestion/Auditoría.md",
    "documentos/gestion/Tareas_activas_6.md","documentos/gestion/CHANGESLOGS.md","documentos/gestion/Plan_implementacion_UX060.md"],check=True)
if subprocess.run(["git","diff","--cached","--quiet"]).returncode==0:
    raise SystemExit("BLOCKING: no hay cambios preparados para commit")
subprocess.run(["git","commit","-m","feat(MAN-UX-RECEPTION-IMG-009E): integrar recursos vectoriales de encendido"],check=True)
commit_sha=subprocess.run(["git","rev-parse","HEAD"],check=True,capture_output=True,text=True).stdout.strip()
subprocess.run(["git","push","origin","HEAD:refs/heads/redesign/manual-ux-2026-11-30"],check=True)
print("COMMIT FUNCIONAL:",commit_sha)
print("RUN INTEGRACIÓN:",os.environ.get("GITHUB_RUN_ID","n/d"))
