#!/usr/bin/env python3
"""Extrae imágenes de PDF y DOCX desde una carpeta local, sin modificar las fuentes.

Uso:
  python extraer_imagenes_fuentes_local.py
  python extraer_imagenes_fuentes_local.py --carpeta "/ruta/a/documentos"
  python extraer_imagenes_fuentes_local.py --carpeta . --salida ./imagenes_extraidas

Dependencia para PDF: pymupdf (pip install pymupdf).
DOCX se procesa con la biblioteca estándar de Python.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

# Las fuentes DOCX del proyecto presentan CRC históricos incorrectos en algunos medios.
# Se replica el mismo bypass del extractor/mapeador del repositorio para poder leerlos.
zipfile.ZipExtFile._update_crc = lambda self, data: None
from pathlib import Path
from PIL import Image

try:
    import pymupdf
except ImportError:
    pymupdf = None

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "v": "urn:schemas-microsoft-com:vml",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}
FIELDS = ["documento", "tipo", "pagina", "parrafo", "contexto", "archivo_salida",
          "formato", "bytes", "sha256", "estado"]


def slug(value: str) -> str:
    value = re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._")
    return value or "documento"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def visual_sha(data: bytes) -> str:
    """Hash visual normalizado: detecta la misma imagen aunque cambie PNG/JPEG."""
    try:
        with Image.open(io.BytesIO(data)) as im:
            rgba = im.convert("RGBA")
            return hashlib.sha256((str(rgba.width) + "x" + str(rgba.height) + ":").encode() + rgba.tobytes()).hexdigest()
    except Exception:
        return "raw:" + sha(data)


def clean(value: str) -> str:
    return " ".join((value or "").replace("\t", " ").replace("\n", " ").split())


def write_media(folder: Path, name: str, data: bytes) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / name
    if target.exists() and sha(target.read_bytes()) != sha(data):
        target = folder / f"{target.stem}_{sha(data)[:8]}{target.suffix}"
    target.write_bytes(data)
    return target


def add_row(rows, source, kind, page, paragraph, context, target, state):
    data = target.read_bytes() if target and target.exists() else b""
    rows.append({
        "documento": source, "tipo": kind, "pagina": page, "parrafo": paragraph,
        "contexto": context, "archivo_salida": str(target) if target else "",
        "formato": target.suffix.lower().lstrip(".") if target else "",
        "bytes": len(data) if data else "", "sha256": sha(data) if data else "",
        "estado": state,
    })


def has_meaningful_vector_drawings(page):
    meaningful = []
    for drawing in page.get_drawings():
        rect = drawing.get("rect")
        if rect is None or rect.width <= 2.5 or rect.height <= 2.5:
            continue
        if rect.width >= page.rect.width * 0.95 and rect.height <= 5:
            continue
        if rect.height >= page.rect.height * 0.95 and rect.width <= 5:
            continue
        if rect.get_area() < 25:
            continue
        meaningful.append(drawing)
    return meaningful


def extract_pdf(path: Path, out: Path, rows, seen):
    if pymupdf is None:
        raise RuntimeError("Para extraer PDF instala PyMuPDF: python -m pip install pymupdf")
    doc = pymupdf.open(path)
    folder = out / slug(path.stem)
    for pidx, page in enumerate(doc, 1):
        found = {}
        skipped_fullpage = []
        skipped_xrefs = set()
        page_area = max(page.rect.get_area(), 1)
        for info in page.get_images(full=True):
            xref = info[0]
            smask = info[1] if len(info) > 1 else 0
            if not xref or xref in found:
                continue
            try:
                rects=page.get_image_rects(xref)
                coverage=max((rect.get_area()/page_area for rect in rects),default=0)
                if coverage>=0.82:
                    skipped_fullpage.append((xref,coverage));skipped_xrefs.add(xref);continue
                item = doc.extract_image(xref)
                data, ext = item["image"], item.get("ext", "bin")
                if smask:
                    try:
                        base = pymupdf.Pixmap(doc, xref)
                        mask = pymupdf.Pixmap(doc, smask)
                        data, ext = pymupdf.Pixmap(base, mask).tobytes("png"), "png"
                    except Exception:
                        pass
                found[xref] = (data, ext)
            except Exception as exc:
                print(f"AVISO: {path.name}, página {pidx}, xref {xref}: {exc}")
        try:
            for info in page.get_image_info(xrefs=True):
                xref = info.get("xref", 0)
                if xref and xref not in found and xref not in skipped_xrefs:
                    item = doc.extract_image(xref)
                    found[xref] = (item["image"], item.get("ext", "bin"))
        except Exception:
            pass

        context = clean(page.get_text("text"))[:220]
        for xref, coverage in skipped_fullpage:
            rows.append({"documento":path.name,"tipo":"PDF_PAGE_SCAN","pagina":pidx,"parrafo":"",
                         "contexto":context,"archivo_salida":"","formato":"SCAN","bytes":"","sha256":"",
                         "estado":f"PAGINA_COMPLETA_NO_EXPORTADA:{coverage:.3f}"})
        if not found:
            drawings=has_meaningful_vector_drawings(page)
            rows.append({"documento":path.name,"tipo":"PDF_PAGE_REVIEW","pagina":pidx,"parrafo":"",
                         "contexto":context,"archivo_salida":"","formato":"","bytes":"","sha256":"",
                         "estado":"REVISION_VECTORIAL" if drawings else "SIN_FIGURAS_INDEPENDIENTES"})
            continue

        for index, (xref, (data, ext)) in enumerate(sorted(found.items()), 1):
            key = visual_sha(data)
            if key in seen:
                target = seen[key]
                state = "DUPLICADO_REUTILIZADO"
            else:
                target = write_media(folder, f"p{pidx:03d}_img{index:02d}_xref{xref}.{ext}", data)
                seen[key] = target
                state = "EXTRAIDA_UNICA"
            add_row(rows, path.name, "PDF_IMAGEN", pidx, "", context, target, state)


def docx_contexts(archive: zipfile.ZipFile):
    """Relaciona cada rId de imagen con índice de párrafo y texto cercano."""
    try:
        rel_root = ET.fromstring(archive.read("word/_rels/document.xml.rels"))
        rels = {r.attrib["Id"]: r.attrib["Target"] for r in rel_root
                if r.attrib.get("Id") and r.attrib.get("Target")}
        root = ET.fromstring(archive.read("word/document.xml"))
    except Exception:
        return {}, {}
    rel_to_context = {}
    paragraphs = []
    body = root.find("w:body", NS)
    if body is None:
        return rels, rel_to_context
    pidx = 0
    for node in body.iter():
        if node.tag.endswith("}p"):
            pidx += 1
            text = clean("".join(t.text or "" for t in node.findall(".//w:t", NS)))
            paragraphs.append((pidx, text))
            ids = []
            for blip in node.findall(".//a:blip", NS):
                rid = blip.attrib.get(f"{{{NS['r']}}}embed")
                if rid: ids.append(rid)
            for data in node.findall(".//v:imagedata", NS):
                rid = data.attrib.get(f"{{{NS['r']}}}id")
                if rid: ids.append(rid)
            for rid in ids:
                rel_to_context[rid] = (pidx, text)
    return rels, rel_to_context


def extract_docx(path: Path, out: Path, rows, seen):
    folder = out / slug(path.stem)
    with zipfile.ZipFile(path) as archive:
        rels, contexts = docx_contexts(archive)
        media = sorted(n for n in archive.namelist()
                       if n.startswith("word/media/") and not n.endswith("/"))
        by_target = {v.replace("\\", "/"): k for k, v in rels.items()}
        for index, member in enumerate(media, 1):
            data = archive.read(member)
            basename = Path(member).name
            ext = Path(basename).suffix.lower() or ".bin"
            rid = by_target.get(member.replace("word/", "", 1))
            paragraph, context = contexts.get(rid, ("", "Contexto no resuelto; consultar documento fuente"))
            key = visual_sha(data)
            if key in seen:
                target = seen[key]
                state = "DUPLICADO_REUTILIZADO"
            else:
                target = write_media(folder, f"img{index:03d}_{basename}", data)
                seen[key] = target
                state = "EXTRAIDA_UNICA"
            if ext in (".wmf", ".emf", ".wdp") and state != "DUPLICADO_REUTILIZADO":
                state = "EXTRAIDA_FORMATO_ESPECIAL_CONSERVADO"
            add_row(rows, path.name, "DOCX_IMAGEN", "", paragraph, context,
                    target, state)


def main():
    parser = argparse.ArgumentParser(description="Extrae imágenes PDF/DOCX en una carpeta local.")
    parser.add_argument("--carpeta", type=Path, default=Path.cwd(),
                        help="Carpeta que contiene los documentos (por defecto: carpeta actual).")
    parser.add_argument("--salida", type=Path, default=None,
                        help="Carpeta de salida (por defecto: <carpeta>/imagenes_extraidas).")
    args = parser.parse_args()
    source = args.carpeta.expanduser().resolve()
    output = (args.salida.expanduser().resolve() if args.salida else source / "imagenes_extraidas")
    if not source.is_dir():
        parser.error(f"No existe la carpeta: {source}")
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    files = sorted(p for p in source.iterdir()
                   if p.is_file() and p.suffix.lower() in (".pdf", ".docx"))
    if not files:
        print(f"No se encontraron PDF ni DOCX en: {source}")
        return 0
    # Procesar primero DOCX para que el PDF compilado reutilice los medios Word
    # cuando sean visualmente idénticos. El índice también elimina repeticiones internas.
    seen = {}
    ordered = [p for p in files if p.suffix.lower() == ".docx"] + [p for p in files if p.suffix.lower() == ".pdf"]
    for path in ordered:
        try:
            if path.suffix.lower() == ".pdf":
                extract_pdf(path, output, rows, seen)
            else:
                extract_docx(path, output, rows, seen)
            print(f"OK: {path.name}")
        except Exception as exc:
            print(f"ERROR: {path.name}: {type(exc).__name__}: {exc}", file=sys.stderr)
            rows.append({"documento": path.name, "tipo": "ERROR", "pagina": "",
                         "parrafo": "", "contexto": str(exc), "archivo_salida": "",
                         "formato": "", "bytes": "", "sha256": "", "estado": "ERROR"})
    report = output / "inventario_imagenes.tsv"
    with report.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    unique_count = sum(1 for r in rows if r["estado"] in ("EXTRAIDA_UNICA", "EXTRAIDA_FORMATO_ESPECIAL_CONSERVADO"))
    duplicate_count = sum(1 for r in rows if r["estado"] == "DUPLICADO_REUTILIZADO")
    print(f"\nFinalizado: {len(rows)} referencias; {unique_count} archivos únicos; {duplicate_count} referencias duplicadas reutilizadas.")
    print(f"Carpeta de imágenes: {output}")
    print(f"Inventario: {report}")
    return 1 if any(r["estado"] == "ERROR" for r in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())
