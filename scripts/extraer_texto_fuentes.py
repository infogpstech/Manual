#!/usr/bin/env python3
"""Extrae texto PDF/DOCX en orden; los medios DOCX se guardan por separado."""
# MAN-SRC-090: mantener trazabilidad de párrafos, tablas y medios para cotejar la cobertura fuente antes de cerrar la migración.
from __future__ import annotations
import csv,hashlib,io,json,os,re,shutil,zipfile,sys,tempfile
from pathlib import Path
import fitz,pytesseract
from PIL import Image
from docx import Document
from docx.oxml.ns import qn
from docx.oxml.text.paragraph import CT_P
from docx.oxml.table import CT_Tbl
from docx.text.paragraph import Paragraph
from docx.table import Table
zipfile.ZipExtFile._update_crc=lambda self,data:None
ROOT,OUT=Path("documentos/fuentes"),Path("extraccion")
def relative_key(path):
 try: rel=path.relative_to(ROOT)
 except ValueError: rel=Path(path.name)
 return rel.as_posix().replace("/", "__")
def text_path(path): return OUT/(relative_key(path)+".txt")
def media_path(path): return OUT/(relative_key(path)+"_media")
def clean(s):return " ".join((s or "").replace("\t"," ").replace("\r"," ").split())
def paragraph_images(p,doc):
 out=[]
 for node in p._p.iter():
  rid=node.get(qn("r:embed")) or node.get(qn("r:id"));rel=doc.part.rels.get(rid) if rid else None
  if rel and rel.reltype.endswith("/image"):
   target=rel.target_ref.replace("\\","/")
   if not target.startswith("word/"):target="word/"+target.lstrip("/")
   if target not in out:out.append(target)
 return out
def extract_docx(path):
 doc=Document(path);lines=[];pi=0;ti=0
 for block in doc.element.body.iterchildren():
  if isinstance(block,CT_P):
   pi+=1;p=Paragraph(block,doc);txt=clean(p.text);lines.append(f"[PARRAFO {pi}]"+(" "+txt if txt else ""))
   lines.extend(f"[IMAGEN EN PARRAFO {pi}: {x}]" for x in paragraph_images(p,doc))
  elif isinstance(block,CT_Tbl):
   ti+=1;table=Table(block,doc);lines.append(f"[TABLA {ti}]")
   for row in table.rows:
    cells=[]
    for cell in row.cells:
     vals=[]
     for p in cell.paragraphs:
      pi+=1;txt=clean(p.text)
      if txt:vals.append(txt)
      vals.extend(f"[IMAGEN: {x}]" for x in paragraph_images(p,doc))
     cells.append(" / ".join(vals))
    lines.append(" | ".join(cells))
 media=media_path(path);media.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(path) as z:
  for item in sorted(n for n in z.namelist() if n.startswith("word/media/") and not n.endswith("/")):
   (media/Path(item).name).write_bytes(z.read(item))
 text_path(path).write_text("\n".join(lines).strip()+"\n",encoding="utf-8")
def extract_pdf(path,report):
 doc=fitz.open(path);lines=[]
 for pn,page in enumerate(doc,1):
  txt=page.get_text("text").strip();method="TEXT_LAYER";conf=""
  if len(re.sub(r"[^A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ]","",txt))<60:
   pix=page.get_pixmap(matrix=fitz.Matrix(2,2),alpha=False);im=Image.open(io.BytesIO(pix.tobytes("png")))
   data=pytesseract.image_to_data(im,lang="spa+eng",output_type=pytesseract.Output.DICT);scores=[]
   for raw in data.get("conf",[]):
    try:
     val=float(raw)
     if val>=0:scores.append(val)
    except (TypeError,ValueError):pass
   conf=round(sum(scores)/len(scores),2) if scores else ""
   ocr=pytesseract.image_to_string(im,lang="spa+eng").strip()
   if ocr:txt,method=ocr,"OCR"
   else:method="OCR_NO_TEXT"
  lines.append(f"===== PAGINA {pn} | {method} =====")
  if txt:lines.append(txt)
  report.append({"documento":relative_key(path),"pagina":pn,"metodo":method,"caracteres":len(txt),"confianza_media":conf})
 text_path(path).write_text("\n\n".join(lines).strip()+"\n",encoding="utf-8")
