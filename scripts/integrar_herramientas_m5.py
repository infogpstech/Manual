from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib, subprocess, os

ROOT=Path(".")
NL=chr(10)
MEDIA=ROOT/"extraccion/Manual Borrador_parte II.docx_media/image4.jpeg"
ASSET=ROOT/"assets/images/m5_pelacables.webp"
HTML=ROOT/"modulos/modulo5.html"
EXPECTED_SHA="be4bd3be4fdfb9660ebe85c850ea47cc5e0145f0fd8e72c9c5cfbf751b931708"
ALT_WIRE="Pelacables o desguarnizador con mangos rojos para retirar el aislamiento del conductor sin dañar los filamentos internos."
ALT_CRIMP="Pinza crimpeadora para colocar terminales y conectores en los conductores y asegurar una unión eléctrica firme."

def block(name,alt):
    return NL.join([
        '     <div class="img-container">',
        '      <img src="../assets/images/'+name+'" alt="'+alt+'"/>',
        '     </div>',
        ''
    ])
BLOCK3=block("m1_herramientas_necesarias_3.png","Llave de ratchet, juego de llaves fijas milimétricas y palanca para retirar seguros plásticos.")
BLOCK4=block("m1_herramientas_necesarias_4.png","Navaja o cutter retráctil para cortar materiales.")
BLOCK5_OLD=block("m1_herramientas_necesarias_5.png","Herramienta pelacables para retirar el aislamiento de los conductores.")
BLOCK5_NEW=block("m1_herramientas_necesarias_5.png",ALT_CRIMP)
BLOCK6=block("m1_herramientas_necesarias_6.png","Pinza de corte diagonal con mangos aislados.")
GROUP=BLOCK3+BLOCK4+BLOCK5_OLD+BLOCK6
GROUP_REMAIN=BLOCK3+BLOCK6
NEW_WIRE=NL.join([
    '     <div class="img-container img-pelacables">',
    '      <img src="../assets/images/m5_pelacables.webp" alt="'+ALT_WIRE+'"/>',
    '     </div>',
    ''
])
ANCHOR_CUTTER=NL.join([
    '       <li>Evite apoyar la herramienta sobre módulos electrónicos, bolsas de aire o superficies delicadas.</li>',
    '      </ul>',
    '      <h2>',
    '       Pela Cable o Desguarnizador'
])
ANCHOR_WIRE=NL.join([
    '       <li>Evite retirar demasiado aislamiento, ya que el conductor expuesto puede tocar partes metálicas y provocar cortocircuitos.</li>',
    '      </ul>',
    '      <h2>',
    '       Remachadora'
])
ANCHOR_CRIMP=NL.join([
    '       <li>Proteja la conexión con aislamiento adecuado, cinta automotriz o tubo termocontraíble, según corresponda.</li>',
    '      </ul>',
    '      <h2>',
    '       Otras Herramientas'
])

def git_show(path):
    return subprocess.run(["git","show","HEAD:"+path],check=True,capture_output=True,text=True).stdout
def record(path,text):
    p=ROOT/path;p.write_text(text+p.read_text(encoding="utf-8"),encoding="utf-8")

def section_contains(html, title, block):
    start = html.find(title)
    if start < 0:
        return False
    block_pos = html.find(block)
    next_heading = html.find("      <h2>", start + len(title))
    return block_pos > start and (next_heading < 0 or block_pos < next_heading)


original=git_show("modulos/modulo5.html")
has_new_wire = NEW_WIRE in original
has_new_crimper = BLOCK5_NEW in original
if has_new_wire or has_new_crimper:
    complete = (
        has_new_wire and has_new_crimper
        and original.count(NEW_WIRE) == 1
        and original.count(BLOCK5_NEW) == 1
        and original.count(BLOCK4) == 1
        and original.count(BLOCK3) == 1
        and original.count(BLOCK6) == 1
        and original.count(BLOCK5_OLD) == 0
        and original.count(GROUP_REMAIN) == 1
        and section_contains(original, "Navaja o Cutter", BLOCK4)
        and section_contains(original, "Pela Cable o Desguarnizador", NEW_WIRE)
        and section_contains(original, "Remachadora", BLOCK5_NEW)
        and section_contains(original, "Otras Herramientas", GROUP_REMAIN)
    )
    if not complete:
        raise SystemExit("BLOCKING: integración M5 parcial o inconsistente; revisión manual requerida")

    class ExistingAudit(HTMLParser):
        def __init__(self):
            super().__init__()
            self.ids = []
            self.images = {}
        def handle_starttag(self, tag, attrs):
            d = dict(attrs)
            if "id" in d:
                self.ids.append(d["id"])
            if tag == "img" and d.get("src"):
                self.images.setdefault(d["src"], []).append(d)

    audit = ExistingAudit()
    audit.feed(original)
    if len(audit.ids) != len(set(audit.ids)):
        raise SystemExit("BLOCKING: IDs duplicados en M5 ya integrado")
    for name in ("m1_herramientas_necesarias_3.png", "m1_herramientas_necesarias_4.png",
                 "m1_herramientas_necesarias_5.png", "m1_herramientas_necesarias_6.png",
                 "m5_pelacables.webp"):
        if len(audit.images.get("../assets/images/" + name, [])) != 1:
            raise SystemExit("BLOCKING: referencia duplicada o ausente " + name)
    if audit.images["../assets/images/m1_herramientas_necesarias_5.png"][0].get("alt") != ALT_CRIMP:
        raise SystemExit("BLOCKING: alt de pinza crimpeadora incorrecto")
    print("M5 ya está integrada y validada; se omite sin escribir ni crear commit.")
    raise SystemExit(0)

