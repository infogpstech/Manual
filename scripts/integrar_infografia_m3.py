from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib, subprocess, os

ROOT = Path(".")
MEDIA = ROOT / "extraccion/Manual Borrador_parte II.docx_media/image16.png"
ASSET = ROOT / "assets/images/m3_aseguramiento_area_trabajo.webp"
HTML = ROOT / "modulos/modulo3.html"
CSS = ROOT / "assets/css/style.css"
EXPECTED_SOURCE_SHA = "61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad"
ALT = ("Infografía de cinco verificaciones para asegurar el área de trabajo: vehículo estacionado, "
       "apertura completa de puertas, zona sin tránsito de personas, ausencia de reparaciones, "
       "lavado o instalación de accesorios simultáneos y capacidad de encendido.")
INSERT = (
    '      <div class="img-container img-area-aseguramiento">\n'
    '       <img src="../assets/images/m3_aseguramiento_area_trabajo.webp" alt="' + ALT + '"/>\n'
    '      </div>\n'
)
ANCHOR = '      </ul>\n      <h2  id="m3-aproximacion-cliente"'
CSS_RULE = (
    '\n\n/* MAN-UX-IMG-MATRIX-004C — infografía de aseguramiento del área de trabajo M3 */\n'
    '.img-container.img-area-aseguramiento img{display:block;width:100%;max-width:680px;'
    'max-height:none;height:auto;object-fit:contain;margin:0 auto}\n'
)

def git_show(path):
    return subprocess.run(["git", "show", "HEAD:" + path], check=True,
                          capture_output=True, text=True).stdout

def record(path, text):
    p = ROOT / path
    old = p.read_text(encoding="utf-8")
    p.write_text(text + old, encoding="utf-8")

if not MEDIA.is_file():
    raise SystemExit("BLOCKING: no se encontró el medio extraído image16.png")
source_bytes = MEDIA.read_bytes()
source_sha = hashlib.sha256(source_bytes).hexdigest()
if source_sha != EXPECTED_SOURCE_SHA:
    raise SystemExit("BLOCKING: el SHA-256 de image16 no coincide con la extracción auditada")

original_html = git_show("modulos/modulo3.html")
html = original_html
if INSERT.strip() not in html:
    if html.count(ANCHOR) != 1:
        raise SystemExit("BLOCKING: ancla de inserción de M3 ausente o duplicada")
    html = html.replace(ANCHOR, '      </ul>' + chr(10) + INSERT + '      <h2  id="m3-aproximacion-cliente"', 1)
if INSERT not in original_html and html.replace(INSERT, "") != original_html:
    raise SystemExit("BLOCKING: el diff HTML contiene cambios fuera de la inserción de la infografía")

original_css = git_show("assets/css/style.css")
css = original_css
if CSS_RULE.strip() not in css:
    css += CSS_RULE
if css.replace(CSS_RULE, "") != original_css:
    raise SystemExit("BLOCKING: el diff CSS contiene cambios fuera de la regla específica")

ASSET.parent.mkdir(parents=True, exist_ok=True)
with Image.open(MEDIA) as image:
    if image.size != (1090, 1042):
        raise SystemExit("BLOCKING: dimensiones fuente inesperadas")
    image.convert("RGB").save(ASSET, "WEBP", quality=90, method=6)
asset_bytes = ASSET.read_bytes()
asset_sha = hashlib.sha256(asset_bytes).hexdigest()
if not asset_bytes.startswith(b"RIFF") or asset_bytes[8:12] != b"WEBP":
    raise SystemExit("BLOCKING: salida WebP inválida")
if len(asset_bytes) > 250_000:
    raise SystemExit("BLOCKING: el recurso optimizado supera 250 KB")

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.images = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.append(d["id"])
        if tag == "img" and d.get("src") == "../assets/images/m3_aseguramiento_area_trabajo.webp":
            self.images.append(d)

parser = Audit()
parser.feed(html)
if len(parser.ids) != len(set(parser.ids)):
    raise SystemExit("BLOCKING: IDs duplicados en M3")
if len(parser.images) != 1 or parser.images[0].get("alt") != ALT:
    raise SystemExit("BLOCKING: imagen ausente, duplicada o alt text incorrecto")
if html.count("Vehículo correctamente estacionado") != 1 or html.count("Capacidad de encendido") != 1:
    raise SystemExit("BLOCKING: se alteró la lista textual de verificaciones")
if css.count("{") != css.count("}"):
    raise SystemExit("BLOCKING: llaves CSS desbalanceadas")
if not ASSET.is_file():
    raise SystemExit("BLOCKING: archivo visual no generado")

HTML.write_text(html, encoding="utf-8")
CSS.write_text(css, encoding="utf-8")

