#!/usr/bin/env python3
"""Extract and integrity-check only the unique original media referenced by Parte VI."""
from __future__ import annotations
import csv
import hashlib
import posixpath
import subprocess
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DOCX = ROOT / "documentos/fuentes/Manual Borrador_parte VI.docx"
EXPECTED_BLOB = "804fab4a4f43d580b198a750d0370ade2522cfed"
CONTEXT = ROOT / "extraccion/docx_image_context.tsv"
OUT = ROOT / "extraccion/seleccionada/parte-vi-media"
SOURCE_NAME = "Manual Borrador_parte VI.docx"
EXPECTED_UNIQUE = 25
EXPECTED_REFERENCES = 30
EMU_PER_INCH = 914400
NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
}


# Match the repository's existing workaround for malformed source ZIP CRC metadata.
# SHA-256 and byte-length checks below remain the integrity gate for every extracted member.
zipfile.ZipExtFile._update_crc = lambda self, data: None

def fail(message: str) -> None:
    raise SystemExit(f"BLOCKING: {message}")


def relation_path(target: str) -> str:
    target = target.replace("\\", "/")
    if target.startswith("/"):
        return posixpath.normpath(target.lstrip("/"))
    return posixpath.normpath(posixpath.join("word", target))


def extract_layout(archive: ZipFile) -> list[dict[str, str]]:
    """Capture original Word drawing size and placement for every Parte VI image reference."""
    rel_root = ET.fromstring(archive.read("word/_rels/document.xml.rels"))
    relationships = {}
    for rel in list(rel_root):
        if rel.attrib.get("TargetMode") == "External":
            continue
        if rel.attrib.get("Type", "").endswith("/image"):
            relationships[rel.attrib["Id"]] = relation_path(rel.attrib["Target"])

    document = ET.fromstring(archive.read("word/document.xml"))
    rows: list[dict[str, str]] = []
    paragraph_index = 0
    for paragraph in document.iter(f"{{{NS['w']}}}p"):
        paragraph_index += 1
        image_order = 0
        for drawing in paragraph.iter():
            if drawing.tag not in (f"{{{NS['wp']}}}inline", f"{{{NS['wp']}}}anchor"):
                continue
            extent = drawing.find(f"{{{NS['wp']}}}extent")
            cx = extent.attrib.get("cx", "") if extent is not None else ""
            cy = extent.attrib.get("cy", "") if extent is not None else ""
            pos_h = drawing.find(f"{{{NS['wp']}}}positionH")
            pos_v = drawing.find(f"{{{NS['wp']}}}positionV")

            def position(node):
                if node is None:
                    return "", "", ""
                align = node.find(f"{{{NS['wp']}}}align")
                offset = node.find(f"{{{NS['wp']}}}posOffset")
                return (
                    node.attrib.get("relativeFrom", ""),
                    (align.text or "").strip() if align is not None else "",
                    (offset.text or "").strip() if offset is not None else "",
                )

            h_rel, h_align, h_offset = position(pos_h)
            v_rel, v_align, v_offset = position(pos_v)
            wrap = ""
            for child in list(drawing):
                if child.tag.startswith(f"{{{NS['wp']}}}") and child.tag.rsplit("}", 1)[-1].startswith("wrap"):
                    wrap = child.tag.rsplit("}", 1)[-1]
                    break
            src_rect = drawing.find(f".//{{{NS['a']}}}srcRect")
            crop = {}
            for key in ("l", "t", "r", "b"):
                value = src_rect.attrib.get(key, "0") if src_rect is not None else "0"
                crop[key] = f"{int(value) / 1000:.3f}" if value.lstrip("-").isdigit() else ""
            if drawing.find(f".//{{{NS['a']}}}stretch") is not None:
                fill_mode = "stretch"
            elif drawing.find(f".//{{{NS['a']}}}tile") is not None:
                fill_mode = "tile"
            else:
                fill_mode = ""
            for blip in drawing.iter(f"{{{NS['a']}}}blip"):
                rid = blip.attrib.get(f"{{{NS['r']}}}embed", "")
                media = relationships.get(rid, "")
                if not media:
                    continue
                image_order += 1
                doc_pr = drawing.find(f"{{{NS['wp']}}}docPr")
                descr = doc_pr.attrib.get("descr", "") if doc_pr is not None else ""
                title = doc_pr.attrib.get("title", "") if doc_pr is not None else ""
                rows.append({
                    "indice_parrafo": str(paragraph_index),
                    "orden_en_parrafo": str(image_order),
                    "medio": media,
                    "disposicion": "inline" if drawing.tag.endswith("}inline") else "anchor",
                    "ancho_emu": cx,
                    "alto_emu": cy,
                    "ancho_pulgadas": f"{int(cx) / EMU_PER_INCH:.4f}" if cx.isdigit() else "",
                    "alto_pulgadas": f"{int(cy) / EMU_PER_INCH:.4f}" if cy.isdigit() else "",
                    "horizontal_relativo_a": h_rel,
                    "horizontal_alineacion": h_align,
                    "horizontal_offset_emu": h_offset,
                    "vertical_relativo_a": v_rel,
                    "vertical_alineacion": v_align,
                    "vertical_offset_emu": v_offset,
                    "ajuste_texto": wrap,
                    "relleno_imagen": fill_mode,
                    "recorte_izquierda_pct": crop["l"],
                    "recorte_superior_pct": crop["t"],
                    "recorte_derecha_pct": crop["r"],
                    "recorte_inferior_pct": crop["b"],
                    "distancia_superior_emu": drawing.attrib.get("distT", ""),
                    "distancia_inferior_emu": drawing.attrib.get("distB", ""),
                    "distancia_izquierda_emu": drawing.attrib.get("distL", ""),
                    "distancia_derecha_emu": drawing.attrib.get("distR", ""),
                    "alt": descr,
                    "titulo": title,
                })
    if len(rows) != EXPECTED_REFERENCES:
        fail(f"expected {EXPECTED_REFERENCES} layout references, found {len(rows)}")
    if len({row["medio"] for row in rows}) != EXPECTED_UNIQUE:
        fail("layout map does not contain the expected 25 unique media members")
    return rows


