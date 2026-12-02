from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib, subprocess, os

ROOT=Path(".")
NL=chr(10)
MEDIA=ROOT/"extraccion/Manual Borrador_parte II.docx_media/image12.png"
MEDIA_DUP=ROOT/"extraccion/Manual Borrador_parte II.docx_media/image13.png"
ASSET=ROOT/"assets/images/m3_formato_orden_trabajo_recepcion.webp"
HTML=ROOT/"modulos/modulo3.html"
CSS=ROOT/"assets/css/style.css"
EXPECTED_SHA="97e8f40d7ff0be8aa553656f4145e8e87608e668c43591ab0e348457a64d68e8"
ALT=("Formato de orden de trabajo para la recepción del vehículo, con campos de orden, instalación, "
     "cliente, datos del vehículo, servicios, herramientas, funcionalidades, estado del vehículo, "
     "observaciones y firmas de recepción y entrega.")
INSERT=NL.join([
    '      <div class="img-container img-formato-orden-trabajo">',
    '       <img src="../assets/images/m3_formato_orden_trabajo_recepcion.webp" alt="'+ALT+'"/>',
    '      </div>',
    ''
])
ANCHOR=NL.join([
    '      </div>',
    '      <div class="text-block">',
    '       <h2 id="m3-protocolo-inspeccion-visual-interior"'
])
RULE=(
    NL+NL+'/* MAN-UX-RECEPTION-IMG-009F — formato anotado de orden de trabajo */'+NL
    +'.img-container.img-formato-orden-trabajo img{display:block;width:100%;max-width:760px;'
    +'max-height:none;height:auto;object-fit:contain;margin:0 auto}'+NL
)
def git_show(path):
    return subprocess.run(["git","show","HEAD:"+path],check=True,capture_output=True,text=True).stdout
def record(path,text):
    p=ROOT/path;p.write_text(text+p.read_text(encoding="utf-8"),encoding="utf-8")

for p in (MEDIA,MEDIA_DUP):
    if not p.is_file():raise SystemExit("BLOCKING: falta imagen de formulario "+str(p))
raw=MEDIA.read_bytes()
if hashlib.sha256(raw).hexdigest()!=EXPECTED_SHA or hashlib.sha256(MEDIA_DUP.read_bytes()).hexdigest()!=EXPECTED_SHA:
    raise SystemExit("BLOCKING: image12/image13 no son las fuentes duplicadas verificadas")
with Image.open(MEDIA) as im:
    if im.size!=(1294,1112):raise SystemExit("BLOCKING: dimensiones de formulario inesperadas")
    im.thumbnail((1200,1200),Image.Resampling.LANCZOS)
    im.convert("RGB").save(ASSET,"WEBP",quality=88,method=6)
data=ASSET.read_bytes()
asset_sha=hashlib.sha256(data).hexdigest()
if not data.startswith(b"RIFF") or data[8:12]!=b"WEBP" or len(data)>250_000:
    raise SystemExit("BLOCKING: WebP del formulario inválido o demasiado pesado")

original_html=git_show("modulos/modulo3.html")
original_css=git_show("assets/css/style.css")
if INSERT in original_html and RULE.strip() in original_css and ASSET.is_file():
    print("formato de orden ya está integrado; se omite commit duplicado.")
    raise SystemExit(0)
html=original_html
if INSERT not in html:
    if html.count(ANCHOR)!=1:raise SystemExit("BLOCKING: ancla para formulario en M3 §4 ausente o duplicada")
    replacement='      </div>'+NL+INSERT+'      <div class="text-block">'+NL+'       <h2 id="m3-protocolo-inspeccion-visual-interior"'
    html=html.replace(ANCHOR,replacement,1)
    if html.replace(INSERT,"")!=original_html:
        raise SystemExit("BLOCKING: comparación inversa HTML del formulario no coincide")
elif html.count(INSERT)!=1:
    raise SystemExit("BLOCKING: formulario duplicado en M3")
original_css=git_show("assets/css/style.css")
css=original_css
if RULE.strip() not in css:
    css+=RULE
    if css.replace(RULE,"")!=original_css:
        raise SystemExit("BLOCKING: comparación inversa CSS del formulario no coincide")
elif css.count(RULE.strip())!=1:
    raise SystemExit("BLOCKING: regla CSS de formulario duplicada")

