from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib, subprocess, os

ROOT = Path(".")
NL = chr(10)
MEDIA14 = ROOT / "extraccion/Manual Borrador_parte II.docx_media/image14.png"
MEDIA15 = ROOT / "extraccion/Manual Borrador_parte II.docx_media/image15.png"
ASSET14 = ROOT / "assets/images/m3_procedimiento_recepcion_vehiculo.webp"
ASSET15 = ROOT / "assets/images/m3_identificacion_vehiculo.webp"
HTML = ROOT / "modulos/modulo3.html"
CSS = ROOT / "assets/css/style.css"
SHA14 = "28a7d985507adacaa669a43eb303ea7d59d95796bbf2d428f3723e8c208950a0"
SHA15 = "3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3"
ALT14 = ("Infografía del procedimiento de recepción del vehículo: acercamiento cordial al cliente, "
         "saludo y presentación, solicitud de llaves o control y acompañamiento durante la inspección visual.")
ALT15 = ("Infografía de los seis datos para confirmar la identidad del vehículo: marca, modelo, color, año, "
         "placa y VIN, con la indicación de comparar la Orden de Trabajo con el vehículo físico.")
INSERT14 = NL.join([
    '      <div class="img-container img-procedimiento-recepcion">',
    '       <img src="../assets/images/m3_procedimiento_recepcion_vehiculo.webp" alt="' + ALT14 + '"/>',
    '      </div>',
    ''
])
ANCHOR14 = NL.join([
    '      </ol>',
    '</div>',
    '<div class="text-block">',
    '      <h2 id="m3-identificacion-vehiculo"'
])
INSERT15 = NL.join([
    '      <div class="img-container img-identificacion-vehiculo">',
    '       <img src="../assets/images/m3_identificacion_vehiculo.webp" alt="' + ALT15 + '"/>',
    '      </div>',
    ''
])
ANCHOR15 = NL.join([
    '      <ul><li>Marca o fabricante.</li><li>Modelo o línea específica.</li><li>Color del vehículo.</li><li>Año de fabricación.</li><li>Número de placa.</li><li>Número de identificación vehicular (VIN).</li></ul>',
    '      <p>Si alguno de estos datos no coincide'
])
RULE14 = (
    NL + NL + '/* MAN-UX-RECEPTION-IMG-009C — infografía del procedimiento de recepción */' + NL
    + '.img-container.img-procedimiento-recepcion img{display:block;width:100%;max-width:680px;'
    + 'max-height:none;height:auto;object-fit:contain;margin:0 auto}' + NL
)
RULE15 = (
    NL + NL + '/* MAN-UX-RECEPTION-IMG-009C — infografía de identificación del vehículo */' + NL
    + '.img-container.img-identificacion-vehiculo img{display:block;width:100%;max-width:680px;'
    + 'max-height:none;height:auto;object-fit:contain;margin:0 auto}' + NL
)

def git_show(path):
    return subprocess.run(["git", "show", "HEAD:" + path], check=True,
                          capture_output=True, text=True).stdout

def record(path, text):
    p = ROOT / path
    old = p.read_text(encoding="utf-8")
    p.write_text(text + old, encoding="utf-8")

for media in (MEDIA14, MEDIA15):
    if not media.is_file():
        raise SystemExit("BLOCKING: falta medio fuente " + str(media))
sha14 = hashlib.sha256(MEDIA14.read_bytes()).hexdigest()
sha15 = hashlib.sha256(MEDIA15.read_bytes()).hexdigest()
if sha14 != SHA14 or sha15 != SHA15:
    raise SystemExit("BLOCKING: hash de image14/image15 no coincide con la auditoría")

original_html = git_show("modulos/modulo3.html")
original_css = git_show("assets/css/style.css")
selector14 = ".img-container.img-procedimiento-recepcion img"
selector15 = ".img-container.img-identificacion-vehiculo img"

def valid_webp(asset, expected_size):
    if not asset.is_file():
        return False
    try:
        with Image.open(asset) as image:
            return image.format == "WEBP" and image.size == expected_size
    except Exception:
        return False

already_integrated = (
    original_html.count("../assets/images/m3_procedimiento_recepcion_vehiculo.webp") == 1
    and original_html.count("../assets/images/m3_identificacion_vehiculo.webp") == 1
    and selector14 in original_css
    and selector15 in original_css
    and valid_webp(ASSET14, (842, 1264))
    and valid_webp(ASSET15, (1047, 1203))
)
html = original_html
html_additions = []
src14 = "../assets/images/m3_procedimiento_recepcion_vehiculo.webp"
src15 = "../assets/images/m3_identificacion_vehiculo.webp"
if src14 not in html:
    if html.count(ANCHOR14) != 1:
        raise SystemExit("BLOCKING: ancla de recepción image14 ausente o duplicada")
    replacement = '      </ol>' + NL + '</div>' + NL + INSERT14 + '<div class="text-block">' + NL + '      <h2 id="m3-identificacion-vehiculo"'
    html = html.replace(ANCHOR14, replacement, 1)
    html_additions.append(INSERT14)
elif html.count(src14) != 1:
    raise SystemExit("BLOCKING: image14 duplicada en M3")

