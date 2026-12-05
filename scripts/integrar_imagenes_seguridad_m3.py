from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib

ROOT = Path(".")
HTML = ROOT / "modulos/modulo3.html"
CSS = ROOT / "assets/css/style.css"

# Fuente primaria: medios embebidos de Parte II. Los WebP ya fueron integrados
# en los pasos de preparación/encendido de M3; este script solo audita su estado.
ITEMS = [
    ("image19.png", "721a736a085ed612cb4cc0f8a1b65ed3807c7598326fbed967e8e8779dbf99d0",
     (600, 400), "m3_freno_estacionamiento.webp"),
    ("image20.jpeg", "a6eab392e1c7ad09a28f1f54addd7d825e7cd81d0a6a2f80de882e5960c69c1e",
     (768, 576), "m3_pedal_freno_arranque.webp"),
    ("image22.jpeg", "b1d2e34748d3e06abaa2aa37051ef8b0b34245e18ae393b10b8215d85545d1e6",
     (1200, 675), "m3_selector_cambios.webp"),
    ("image24.jpeg", "1ed9c92b1e658ca9714c45219f9a279886e4572554e30f964a62751ebe469150",
     (626, 417), "m3_boton_start_stop.webp"),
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

for filename, expected_sha, expected_size, output_name in ITEMS:
    source = ROOT / ("extraccion/Manual Borrador_parte II.docx_media/" + filename)
    asset = ROOT / ("assets/images/" + output_name)
    if not source.is_file():
        raise SystemExit("BLOCKING: falta medio fuente " + filename)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != expected_sha:
        raise SystemExit("BLOCKING: hash fuente incorrecto " + filename)
    with Image.open(source) as image:
        if image.size != expected_size:
            raise SystemExit("BLOCKING: dimensiones fuente inesperadas " + filename)
    if not asset.is_file():
        raise SystemExit("BLOCKING: falta WebP publicado " + output_name)
    try:
        with Image.open(asset) as image:
            if image.format != "WEBP" or image.size != expected_size:
                raise SystemExit("BLOCKING: WebP publicado inválido " + output_name)
            image.verify()
    except SystemExit:
        raise
    except Exception as exc:
        raise SystemExit("BLOCKING: no se puede validar WebP " + output_name + ": " + str(exc))

    src = "../assets/images/" + output_name
    refs = audit.images.get(src, [])
    if len(refs) != 1:
        raise SystemExit("BLOCKING: referencia ausente o duplicada " + src)
    if not refs[0]["alt"].strip():
        raise SystemExit("BLOCKING: alt ausente " + src)
    if not refs[0]["inside_figure"]:
        raise SystemExit("BLOCKING: imagen fuera de figura semántica " + src)
    print("PASS", filename, "->", output_name, digest, expected_size, "alt presente; referencia única en figure")

# M3 ya presenta cada imagen en el paso operativo que ilustra. Añadir otra
# cuadrícula repetiría contenido visual y rompería el contexto de lectura.
print("MAN-UX-RECEPTION-IMG-009D: cuatro imágenes ya integradas en pasos contextuales; sin duplicar grid ni commit funcional.")