if not MEDIA.is_file():raise SystemExit("BLOCKING: falta fuente image4.jpeg")
raw=MEDIA.read_bytes()
source_sha=hashlib.sha256(raw).hexdigest()
if source_sha!=EXPECTED_SHA:raise SystemExit("BLOCKING: hash fuente de pelacables incorrecto")
with Image.open(MEDIA) as im:
    if im.size!=(1200,1147):raise SystemExit("BLOCKING: dimensiones fuente de pelacables inesperadas")
    im.thumbnail((1200,1200),Image.Resampling.LANCZOS)
    im.convert("RGB").save(ASSET,"WEBP",quality=88,method=6)
data=ASSET.read_bytes()
asset_sha=hashlib.sha256(data).hexdigest()
if not data.startswith(b"RIFF") or data[8:12]!=b"WEBP" or len(data)>250_000:
    raise SystemExit("BLOCKING: WebP pelacables inválido o demasiado pesado")

if original.count(GROUP)!=1:raise SystemExit("BLOCKING: grupo de imágenes de Otras Herramientas no coincide")
html=original.replace(GROUP,GROUP_REMAIN,1)
if html.count(ANCHOR_CUTTER)!=1:raise SystemExit("BLOCKING: ancla Cutter no única")
html=html.replace(ANCHOR_CUTTER,ANCHOR_CUTTER.replace('      <h2>',BLOCK4+'      <h2>',1),1)
if html.count(ANCHOR_WIRE)!=1:raise SystemExit("BLOCKING: ancla Pela Cable no única")
html=html.replace(ANCHOR_WIRE,ANCHOR_WIRE.replace('      <h2>',NEW_WIRE+'      <h2>',1),1)
if html.count(ANCHOR_CRIMP)!=1:raise SystemExit("BLOCKING: ancla Remachadora no única")
html=html.replace(ANCHOR_CRIMP,ANCHOR_CRIMP.replace('      <h2>',BLOCK5_NEW+'      <h2>',1),1)
reconstructed=html.replace(BLOCK4,"",1).replace(NEW_WIRE,"",1).replace(BLOCK5_NEW,"",1)
reconstructed=reconstructed.replace(GROUP_REMAIN,GROUP,1)
if reconstructed!=original:raise SystemExit("BLOCKING: comparación inversa de reubicación de imágenes M5 no coincide")

