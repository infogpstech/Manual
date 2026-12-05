from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib

ROOT = Path(".")
SOURCE = ROOT / "extraccion/Manual Borrador_parte II.docx_media"
HTML = ROOT / "modulos/modulo3.html"
CSS = ROOT / "assets/css/style.css"
ASSET = ROOT / "assets/images/m3_formato_orden_trabajo_recepcion.webp"
EXPECTED_SHA = "97e8f40d7ff0be8aa553656f4145e8e87608e668c43591ab0e348457a64d68e8"
EXPECTED_SIZE = (1294, 1112)
SRC = "../assets/images/m3_formato_orden_trabajo_recepcion.webp"

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.images = []
        self.links = []
        self.container_depth = 0
        self.div_stack = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()
        if tag == "div":
            is_target_container = bool({"img-formato-orden-trabajo", "img-formulario-orden"} & set(classes))
            self.div_stack.append(is_target_container)
            if is_target_container:
                self.container_depth += 1
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "img" and attrs.get("src") == SRC:
            self.images.append((attrs, self.container_depth > 0))
        if tag == "a" and attrs.get("href") == SRC:
            self.links.append(attrs)

    def handle_endtag(self, tag):
        if tag == "div" and self.div_stack:
            was_target_container = self.div_stack.pop()
            if was_target_container:
                self.container_depth -= 1

for filename in ("image12.png", "image13.png"):
    source = SOURCE / filename
    if not source.is_file():
        raise SystemExit("BLOCKING: falta fuente " + filename)
    if hashlib.sha256(source.read_bytes()).hexdigest() != EXPECTED_SHA:
        raise SystemExit("BLOCKING: hash fuente incorrecto " + filename)
    with Image.open(source) as image:
        if image.size != EXPECTED_SIZE:
            raise SystemExit("BLOCKING: dimensiones fuente inesperadas " + filename)

if not ASSET.is_file():
    raise SystemExit("BLOCKING: falta WebP publicado del formulario")
try:
    with Image.open(ASSET) as image:
        if image.format != "WEBP" or image.size != (1200, 1031):
            raise SystemExit("BLOCKING: WebP del formulario inválido")
        image.verify()
except SystemExit:
    raise
except Exception as exc:
    raise SystemExit("BLOCKING: no se puede leer WebP del formulario: " + str(exc))

if not HTML.is_file() or not CSS.is_file():
    raise SystemExit("BLOCKING: faltan M3 o CSS")
html = HTML.read_text(encoding="utf-8")
css = CSS.read_text(encoding="utf-8")
audit = Audit()
audit.feed(html)
if len(audit.ids) != len(set(audit.ids)):
    raise SystemExit("BLOCKING: IDs duplicados en M3")
if len(audit.images) != 1 or not audit.images[0][0].get("alt", "").strip():
    raise SystemExit("BLOCKING: imagen de formulario ausente, duplicada o sin alt")
if not audit.images[0][1]:
    raise SystemExit("BLOCKING: imagen de formulario fuera de su contenedor semántico")
if len(audit.links) != 1:
    raise SystemExit("BLOCKING: enlace ampliado del formulario ausente o duplicado")
link = audit.links[0]
if link.get("target") != "_blank" or "noopener" not in link.get("rel", "").split() or "noreferrer" not in link.get("rel", "").split():
    raise SystemExit("BLOCKING: enlace ampliado sin atributos seguros")
if ".img-container.img-formato-orden-trabajo img" not in css and ".img-container.img-formulario-orden img" not in css:
    raise SystemExit("BLOCKING: falta regla CSS de presentación del formulario")
if css.count("{") != css.count("}"):
    raise SystemExit("BLOCKING: llaves CSS desbalanceadas")

for name in ("m3_procedimiento_recepcion_vehiculo.webp", "m3_identificacion_vehiculo.webp",
             "m3_aseguramiento_area_trabajo.webp", "m3_protocolo_inspeccion_visual_interior.webp"):
    if html.count(name) != 1:
        raise SystemExit("BLOCKING: infografía existente ausente o duplicada " + name)

print("MAN-UX-RECEPTION-IMG-009F: image12/image13 son duplicados; una sola imagen WebP y un enlace ampliado ya están publicados. Sin cambios ni commit duplicado.")
