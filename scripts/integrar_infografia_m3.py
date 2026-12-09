from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib, subprocess, os

ROOT = Path(".")
MEDIA16 = ROOT / "extraccion/seleccionada/parte-ii-image16.png"
MEDIA17 = ROOT / "extraccion/seleccionada/parte-ii-image17.png"
ASSET16 = ROOT / "assets/images/m3_aseguramiento_area_trabajo.webp"
ASSET17 = ROOT / "assets/images/m3_protocolo_inspeccion_visual_interior.webp"
HTML = ROOT / "modulos/modulo3.html"
CSS = ROOT / "assets/css/style.css"
SHA16 = "61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad"
SHA16_WEBP = "c2e9c2c1fbafffafeaf2a20bde0c33879429b3ce042443ec21c9acb83389da13"
SHA17 = "95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a"
ALT16 = ("Infografía de cinco verificaciones para asegurar el área de trabajo: vehículo estacionado, "
         "apertura completa de puertas, zona sin tránsito de personas, ausencia de reparaciones, "
         "lavado o instalación de accesorios simultáneos y capacidad de encendido.")
ALT17 = ("Infografía de inspección visual interior con ocho componentes: tablero de instrumentos; paneles y cubiertas plásticas; empaques de puertas; asientos y alfombrado; consola central y revestimientos; tapicería del techo; palanca de cambios; parabrisas interior. También muestra el registro de pertenencias del cliente y la evidencia fotográfica de daños o faltantes.")
INSERT16 = (
    '      <div class="img-container img-area-aseguramiento">\n'
    '       <img src="../assets/images/m3_aseguramiento_area_trabajo.webp" alt="' + ALT16 + '"/>\n'
    '      </div>\n'
)
ANCHOR16 = '      </ul>\n      <h2  id="m3-aproximacion-cliente"'
RULE16 = (
    '\n\n/* MAN-UX-IMG-MATRIX-004C — infografía de aseguramiento del área de trabajo M3 */\n'
    '.img-container.img-area-aseguramiento img{display:block;width:100%;max-width:680px;'
    'max-height:none;height:auto;object-fit:contain;margin:0 auto}\n'
)
INSERT17 = (
    '      <div class="img-container img-protocolo-inspeccion-visual">\n'
    '       <img src="../assets/images/m3_protocolo_inspeccion_visual_interior.webp" alt="' + ALT17 + '"/>\n'
    '      </div>\n'
)
ANCHOR17 = '      <h2 id="m3-inicio-procedimiento-instalacion"'
RULE17 = (
    '\n\n/* MAN-UX-IMG-MATRIX-004D — infografía del protocolo de inspección visual interior M3 */\n'
    '.img-container.img-protocolo-inspeccion-visual img{display:block;width:100%;max-width:680px;'
    'max-height:none;height:auto;object-fit:contain;margin:0 auto}\n'
)

def git_show(path):
    return subprocess.run(["git", "show", "HEAD:" + path], check=True,
                          capture_output=True, text=True).stdout

def record(path, text):
    p = ROOT / path
    old = p.read_text(encoding="utf-8")
    p.write_text(text + old, encoding="utf-8")

for path in (MEDIA16, MEDIA17):
    if not path.is_file():
        raise SystemExit("BLOCKING: falta un medio DOCX extraído: " + str(path))
sha16 = hashlib.sha256(MEDIA16.read_bytes()).hexdigest()
sha17 = hashlib.sha256(MEDIA17.read_bytes()).hexdigest()
if sha16 != SHA16 or sha17 != SHA17:
    raise SystemExit("BLOCKING: hash de medio fuente distinto al auditado")
if not ASSET16.is_file() or hashlib.sha256(ASSET16.read_bytes()).hexdigest() != SHA16_WEBP:
    raise SystemExit("BLOCKING: el asset image16 ya publicado no coincide con su hash")

original_html = git_show("modulos/modulo3.html")
original_css = git_show("assets/css/style.css")
selector16 = ".img-container.img-area-aseguramiento img"
selector17 = ".img-container.img-protocolo-inspeccion-visual img"
src16 = "../assets/images/m3_aseguramiento_area_trabajo.webp"
src17 = "../assets/images/m3_protocolo_inspeccion_visual_interior.webp"
if src16 in original_html and src17 in original_html:
    count16 = original_css.count(selector16)
    count17 = original_css.count(selector17)
    if count16 > 3 or count17 > 3:
        raise SystemExit("BLOCKING: selector CSS duplicado más allá de las tres capas previstas (base, móvil y límite global)")
    if count16 >= 2 and count17 >= 2 and ASSET17.is_file():
        try:
            with Image.open(ASSET17) as existing:
                asset17_ready = existing.format == "WEBP" and existing.size == (1200, 1600)
        except Exception:
            asset17_ready = False
        if asset17_ready:
            print("image16 e image17 ya están integradas con assets y selectores únicos; se omite commit duplicado.")
            raise SystemExit(0)