if src15 not in html:
    if html.count(ANCHOR15) != 1:
        raise SystemExit("BLOCKING: ancla de identidad image15 ausente o duplicada")
    replacement = '      <ul><li>Marca o fabricante.</li><li>Modelo o línea específica.</li><li>Color del vehículo.</li><li>Año de fabricación.</li><li>Número de placa.</li><li>Número de identificación vehicular (VIN).</li></ul>' + NL + INSERT15 + '      <p>Si alguno de estos datos no coincide'
    html = html.replace(ANCHOR15, replacement, 1)
    html_additions.append(INSERT15)
elif html.count(src15) != 1:
    raise SystemExit("BLOCKING: image15 duplicada en M3")

reverted_html = html
for insertion in html_additions:
    if reverted_html.count(insertion) != 1:
        raise SystemExit("BLOCKING: inserción HTML nueva ausente o duplicada")
    reverted_html = reverted_html.replace(insertion, "", 1)
if reverted_html != original_html:
    raise SystemExit("BLOCKING: comparación inversa HTML de image14/image15 no coincide")

original_css = git_show("assets/css/style.css")
css = original_css
new_rules = []
for selector, rule in ((selector14, RULE14), (selector15, RULE15)):
    # Las reglas existentes pueden estar distribuidas entre base, editorial y media query.
    # Solo se agrega una regla si el selector todavía no está definido.
    if selector not in original_css:
        css += rule
        new_rules.append(rule)
for rule in new_rules:
    if css.count(rule) != 1:
        raise SystemExit("BLOCKING: regla CSS nueva ausente o duplicada")
    css = css.replace(rule, "", 1)
if css != original_css:
    raise SystemExit("BLOCKING: comparación inversa CSS image14/image15 no coincide")
css = original_css + "".join(new_rules)

if not already_integrated:
    for media, asset, expected_size in (
        (MEDIA14, ASSET14, (842, 1264)),
        (MEDIA15, ASSET15, (1047, 1203))
    ):
        with Image.open(media) as image:
            if image.size != expected_size:
                raise SystemExit("BLOCKING: dimensiones fuente inesperadas: " + str(media))
            image.thumbnail((1200, 1600), Image.Resampling.LANCZOS)
            image.convert("RGB").save(asset, "WEBP", quality=88, method=6)

assets = {}
for asset in (ASSET14, ASSET15):
    data = asset.read_bytes()
    if not data.startswith(b"RIFF") or data[8:12] != b"WEBP" or len(data) > 400_000:
        raise SystemExit("BLOCKING: WebP inválido o demasiado pesado: " + str(asset))
    assets[asset.name] = (len(data), hashlib.sha256(data).hexdigest())

class Audit(HTMLParser):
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

parser = Audit()
parser.feed(html)
if len(parser.ids) != len(set(parser.ids)):
    raise SystemExit("BLOCKING: IDs duplicados en M3")
for src, alt in (
    ("../assets/images/m3_procedimiento_recepcion_vehiculo.webp", ALT14),
    ("../assets/images/m3_identificacion_vehiculo.webp", ALT15)
):
    if len(parser.images.get(src, [])) != 1 or parser.images[src][0].get("alt") != alt:
        raise SystemExit("BLOCKING: referencia o alt text incorrecto: " + src)
for existing in ("m1_inspeccion_de_vehiculo_14.png", "m1_inspeccion_de_vehiculo_15.png",
                 "m3_aseguramiento_area_trabajo.webp", "m3_protocolo_inspeccion_visual_interior.webp"):
    if html.count(existing) != 1:
        raise SystemExit("BLOCKING: recurso previo alterado o duplicado: " + existing)
if css.count("{") != css.count("}"):
    raise SystemExit("BLOCKING: llaves CSS desbalanceadas")

if already_integrated and not html_additions and not new_rules:
    print("image14 e image15 ya están integradas; validaciones estáticas PASS, se omite commit duplicado.")
    raise SystemExit(0)

HTML.write_text(html, encoding="utf-8")
CSS.write_text(css, encoding="utf-8")

