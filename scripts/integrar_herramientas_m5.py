from pathlib import Path
from html.parser import HTMLParser
from PIL import Image

ROOT = Path(".")
M3 = ROOT / "modulos/modulo3.html"
M5 = ROOT / "modulos/modulo5.html"
CSS = ROOT / "assets/css/style.css"

# Nombre historico conservado porque el workflow ya lo invoca.
# MAN-M3-TOOLS-MIGRATION-001: valida la migracion a M3 y evita reinsertar el catalogo en M5.
EXPECTED_TOOLS = [
    "m5_multimetro_digital.svg",
    "m1_herramientas_necesarias_1.png",
    "m1_herramientas_necesarias_2.png",
    "m1_herramientas_necesarias_4.png",
    "m1_herramientas_necesarias_5.png",
    "m1_herramientas_necesarias_6.png",
    "m1_herramientas_necesarias_3.png",
]
EXPECTED_SAFETY = [
    "5.1. Medidas de Seguridad Personal y Vehicular",
    "5.2. Prevención de Accidentes",
    "5.3. Prevención de Cortocircuito y Manejo de Herramientas",
]

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.images = []
        self.div_stack = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "div":
            self.div_stack.append({"id": attrs.get("id", ""), "image_layout": attrs.get("data-image-layout", "")})
        if tag == "img" and attrs.get("src"):
            self.images.append({
                "name": Path(attrs["src"]).name,
                "alt": attrs.get("alt", "").strip(),
                "static": any(node["image_layout"] == "static" for node in self.div_stack),
                "inside_tools": any(node["id"] == "m3-herramientas-equipamiento" for node in self.div_stack),
            })

    def handle_endtag(self, tag):
        if tag == "div" and self.div_stack:
            self.div_stack.pop()

for path in (M3, M5, CSS):
    if not path.is_file():
        raise SystemExit("BLOCKING: falta archivo requerido " + str(path))

m3_html = M3.read_text(encoding="utf-8")
m5_html = M5.read_text(encoding="utf-8")
css = CSS.read_text(encoding="utf-8")
m3 = Audit()
m5 = Audit()
m3.feed(m3_html)
m5.feed(m5_html)

if len(m3.ids) != len(set(m3.ids)):
    raise SystemExit("BLOCKING: IDs duplicados en M3")
if len(m5.ids) != len(set(m5.ids)):
    raise SystemExit("BLOCKING: IDs duplicados en M5")
if css.count("{") != css.count("}"):
    raise SystemExit("BLOCKING: llaves CSS desbalanceadas")
if m3_html.count('id="m3-herramientas-equipamiento"') != 1:
    raise SystemExit("BLOCKING: panel de herramientas M3 ausente o duplicado")
if 'aria-controls="m3-herramientas-equipamiento"' not in m3_html:
    raise SystemExit("BLOCKING: acordeón M3 sin aria-controls")

tool_refs = [image for image in m3.images if image["name"] in EXPECTED_TOOLS]
actual_order = [image["name"] for image in tool_refs]
if actual_order != EXPECTED_TOOLS:
    raise SystemExit("BLOCKING: orden de herramientas M3 incorrecto: " + repr(actual_order))
for image in tool_refs:
    if not image["inside_tools"]:
        raise SystemExit("BLOCKING: figura fuera del panel M3: " + image["name"])
    if not image["alt"]:
        raise SystemExit("BLOCKING: alt ausente: " + image["name"])
    if not image["static"]:
        raise SystemExit("BLOCKING: figura no marcada static: " + image["name"])
    asset = ROOT / "assets/images" / image["name"]
    if not asset.is_file():
        raise SystemExit("BLOCKING: falta asset: " + image["name"])
    if asset.suffix.lower() == ".svg":
        if "<svg" not in asset.read_text(encoding="utf-8", errors="ignore").lower():
            raise SystemExit("BLOCKING: SVG ilegible: " + image["name"])
    else:
        try:
            with Image.open(asset) as opened:
                opened.verify()
        except Exception as exc:
            raise SystemExit("BLOCKING: imagen ilegible " + image["name"] + ": " + str(exc))
    print("PASS M3", image["name"], "orden, panel, static, alt y archivo")

if len(tool_refs) != len(EXPECTED_TOOLS):
    raise SystemExit("BLOCKING: referencias de herramientas duplicadas en M3")
for image in m5.images:
    if image["name"] in EXPECTED_TOOLS or image["name"] == "m5_pelacables.webp":
        raise SystemExit("BLOCKING: catálogo de herramientas reaparece en M5: " + image["name"])
if "Herramientas y Equipo de Medición" in m5_html or "m5-multimetro-digital" in m5_html:
    raise SystemExit("BLOCKING: sección general de herramientas sigue en M5")
for heading in EXPECTED_SAFETY:
    if heading not in m5_html:
        raise SystemExit("BLOCKING: sección de seguridad M5 ausente: " + heading)
if "m5_pelacables.webp" in m3_html:
    raise SystemExit("BLOCKING: recurso de pelacables incorrecto todavía referenciado")

print("MAN-M3-TOOLS-MIGRATION-001: catálogo y figuras en M3; M5 conserva únicamente seguridad; sin escrituras.")
