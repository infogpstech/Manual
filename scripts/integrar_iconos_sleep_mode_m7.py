from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import hashlib
import os
import subprocess

ROOT = Path(".")
SOURCE_DIR = ROOT / "extraccion/Manual Borrador_parte V.docx_media"
SOURCE_LOCKS = SOURCE_DIR / "image13.png"
SOURCE_ENGINE = SOURCE_DIR / "image14.png"
ASSET_LOCKS = ROOT / "assets/images/m7_sleep_mode_locks.webp"
ASSET_ENGINE = ROOT / "assets/images/m7_testigo_motor.webp"
HTML = ROOT / "modulos/modulo7.html"
SHA_LOCKS = "b01100d5f330dd39faa5d6d8d5f0161bd9ca431b57fc84a08a67941ca664dbc0"
SHA_ENGINE = "3da6cbfde92a672a03ce04536e8ff1b7357a7dcc648601ac26315b3270a85010"
ALT_LOCKS = "Secuencia de iconos de candados abiertos y cerrados que representa el bloqueo y desbloqueo de los seguros del vehículo."
ALT_ENGINE = "Símbolo de advertencia del motor que representa un testigo de avería en el tablero de instrumentos."
NL = chr(10)


def block(asset, alt):
    return NL.join([
        '      <div class="img-container">',
        '       <img src="../assets/images/' + asset + '" alt="' + alt + '"/>',
        '      </div>',
        ''
    ])


BLOCK_LOCKS = block("m7_sleep_mode_locks.webp", ALT_LOCKS)
BLOCK_ENGINE = NL.join([
    '       <p><em>Ejemplo visual de testigo de avería del motor; los indicadores pueden variar según el vehículo.</em></p>',
    '      <div class="img-container">',
    '       <img src="../assets/images/m7_testigo_motor.webp" alt="' + ALT_ENGINE + '"/>',
    '      </div>',
    ''
])
ANCHOR_SLEEP = NL.join([
    '      </ol>',
    '      <p>',
    '       Una vez transcurrido este tiempo, la mayoría de los módulos electrónicos del vehículo entrarán en modo de reposo (Sleep Mode), permaneciendo activas únicamente las líneas de alimentación constante auténtica.',
    '      </p>'
])
ANCHOR_PUMP = NL.join([
    '       <p>Este método no es aplicable a muchos motores turbodiésel ni a vehículos con sistema LPG y, en algunos modelos, puede activar testigos de avería. Solo debe considerarse cuando el diagrama del fabricante y la autorización técnica confirmen su compatibilidad; no se recomienda como alternativa genérica.</p>',
    '       <h3>Corte de ignición</h3>'
])


def git_show(path):
    return subprocess.run(["git", "show", "HEAD:" + path], check=True, capture_output=True, text=True).stdout


class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.images = {}
    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if "id" in data:
            self.ids.append(data["id"])
        if tag == "img" and data.get("src"):
            self.images.setdefault(data["src"], []).append(data)


def validate_html(html):
    parser = Audit()
    parser.feed(html)
    if len(parser.ids) != len(set(parser.ids)):
        raise SystemExit("BLOCKING: IDs duplicados en M7")
    for name, alt in (("m7_sleep_mode_locks.webp", ALT_LOCKS), ("m7_testigo_motor.webp", ALT_ENGINE)):
        refs = parser.images.get("../assets/images/" + name, [])
        if len(refs) != 1 or refs[0].get("alt") != alt:
            raise SystemExit("BLOCKING: referencia o alt inválido para " + name)
    return parser


def record(path, content):
    target = ROOT / path
    target.write_text(content + target.read_text(encoding="utf-8"), encoding="utf-8")


original = git_show("modulos/modulo7.html")
has_locks = BLOCK_LOCKS in original
has_engine = BLOCK_ENGINE in original
if has_locks or has_engine or ASSET_LOCKS.exists() or ASSET_ENGINE.exists():
    if not (has_locks and has_engine and original.count(BLOCK_LOCKS) == 1 and original.count(BLOCK_ENGINE) == 1
            and ASSET_LOCKS.is_file() and ASSET_ENGINE.is_file()):
        raise SystemExit("BLOCKING: integración parcial de iconos M7; revisión manual requerida")
    validate_html(original)
    print("Los iconos de M7 ya están integrados y validados; se omite sin cambios.")
    raise SystemExit(0)

for path in (SOURCE_LOCKS, SOURCE_ENGINE):
    if not path.is_file():
        raise SystemExit("BLOCKING: falta fuente " + str(path))

raw_locks = SOURCE_LOCKS.read_bytes()
raw_engine = SOURCE_ENGINE.read_bytes()
if hashlib.sha256(raw_locks).hexdigest() != SHA_LOCKS:
    raise SystemExit("BLOCKING: hash fuente image13 incorrecto")
if hashlib.sha256(raw_engine).hexdigest() != SHA_ENGINE:
    raise SystemExit("BLOCKING: hash fuente image14 incorrecto")

with Image.open(SOURCE_LOCKS) as image:
    if image.size != (450, 225):
        raise SystemExit("BLOCKING: dimensiones image13 inesperadas")
    image.convert("RGB").save(ASSET_LOCKS, "WEBP", lossless=True, method=6)
with Image.open(SOURCE_ENGINE) as image:
    if image.size != (1280, 1024):
        raise SystemExit("BLOCKING: dimensiones image14 inesperadas")
    image.convert("RGBA").save(ASSET_ENGINE, "WEBP", lossless=True, method=6)

for path in (ASSET_LOCKS, ASSET_ENGINE):
    data = path.read_bytes()
    if not data.startswith(b"RIFF") or data[8:12] != b"WEBP" or len(data) > 300_000:
        raise SystemExit("BLOCKING: WebP inválido o demasiado pesado: " + path.name)