result = f"""### MAN-CP-UX-IMG-MATRIX-004C — infografía de aseguramiento publicada en M3
- Fecha: 2026-12-02. Rama: redesign/manual-ux-2026-11-30.
- GitHub Actions run de extracción: 46790304439; run de integración: {os.environ.get('GITHUB_RUN_ID', 'n/d')}.
- Se recupera Parte II image16.png (1090×1042; SHA-256 {source_sha}) y se coteja visualmente con PDF p.25: coincidencia de los cinco controles y fotografías.
- Se publica assets/images/m3_aseguramiento_area_trabajo.webp ({len(asset_bytes)} bytes; SHA-256 {asset_sha}; WebP quality 90).
- M3 inserta la infografía inmediatamente después de «Verificaciones previas del área de trabajo» y antes de «4. Aproximación Inicial con el Cliente». Se conserva el texto de los cinco controles.
- CSS específico responsive: ancho 100%, máximo 680px, altura automática y sin límite heredado de 340px.
- Comparación inversa: al retirar el bloque de imagen, M3 coincide byte por byte con el original; CSS coincide con el original al retirar la única regla añadida.
- Code Review estático: 0 IDs duplicados; una referencia a la imagen; alt text descriptivo; CSS balanceado; WebP válido y menor de 250 KB.
- Pendiente: revisión visual desplegada en móvil/escritorio y QA real de teclado/navegador. No se declara Beta final.
"""
record("documentos/gestion/checkpoint.md", result + "\n")
record("documentos/gestion/Auditoría.md", "\n### MAN-UX-IMG-MATRIX-004C — implementación de infografía M3\n- Fuente DOCX Parte II image16.png recuperada mediante artifact GitHub Actions y cotejada visualmente con PDF p.25. Coinciden los cinco criterios y las imágenes de apoyo.\n- Medio original: 1090×1042; SHA-256 " + source_sha + ". WebP optimizado: " + str(len(asset_bytes)) + " bytes; SHA-256 " + asset_sha + ".\n- modulos/modulo3.html: inserción única tras la lista «Verificaciones previas del área de trabajo»; sin alterar texto, IDs ni orden existente.\n- assets/css/style.css: regla específica .img-area-aseguramiento con ancho fluido y máximo 680px; altura natural, sin recorte ni límite heredado.\n- Respaldo M3: blob 899e6b1fb98ed8cb58c0d14ccda40a0b711ce74a. Respaldo CSS: blob bf8eb8f4fe04647f4f2c3749b1a40df9fe5783e9.\n- Comparación inversa exacta PASS en HTML y CSS; IDs únicos; referencia y alt text únicos; llaves CSS balanceadas; WebP válido <250 KB. QA visual real pendiente.\n")
record("documentos/gestion/Tareas_activas_6.md", "\n\n### Resultado MAN-UX-IMG-MATRIX-004C — infografía Parte II image16\n- **Estado:** implementada; revisión estática PASS; QA visual desplegado pendiente.\n- **Fuente:** DOCX Parte II image16.png (1090×1042) recuperada del artifact GitHub Actions y cotejada con PDF p.25.\n- **Asset:** assets/images/m3_aseguramiento_area_trabajo.webp, WebP optimizado; el script registra tamaño y SHA-256 en checkpoint/auditoría.\n- **Ubicación:** M3, inmediatamente después de la lista «Verificaciones previas del área de trabajo» y antes de «4. Aproximación Inicial con el Cliente».\n- **Diseño:** clase responsive específica, ancho fluido y máximo 680px; sin recorte ni límite de altura heredado.\n- **Pruebas:** comparación inversa HTML/CSS exacta, IDs únicos, imagen única con alt descriptivo, CSS balanceado y WebP válido <250 KB.\n- **Pendiente:** revisar despliegue real a móvil/escritorio, teclado y navegador; mantener Beta global pendiente.\n")
record("documentos/gestion/CHANGESLOGS.md", "\n| 2026-12-02 | modulos/modulo3.html, assets/css/style.css, assets/images/m3_aseguramiento_area_trabajo.webp, Auditoría.md, Tareas_activas_6.md, checkpoint.md | MAN-UX-IMG-MATRIX-004C | Se publica la infografía original de Parte II image16 en M3 tras cotejo con PDF p.25. WebP optimizado; regla responsive específica; comparación inversa exacta y revisión estática PASS. |\n")


record("documentos/gestion/Plan_implementacion_UX056.md", "\n\n## Resultado de integración\n- Imagen original recuperada y cotejada con PDF p.25; fuente SHA-256 " + source_sha + ".\n- WebP generado (" + str(len(asset_bytes)) + " bytes; SHA-256 " + asset_sha + "), referencia única insertada en M3 y CSS responsive dedicado.\n- Comparación inversa exacta, IDs únicos, alt text, llaves CSS y formato WebP validados.\n- QA de navegador desplegado pendiente.\n")

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], check=True)
subprocess.run([
    "git", "add",
    "assets/images/m3_aseguramiento_area_trabajo.webp",
    "modulos/modulo3.html",
    "assets/css/style.css",
    "documentos/gestion/checkpoint.md",
    "documentos/gestion/Auditoría.md",
    "documentos/gestion/Tareas_activas_6.md",
    "documentos/gestion/CHANGESLOGS.md",
    "documentos/gestion/Plan_implementacion_UX056.md"
], check=True)
if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
    raise SystemExit("BLOCKING: no hay cambios preparados para commit")
subprocess.run([
    "git", "commit", "-m",
    "feat(MAN-UX-IMG-MATRIX-004C): publicar infografía original en M3"
], check=True)
commit_sha = subprocess.run(["git", "rev-parse", "HEAD"], check=True,
                            capture_output=True, text=True).stdout.strip()
subprocess.run([
    "git", "push", "origin",
    "HEAD:refs/heads/redesign/manual-ux-2026-11-30"
], check=True)
print("COMMIT FUNCIONAL:", commit_sha)
print("RUN INTEGRACIÓN:", os.environ.get("GITHUB_RUN_ID", "n/d"))
