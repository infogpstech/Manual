from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib

ROOT = Path(".")
SOURCE_ENGINE = ROOT / "extraccion/Manual Borrador_parte V.docx_media/image14.png"
ASSET_LOCK = ROOT / "assets/images/m7_sleep_mode_locks.png"
ASSET_UNLOCK = ROOT / "assets/images/m7_sleep_mode_unlocks.png"
ASSET_ENGINE = ROOT / "assets/images/m7_testigo_motor.webp"
HTML = ROOT / "modulos/modulo7.html"
CSS = ROOT / "assets/css/style.css"
SHA_ENGINE = "3da6cbfde92a672a03ce04536e8ff1b7357a7dcc648601ac26315b3270a85010"
ALT_LOCK = "Icono del botón de cierre de seguros"
ALT_UNLOCK = "Icono del botón de apertura de seguros"
ALT_ENGINE = "Símbolo de advertencia del motor que representa un testigo de avería en el tablero de instrumentos."
COMPOSITE_NAME = "m7_sleep_mode_locks.webp"

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.images = {}
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "img" and attrs.get("src"):
            self.images.setdefault(Path(attrs["src"]).name, []).append(attrs)

for path in (ASSET_LOCK, ASSET_UNLOCK, ASSET_ENGINE, SOURCE_ENGINE, HTML, CSS):
    if not path.is_file():
        raise SystemExit("BLOCKING: falta recurso requerido " + str(path))

if hashlib.sha256(SOURCE_ENGINE.read_bytes()).hexdigest() != SHA_ENGINE:
    raise SystemExit("BLOCKING: hash fuente de testigo de motor incorrecto")

for path in (ASSET_LOCK, ASSET_UNLOCK):
    try:
        with Image.open(path) as image:
            if image.format != "PNG" or image.width < 1 or image.height < 1:
                raise SystemExit("BLOCKING: icono PNG lock/unlock inválido " + path.name)
            image.verify()
    except SystemExit:
        raise
    except Exception as exc:
        raise SystemExit("BLOCKING: icono PNG ilegible " + path.name + ": " + str(exc))

try:
    with Image.open(ASSET_ENGINE) as image:
        if image.format != "WEBP" or image.width < 1 or image.height < 1:
            raise SystemExit("BLOCKING: WebP de testigo de motor inválido")
        image.verify()
except SystemExit:
    raise
except Exception as exc:
    raise SystemExit("BLOCKING: WebP de testigo de motor ilegible: " + str(exc))

html = HTML.read_text(encoding="utf-8")
css = CSS.read_text(encoding="utf-8")
audit = Audit()
audit.feed(html)
if len(audit.ids) != len(set(audit.ids)):
    raise SystemExit("BLOCKING: IDs duplicados en M7")
if css.count("{") != css.count("}"):
    raise SystemExit("BLOCKING: llaves CSS desbalanceadas")

for name, expected_alt in (
    ("m7_sleep_mode_locks.png", ALT_LOCK),
    ("m7_sleep_mode_unlocks.png", ALT_UNLOCK),
    ("m7_testigo_motor.webp", ALT_ENGINE),
):
    refs = audit.images.get(name, [])
    if len(refs) != 1:
        raise SystemExit("BLOCKING: referencia M7 ausente o duplicada " + name)
    if refs[0].get("alt") != expected_alt:
        raise SystemExit("BLOCKING: alt M7 incorrecto " + name)

if audit.images.get(COMPOSITE_NAME):
    raise SystemExit("BLOCKING: imagen compuesta de candados no autorizada sigue referenciada")
if (ROOT / "assets/images" / COMPOSITE_NAME).exists():
    raise SystemExit("BLOCKING: imagen compuesta de candados no autorizada sigue publicada")

print("MAN-UX-PARTV-IMG-006C: iconos PNG lock/unlock individuales y testigo WebP están validados; imagen compuesta excluida; sin escritura.")