html = original_html
before_image16 = html
if src16 not in html:
    if html.count(ANCHOR16) != 1:
        raise SystemExit("BLOCKING: ancla de image16 ausente o duplicada")
    html = html.replace(ANCHOR16, '      </ul>' + chr(10) + INSERT16 + '      <h2  id="m3-aproximacion-cliente"', 1)
    if html.replace(INSERT16, "") != before_image16:
        raise SystemExit("BLOCKING: comparación inversa image16 no coincide")
elif html.count(src16) != 1:
    raise SystemExit("BLOCKING: image16 está duplicada en M3")

before_image17 = html
if src17 not in html:
    if html.count(ANCHOR17) != 1:
        raise SystemExit("BLOCKING: ancla de image17 ausente o duplicada")
    html = html.replace(ANCHOR17, INSERT17 + ANCHOR17, 1)
    if html.replace(INSERT17, "") != before_image17:
        raise SystemExit("BLOCKING: comparación inversa image17 no coincide")
elif html.count(src17) != 1:
    raise SystemExit("BLOCKING: image17 está duplicada en M3")

original_css = git_show("assets/css/style.css")
css = original_css
css_additions = []
for selector, rule in ((selector16, RULE16), (selector17, RULE17)):
    selector_count = css.count(selector)
    if selector_count not in (0, 2, 3):
        raise SystemExit("BLOCKING: selector CSS con cantidad de reglas inesperada: " + selector + " (" + str(selector_count) + ")")
    if selector_count == 0:
        css += rule
        css_additions.append(rule)

# La comparación inversa retira todas y solo las reglas añadidas en esta ejecución.
reverted_css = css
for rule in css_additions:
    if reverted_css.count(rule) != 1:
        raise SystemExit("BLOCKING: regla CSS nueva ausente o duplicada")
    reverted_css = reverted_css.replace(rule, "", 1)
if reverted_css != original_css:
    raise SystemExit("BLOCKING: diff CSS fuera de las reglas de infografía autorizadas")

with Image.open(MEDIA17) as image:
    if image.size != (2398, 3198):
        raise SystemExit("BLOCKING: dimensiones fuente image17 inesperadas")
    image.thumbnail((1200, 1600), Image.Resampling.LANCZOS)
    image.convert("RGB").save(ASSET17, "WEBP", quality=88, method=6)
asset17 = ASSET17.read_bytes()
asset17_sha = hashlib.sha256(asset17).hexdigest()
if not asset17.startswith(b"RIFF") or asset17[8:12] != b"WEBP" or len(asset17) > 350_000:
    raise SystemExit("BLOCKING: WebP image17 inválido o demasiado pesado")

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
required_alt_terms = {
    "../assets/images/m3_aseguramiento_area_trabajo.webp": (
        "asegurar el área de trabajo", "vehículo estacionado", "ausencia de reparaciones"
    ),
    "../assets/images/m3_protocolo_inspeccion_visual_interior.webp": (
        "inspección visual interior", "pertenencias del cliente", "evidencia fotográfica"
    ),
}
for src, terms in required_alt_terms.items():
    matches = parser.images.get(src, [])
    actual_alt = " ".join((matches[0].get("alt") or "").split()) if matches else ""
    if len(matches) != 1 or not actual_alt or not all(term in actual_alt for term in terms):
        raise SystemExit(
            "BLOCKING: referencia o alt text incompleto: " + src +
            " (count=" + str(len(matches)) + ", alt=" + repr(actual_alt) + ")"
        )
if html.count("../assets/images/m1_inspeccion_de_vehiculo_17.png") != 1:
    raise SystemExit("BLOCKING: se alteró la fotografía de tablero existente; debe conservarse")
if "Componentes a inspeccionar visualmente" not in html or "Pertenencias del cliente" not in html or "Registro obligatorio y evidencia fotográfica" not in html:
    raise SystemExit("BLOCKING: falta contenido textual fuente de la sección 5")
if css.count("{") != css.count("}"):
    raise SystemExit("BLOCKING: llaves CSS desbalanceadas")

HTML.write_text(html, encoding="utf-8")
CSS.write_text(css, encoding="utf-8")

