#!/usr/bin/env python3
"""Migra los calibres de cable y los empalmes escalonados de Parte III a M4."""
from pathlib import Path
from zipfile import ZipFile
import hashlib, os, subprocess

from PIL import Image

SOURCE = Path("documentos/fuentes/Manual Borrador_parte III.docx")
MEDIA = [
    {
        "member": "word/media/image41.png",
        "sha256": "e902a69b315c5e8e4c4ad4b38d0b95a0f3b4b8ade0cdaa8e017561eb02034e17",
        "name": "m4_calibres_cableado_referencia.png",
        "alt": "Conductores de referencia identificados en la fuente: cable café calibre 16 y cables calibre 22 para extensión del arnés.",
        "caption": "Referencia visual de calibres citados en la fuente. Confirme siempre la capacidad de corriente, longitud, aislamiento y especificaciones del dispositivo y del vehículo."
    },
    {
        "member": "word/media/image42.png",
        "sha256": "efcaf0e83402b0036211543f0523bacffe526676096e40c7fa7a2c9123ad817f",
        "name": "m4_empalmes_escalonados.png",
        "alt": "Ejemplo de empalmes escalonados en varios conductores antes de agrupar y aislar el arnés.",
        "caption": "Ejemplo de uniones escalonadas para evitar concentrar todos los empalmes en un mismo punto del arnés."
    }
]

def fig(item):
    return (
        '<figure class="img-container">'
        f'<img src="../assets/images/{item["name"]}" alt="{item["alt"]}" loading="lazy" decoding="async"/>'
        f'<figcaption>{item["caption"]}</figcaption>'
        '</figure>'
    )

def append_once(path, marker, content):
    old = path.read_text(encoding="utf-8")
    if marker not in old:
        path.write_text(old.rstrip() + "\n\n" + content.strip() + "\n", encoding="utf-8")