class Audit(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.images=[]
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if "id" in d:self.ids.append(d["id"])
        if tag=="img" and d.get("src")=="../assets/images/m3_formato_orden_trabajo_recepcion.webp":self.images.append(d)
parser=Audit();parser.feed(html)
if len(parser.ids)!=len(set(parser.ids)):raise SystemExit("BLOCKING: IDs duplicados en M3")
if len(parser.images)!=1 or parser.images[0].get("alt")!=ALT:raise SystemExit("BLOCKING: referencia/alt del formulario incorrectos")
for name in ("m3_procedimiento_recepcion_vehiculo.webp","m3_identificacion_vehiculo.webp",
             "m3_aseguramiento_area_trabajo.webp","m3_protocolo_inspeccion_visual_interior.webp"):
    if html.count(name)!=1:raise SystemExit("BLOCKING: recurso existente alterado "+name)
if css.count("{")!=css.count("}"):raise SystemExit("BLOCKING: llaves CSS desbalanceadas")

HTML.write_text(html,encoding="utf-8")
CSS.write_text(css,encoding="utf-8")
result=f"""### MAN-CP-UX-RECEPTION-IMG-009F — formato de orden de trabajo integrado
- Fecha: 2026-12-02. GitHub Actions run: {os.environ.get('GITHUB_RUN_ID','n/d')}.
- Parte II image12.png e image13.png son duplicados exactos (1294×1112; SHA-256 {EXPECTED_SHA}); se utiliza una sola copia.
- Se publica m3_formato_orden_trabajo_recepcion.webp (1200×1031; {len(data)} bytes; SHA-256 {asset_sha}).
- Se inserta después de la infografía de recepción en M3 §4 y antes del protocolo de inspección visual interior §5.
- El alt describe el formato y sus campos; CSS dedicado con ancho fluido y máximo 760px.
- Comparación inversa HTML/CSS exacta; IDs únicos; referencia única; infografías previas preservadas.
- Pendiente: QA visual desplegado móvil/escritorio y revisión de legibilidad de campos pequeños.
"""
record("documentos/gestion/checkpoint.md",result+"\n")
record("documentos/gestion/Auditoría.md","\n### MAN-UX-RECEPTION-IMG-009F — formato de orden de trabajo\n- Parte II image12.png e image13.png son duplicados exactos de 1294×1112, SHA-256 "+EXPECTED_SHA+"; se integra una sola copia.\n- El formato anotado muestra número de orden, datos de instalación/cliente/vehículo, servicio, herramientas, funcionalidades, estado del vehículo, firmas y observaciones.\n- Se publica m3_formato_orden_trabajo_recepcion.webp (1200×1031; "+str(len(data))+" bytes; SHA-256 "+asset_sha+") después de la infografía de recepción en M3 §4 y antes de §5.\n- Respaldo M3: blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5; CSS: blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.\n- Comparación inversa exacta HTML/CSS, IDs únicos, alt y referencia únicos; recursos previos preservados. QA legibilidad móvil pendiente.\n")
record("documentos/gestion/Tareas_activas_6.md","\n\n### Resultado MAN-UX-RECEPTION-IMG-009F — formato de orden de trabajo\n- **Estado:** integración estática completada; QA visual/legibilidad móvil pendiente.\n- **Fuente:** image12/image13 duplicadas exactamente; se publica una sola copia optimizada WebP.\n- **Ubicación:** M3 §4, después del procedimiento de recepción y antes de §5.\n- **Pruebas:** hash fuente, WebP <250 KB, comparación inversa HTML/CSS, IDs únicos, alt y referencia única.\n- **Pendiente:** comprobar legibilidad de campos pequeños en móvil; continuar inventario de otras partes y resolver multímetro con licencia.\n")
record("documentos/gestion/CHANGESLOGS.md","\n| 2026-12-02 | modulos/modulo3.html, assets/css/style.css, assets/images/m3_formato_orden_trabajo_recepcion.webp, Auditoría.md, Tareas_activas_6.md, checkpoint.md | MAN-UX-RECEPTION-IMG-009F | Se integra una copia de la imagen de formato de orden de trabajo (image12/image13 duplicadas) en M3 §4, con WebP optimizado y CSS responsive. |\n")
record("documentos/gestion/Plan_implementacion_UX061.md","\n## Resultado de implementación\nSe integra una sola copia de image12/image13, duplicadas exactamente, como WebP optimizado en M3 §4. La comparación inversa HTML/CSS, IDs, alt, referencia y tamaño pasan. Pendiente QA de legibilidad de campos pequeños en móvil.\n")

subprocess.run(["git","config","user.name","github-actions[bot]"],check=True)
subprocess.run(["git","config","user.email","41898282+github-actions[bot]@users.noreply.github.com"],check=True)
subprocess.run(["git","add","assets/images/m3_formato_orden_trabajo_recepcion.webp","modulos/modulo3.html","assets/css/style.css",
    "documentos/gestion/checkpoint.md","documentos/gestion/Auditoría.md","documentos/gestion/Tareas_activas_6.md",
    "documentos/gestion/CHANGESLOGS.md","documentos/gestion/Plan_implementacion_UX061.md"],check=True)
if subprocess.run(["git","diff","--cached","--quiet"]).returncode==0:raise SystemExit("BLOCKING: no hay cambios preparados")
subprocess.run(["git","commit","-m","feat(MAN-UX-RECEPTION-IMG-009F): integrar formato de orden de trabajo"],check=True)
commit_sha=subprocess.run(["git","rev-parse","HEAD"],check=True,capture_output=True,text=True).stdout.strip()
subprocess.run(["git","push","origin","HEAD:refs/heads/redesign/manual-ux-2026-11-30"],check=True)
print("COMMIT FUNCIONAL:",commit_sha)
print("RUN INTEGRACIÓN:",os.environ.get("GITHUB_RUN_ID","n/d"))