if original.count(ANCHOR_SLEEP) != 1:
    raise SystemExit("BLOCKING: ancla Sleep Mode no única")
if original.count(ANCHOR_PUMP) != 1:
    raise SystemExit("BLOCKING: ancla de advertencia de bomba no única")

html = original.replace(ANCHOR_SLEEP, ANCHOR_SLEEP.replace('      </ol>' + NL, '      </ol>' + NL + BLOCK_LOCKS, 1), 1)
html = html.replace(ANCHOR_PUMP, ANCHOR_PUMP.replace('       <h3>Corte de ignición</h3>', BLOCK_ENGINE + '       <h3>Corte de ignición</h3>', 1), 1)

reconstructed = html.replace(BLOCK_LOCKS, "", 1).replace(BLOCK_ENGINE, "", 1)
if reconstructed != original:
    raise SystemExit("BLOCKING: comparación inversa M7 no coincide")
validate_html(html)

HTML.write_text(html, encoding="utf-8")
source_lock_sha = hashlib.sha256(raw_locks).hexdigest()
source_engine_sha = hashlib.sha256(raw_engine).hexdigest()
asset_lock_sha = hashlib.sha256(ASSET_LOCKS.read_bytes()).hexdigest()
asset_engine_sha = hashlib.sha256(ASSET_ENGINE.read_bytes()).hexdigest()
result = f"""### MAN-CP-MAN-UX-PARTV-IMG-006C — iconos de M7 integrados
- Fecha: 2026-12-02. GitHub Actions run: {os.environ.get('GITHUB_RUN_ID', 'n/d')}.
- Parte V image13.png ({source_lock_sha}) se convierte a m7_sleep_mode_locks.webp; insertada tras la lista de cierre centralizado y antes de la explicación Sleep Mode.
- Parte V image14.png ({source_engine_sha}) se convierte a m7_testigo_motor.webp con transparencia preservada; insertada tras la advertencia de corte a bomba con nota de ejemplo y variación por vehículo.
- WebP lossless: locks {ASSET_LOCKS.stat().st_size} bytes ({asset_lock_sha}); testigo {ASSET_ENGINE.stat().st_size} bytes ({asset_engine_sha}).
- Comparación inversa exacta del HTML; IDs únicos; dos referencias únicas con alt descriptivo. CSS sin cambios.
- Pendiente: QA visual responsive y revisión de legibilidad en navegador real.
"""
record("documentos/gestion/checkpoint.md", result + NL)
record("documentos/gestion/Auditoría.md", NL + "### MAN-UX-PARTV-IMG-006C — resultado de integración M7\n- image13 se integra como iconos de bloqueo/desbloqueo bajo el procedimiento Central Lock/Sleep Mode. image14 se integra como ejemplo de testigo de motor después de la advertencia de corte a bomba.\n- WebP lossless; transparencia de image14 preservada; alt descriptivos; comparación inversa exacta; IDs únicos; referencias únicas. CSS sin cambios.\n- QA visual responsive pendiente.\n")
record("documentos/gestion/Tareas_activas_7.md", NL + "### Resultado MAN-UX-PARTV-IMG-006C — iconos M7\n- **Estado:** integración estática completada; QA visual responsive pendiente.\n- image13 → m7_sleep_mode_locks.webp bajo Central Lock/Sleep Mode. image14 → m7_testigo_motor.webp bajo advertencia de corte a bomba.\n- WebP lossless; transparencia conservada; comparación inversa, IDs, referencias y alt PASS. CSS sin cambios.\n")
record("documentos/gestion/Plan_implementacion_UX070.md", NL + "## Resultado de implementación\nSe integran image13 e image14 en M7 en sus contextos fuente. Conversiones WebP lossless; transparencia preservada; comparación inversa exacta; IDs/referencias/alt PASS; CSS sin cambios. QA visual responsive pendiente.\n")
record("documentos/gestion/CHANGESLOGS.md", NL + "| 2026-12-02 | modulos/modulo7.html, assets/images/m7_sleep_mode_locks.webp, assets/images/m7_testigo_motor.webp, documentos/gestion/checkpoint.md, documentos/gestion/Auditoría.md, documentos/gestion/Tareas_activas_7.md, documentos/gestion/Plan_implementacion_UX070.md, documentos/gestion/CHANGESLOGS.md | MAN-UX-PARTV-IMG-006C | Se integran los iconos de bloqueo/desbloqueo y testigo de motor en M7 con WebP lossless; comparación inversa PASS; CSS sin cambios. |")

subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], check=True)
subprocess.run(["git", "add", "assets/images/m7_sleep_mode_locks.webp", "assets/images/m7_testigo_motor.webp",
                "modulos/modulo7.html", "documentos/gestion/checkpoint.md", "documentos/gestion/Auditoría.md",
                "documentos/gestion/Tareas_activas_7.md", "documentos/gestion/Plan_implementacion_UX070.md",
                "documentos/gestion/CHANGESLOGS.md"], check=True)
if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
    raise SystemExit("BLOCKING: no hay cambios preparados")
subprocess.run(["git", "commit", "-m", "feat(MAN-UX-PARTV-IMG-006C): integrar iconos de Sleep Mode y motor M7"], check=True)
commit_sha = subprocess.run(["git", "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
subprocess.run(["git", "push", "origin", "HEAD:refs/heads/redesign/manual-ux-2026-11-30"], check=True)
print("COMMIT FUNCIONAL:", commit_sha)
print("RUN INTEGRACIÓN:", os.environ.get("GITHUB_RUN_ID", "n/d"))