result = f"""### MAN-CP-UX-IMG-MATRIX-004D — imagen17 identificada e integrada en M3
- Fecha: 2026-12-02. GitHub Actions run: {os.environ.get('GITHUB_RUN_ID', 'n/d')}.
- DOCX Parte II image17.png: 2398×3198; SHA-256 {sha17}. Coincide con la infografía «Procedimiento obligatorio de inspección visual interna al recibir el vehículo».
- El recurso existente m1_inspeccion_de_vehiculo_17.png es una fotografía panorámica de tablero (640×287 en el inventario); no corresponde a image17 de la fuente. Se conserva sin modificación y sin renombrar.
- Se crea assets/images/m3_protocolo_inspeccion_visual_interior.webp (1200×1600; {len(asset17)} bytes; SHA-256 {asset17_sha}; WebP quality 88).
- Se inserta después del bloque de texto del apartado 5 «Protocolo de Inspección Visual Interior» y antes del apartado 6 «Procedimiento estándar de Inspección».
- Se conserva el contenido textual existente; la infografía complementa componentes, pertenencias y registro fotográfico.
- Comparación inversa HTML/CSS exacta para la nueva inserción/regla; IDs únicos; referencias únicas y alt text descriptivos; la fotografía previa _17 permanece referenciada una vez.
- Pendiente: revisión visual desplegada móvil/escritorio y teclado/navegador real.
"""
record("documentos/gestion/checkpoint.md", result + "\n")
record("documentos/gestion/Auditoría.md", "\n### MAN-UX-IMG-MATRIX-004D — identificación y colocación de image17\n- Parte II image17.png (2398×3198; SHA-256 " + sha17 + ") muestra la infografía del protocolo obligatorio de inspección visual interna, con componentes, pertenencias y registro fotográfico.\n- La imagen existente m1_inspeccion_de_vehiculo_17.png es una fotografía panorámica del tablero (640×287), no la infografía fuente. No se reemplaza ni se renombra; su referencia y alt se conservan.\n- Se publica m3_protocolo_inspeccion_visual_interior.webp (1200×1600; " + str(len(asset17)) + " bytes; SHA-256 " + asset17_sha + ") después del contenido textual de la sección 5 y antes de la sección 6.\n- Respaldo M3 previo: blob 76706eae96505d6960956ca0259583ff071d00f6. Respaldo CSS previo: blob ae70cabb782335060e7dd8def30f897cfd3e06e1.\n- Comparación inversa exacta, IDs únicos, una referencia a cada infografía, alt text descriptivo, CSS balanceado y fotografía existente preservada. QA visual desplegado pendiente.\n")
record("documentos/gestion/Tareas_activas_6.md", "\n\n### Resultado MAN-UX-IMG-MATRIX-004D — infografía de inspección visual interior\n- **Estado:** integración estática ejecutada; QA visual desplegado pendiente.\n- **Hallazgo:** Parte II image17 es una infografía vertical de inspección interior, no coincide con el asset existente m1_inspeccion_de_vehiculo_17.png (fotografía panorámica del tablero). Se evita reemplazar la fotografía.\n- **Asset nuevo:** assets/images/m3_protocolo_inspeccion_visual_interior.webp (1200×1600; WebP optimizado; hash registrado en checkpoint).\n- **Ubicación:** M3, sección 5, después del protocolo textual de componentes/pertenencias/evidencia y antes de la sección 6.\n- **Pruebas:** hash fuente, formato/tamaño WebP, comparación inversa HTML/CSS, IDs únicos, referencias/alt únicos, fotografía existente preservada.\n- **Pendiente:** QA visual móvil/escritorio y teclado/navegador real; matriz global continúa abierta por multímetro autorizado y otros medios pendientes.\n")
record("documentos/gestion/CHANGESLOGS.md", "\n| 2026-12-02 | modulos/modulo3.html, assets/css/style.css, assets/images/m3_protocolo_inspeccion_visual_interior.webp, Auditoría.md, Tareas_activas_6.md, checkpoint.md | MAN-UX-IMG-MATRIX-004D | Se incorpora Parte II image17 como infografía de inspección visual interior. Se conserva el asset _17 existente porque es una fotografía distinta. WebP optimizado y revisión estática registrada. |\n")
record("documentos/gestion/Plan_implementacion_UX057.md", "\n## Resultado de integración\nSe recupera image17 original, se coteja su identidad y se publica como WebP independiente en M3 sección 5. La fotografía de tablero existente no se reemplaza. Hashes, comparación inversa y pruebas estáticas quedan registrados en checkpoint/auditoría. QA visual real pendiente.\n")

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], check=True)
subprocess.run([
    "git", "add",
    "assets/images/m3_protocolo_inspeccion_visual_interior.webp",
    "modulos/modulo3.html",
    "assets/css/style.css",
    "documentos/gestion/checkpoint.md",
    "documentos/gestion/Auditoría.md",
    "documentos/gestion/Tareas_activas_6.md",
    "documentos/gestion/CHANGESLOGS.md",
    "documentos/gestion/Plan_implementacion_UX057.md"
], check=True)
if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
    raise SystemExit("BLOCKING: no hay cambios preparados para commit")
subprocess.run(["git", "commit", "-m", "feat(MAN-UX-IMG-MATRIX-004D): publicar infografía image17 en M3"], check=True)
commit_sha = subprocess.run(["git", "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
subprocess.run(["git", "push", "origin", "HEAD:refs/heads/redesign/manual-ux-2026-11-30"], check=True)
print("COMMIT FUNCIONAL:", commit_sha)
print("RUN INTEGRACIÓN:", os.environ.get("GITHUB_RUN_ID", "n/d"))
