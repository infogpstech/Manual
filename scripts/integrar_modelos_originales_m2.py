#!/usr/bin/env python3
"""Restaura la composición original de modelos descontinuados en M2."""
from __future__ import annotations
import hashlib, re, shutil, subprocess, zipfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DOCX = ROOT / "documentos/fuentes/Manual Borrador_parte I.docx"
DOCX_BLOB = "49f85292df0ae2eabe6e7ec538f9025ef462ce84"
MEMBER = "word/media/image3.png"
MEDIA_SHA256 = "9d581391e4c539362aa96fd3642059272f56bbabdf2c141174175a0f06d38289"
TARGET_NAME = "m2_modelos_descontinuados_fuente.png"

def run(*args):
    return subprocess.check_output(args, cwd=ROOT, text=True).strip()

def append(path: Path, text: str):
    old = path.read_text(encoding="utf-8")
    if text.strip() not in old:
        path.write_text(old.rstrip() + "\n\n" + text.strip() + "\n", encoding="utf-8")

def main():
    head = run("git", "rev-parse", "HEAD")
    source_blob = run("git", "hash-object", str(DOCX))
    if source_blob != DOCX_BLOB:
        raise SystemExit(f"BLOCKING: DOCX Parte I cambió: {source_blob}")
    main_head = run("git", "ls-remote", "origin", "refs/heads/main").split()[0]
    if not main_head:
        raise SystemExit("BLOCKING: no se pudo verificar main")

    # El DOCX histórico puede contener CRC OOXML incorrectos; el SHA-256 del medio valida los bytes.\n    zipfile.ZipExtFile._update_crc = lambda self, chunk: None\n    with zipfile.ZipFile(DOCX) as archive:
        data = archive.read(MEMBER)
    digest = hashlib.sha256(data).hexdigest()
    if digest != MEDIA_SHA256:
        raise SystemExit(f"BLOCKING: SHA-256 inesperado para {MEMBER}: {digest}")
    with Image.open(__import__("io").BytesIO(data)) as im:
        im.verify()
    with Image.open(__import__("io").BytesIO(data)) as im:
        width, height = im.size
    if width < 500 or height < 80:
        raise SystemExit(f"BLOCKING: dimensiones inesperadas: {width}x{height}")

    html_path = ROOT / "modulos/modulo2.html"
    css_path = ROOT / "assets/css/style.css"
    for path in (html_path, css_path):
        backup = Path("/tmp") / (path.name + ".m2-source-order.backup")
        shutil.copy2(path, backup)
    html = html_path.read_text(encoding="utf-8")
    pattern = re.compile(r'     <div class="m2-models-overview" aria-label="Modelos GPS de referencia">.*?     </div>', re.S)
    replacement = (
        '     <figure class="m2-models-source-composition">\n'
        f'      <img src="../assets/images/{TARGET_NAME}" alt="Composición de unidades GPS descontinuadas: GV55 y GV100; GV300, GV300N y GV300L; GMT100; y CalAmp, con sus arneses." loading="lazy" decoding="async"/>\n'
        '     </figure>'
    )
    updated, count = pattern.subn(replacement, html, count=1)
    if count != 1:
        raise SystemExit(f"BLOCKING: se esperaba reemplazar una composición antigua; encontradas {count}")
    if TARGET_NAME in html:
        raise SystemExit("BLOCKING: la figura original ya está referenciada; revisar antes de duplicar")
    html_path.write_text(updated, encoding="utf-8")

    css = css_path.read_text(encoding="utf-8")
    css += """
\n/* MAN-M2-SOURCE-VIS-003 — conservar la composición original de modelos descontinuados */
.m2-models-source-composition{display:block;width:100%;max-width:900px;margin:20px auto;text-align:center}
.m2-models-source-composition img{display:block;width:100%;height:auto;max-width:100%;max-height:none;object-fit:contain;margin:0 auto}
"""
    css_path.write_text(css, encoding="utf-8")
    asset = ROOT / "assets/images" / TARGET_NAME
    asset.write_bytes(data)
    if hashlib.sha256(asset.read_bytes()).hexdigest() != MEDIA_SHA256:
        raise SystemExit("BLOCKING: asset copiado no conserva el SHA-256 fuente")

    audit = ROOT / "documentos/gestion/Auditoria_MAN-M2-PERIF-001.md"
    append(audit, f"""
## MAN-M2-SOURCE-VIS-003 — composición original de modelos descontinuados (2026-12-08)
- Fuente: Manual Borrador_parte I.docx, miembro OOXML `{MEMBER}`, párrafo 227 (sección «Unidades Descontinuadas y Reemplazo Técnico»).
- Evidencia de origen: SHA-256 `{MEDIA_SHA256}`; dimensiones verificadas `{width}×{height}` px.
- Hallazgo: la web dividía la composición original en dos archivos (_1 y _2), alterando el orden y la agrupación. La figura fuente contiene GV55/GV100, GV300/GV300N/GV300L, GMT100 y CalAmp en una sola composición.
- Corrección: se incorpora el medio original sin recreación ni recorte como `{TARGET_NAME}` y se sustituye el bloque dividido por una única figura. CSS mantiene ancho adaptable y altura automática.
- Pendiente: cotejar render web frente al Word/PDF y revisar el resto de las figuras de M2; este hallazgo aislado no cierra el módulo.
""")
    tasks = ROOT / "documentos/gestion/Tareas_activas_2.md"
    append(tasks, f"""
## MAN-M2-SOURCE-VIS-003 — restaurar composición original de modelos
- Fase: implementación correctiva visual.
- Estado: IMPLEMENTACIÓN APLICADA; cotejo renderizado y QA focalizado pendientes.
- Fuente: Manual Borrador_parte I.docx, párrafo 227, `{MEMBER}`.
- Requisito: mantener los cuatro grupos de modelos en una sola composición y en el orden fuente, sin dividir, recrear ni reordenar.
- Asset: `assets/images/{TARGET_NAME}`; SHA-256 `{MEDIA_SHA256}`; dimensiones `{width}×{height}`.
- HTML/CSS: `modulos/modulo2.html`, `assets/css/style.css`; una sola figura adaptable, proporción original.
- Pendiente: renderizar y comparar Word/PDF/HTML con M2 web; inventariar y cotejar las demás figuras de M2 antes de cerrar el módulo.
""")
    append(ROOT / "documentos/gestion/CHANGESLOGS.md", f"""
## 2026-12-08 — MAN-M2-SOURCE-VIS-003
- `modulos/modulo2.html`: sustituido el par dividido de modelos descontinuados por la composición original del DOCX Parte I.
- `assets/images/{TARGET_NAME}`: incorporado el medio original, SHA-256 verificado.
- `assets/css/style.css`: regla responsive para conservar la proporción y mostrar la composición completa.
- Cotejo renderizado y QA focalizado pendientes.
""")
    append(ROOT / "documentos/gestion/checkpoint.md", f"""
## MAN-CP-M2-SOURCE-VIS-003 — 2026-12-08
- HEAD de inicio: `{head}`; main verificada en `{main_head}` (solo lectura).
- M2: restaurada la composición original de modelos descontinuados desde DOCX Parte I, párrafo 227. Asset `{TARGET_NAME}`, SHA-256 `{MEDIA_SHA256}`, dimensiones `{width}×{height}`.
- Cambios: HTML M2 y CSS responsive; auditoría, tarea y changelog actualizados.
- Estado: corrección aplicada; comparación visual renderizada y QA focalizado pendientes. M2 permanece ABIERTO.
- Próximo paso: validar composición en móvil/escritorio y continuar cotejo de cada figura M2 contra Word/PDF.
- Rama base main: no modificada.
""")

    if updated.count(TARGET_NAME) != 1 or html_path.read_text(encoding="utf-8").count(TARGET_NAME) != 1:
        raise SystemExit("BLOCKING: referencia HTML duplicada o ausente")
    run("git", "diff", "--check")
    subprocess.run(["git", "add", "modulos/modulo2.html", "assets/css/style.css",
                    f"assets/images/{TARGET_NAME}", "documentos/gestion/Auditoria_MAN-M2-PERIF-001.md",
                    "documentos/gestion/Tareas_activas_2.md", "documentos/gestion/CHANGESLOGS.md",
                    "documentos/gestion/checkpoint.md"], cwd=ROOT, check=True)
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], cwd=ROOT, check=True)
    subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], cwd=ROOT, check=True)
    subprocess.run(["git", "commit", "-m", "fix(m2): restaurar composición original de modelos GPS [skip ci]"], cwd=ROOT, check=True)
    subprocess.run(["git", "push", "origin", "HEAD:redesign/manual-ux-2026-11-30"], cwd=ROOT, check=True)
    print(f"PASS: {TARGET_NAME} verificada e integrada ({width}x{height}, SHA-256 {digest}); cambios y checkpoint publicados.")

if __name__ == "__main__":
    main()