result = f"""### MAN-CP-UX-RECEPTION-IMG-009C — infografías de recepción e identidad integradas
- Fecha: 2026-12-02. GitHub Actions run: {os.environ.get('GITHUB_RUN_ID', 'n/d')}.
- Parte II image14.png (842×1264; SHA-256 {sha14}) es el procedimiento de recepción: acercamiento cordial, saludo/presentación, solicitud de llaves/control y acompañamiento.
- Parte II image15.png (1047×1203; SHA-256 {sha15}) es la infografía de identificación: marca, modelo, color, año, placa y VIN, con regla de cotejo contra la OT.
- Los assets existentes m1_inspeccion_de_vehiculo_14.png y _15.png son collages de controles interiores, no equivalentes; se conservan intactos.
- Se publican m3_procedimiento_recepcion_vehiculo.webp ({assets['m3_procedimiento_recepcion_vehiculo.webp'][0]} bytes; SHA-256 {assets['m3_procedimiento_recepcion_vehiculo.webp'][1]}) y m3_identificacion_vehiculo.webp ({assets['m3_identificacion_vehiculo.webp'][0]} bytes; SHA-256 {assets['m3_identificacion_vehiculo.webp'][1]}).
- image14 se ubica después del texto de §4 «Aproximación Inicial con el Cliente»; image15 debajo de «I. Confirmación de Identidad del Vehículo» en §6.
- Comparación inversa exacta HTML/CSS; IDs únicos; referencias únicas y alt text descriptivos; recursos _14/_15 e infografías image16/image17 preservados.
- Pendiente: QA visual desplegado móvil/escritorio y teclado/navegador real.
"""
record("documentos/gestion/checkpoint.md", result + "\n")
record("documentos/gestion/Auditoria_MAN-M3-VIS-010.md", "\n### MAN-UX-RECEPTION-IMG-009C — implementación de image14/image15\n- M3 líneas 170–187: sección §4 recepción; M3 líneas 206–220: identificación del vehículo. Se audita el contenido y la ubicación de inserción.\n- Parte II image14.png (842×1264; SHA-256 " + sha14 + ") muestra cuatro pasos de recepción. Parte II image15.png (1047×1203; SHA-256 " + sha15 + ") muestra seis datos de identidad y regla de cotejo con OT.\n- Los recursos web existentes _14 y _15 son collages de controles interiores, no equivalentes a los originales; no se reemplazan.\n- Se añaden m3_procedimiento_recepcion_vehiculo.webp y m3_identificacion_vehiculo.webp con alt descriptivos y CSS responsive dedicado.\n- Respaldo M3: blob 2b82bb408120abbfb103b0d564bd90bf1bd02cdd. Respaldo CSS: blob 768775763d6f0d1e9dae2d1640388a7f6e4b12bc.\n- Comparación inversa exacta HTML/CSS; IDs únicos; una referencia por recurso; assets previos image14/image15/image16/image17 preservados. QA visual desplegado pendiente.\n")
record("documentos/gestion/Tareas_activas_3.md", "\n\n### Resultado MAN-UX-RECEPTION-IMG-009C — image14/image15\n- **Estado:** integración estática completada; QA visual desplegado pendiente.\n- **image14:** procedimiento de recepción del vehículo; insertada después del texto de M3 §4.\n- **image15:** identificación de vehículo (marca, modelo, color, año, placa y VIN); insertada bajo «I. Confirmación de Identidad» en M3 §6.\n- **Assets nuevos:** m3_procedimiento_recepcion_vehiculo.webp y m3_identificacion_vehiculo.webp, optimizados a WebP.\n- **Restricción:** los assets existentes _14/_15 son collages de controles interiores y se conservan; no se reemplazan por similitud de número.\n- **Pruebas:** hashes fuente, formato/tamaño, comparación inversa HTML/CSS, IDs únicos, alt text, referencias únicas y recursos previos preservados.\n- **Pendiente:** QA responsive real, teclado/navegador y continuar con los medios restantes de Parte II.\n")
record("documentos/gestion/CHANGESLOGS.md", "\n| 2026-12-02 | modulos/modulo3.html, assets/css/style.css, assets/images/m3_procedimiento_recepcion_vehiculo.webp, assets/images/m3_identificacion_vehiculo.webp, Auditoría.md, Tareas_activas_6.md, checkpoint.md | MAN-UX-RECEPTION-IMG-009C | Se incorporan las infografías originales Parte II image14 e image15 en M3 §4 y §6; los collages preexistentes _14/_15 se conservan. WebP optimizados y revisión estática registrada. |\n")
record("documentos/gestion/Auditoria_MAN-M3-VIS-010.md", "\n## Resultado de implementación\nParte II image14 e image15 se recuperan por hash y se integran como WebP independientes en M3 §4 y §6. Los recursos _14/_15 existentes se conservan porque son collages distintos. Comparación inversa HTML/CSS, IDs, referencias, alt text y límites de tamaño pasan. QA visual real pendiente.\n")

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], check=True)
subprocess.run([
    "git", "add",
    "assets/images/m3_procedimiento_recepcion_vehiculo.webp",
    "assets/images/m3_identificacion_vehiculo.webp",
    "modulos/modulo3.html",
    "assets/css/style.css",
    "documentos/gestion/checkpoint.md",
    "documentos/gestion/Auditoria_MAN-M3-VIS-010.md",
    "documentos/gestion/Tareas_activas_3.md",
    "documentos/gestion/CHANGESLOGS.md",
    "documentos/gestion/Auditoria_MAN-M3-VIS-010.md"
], check=True)
if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
    raise SystemExit("BLOCKING: no hay cambios preparados para commit")
subprocess.run(["git", "commit", "-m", "feat(MAN-UX-RECEPTION-IMG-009C): integrar infografías de recepción e identidad en M3"], check=True)
commit_sha = subprocess.run(["git", "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
subprocess.run(["git", "push", "origin", "HEAD:refs/heads/redesign/manual-ux-2026-11-30"], check=True)
print("COMMIT FUNCIONAL:", commit_sha)
print("RUN INTEGRACIÓN:", os.environ.get("GITHUB_RUN_ID", "n/d"))