def main():
    if not SOURCE.is_file():
        raise SystemExit(f"BLOCKING: falta {SOURCE}")
    module = Path("modulos/modulo4.html")
    images = Path("assets/images")
    html = module.read_text(encoding="utf-8")
    missing_refs = [x for x in MEDIA if x["name"] not in html]
    missing_assets = [x for x in MEDIA if not (images / x["name"]).is_file()]
    print("M4 cable/splice missing refs:", [x["name"] for x in missing_refs])
    print("M4 cable/splice missing assets:", [x["name"] for x in missing_assets])
    if missing_assets:
        with ZipFile(SOURCE) as archive:
            for item in missing_assets:
                data = archive.read(item["member"])
                digest = hashlib.sha256(data).hexdigest()
                if digest != item["sha256"]:
                    raise SystemExit(f"BLOCKING: SHA-256 incorrecto para {item['member']}: {digest}")
                out = images / item["name"]
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(data)
                with Image.open(out) as image:
                    image.verify()
                if out.stat().st_size < 1000:
                    raise SystemExit(f"BLOCKING: imagen demasiado pequeña: {out}")

    if any(x["name"] == MEDIA[0]["name"] for x in missing_refs):
        anchor = "<h3>Selección de cables y terminales</h3>"
        if html.count(anchor) != 1:
            raise SystemExit("BLOCKING: no se encontró sección única de selección de cables en M4")
        p_end = html.index("</p>", html.index(anchor)) + len("</p>")
        text = (
            '<p>Como referencia del procedimiento documentado, el cable calibre 16 de color café se utiliza para las conexiones del relé y el circuito de corte remoto, mientras que el calibre 22 se emplea para extender el arnés del dispositivo GPS. No sustituya el calibre 16 por calibre 22 en el circuito de corte. Estas referencias no reemplazan la selección según la corriente, longitud, aislamiento y especificaciones del dispositivo y del vehículo.</p>'
        )
        html = html[:p_end] + "\n" + text + "\n" + fig(MEDIA[0]) + html[p_end:]

    if any(x["name"] == MEDIA[1]["name"] for x in missing_refs):
        anchor = '<div class="img-container">\n       <img src="../assets/images/m2_empalmes_7.png"'
        if html.count(anchor) != 1:
            raise SystemExit("BLOCKING: no se encontró de forma única la secuencia de empalme existente en M4")
        start = html.index(anchor)
        end = html.index("</div>", start) + len("</div>")
        html = html[:end] + "\n" + fig(MEDIA[1]) + html[end:]

    for item in MEDIA:
        if item["name"] not in html or not (images / item["name"]).is_file():
            raise SystemExit(f"BLOCKING: recurso no integrado: {item['name']}")
    module.write_text(html, encoding="utf-8")

    audit = Path("documentos/gestion/Auditoria_MAN-PARTE-III-CABLES-EMPALMES-001.md")
    audit.write_text("""# Auditoría MAN-PARTE-III-CABLES-EMPALMES-001

Fecha: 2026-12-06
Fuente: Manual Borrador_parte III.docx, párrafos 227–236 y medios image41.png/image42.png.

## Contenido migrado a M4

- La fuente documenta cable calibre 16, color café, para las conexiones del relé y el circuito de corte remoto.
- La fuente documenta cable calibre 22 para extender el arnés GPS.
- La fuente advierte expresamente que el calibre 22 no debe sustituir al calibre 16 en el circuito de corte.
- Se conserva la recomendación de seleccionar conductores según corriente y aislamiento, y se añade la precisión de verificar especificaciones del dispositivo y vehículo para evitar convertir los calibres citados en una regla universal.
- Se incorpora image41 como referencia visual de los calibres.
- Se incorpora image42 como referencia visual de empalmes escalonados y aislamiento.

## Recursos y hashes

| Asset | Fuente | SHA-256 |
|---|---|---|
| `m4_calibres_cableado_referencia.png` | `word/media/image41.png` | `e902a69b315c5e8e4c4ad4b38d0b95a0f3b4b8ade0cdaa8e017561eb02034e17` |
| `m4_empalmes_escalonados.png` | `word/media/image42.png` | `efcaf0e83402b0036211543f0523bacffe526676096e40c7fa7a2c9123ad817f` |

## Verificación

- El script verifica SHA-256 antes de publicar cada imagen.
- Los dos recursos quedan referenciados en M4 con texto alternativo y pie de figura.
- La inserción es idempotente y valida los anclajes HTML.
- Pendiente: workflow, HTML5, Pages y pruebas responsive.
""", encoding="utf-8")

    checkpoint = Path("documentos/gestion/checkpoint.md")
    append_once(checkpoint, "## MAN-CP-PARTE-III-CABLES-002", """## MAN-CP-PARTE-III-CABLES-001 — calibres y empalmes de Parte III (2026-12-06)
- Se incorporan a M4 las referencias de calibre 16 café para relé/corte y calibre 22 para extensión del arnés; se conserva la advertencia de no sustituir 16 por 22 en el circuito de corte.
- Se integran las imágenes originales image41 (calibres) e image42 (empalmes escalonados), con SHA-256 verificado.
- Auditoría: documentos/gestion/Auditoria_MAN-PARTE-III-CABLES-EMPALMES-001.md.
- Próximo: validar workflow, HTML5, Pages y visual responsive.""")
    tasks = Path("documentos/gestion/Tareas_activas_36.md")
    append_once(tasks, "## MAN-PARTE-III-CABLES-002", """## MAN-PARTE-III-CABLES-001 — migrar calibres y empalmes escalonados
- [x] Integrar referencia de calibre 16 café para relé/corte y calibre 22 para extensión del arnés.
- [x] Mantener advertencia de no sustituir calibre 16 por 22 en el circuito de corte.
- [x] Integrar image41 (calibres) e image42 (empalmes escalonados) con SHA-256 validado.
- [ ] Confirmar workflow, HTML5, Pages y revisión Beta responsive.""")
    beta = Path("documentos/gestion/Pruebas_Beta_Manual.md")
    append_once(beta, "### MAN-PARTE-III-CABLES-002", """### MAN-PARTE-III-CABLES-001 — figuras y texto de cableado
- [ ] Verificar legibilidad de los rótulos calibre 16 y calibre 22 en móvil.
- [ ] Confirmar que la advertencia de no sustituir 16 por 22 queda visible.
- [ ] Revisar proporción y pie de la figura de empalmes escalonados.
- [ ] Confirmar ausencia de imágenes rotas en M4.""")
    log = Path("documentos/gestion/CHANGESLOGS.md")
    append_once(log, "MAN-PARTE-III-CABLES-002", """## 2026-12-06 — migrar calibres de cable y empalmes escalonados
- M4 incorpora los calibres y advertencias documentados en Parte III, además de dos imágenes originales con hashes verificados.""")
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
    subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], check=True)
    subprocess.run(["git", "add", "-f", "modulos/modulo4.html", "assets/images/m4_calibres_cableado_referencia.png", "assets/images/m4_empalmes_escalonados.png", "documentos/gestion/Auditoria_MAN-PARTE-III-CABLES-EMPALMES-001.md", "documentos/gestion/checkpoint.md", "documentos/gestion/Tareas_activas_36.md", "documentos/gestion/Pruebas_Beta_Manual.md", "documentos/gestion/CHANGESLOGS.md"], check=True)
    status = subprocess.check_output(["git", "status", "--short"], text=True)
    print("M4 cable/splice staged status:", status)
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
        if missing_refs or missing_assets:
            raise SystemExit("BLOCKING: faltan recursos M4 pero git no detectó cambios staged")
        print("M4 cable/splice already integrated; no changes.")
        return
    subprocess.run(["git", "commit", "-m", "feat(manual): migrar calibres y empalmes escalonados a M4"], check=True)
    result = subprocess.run(["git", "push", "origin", "HEAD:refs/heads/" + os.environ["GITHUB_REF_NAME"]], check=False)
    if result.returncode:
        raise SystemExit("BLOCKING: push fast-forward M4 rechazado; repetir workflow desde el HEAD remoto actual")
    print("PASS: calibres y empalmes escalonados integrados en M4.")

if __name__ == "__main__":
    main()
