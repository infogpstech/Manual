from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib

ROOT = Path(".")
SOURCE = ROOT / "extraccion/Manual Borrador_parte II.docx_media/image4.jpeg"
ASSET = ROOT / "assets/images/m5_pelacables.webp"
HTML = ROOT / "modulos/modulo5.html"
CSS = ROOT / "assets/css/style.css"
EXPECTED_SHA = "be4bd3be4fdfb9660ebe85c850ea47cc5e0145f0fd8e72c9c5cfbf751b931708"
EXPECTED_SOURCE_SIZE = (1200, 1147)
EXPECTED_ALT = {
    "m1_herramientas_necesarias_3.png": "Llave de ratchet, juego de llaves fijas milimétricas y palanca para retirar seguros plásticos.",
    "m1_herramientas_necesarias_4.png": "Navaja o cutter retráctil para cortar materiales.",
    "m1_herramientas_necesarias_5.png": "Pinza crimpeadora para colocar terminales y conectores en los conductores y asegurar una unión eléctrica firme.",
    "m1_herramientas_necesarias_6.png": "Pinza de corte diagonal con mangos aislados.",
    "m5_pelacables.webp": "Pelacables o desguarnizador con mangos rojos para retirar el aislamiento del conductor sin dañar los filamentos internos.",
}
EXPECTED_SECTION = {
    "m1_herramientas_necesarias_3.png": "otras herramientas",
    "m1_herramientas_necesarias_4.png": "navaja o cúter",
    "m1_herramientas_necesarias_5.png": "remachadora",
    "m1_herramientas_necesarias_6.png": "otras herramientas",
    "m5_pelacables.webp": "pelacables",
}

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.images = {}
        self.heading = ""
        self.in_h2 = False
        self.heading_buffer = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "h2":
            self.in_h2 = True
            self.heading_buffer = []
        if tag == "img" and attrs.get("src"):
            self.images.setdefault(Path(attrs["src"]).name, []).append({
                "alt": attrs.get("alt", "").strip(),
                "section": self.heading.casefold(),
            })
    def handle_data(self, data):
        if self.in_h2:
            self.heading_buffer.append(data)
    def handle_endtag(self, tag):
        if tag == "h2":
            self.heading = " ".join("".join(self.heading_buffer).split())
            self.in_h2 = False

for path in (SOURCE, ASSET, HTML, CSS):
    if not path.is_file():
        raise SystemExit("BLOCKING: falta archivo requerido " + str(path))
if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != EXPECTED_SHA:
    raise SystemExit("BLOCKING: hash fuente de pelacables incorrecto")
with Image.open(SOURCE) as image:
    if image.size != EXPECTED_SOURCE_SIZE:
        raise SystemExit("BLOCKING: dimensiones fuente de pelacables inesperadas")
try:
    with Image.open(ASSET) as image:
        if image.format != "WEBP" or image.size != EXPECTED_SOURCE_SIZE:
            raise SystemExit("BLOCKING: WebP de pelacables inválido")
        image.verify()
except SystemExit:
    raise
except Exception as exc:
    raise SystemExit("BLOCKING: WebP de pelacables ilegible: " + str(exc))

html = HTML.read_text(encoding="utf-8")
css = CSS.read_text(encoding="utf-8")
audit = Audit()
audit.feed(html)
if len(audit.ids) != len(set(audit.ids)):
    raise SystemExit("BLOCKING: IDs duplicados en M5")
if css.count("{") != css.count("}"):
    raise SystemExit("BLOCKING: llaves CSS desbalanceadas")
for name, expected_alt in EXPECTED_ALT.items():
    refs = audit.images.get(name, [])
    if len(refs) != 1:
        raise SystemExit("BLOCKING: referencia M5 ausente o duplicada " + name)
    if refs[0]["alt"] != expected_alt:
        raise SystemExit("BLOCKING: alt M5 incorrecto " + name)
    if refs[0]["section"] != EXPECTED_SECTION[name]:
        raise SystemExit("BLOCKING: imagen ubicada bajo sección incorrecta " + name +
                         " (" + refs[0]["section"] + ")")
print("MAN-UX-TOOLS-IMG-001: cutter, pelacables, crimpadora y herramientas restantes están en sus secciones correctas; WebP y fuentes validados, sin escritura.")
