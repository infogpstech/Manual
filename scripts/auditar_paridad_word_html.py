#!/usr/bin/env python3
"""Candidatos de cobertura Word→HTML; requiere cotejo humano. Ejecución parity-only."""
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
import csv, re, unicodedata

SRC = Path("extraccion")
OUT = SRC / "word_html_parity.tsv"
MD = SRC / "word_html_parity.md"
MODULES = [Path(f"modulos/modulo{i}.html") for i in range(1, 13)]
TAGS = {"h1", "h2", "h3", "h4", "p", "li", "td", "th", "figcaption", "summary"}
STOP = {"para","como","este","esta","desde","donde","cuando","debe","deben","puede","pueden","vehiculo","vehículo","sistema","instalacion","instalación","gps","que","con","por","del","las","los","una","uno","sus","sobre","entre","tambien","también","ser","sin","mas","más","se","al","el","la","y","o","en","a","un","es","no"}

def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return " ".join(re.sub("[^a-z0-9]+", " ", s).split())

class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.blocks, self.tag, self.parts = [], None, []
    def handle_starttag(self, tag, attrs):
        if tag in TAGS and self.tag is None:
            self.tag, self.parts = tag, []
    def handle_data(self, data):
        if self.tag is not None:
            self.parts.append(data)
    def handle_endtag(self, tag):
        if tag == self.tag:
            value = " ".join(" ".join(self.parts).split())
            if value:
                self.blocks.append((tag, value))
            self.tag, self.parts = None, []

def words(s):
    return {w for w in norm(s).split() if len(w) > 2 and w not in STOP}

def similarity(source_words, target_words):
    if not source_words or not target_words:
        return 0.0
    return len(source_words & target_words) / len(source_words)

def source_blocks(raw):
    raw = raw.replace(chr(92) + "n", chr(10))
    blocks, current = [], []
    def flush():
        value = " ".join(" ".join(current).split())
        if len(norm(value)) >= 24:
            blocks.append(value)
        current.clear()
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            flush()
            continue
        if line.startswith("====="):
            flush()
            continue
        paragraph = re.match(r"^\[PARRAFO\s+\d+\]\s*(.*)$", line)
        if paragraph:
            flush()
            value = paragraph.group(1).strip()
            if len(norm(value)) >= 24:
                blocks.append(value)
            continue
        if re.match(r"^\[TABLA\s+\d+\]$", line) or line.startswith("[IMAGEN"):
            flush()
            continue
        if line.startswith("["):
            continue
        current.append(line)
    flush()
    return blocks

def main():
    source_files = sorted(p for p in SRC.iterdir() if p.is_file() and p.name.endswith((".docx.txt", ".pdf.txt")) )
    if not source_files:
        raise SystemExit("No se encontraron archivos TXT PDF/DOCX en extraccion/")
    modules = {}
    for path in MODULES:
        parser = Parser()
        parser.feed(path.read_text(encoding="utf-8"))
        blocks = [(tag, text, norm(text), words(text)) for tag, text in parser.blocks]
        modules[path.stem] = (norm(" ".join(t for _, t in parser.blocks)), blocks)

    fields = ["documento","indice_bloque","texto_fuente","estado","modulo_candidato","puntuacion","coincidencia_html"]
    rows, summary = [], defaultdict(Counter)
    for source_path in source_files:
        raw = source_path.read_text(encoding="utf-8", errors="replace")
        for index, source in enumerate(source_blocks(raw), 1):
            n = norm(source)
            if not source or len(n) < 24 or re.fullmatch("[0-9 .:/-]+", source):
                continue
            source_words = words(source)
            best_score, best_module, best_match = 0.0, "", ""
            exact = ""
            for module, (full_norm, blocks) in modules.items():
                if len(n) >= 40 and n in full_norm:
                    exact, best_score, best_module, best_match = module, 1.0, module, "Coincidencia literal en el módulo"
                    break
                for tag, target, target_norm, target_words in blocks:
                    candidate = similarity(source_words, target_words)
                    if candidate > best_score:
                        best_score, best_module, best_match = candidate, module, "<" + tag + "> " + target[:260]
            if exact:
                status = "EXACTO"
            elif best_score >= .62:
                status = "PROBABLEMENTE_PRESENTE"
            elif best_score >= .34:
                status = "REVISAR_PARAFRASIS"
            else:
                status = "POSIBLE_OMISION"
            rows.append({"documento":source_path.name,"indice_bloque":index,"texto_fuente":source,"estado":status,"modulo_candidato":best_module,"puntuacion":f"{best_score:.3f}","coincidencia_html":best_match})
            summary[source_path.name][status] += 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter=chr(9), lineterminator=chr(10))
        writer.writeheader()
        writer.writerows(rows)
    lines = ["# Auditoría candidata de paridad PDF/Word → HTML", "",
        "Incluye extractos PDF y DOCX. Los estados POSIBLE_OMISION y REVISAR_PARAFRASIS requieren cotejo humano; no autorizan copiar automáticamente contenido técnico, inseguro, obsoleto, específico de modelo o sin derechos.", "",
        "Bloques revisados: **" + str(len(rows)) + "**", "",
        "| Fuente | Exactos | Probables | Revisar paráfrasis | Posibles omisiones |",
        "|---|---:|---:|---:|---:|"]
    for doc, counts in sorted(summary.items()):
        lines.append("| " + doc + " | " + str(counts["EXACTO"]) + " | " + str(counts["PROBABLEMENTE_PRESENTE"]) + " | " + str(counts["REVISAR_PARAFRASIS"]) + " | " + str(counts["POSIBLE_OMISION"]) + " |")
    lines += ["", "## Candidatos para revisión manual", ""]
    for row in rows:
        if row["estado"] in {"POSIBLE_OMISION","REVISAR_PARAFRASIS"}:
            lines.append("- **" + row["documento"] + "** bloque " + str(row["indice_bloque"]) + " (" + row["estado"] + ", " + row["puntuacion"] + ", " + (row["modulo_candidato"] or "sin módulo") + "): " + row["texto_fuente"][:240])
    MD.write_text(chr(10).join(lines) + chr(10), encoding="utf-8")
    print("Paridad PDF/Word→HTML:", len(rows), "bloques de", len(source_files), "archivos fuente. Reporte:", OUT, "Resumen:", MD)
    for doc, counts in sorted(summary.items()):
        print(doc, dict(counts))

if __name__ == "__main__":
    main()
