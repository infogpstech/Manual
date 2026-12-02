from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib, subprocess, os

ROOT = Path(".")
NL = chr(10)
HTML = ROOT / "modulos/modulo3.html"
CSS = ROOT / "assets/css/style.css"
items = [
    ("image19.png", "721a736a085ed612cb4cc0f8a1b65ed3807c7598326fbed967e8e8779dbf99d0",
     (600, 400), "m3_freno_estacionamiento.webp",
     "Vista de una mano accionando el freno de estacionamiento del vehículo."),
    ("image20.jpeg", "a6eab392e1c7ad09a28f1f54addd7d825e7cd81d0a6a2f80de882e5960c69c1e",
     (768, 576), "m3_pedal_freno_arranque.webp",
     "Vista del pedal de freno presionado con el pie antes de arrancar el vehículo."),
    ("image22.jpeg", "b1d2e34748d3e06abaa2aa37051ef8b0b34245e18ae393b10b8215d85545d1e6",
     (1200, 675), "m3_selector_cambios.webp",
     "Vista de la palanca selectora de cambios y sus posiciones en la consola central del vehículo."),
    ("image24.jpeg", "1ed9c92b1e658ca9714c45219f9a279886e4572554e30f964a62751ebe469150",
     (626, 417), "m3_boton_start_stop.webp",
     "Vista del botón de encendido y apagado Start Stop del vehículo.")
]
blocks=[]
rules=[]
asset_results={}
for filename, expected_sha, expected_size, output_name, alt in items:
    media=ROOT / ("extraccion/Manual Borrador_parte II.docx_media/" + filename)
    asset=ROOT / ("assets/images/" + output_name)
    if not media.is_file():
        raise SystemExit("BLOCKING: falta medio fuente " + filename)
    raw=media.read_bytes()
    source_sha=hashlib.sha256(raw).hexdigest()
    if source_sha != expected_sha:
        raise SystemExit("BLOCKING: hash fuente incorrecto " + filename)
    with Image.open(media) as im:
        if im.size != expected_size:
            raise SystemExit("BLOCKING: dimensiones fuente inesperadas " + filename)
        im.thumbnail((1200, 900), Image.Resampling.LANCZOS)
        im.convert("RGB").save(asset, "WEBP", quality=88, method=6)
    data=asset.read_bytes()
    if not data.startswith(b"RIFF") or data[8:12] != b"WEBP" or len(data)>250_000:
        raise SystemExit("BLOCKING: WebP inválido o demasiado pesado " + output_name)
    asset_results[output_name]=(len(data),hashlib.sha256(data).hexdigest())
    blocks.append('  <div class="img-container"><img src="../assets/images/' + output_name + '" alt="' + alt + '"/></div>')
    print("FUENTE",filename,source_sha,"->",output_name,len(data),asset_results[output_name][1])

GRID = NL.join([
    '      <h3>Referencias visuales para el procedimiento de encendido</h3>',
    '      <div class="img-grid-ignition">',
    *blocks,
    '      </div>',
    ''
])
ANCHOR = NL.join([
    '      </p>',
    '      <div class="img-container">',
    '       <img src="../assets/images/m1_inspeccion_de_vehiculo_7.png"'
])
RULE = (
    NL + NL + '/* MAN-UX-RECEPTION-IMG-009D — referencias visuales del procedimiento de encendido */' + NL
    + '.img-grid-ignition{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;'
    + 'max-width:960px;margin:16px auto}' + NL
    + '.img-grid-ignition .img-container{margin:0;width:100%;max-width:none}' + NL
    + '.img-grid-ignition img{width:100%;max-height:360px;object-fit:contain}' + NL
    + '@media(max-width:700px){.img-grid-ignition{grid-template-columns:1fr;gap:12px}'
    + '.img-grid-ignition img{max-height:none}}' + NL
)

def git_show(path):
    return subprocess.run(["git","show","HEAD:"+path],check=True,capture_output=True,text=True).stdout

