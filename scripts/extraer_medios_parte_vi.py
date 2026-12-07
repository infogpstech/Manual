#!/usr/bin/env python3
"""Extract and integrity-check only the unique original media referenced by Parte VI."""
from __future__ import annotations
import csv
import hashlib
import subprocess
import zipfile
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

# Match the repository's existing workaround for malformed source ZIP CRC metadata.
# SHA-256 and byte-length checks below remain the integrity gate for every extracted member.
zipfile.ZipExtFile._update_crc = lambda self, data: None

def fail(message: str) -> None:
    raise SystemExit(f"BLOCKING: {message}")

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
    print(f"PASS: {len(manifest)} unique Parte VI media files; {sum(int(x['bytes']) for x in manifest)} bytes; hashes and {sum(int(x['referencias']) for x in manifest)} contexts verified")

if __name__ == "__main__":
    main()