def main() -> None:
    if not DOCX.is_file() or not CONTEXT.is_file():
        fail("Parte VI DOCX or generated context TSV is missing")
    actual_blob = subprocess.check_output(
        ["git", "hash-object", str(DOCX)], cwd=ROOT, text=True
    ).strip()
    if actual_blob != EXPECTED_BLOB:
        fail(f"Parte VI DOCX blob mismatch: {actual_blob}")

    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    with CONTEXT.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            if row.get("documento") == SOURCE_NAME:
                grouped[row["medio"]].append(row)
    if len(grouped) != EXPECTED_UNIQUE:
        fail(f"expected {EXPECTED_UNIQUE} unique media members, found {len(grouped)}")

    # Avoid overwriting distinct OOXML members that share the same basename.
    basenames = [Path(member).name for member in grouped]
    if len(basenames) != len(set(basenames)):
        fail("distinct media members collide on output basename; preserve unique names")

    OUT.mkdir(parents=True, exist_ok=True)
    manifest = []
    with ZipFile(DOCX) as archive:
        layout_rows = extract_layout(archive)
        members = set(archive.namelist())
        for member in sorted(grouped):
            if member not in members:
                fail(f"missing DOCX member: {member}")
            rows = grouped[member]
            sizes = {int(row["bytes"]) for row in rows}
            hashes = {row["sha256"] for row in rows}
            if len(sizes) != 1 or len(hashes) != 1:
                fail(f"inconsistent repeated context metadata: {member}")
            data = archive.read(member)
            digest = hashlib.sha256(data).hexdigest()
            expected_size = next(iter(sizes))
            expected_sha = next(iter(hashes))
            if len(data) != expected_size or digest != expected_sha:
                fail(f"integrity mismatch for {member}: {len(data)} {digest}")
            target = OUT / Path(member).name
            target.write_bytes(data)
            manifest.append({
                "medio": member,
                "bytes": str(len(data)),
                "sha256": digest,
                "referencias": str(len(rows)),
                "parrafos": ",".join(sorted({r.get("indice_parrafo", "") for r in rows if r.get("indice_parrafo")})),
                "tablas": ",".join(sorted({r.get("indice_tabla", "") for r in rows if r.get("indice_tabla")})),
            })

    with (OUT / "manifest.tsv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(manifest[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(manifest)
    with (OUT / "contexto.tsv").open("w", encoding="utf-8", newline="") as stream:
        fields = ["documento", "indice_parrafo", "indice_tabla", "medio", "alt",
                  "texto_anterior", "texto_parrafo", "texto_siguiente", "bytes", "sha256", "estado"]
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for rows in grouped.values():
            for row in rows:
                writer.writerow({field: row.get(field, "") for field in fields})
    with (OUT / "layout.tsv").open("w", encoding="utf-8", newline="") as stream:
        fields = list(layout_rows[0])
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(layout_rows)
    print(f"PASS: {len(layout_rows)} Word layout references; {len(manifest)} unique Parte VI media files; {sum(int(x['bytes']) for x in manifest)} bytes; hashes and {sum(int(x['referencias']) for x in manifest)} contexts verified")

if __name__ == "__main__":
    main()
