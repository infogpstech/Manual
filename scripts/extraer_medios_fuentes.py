from pathlib import Path
import csv
import hashlib
import io
import re
import xml.etree.ElementTree as ET
import fitz
from PIL import Image

ROOT = Path("documentos/fuentes")
OUT = Path("extraccion")
PDF_OUT = OUT / "pdf_media"
DOCX_MEDIA = OUT
REPORT = OUT / "inventario_medios_fuentes.tsv"

def relative_key(path):
    try: return path.relative_to(ROOT).as_posix()
    except ValueError: return path.name
FIELDS = ["documento", "tipo", "pagina", "apartado_contexto", "medio", "formato",
          "bytes", "sha256", "estado", "alternativa_manual"]


def clean(value):
    return " ".join((value or "").replace("\t", " ").replace("\r", " ").replace("\n", " ").split())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def visual_digest(data):
    """Hash normalizado de píxeles para detectar la misma imagen entre PDF y DOCX."""
    try:
        with Image.open(io.BytesIO(data)) as im:
            rgba = im.convert("RGBA")
            return hashlib.sha256(
                f"{rgba.width}x{rgba.height}:".encode() + rgba.tobytes()
            ).hexdigest()
    except Exception:
        return "raw:" + digest(data)


def safe_name(value):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._") or "medio"


def heading_context(text):
    lines = [clean(line) for line in (text or "").splitlines() if clean(line)]
    headings = []
    for line in lines:
        if len(line) <= 110 and (re.match(r"^(?:\d+(?:\.\d+)*[.)]?\s+|[A-ZÁÉÍÓÚÑ][A-ZÁÉÍÓÚÑ0-9 /-]{5,}$)", line)):
            headings.append(line)
    return " > ".join(headings[-3:]) if headings else (lines[0][:110] if lines else "Sin texto reconocible; revisar página renderizada")


def add(rows, doc, kind, page, context, name, ext, data, status, manual=""):
    rows.append({
        "documento": doc, "tipo": kind, "pagina": page, "apartado_contexto": context,
        "medio": name, "formato": ext.upper(), "bytes": len(data) if data else "",
        "sha256": digest(data) if data else "", "estado": status,
        "alternativa_manual": manual,
    })


def save_pdf_image(rows, pdf_name, page_no, index, xref, data, ext, context, seen):
    folder = PDF_OUT / safe_name(pdf_name)
    folder.mkdir(parents=True, exist_ok=True)
    key = visual_digest(data)
    if key in seen:
        target = Path(seen[key])
        state = "DUPLICADO_REUTILIZADO"
    else:
        filename = f"p{page_no:03d}_img{index:03d}_xref{xref}.{ext.lower()}"
        target = folder / filename
        target.write_bytes(data)
        seen[key] = str(target)
        try:
            with Image.open(io.BytesIO(data)) as im:
                im.verify()
            state = "EXTRAIDA_UNICA_VERIFICADA"
        except Exception:
            if ext.lower() == "svg":
                try:
                    ET.fromstring(data)
                    state = "EXTRAIDA_UNICA_SVG_XML_VALIDO"
                except Exception:
                    state = "EXTRAIDA_FORMATO_PENDIENTE_CONVERSION"
            else:
                state = "EXTRAIDA_FORMATO_PENDIENTE_CONVERSION"
    # El inventario describe el archivo canónico enlazado, no los bytes de la
    # copia PDF descartada cuando se reutiliza un medio DOCX.
    stored_data = target.read_bytes()
    stored_ext = target.suffix.lstrip(".") or ext
    add(rows, pdf_name, "PDF_EMBEDDED", page_no, context, str(target), stored_ext, stored_data, state)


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


def extract_pdf(path, rows, seen):
    doc_label = relative_key(path)
    doc = fitz.open(path)
    folder = PDF_OUT / safe_name(path.name)
    folder.mkdir(parents=True, exist_ok=True)
    for page_index, page in enumerate(doc):
        page_no = page_index + 1
        page_text = page.get_text("text")
        context = heading_context(page_text)
        extracted = {}
        skipped_fullpage = []
        skipped_xrefs = set()
        page_area = max(page.rect.get_area(), 1)
        # Images referenced by page resources, including soft masks.
        for item in page.get_images(full=True):
            xref = item[0]
            smask = item[1] if len(item) > 1 else 0
            if not xref or xref in extracted:
                continue
            try:
                rects = page.get_image_rects(xref)
                coverage = max((rect.get_area() / page_area for rect in rects), default=0)
                if coverage >= 0.82:
                    skipped_fullpage.append((xref, coverage))
                    skipped_xrefs.add(xref)
                    continue
                info = doc.extract_image(xref)
                data, ext = info["image"], info.get("ext", "bin")
                if smask:
                    try:
                        base = fitz.Pixmap(doc, xref)
                        mask = fitz.Pixmap(doc, smask)
                        merged = fitz.Pixmap(base, mask)
                        data, ext = merged.tobytes("png"), "png"
                    except Exception:
                        pass
                extracted[xref] = (data, ext)
            except Exception as exc:
                add(rows, doc_label, "PDF_EMBEDDED", page_no, context,
                    f"xref:{xref}", "UNKNOWN", b"", "ERROR_EXTRACCION",
                    f"Revisar página {page_no}, apartado «{context}»; subir como {safe_name(path.stem)}_p{page_no:03d}_img{xref:03d}.png")
                print(f"WARN PDF {path.name} p.{page_no} xref {xref}: {exc}")
        # Also discover inline images with xrefs not listed in get_images.
        try:
            for info in page.get_image_info(xrefs=True):
                xref = info.get("xref", 0)
                if xref and xref not in extracted and xref not in skipped_xrefs:
                    try:
                        image = doc.extract_image(xref)
                        extracted[xref] = (image["image"], image.get("ext", "bin"))
                    except Exception:
                        pass
        except Exception:
            pass
        for index, (xref, (data, ext)) in enumerate(sorted(extracted.items()), 1):
            save_pdf_image(rows, doc_label, page_no, index, xref, data, ext, context, seen)
        if skipped_fullpage:
            for xref, coverage in skipped_fullpage:
                add(rows, doc_label, "PDF_PAGE_SCAN", page_no, context, f"xref:{xref}",
                    "SCAN", b"", "PAGINA_COMPLETA_NO_EXPORTADA",
                    f"Escaneo ({coverage:.1%}); texto por OCR y figuras pendientes de recorte independiente.")
        if not extracted:
            drawings = has_meaningful_vector_drawings(page)
            state = "REVISION_VECTORIAL" if drawings else "SIN_FIGURAS_INDEPENDIENTES"
            add(rows, doc_label, "PDF_PAGE_REVIEW", page_no, context, "", "", b"", state,
                f"{len(drawings)} objetos vectoriales no decorativos; revisar regiones." if drawings else "Solo marcas finas de encabezado/pie o ningún dibujo; no hay figura independiente.")
    print(f"PDF {path.name}: {len(doc)} páginas procesadas")


