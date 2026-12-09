#!/usr/bin/env python3
"""Replace PDF-cropped M3 tester photos with verified original Word media."""
from __future__ import annotations

import argparse
import hashlib
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "extraccion" / "seleccionada" / "parte-iii-media"
HTML = ROOT / "modulos" / "modulo3.html"
CSS = ROOT / "assets" / "css" / "style.css"

FILES = (
    {
        "source": "image19.png",
        "sha256": "cc6f93550840224fd55fcc960fc46fd8c0be6c27b43ac9c1717dce7fdf75a1cb",
        "bytes": 340755,
        "width": 796,
        "height": 325,
        "target": "m3_probador_luz_tenue_fuente.png",
        "alt": "Probador de línea encendido con luz tenue; el brillo es una referencia visual y debe confirmarse con multímetro.",
        "caption": "Luz tenue: referencia visual de menor intensidad",
    },
    {
        "source": "image18.png",
        "sha256": "6dca5536c834c1f2497267a2bcef8c2f5116c6e85a819e2f4391d08c5c8cb8e9",
        "bytes": 1916735,
        "width": 1607,
        "height": 656,
        "target": "m3_probador_luz_intensa_fuente.png",
        "alt": "Probador de línea encendido con luz intensa; el brillo es una referencia visual y debe confirmarse con multímetro.",
        "caption": "Luz intensa: referencia visual de mayor intensidad",
    },
)

def verify_source(item: dict) -> bytes:
    path = MEDIA / item["source"]
    if not path.is_file():
        raise SystemExit(f"BLOCKING: falta el medio original Parte III: {path}")
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if len(data) != item["bytes"] or digest != item["sha256"]:
        raise SystemExit(f"BLOCKING: integridad del medio no coincide: {item['source']}")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"BLOCKING: formato PNG incorrecto: {item['source']}")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (item["width"], item["height"]):
        raise SystemExit(f"BLOCKING: dimensiones inesperadas para {item['source']}: {(width, height)}")
    return data

def build_figure(item: dict) -> str:
    return (
        '       <figure class="m3-tester-photo">\n'
        f'        <img src="../assets/images/{item["target"]}" alt="{item["alt"]}" loading="lazy" decoding="async"/>\n'
        f'        <figcaption>{item["caption"]}</figcaption>\n'
        '       </figure>'
    )

def update_docs(note: str) -> None:
    entries = {
        "documentos/gestion/checkpoint.md": note,
        "documentos/gestion/Auditoria_MAN-M3-VIS-010.md": note,
        "documentos/gestion/Tareas_activas_3.md": note,
        "documentos/gestion/CHANGESLOGS.md": note,
    }
    for relative, text in entries.items():
        path = ROOT / relative
        current = path.read_text(encoding="utf-8")
        if "MAN-M3-ORIGINAL-TESTER-001" not in current:
            path.write_text(current.rstrip() + "\n\n" + text.strip() + "\n", encoding="utf-8")

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if args.dry_run == args.apply:
        raise SystemExit("Use exactly one of --dry-run or --apply")

    payloads = {item["target"]: verify_source(item) for item in FILES}
    html = HTML.read_text(encoding="utf-8")
    css = CSS.read_text(encoding="utf-8")
    marker = '<div class="m3-tester-photo-pair"'
    start = html.find(marker)
    if start < 0:
        raise SystemExit("BLOCKING: no se encontró la pareja de fotos del probador en M3")
    close = html.find("</div>", start)
    if close < 0:
        raise SystemExit("BLOCKING: contenedor del probador sin cierre")
    end = close + len("</div>")
    container = html[start:end]
    figures = list(re.finditer(r'<figure class="m3-tester-photo">[\s\S]*?</figure>', container))
    if len(figures) != 2:
        raise SystemExit(f"BLOCKING: se esperaban dos figuras de probador; encontradas {len(figures)}")

    targets = [item["target"] for item in FILES]
    present = [html.count(f'../assets/images/{target}') for target in targets]
    if present == [1, 1]:
        if not all("manual034.png" not in figure.group(0) for figure in figures):
            raise SystemExit("BLOCKING: mezcla de fotos originales y recortes PDF en la pareja")
        print("PASS: las dos fotos originales del probador ya están integradas")
        if args.dry_run:
            return
    else:
        if present != [0, 0]:
            raise SystemExit(f"BLOCKING: referencias originales parciales o duplicadas: {present}")
        if any("manual034.png" not in figure.group(0) for figure in figures):
            raise SystemExit("BLOCKING: las figuras actuales no son los dos recortes esperados de la página 34")
        replacements = [build_figure(item) for item in FILES]
        updated_container = container
        for match, replacement in reversed(list(zip(figures, replacements))):
            updated_container = updated_container[:match.start()] + replacement + updated_container[match.end():]
        html = html[:start] + updated_container + html[end:]

    css_rule = ".m3-tester-photo img{display:block;width:100%;height:auto;object-fit:contain}"
    if css_rule not in css:
        if ".m3-tester-photo svg{display:block;width:100%;height:auto}" not in css:
            raise SystemExit("BLOCKING: regla SVG del probador no encontrada para extender")
        css = css.replace(
            ".m3-tester-photo svg{display:block;width:100%;height:auto}",
            ".m3-tester-photo img,.m3-tester-photo svg{display:block;width:100%;height:auto;object-fit:contain}",
            1,
        )

    if args.dry_run:
        print("PASS: medios originales image19 (tenue) e image18 (intensa), SHA-256, tamaño, orden HTML y CSS verificados")
        return

    for target, data in payloads.items():
        (ROOT / "assets" / "images" / target).write_bytes(data)
    HTML.write_text(html, encoding="utf-8")
    CSS.write_text(css, encoding="utf-8")
    note = """## MAN-M3-ORIGINAL-TESTER-001 — fotos originales del probador de línea
- Sustituidos los dos recortes SVG de la página PDF 34 por los medios originales de Word Parte III: image19 (luz tenue) → image18 (luz intensa).
- Recursos preservados sin recomprimir: m3_probador_luz_tenue_fuente.png y m3_probador_luz_intensa_fuente.png; SHA-256 y dimensiones validados desde extraccion/seleccionada/parte-iii-media/.
- El orden, captions y alts identifican luz tenue/intensa; las dos imágenes conservan una fila horizontal en móvil/escritorio, sin scroll.
- QA Chromium posterior pendiente; M3 permanece abierto hasta PASS."""
    update_docs(note)
    print("PASS: dos fotos originales del probador integradas y registros actualizados")

if __name__ == "__main__":
    main()
