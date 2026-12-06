from pathlib import Path
import zipfile
from zipfile import ZipFile

# Mantener el mismo tratamiento CRC que usa el extractor DOCX existente.
zipfile.ZipExtFile._update_crc = lambda self, data: None
import csv
import hashlib
import posixpath
import xml.etree.ElementTree as ET

ROOT = Path("documentos/fuentes")
OUTPUT = Path("extraccion/docx_image_context.tsv")
NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "v": "urn:schemas-microsoft-com:vml",
}
W_P = f"{{{NS['w']}}}p"
W_TBL = f"{{{NS['w']}}}tbl"
W_TEXT = f"{{{NS['w']}}}t"
IMAGE_ATTRS = (f"{{{NS['r']}}}embed", f"{{{NS['r']}}}id")
FIELDS = [
    "documento", "indice_parrafo", "indice_tabla", "medio", "alt", "texto_anterior",
    "texto_parrafo", "texto_siguiente", "bytes", "sha256", "estado",
]


def clean(value):
    return " ".join((value or "").replace("\t", " ").replace("\r", " ").replace("\n", " ").split())


def relationship_target(target):
    target = target.replace("\\", "/")
    if target.startswith("/"):
        return posixpath.normpath(target.lstrip("/"))
    return posixpath.normpath(posixpath.join("word", target))


def walk_paragraphs(element, table_state=None, current_table=None):
    if table_state is None:
        table_state = {"count": 0}
    if element.tag == W_TBL:
        table_state["count"] += 1
        current_table = table_state["count"]
    if element.tag == W_P:
        yield element, current_table
    for child in list(element):
        yield from walk_paragraphs(child, table_state, current_table)


def paragraph_text(paragraph):
    return "".join(node.text or "" for node in paragraph.iter(W_TEXT))


def paragraph_images(paragraph, relationships):
    found = []
    for node in paragraph.iter():
        for attr in IMAGE_ATTRS:
            rid = node.attrib.get(attr)
            target = relationships.get(rid) if rid else None
            if target and target not in found:
                found.append(target)
    return found


def paragraph_alt(paragraph):
    values = []
    for node in paragraph.iter():
        if node.tag.endswith("}docPr") or node.tag.endswith("}cNvPr"):
            value = clean(node.attrib.get("descr") or node.attrib.get("title"))
            if value and value not in values:
                values.append(value)
    return " | ".join(values)


def map_document(path):
    rows = []
    doc_label = path.relative_to(ROOT).as_posix()
    with ZipFile(path) as archive:
        names = set(archive.namelist())
        document = ET.fromstring(archive.read("word/document.xml"))
        rel_root = ET.fromstring(archive.read("word/_rels/document.xml.rels"))
        relationships = {}
        for rel in list(rel_root):
            if rel.attrib.get("TargetMode") == "External":
                continue
            if rel.attrib.get("Type", "").endswith("/image"):
                relationships[rel.attrib["Id"]] = relationship_target(rel.attrib["Target"])

        paragraphs = []
        for index, (paragraph, table_index) in enumerate(walk_paragraphs(document), start=1):
            paragraphs.append({
                "index": index, "table": table_index or "", "text": clean(paragraph_text(paragraph)),
                "images": paragraph_images(paragraph, relationships), "alt": paragraph_alt(paragraph),
            })

        previous, following = {}, {}
        last = ""
        for i, item in enumerate(paragraphs):
            previous[i] = last
            if item["text"]:
                last = item["text"]
        last = ""
        for i in range(len(paragraphs) - 1, -1, -1):
            following[i] = last
            if paragraphs[i]["text"]:
                last = paragraphs[i]["text"]

        for i, item in enumerate(paragraphs):
            for media in item["images"]:
                if media not in names:
                    rows.append({
                        "documento": doc_label, "indice_parrafo": item["index"], "indice_tabla": item["table"],
                        "medio": media, "alt": item["alt"], "texto_anterior": previous[i],
                        "texto_parrafo": item["text"], "texto_siguiente": following[i],
                        "bytes": "", "sha256": "", "estado": "RELACION_NO_RESUELTA",
                    })
                    continue
                data = archive.read(media)
                rows.append({
                    "documento": doc_label, "indice_parrafo": item["index"], "indice_tabla": item["table"],
                    "medio": media, "alt": item["alt"], "texto_anterior": previous[i],
                    "texto_parrafo": item["text"], "texto_siguiente": following[i],
                    "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "estado": "OK",
                })
    return rows


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for path in sorted(ROOT.rglob("*.docx")):
        try:
            rows.extend(map_document(path))
        except Exception as exc:
            print(f"WARN: {path.name}: {type(exc).__name__}: {exc}")
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Mapa DOCX: {len(rows)} referencias de imagen en {OUTPUT}")
    if not rows:
        print("WARN: no se encontraron referencias de imagen DOCX")


if __name__ == "__main__":
    main()