class Audit(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.images={}
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if "id" in d:self.ids.append(d["id"])
        if tag=="img" and d.get("src"):self.images.setdefault(d["src"],[]).append(d)
parser=Audit();parser.feed(html)
if len(parser.ids)!=len(set(parser.ids)):raise SystemExit("BLOCKING: IDs duplicados en M5")
for name in ("m1_herramientas_necesarias_3.png","m1_herramientas_necesarias_4.png",
             "m1_herramientas_necesarias_5.png","m1_herramientas_necesarias_6.png",
             "m5_pelacables.webp"):
    if len(parser.images.get("../assets/images/"+name,[]))!=1:
        raise SystemExit("BLOCKING: referencia duplicada o ausente "+name)
if parser.images["../assets/images/m1_herramientas_necesarias_5.png"][0].get("alt")!=ALT_CRIMP:
    raise SystemExit("BLOCKING: alt de pinza crimpeadora incorrecto")
if "Pela Cable o Desguarnizador" not in html or "Remachadora" not in html or "Navaja o Cutter" not in html:
    raise SystemExit("BLOCKING: contenido textual M5 alterado")

HTML.write_text(html,encoding="utf-8")
result=f"""### MAN-CP-MAN-UX-TOOLS-IMG-001 — correspondencia de herramientas M5 corregida
- Fecha: 2026-12-02. GitHub Actions run: {os.environ.get('GITHUB_RUN_ID','n/d')}.
- Parte II image4.jpeg (1200×1147; SHA-256 {source_sha}) es un pelacables/desguarnizador de mangos rojos; se publica m5_pelacables.webp (1200×1147; {len(data)} bytes; SHA-256 {asset_sha}).
- Se reubica m1_herramientas_necesarias_4.png (cutter) bajo «Navaja o Cutter» y m1_herramientas_necesarias_5.png bajo «Remachadora». Se corrige el alt de _5: la imagen muestra una pinza crimpeadora, no un pelacables.
- Se mantiene _3 (ratchet/llaves) y _6 (corte diagonal) bajo «Otras Herramientas».
- Comparación inversa exacta del HTML reconstruido; IDs únicos; referencias únicas; texto sin cambios.
- Respaldo M5: blob 9e07dc4ce1bbaefa64ef8d5db847d305a6a92fef. CSS sin cambios: blob 36f0d49b9f61afe5a3c4707f0f3840c5525ef1ab.
- Pendiente: QA visual responsive y revisión de imágenes de herramientas/relay restantes.
"""
record("documentos/gestion/checkpoint.md",result+"\n")
record("documentos/gestion/Auditoría.md","\n### MAN-UX-TOOLS-IMG-001 — correspondencia de herramientas M5\n- Parte II image2 (cutter) está representada por el recurso existente m1_herramientas_necesarias_4.png; image3 (pinza crimpeadora) está representada por m1_herramientas_necesarias_5.png. Se reubican bajo sus encabezados correspondientes, sin duplicar.\n- Hallazgo: el alt actual de _5 decía pelacables, pero la fotografía muestra una pinza crimpeadora. Se corrige el alt y se mueve bajo «Remachadora».\n- Parte II image4.jpeg (1200×1147; SHA-256 "+source_sha+") sí muestra un pelacables y no tiene equivalente en assets actuales. Se publica m5_pelacables.webp ("+str(len(data))+" bytes; SHA-256 "+asset_sha+") bajo «Pela Cable o Desguarnizador».\n- _3 y _6 se mantienen bajo «Otras Herramientas». Se conserva texto. Comparación inversa exacta del HTML, IDs únicos, referencias únicas.\n- Respaldo M5 blob 9e07dc4ce1bbaefa64ef8d5db847d305a6a92fef; CSS blob 36f0d49b9f61afe5a3c4707f0f3840c5525ef1ab (sin cambios).\n")
record("documentos/gestion/Tareas_activas_6.md","\n\n### Resultado MAN-UX-TOOLS-IMG-001 — imágenes de herramientas M5\n- **Estado:** integración estática completada; QA visual responsive pendiente.\n- Cutter existente _4 movido bajo «Navaja o Cutter»; pinza crimpeadora _5 movida bajo «Remachadora» y alt corregido.\n- Se añade image4 original como m5_pelacables.webp bajo «Pela Cable o Desguarnizador».\n- _3 y _6 permanecen en «Otras Herramientas».\n- **Pruebas:** hash fuente, WebP <250 KB, comparación inversa HTML, IDs únicos, referencias únicas y contenido textual preservado.\n- **Pendiente:** revisar relay image8 frente a M7, multímetro con licencia y QA móvil/escritorio.\n")
record("documentos/gestion/CHANGESLOGS.md","\n| 2026-12-02 | modulos/modulo5.html, assets/images/m5_pelacables.webp, Auditoría.md, Tareas_activas_6.md, checkpoint.md | MAN-UX-TOOLS-IMG-001 | Se añade el pelacables original y se reubican cutter/crimpadora bajo sus encabezados correctos; se corrige el alt erróneo de la crimpadora. CSS sin cambios. |\n")
record("documentos/gestion/Plan_implementacion_UX062.md","\n## Resultado de implementación\nSe añade image4 como WebP bajo «Pela Cable», se mueve el cutter _4 bajo «Navaja o Cutter» y la crimpadora _5 bajo «Remachadora», corrigiendo su alt. _3/_6 permanecen en Otras Herramientas. Comparación inversa exacta y pruebas estáticas PASS. QA visual pendiente.\n")

subprocess.run(["git","config","user.name","github-actions[bot]"],check=True)
subprocess.run(["git","config","user.email","41898282+github-actions[bot]@users.noreply.github.com"],check=True)
subprocess.run(["git","add","assets/images/m5_pelacables.webp","modulos/modulo5.html",
    "documentos/gestion/checkpoint.md","documentos/gestion/Auditoría.md","documentos/gestion/Tareas_activas_6.md",
    "documentos/gestion/CHANGESLOGS.md","documentos/gestion/Plan_implementacion_UX062.md"],check=True)
if subprocess.run(["git","diff","--cached","--quiet"]).returncode==0:raise SystemExit("BLOCKING: no hay cambios preparados")
subprocess.run(["git","commit","-m","feat(MAN-UX-TOOLS-IMG-001): corregir imágenes de herramientas M5"],check=True)
commit_sha=subprocess.run(["git","rev-parse","HEAD"],check=True,capture_output=True,text=True).stdout.strip()
subprocess.run(["git","push","origin","HEAD:refs/heads/redesign/manual-ux-2026-11-30"],check=True)
print("COMMIT FUNCIONAL:",commit_sha)
print("RUN INTEGRACIÓN:",os.environ.get("GITHUB_RUN_ID","n/d"))