def self_test():
 import extraer_medios_fuentes as extractor
 from tempfile import TemporaryDirectory
 with TemporaryDirectory() as tmp:
  root=Path(tmp);buf=io.BytesIO();Image.new("RGB",(600,800),"white").save(buf,format="PNG")
  src=root/"scan.pdf";pdf=fitz.open();page=pdf.new_page(width=600,height=800);page.insert_image(page.rect,stream=buf.getvalue());pdf.save(src);pdf.close()
  old=extractor.PDF_OUT;extractor.PDF_OUT=root/"out"
  try:rows=[];extractor.extract_pdf(src,rows,{})
  finally:extractor.PDF_OUT=old
  assert any(r["estado"]=="PAGINA_COMPLETA_NO_EXPORTADA" for r in rows)
  assert not any(p.is_file() and p.suffix.lower() in {".png",".jpg",".jpeg"} for p in (root/"out").rglob("*"))
  buf=io.BytesIO();Image.new("RGB",(100,100),"black").save(buf,format="PNG")
  src=root/"figure.pdf";pdf=fitz.open();page=pdf.new_page(width=600,height=800);page.insert_image(fitz.Rect(100,150,300,350),stream=buf.getvalue());pdf.save(src);pdf.close()
  extractor.PDF_OUT=root/"out"
  try:rows=[];extractor.extract_pdf(src,rows,{})
  finally:extractor.PDF_OUT=old
  assert any(r["tipo"]=="PDF_EMBEDDED" for r in rows)
  check=fitz.open();page=check.new_page(width=600,height=800)
  page.draw_line((20,20),(20,35),color=(0,0,1),width=1)
  page.draw_line((20,760),(20,775),color=(0,0,1),width=1)
  assert not extractor.has_meaningful_vector_drawings(page)
  page.draw_rect(fitz.Rect(100,100,250,200),color=(0,0,0))
  assert extractor.has_meaningful_vector_drawings(page)
  check.close()
 with TemporaryDirectory() as tmp:
  from docx import Document
  root=Path(tmp);src=root/"order.docx";d=Document();d.add_paragraph("PRIMERO");d.add_table(rows=1,cols=1).cell(0,0).text="SEGUNDO TABLA";d.add_paragraph("TERCERO");d.save(src)
  oldout=OUT
  try:
   globals()["OUT"]=root/"out";OUT.mkdir();extract_docx(src);out=(OUT/"order.docx.txt").read_text()
  finally:globals()["OUT"]=oldout
  assert out.index("PRIMERO")<out.index("TABLA 1")<out.index("SEGUNDO TABLA")<out.index("TERCERO")
 print("SELF-TEST PASS: páginas completas excluidas, figuras independientes y orden DOCX.")
def main():
 OUT.mkdir(parents=True,exist_ok=True);report=[]
 for p in sorted(ROOT.rglob("*")):
  if p.is_file() and p.suffix.lower()==".docx":extract_docx(p)
  elif p.is_file() and p.suffix.lower()==".pdf":extract_pdf(p,report)
 with (OUT/"pdf_ocr_report.tsv").open("w",encoding="utf-8",newline="") as h:
  w=csv.DictWriter(h,fieldnames=["documento","pagina","metodo","caracteres","confianza_media"],delimiter="\t",lineterminator="\n");w.writeheader();w.writerows(report)
 names=sorted(n for n in os.listdir("assets/images") if n.lower().endswith(".png") and os.path.isfile(os.path.join("assets/images",n)))
 dest=OUT/"web_assets";dest.mkdir(parents=True,exist_ok=True);rows=[]
 for n in names:
  src=Path("assets/images")/n
  try:shutil.copy2(src,dest/n);rows.append("\t".join((n,str(src.stat().st_size),hashlib.sha256(src.read_bytes()).hexdigest(),"COPIADA")))
  except Exception as e:rows.append("\t".join((n,"0","-","ERROR "+str(e))))
 (OUT/"web_assets_manifest.tsv").write_text("archivo\ttamano_bytes\tsha256\testado\n"+"\n".join(rows),encoding="utf-8")
 index=[]
 for p in sorted(ROOT.rglob("*")):
  if not p.is_file() or p.suffix.lower() not in {".pdf",".docx"}:continue
  key=relative_key(p);tp=text_path(p);raw=tp.read_text(encoding="utf-8") if tp.exists() else ""
  entry={"source_file":key,"type":p.suffix.lower().lstrip("."),"source_size_bytes":p.stat().st_size,"source_sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"text_file":tp.name if tp.exists() else None,"text_characters":len(raw),"text_sha256":hashlib.sha256(raw.encode("utf-8")).hexdigest()}
  if p.suffix.lower()==".pdf":
   pages=[r for r in report if r["documento"]==key]
   entry["page_count"]=len(pages)
   entry["pages_by_method"]={method:sum(1 for row in pages if row["metodo"]==method) for method in sorted({row["metodo"] for row in pages})}
   entry["ocr_pages"]=[row["pagina"] for row in pages if row["metodo"]=="OCR"]
  else:
   md=media_path(p);media_files=sorted(x.name for x in md.iterdir() if x.is_file()) if md.exists() else []
   entry["paragraph_count"]=len(re.findall(r"^\[PARRAFO \d+\]",raw,re.M))
   entry["table_count"]=len(re.findall(r"^\[TABLA \d+\]",raw,re.M))
   entry["media_count"]=len(media_files);entry["media_files"]=media_files
  index.append(entry)
 (OUT/"source_index.json").write_text(json.dumps(index,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 rows_md=["| Fuente | Tipo | Páginas PDF | Párrafos DOCX | Tablas | Medios | Texto extraído |","|---|---:|---:|---:|---:|---:|---:|"]
 for e in index:
  name=e["source_file"].replace("|","\\|")
  rows_md.append("| "+name+" | "+e["type"]+" | "+str(e.get("page_count","—"))+" | "+str(e.get("paragraph_count","—"))+" | "+str(e.get("table_count","—"))+" | "+str(e.get("media_count","—"))+" | "+str(e["text_characters"])+" |")
 (OUT/"source_index.md").write_text("# Índice de extracción de fuentes\n\n"+str(len(index))+" documentos indexados. El índice facilita localizar texto y medios por fuente; no sustituye el cotejo visual.\n\n"+"\n".join(rows_md)+"\n",encoding="utf-8")

if __name__=="__main__":
 if "--self-test" in sys.argv:self_test()
 else:main()