def record(path,text):
    p=ROOT/path
    old=p.read_text(encoding="utf-8")
    p.write_text(text+old,encoding="utf-8")

original_html=git_show("modulos/modulo3.html")
original_css=git_show("assets/css/style.css")
if (GRID in original_html and RULE.strip() in original_css
        and all((ROOT/"assets/images"/name).is_file() for name in (
            "m3_freno_estacionamiento.webp","m3_pedal_freno_arranque.webp",
            "m3_selector_cambios.webp","m3_boton_start_stop.webp"))):
    print("image19/image20/image22/image24 ya están integradas; se omite commit duplicado.")
    raise SystemExit(0)
html=original_html
if GRID not in html:
    if html.count(ANCHOR)!=1:
        raise SystemExit("BLOCKING: ancla del procedimiento de encendido ausente o duplicada")
    replacement='      </p>'+NL+GRID+'      <div class="img-container">'+NL+'       <img src="../assets/images/m1_inspeccion_de_vehiculo_7.png"'
    html=html.replace(ANCHOR,replacement,1)
    if html.replace(GRID,"")!=original_html:
        raise SystemExit("BLOCKING: comparación inversa HTML de las cuatro imágenes no coincide")
elif html.count(GRID)!=1:
    raise SystemExit("BLOCKING: grid de seguridad/encendido duplicado")

original_css=git_show("assets/css/style.css")
css=original_css
if RULE.strip() not in css:
    css+=RULE
    if css.replace(RULE,"")!=original_css:
        raise SystemExit("BLOCKING: comparación inversa CSS no coincide")
elif css.count(RULE.strip())!=1:
    raise SystemExit("BLOCKING: regla de grid duplicada")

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
for _,_,_,output_name,alt in items:
    src="../assets/images/"+output_name
    if len(parser.images.get(src,[]))!=1 or parser.images[src][0].get("alt")!=alt:
        raise SystemExit("BLOCKING: referencia/alt incorrecto "+src)
for existing in ("m1_inspeccion_de_vehiculo_19.png","m1_inspeccion_de_vehiculo_22.png",
                 "m3_procedimiento_recepcion_vehiculo.webp","m3_identificacion_vehiculo.webp",
                 "m3_aseguramiento_area_trabajo.webp","m3_protocolo_inspeccion_visual_interior.webp"):
    if html.count(existing)!=1:
        raise SystemExit("BLOCKING: recurso existente alterado o duplicado "+existing)
if css.count("{")!=css.count("}"):
    raise SystemExit("BLOCKING: llaves CSS desbalanceadas")

