from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib

ROOT = Path(".")
HTML = ROOT / "modulos/modulo3.html"
CSS = ROOT / "assets/css/style.css"

# Las fuentes vectoriales ya fueron convertidas e integradas en M3.
# Este script valida el estado publicado y evita recrear una cuadrícula duplicada.
ITEMS = [
    ("image18.wmf", "eb367414c3b65a8a695abbd4725ce5fe6cd461d87530aee4369fcece2e44ff52", [
        ("m3_giro_llave_y_testigos1.jpg", "JPEG"),
        ("m3_giro_llave_y_testigos2.jpg", "JPEG"),
    ]),
    ("image21.emf", "5ec2c1aecd8210204db816b8fddec8d3cfe8ff2ad7ee92dccfbedaf56aa92540", [
        ("m3_cambio_manual_velocidades.webp", "WEBP"),
    ]),
]

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.images = {}
        self.figure_depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "figure":
            self.figure_depth += 1
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "img" and attrs.get("src"):
            self.images.setdefault(attrs["src"], []).append({
                "alt": attrs.get("alt", ""),
                "inside_figure": self.figure_depth > 0,
            })

    def handle_endtag(self, tag):
        if tag == "figure" and self.figure_depth:
            self.figure_depth -= 1

if not HTML.is_file() or not CSS.is_file():
    raise SystemExit("BLOCKING: faltan M3 o CSS")

html = HTML.read_text(encoding="utf-8")
css = CSS.read_text(encoding="utf-8")
audit = Audit()
audit.feed(html)

if len(audit.ids) != len(set(audit.ids)):
    raise SystemExit("BLOCKING: IDs duplicados en M3")
if css.count("{") != css.count("}"):
    raise SystemExit("BLOCKING: llaves CSS desbalanceadas")

for filename, expected_sha, outputs in ITEMS:
    source = ROOT / ("extraccion/Manual Borrador_parte II.docx_media/" + filename)
    if not source.is_file():
        raise SystemExit("BLOCKING: falta fuente vectorial " + filename)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != expected_sha:
        raise SystemExit("BLOCKING: hash vectorial incorrecto " + filename)

    for output_name, expected_format in outputs:
        asset = ROOT / ("assets/images/" + output_name)
        if not asset.is_file():
            raise SystemExit("BLOCKING: falta imagen publicada " + output_name)
        try:
            with Image.open(asset) as image:
                if image.format != expected_format:
                    raise SystemExit("BLOCKING: formato " + str(image.format) + " inválido para " + output_name)
                image.verify()
        except SystemExit:
            raise
        except Exception as exc:
            raise SystemExit("BLOCKING: imagen ilegible " + output_name + ": " + str(exc))

        src = "../assets/images/" + output_name
        refs = audit.images.get(src, [])
        if len(refs) != 1:
            raise SystemExit("BLOCKING: referencia ausente o duplicada " + src)
        if not refs[0]["alt"].strip():
            raise SystemExit("BLOCKING: alt ausente " + src)
        if not refs[0]["inside_figure"]:
            raise SystemExit("BLOCKING: imagen fuera de figura semántica " + src)
        print("PASS", filename, "->", output_name, "formato", expected_format, "alt y figure; referencia única")

print("MAN-UX-RECEPTION-IMG-009E: image18 validada contra las dos imágenes separadas del paso 4; image21 permanece integrada sin duplicar grid.")