def audit_docx(rows, path, docx_seen):
    media_dir = DOCX_MEDIA / (relative_key(path).replace("/", "__") + "_media")
    if not media_dir.is_dir():
        add(rows, relative_key(path), "DOCX_MEDIA", "", "Documento Word", "", "", b"",
            "CARPETA_MEDIA_AUSENTE", "Revisar documento completo y subir cada imagen como " + safe_name(path.stem) + "_imgNN.ext")
        return
    for file in sorted(p for p in media_dir.rglob("*") if p.is_file()):
        data = file.read_bytes()
        ext = file.suffix.lower().lstrip(".") or "bin"
        state = "EXTRAIDA"
        try:
            if ext in ("png", "jpg", "jpeg", "gif", "bmp", "tif", "tiff", "webp"):
                with Image.open(io.BytesIO(data)) as im:
                    im.verify()
                state = "EXTRAIDA_VERIFICADA"
            elif ext == "svg":
                ET.fromstring(data)
                state = "EXTRAIDA_SVG_XML_VALIDO"
            elif ext in ("wmf", "emf"):
                state = "EXTRAIDA_VECTORIAL_REQUIERE_CONVERSION"
            else:
                state = "EXTRAIDA_FORMATO_NO_VALIDADO"
        except Exception as exc:
            state = "ERROR_VALIDACION"
            print(f"WARN DOCX {path.name} {file.name}: {exc}")
        key = visual_digest(data)
        if key in docx_seen:
            canonical = Path(docx_seen[key])
            report_data = canonical.read_bytes()
            report_ext = canonical.suffix.lower().lstrip(".") or ext
            report_path = str(canonical)
            state = "DUPLICADO_REUTILIZADO"
        else:
            docx_seen[key] = str(file)
            report_data = data
            report_ext = ext
            report_path = str(file)
        add(rows, relative_key(path), "DOCX_MEDIA", "", "Ver docx_image_context.tsv para párrafo/tabla",
            report_path, report_ext, report_data, state)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    PDF_OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    # Indexar primero los medios Word: el PDF es la compilación del mismo manual.
    # Las imágenes PDF visualmente idénticas reutilizan la copia DOCX ya extraída.
    seen = {}
    docx_seen = {}
    for docx_path in sorted(ROOT.rglob("*.docx")):
        media_dir = DOCX_MEDIA / (docx_path.name + "_media")
        if media_dir.is_dir():
            for media_file in sorted(p for p in media_dir.rglob("*") if p.is_file()):
                try:
                    data = media_file.read_bytes()
                    seen.setdefault(visual_digest(data), str(media_file))
                except Exception as exc:
                    print(f"WARN index DOCX {docx_path.name}/{media_file.name}: {exc}")
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() == ".pdf":
            try:
                extract_pdf(path, rows, seen)
            except Exception as exc:
                add(rows, relative_key(path), "PDF", "", "Documento PDF", "", "", b"",
                    "ERROR_DOCUMENTO", f"Revisar PDF completo; si no puede recuperarse, subir imagen como {safe_name(path.stem)}_pNNN_imgNN.png")
                print(f"WARN PDF {path.name}: {type(exc).__name__}: {exc}")
        elif path.suffix.lower() == ".docx":
            audit_docx(rows, path, docx_seen)
    with REPORT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    pdf_count = sum(1 for row in rows if row["tipo"] == "PDF_EMBEDDED" and row["estado"] != "DUPLICADO_REUTILIZADO")
    duplicate_count = sum(1 for row in rows if row["estado"] == "DUPLICADO_REUTILIZADO")
    fallback_count = sum(1 for row in rows if row["tipo"] == "PDF_PAGE_REVIEW")
    docx_count = sum(1 for row in rows if row["tipo"] == "DOCX_MEDIA")
    errors = sum(1 for row in rows if row["estado"].startswith("ERROR") or row["estado"].endswith("AUSENTE"))
    print(f"Inventario medios: {len(rows)} filas; PDF archivos únicos nuevos={pdf_count}; páginas fallback={fallback_count}; DOCX medios auditados={docx_count}; duplicados reutilizados={duplicate_count}; errores={errors}")
    print(f"Informe: {REPORT}")
    if errors:
        raise SystemExit("BLOCKING: hay medios fuente no recuperados; revisar inventario y notificar página/apartado/nombre de archivo requerido")


if __name__ == "__main__":
    main()