HTML.write_text(html,encoding="utf-8")
CSS.write_text(css,encoding="utf-8")
result = f"""### MAN-CP-UX-RECEPTION-IMG-009D — controles de seguridad y encendido ilustrados
- Fecha: 2026-12-02. GitHub Actions run: {os.environ.get('GITHUB_RUN_ID','n/d')}.
- Parte II image19: freno de estacionamiento; image20: pedal de freno; image22: selector de cambios; image24: botón Start/Stop. Se verifican hashes fuente y dimensiones en el script.
- Se publican cuatro WebP independientes: {asset_results}.
- Se agrupan en M3 §6 tras el procedimiento textual de encendido, antes del diagrama de posiciones del interruptor. Diseño 2 columnas en escritorio y 1 columna en móvil.
- Comparación inversa HTML/CSS exacta; IDs únicos; referencias únicas y alt descriptivos; imágenes _19/_22 existentes y recursos image14–image17 conservados.
- Pendiente: QA visual desplegado móvil/escritorio y teclado/navegador real.
"""
record("documentos/gestion/checkpoint.md",result+"\n")
record("documentos/gestion/Auditoría.md","\n### MAN-UX-RECEPTION-IMG-009D — image19/image20/image22/image24\n- Parte II image19 (600×400) muestra el freno de estacionamiento; image20 (768×576), el pedal de freno; image22 (1200×675), el selector de cambios; image24 (626×417), el botón Start/Stop. Los cuatro hashes se verifican en el script y los originales permanecen intactos.\n- Se añaden cuatro WebP independientes en M3 §6 tras el texto del procedimiento y antes del diagrama del interruptor de encendido.\n- Grid responsive: 2 columnas en escritorio, 1 en móvil; máximo 960px, imágenes contenidas y sin recorte.\n- Respaldo M3: blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5. Respaldo CSS: blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.\n- Comparación inversa exacta, IDs únicos, una referencia por recurso, alt text y preservación de assets existentes. QA visual real pendiente.\n")
record("documentos/gestion/Tareas_activas_6.md","\n\n### Resultado MAN-UX-RECEPTION-IMG-009D — imágenes de seguridad/encendido\n- **Estado:** integración estática completada; QA visual desplegado pendiente.\n- **Recursos:** image19 (freno estacionamiento), image20 (pedal de freno), image22 (selector de cambios) e image24 (botón Start/Stop).\n- **Ubicación:** M3 §6, agrupadas tras el procedimiento textual y antes del diagrama de encendido.\n- **Diseño:** grid 2 columnas escritorio / 1 columna móvil.\n- **Pruebas:** hashes fuente, WebP válidos <250 KB, comparación inversa HTML/CSS, IDs únicos, alt y preservación de assets _19/_22.\n- **Pendiente:** QA visual real y cotejo de imagen23/image25 y collages 27–30.\n")
record("documentos/gestion/CHANGESLOGS.md","\n| 2026-12-02 | modulos/modulo3.html, assets/css/style.css, assets/images/m3_freno_estacionamiento.webp, m3_pedal_freno_arranque.webp, m3_selector_cambios.webp, m3_boton_start_stop.webp, Auditoría.md, Tareas_activas_6.md, checkpoint.md | MAN-UX-RECEPTION-IMG-009D | Se añaden cuatro imágenes fuente de seguridad y encendido en M3 §6, en grid responsive 2/1 columnas. Los recursos _19/_22 existentes se conservan. |\n")
record("documentos/gestion/Plan_implementacion_UX059.md","\n## Resultado de implementación\nSe integran image19, image20, image22 e image24 como cuatro WebP independientes en M3 §6, agrupados en grid responsive 2/1 columnas. Hashes fuente y WebP, comparación inversa, IDs, referencias y alt text quedan registrados en checkpoint/auditoría. QA visual real pendiente.\n")

subprocess.run(["git","config","user.name","github-actions[bot]"],check=True)
subprocess.run(["git","config","user.email","41898282+github-actions[bot]@users.noreply.github.com"],check=True)
subprocess.run(["git","add",
    "assets/images/m3_freno_estacionamiento.webp",
    "assets/images/m3_pedal_freno_arranque.webp",
    "assets/images/m3_selector_cambios.webp",
    "assets/images/m3_boton_start_stop.webp",
    "modulos/modulo3.html","assets/css/style.css",
    "documentos/gestion/checkpoint.md","documentos/gestion/Auditoría.md",
    "documentos/gestion/Tareas_activas_6.md","documentos/gestion/CHANGESLOGS.md",
    "documentos/gestion/Plan_implementacion_UX059.md"],check=True)
if subprocess.run(["git","diff","--cached","--quiet"]).returncode==0:
    raise SystemExit("BLOCKING: no hay cambios preparados para commit")
subprocess.run(["git","commit","-m","feat(MAN-UX-RECEPTION-IMG-009D): integrar imágenes de seguridad y encendido"],check=True)
commit_sha=subprocess.run(["git","rev-parse","HEAD"],check=True,capture_output=True,text=True).stdout.strip()
subprocess.run(["git","push","origin","HEAD:refs/heads/redesign/manual-ux-2026-11-30"],check=True)
print("COMMIT FUNCIONAL:",commit_sha)
print("RUN INTEGRACIÓN:",os.environ.get("GITHUB_RUN_ID","n/d"))
