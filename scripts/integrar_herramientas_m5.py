from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
ROOT=Path(".")
M1,M3,M5,CSS=ROOT/"modulos/modulo1.html",ROOT/"modulos/modulo3.html",ROOT/"modulos/modulo5.html",ROOT/"assets/css/style.css"
EXPECTED_TOOLS=["m5_multimetro_digital.svg","m1_herramientas_necesarias_1.png","m1_herramientas_necesarias_2.png","m1_herramientas_necesarias_4.png","m1_herramientas_necesarias_5.png","m1_herramientas_necesarias_6.png","m1_herramientas_necesarias_3.png"]
EXPECTED_SAFETY=["5.1. Medidas de Seguridad Personal y Vehicular","5.2. Prevención de Accidentes","5.3. Prevención de Cortocircuito y Manejo de Herramientas"]
class Audit(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.images=[];self.stack=[]
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs)
  if attrs.get("id"):self.ids.append(attrs["id"])
  if tag=="div":self.stack.append({"id":attrs.get("id",""),"layout":attrs.get("data-image-layout","")})
  if tag=="img" and attrs.get("src"):self.images.append({"name":Path(attrs["src"]).name,"alt":attrs.get("alt","").strip(),"static":any(x["layout"]=="static" for x in self.stack),"inside":any(x["id"]=="m1-herramientas-equipamiento" for x in self.stack)})
 def handle_endtag(self,tag):
  if tag=="div" and self.stack:self.stack.pop()
for p in (M1,M3,M5,CSS):
 if not p.is_file():raise SystemExit("BLOCKING: falta archivo "+str(p))
h1,h3,h5,css=M1.read_text(encoding="utf-8"),M3.read_text(encoding="utf-8"),M5.read_text(encoding="utf-8"),CSS.read_text(encoding="utf-8")
a1,a3,a5=Audit(),Audit(),Audit();a1.feed(h1);a3.feed(h3);a5.feed(h5)
for name,a in (("M1",a1),("M3",a3),("M5",a5)):
 if len(a.ids)!=len(set(a.ids)):raise SystemExit("BLOCKING: IDs duplicados en "+name)
if css.count("{")!=css.count("}"):raise SystemExit("BLOCKING: llaves CSS desbalanceadas")
if h1.count('id="m1-herramientas-equipamiento"')!=1 or 'aria-controls="m1-herramientas-equipamiento"' not in h1:raise SystemExit("BLOCKING: acordeón/panel M1 ausente")
if 'id="m1-herramientas-equipamiento"' in h3 or "m3-tools-module" in h3:raise SystemExit("BLOCKING: panel/clase del catálogo aún en M3")
if "<h1>3. Recepción y preparación para la instalación</h1>" not in h3:raise SystemExit("BLOCKING: encabezado M3 no corresponde a recepción y preparación")
refs=[x for x in a1.images if x["name"] in EXPECTED_TOOLS]
if [x["name"] for x in refs]!=EXPECTED_TOOLS:raise SystemExit("BLOCKING: orden de herramientas M1 incorrecto")
for x in refs:
 if not x["inside"] or not x["alt"] or not x["static"]:raise SystemExit("BLOCKING: figura fuera del panel/sin alt/no static: "+x["name"])
 p=ROOT/"assets/images"/x["name"]
 if not p.is_file():raise SystemExit("BLOCKING: falta asset "+x["name"])
 if p.suffix.lower()==".svg":
  if "<svg" not in p.read_text(encoding="utf-8",errors="ignore").lower():raise SystemExit("BLOCKING: SVG ilegible "+x["name"])
 else:
  try:
   with Image.open(p) as im:im.verify()
  except Exception as exc:raise SystemExit("BLOCKING: imagen ilegible "+x["name"]+": "+str(exc))
 print("PASS M1",x["name"])
if len(refs)!=len(EXPECTED_TOOLS):raise SystemExit("BLOCKING: imágenes duplicadas")
for a in (a3,a5):
 if any(x["name"] in EXPECTED_TOOLS or x["name"]=="m5_pelacables.webp" for x in a.images):raise SystemExit("BLOCKING: catálogo en M3/M5")
for title in EXPECTED_SAFETY:
 if title not in h5:raise SystemExit("BLOCKING: sección de seguridad ausente: "+title)
if "<h1>5. Seguridad y prevención de riesgos</h1>" not in h5 or "Manual Técnico GPS - Seguridad y prevención de riesgos" not in h5:raise SystemExit("BLOCKING: título/encabezado M5 desactualizado")
if h5.count('class="accordion"')!=3 or h5.count('class="panel"')!=3:raise SystemExit("BLOCKING: M5 debe conservar tres acordeones y tres paneles")
if h5.count('class="warning-box"')!=3 or "RIESGOS DE DESCONEXIÓN DE BATERÍA" in h5:raise SystemExit("BLOCKING: advertencias M5 no consolidadas")
for term in ("criterios para suspender la intervención","documentación suficiente","can/lin","alta tensión","personal autorizado"):
 if term not in h5.lower():raise SystemExit("BLOCKING: criterio de suspensión M5 ausente: "+term)
if "cortar accidentalmente un cable que no teníamos la intención de cortar durante el remachado o el corte." not in h5:raise SystemExit("BLOCKING: frase de prevención de cortes incompleta")
if "intención cortar al realizar un remache o un corte." in h5:raise SystemExit("BLOCKING: fragmento residual duplicado en M5")
if "m5-cable-image-pair" not in h5 or h5.index("m2_prevencion_de_corto_circuito_9.png")>h5.index("m2_prevencion_de_corto_circuito_10.png"):raise SystemExit("BLOCKING: galería M5 p.36 ausente o fuera de orden")
for cls in ("m5-safety-figures","m5-short-circuit-figures","m5-tool-technique-pair"):
 if cls not in h5:raise SystemExit("BLOCKING: grupo de imágenes M5 sin cuadrícula: "+cls)
m7=(ROOT/"modulos/modulo7.html").read_text(encoding="utf-8")
if "Selección del relé según el voltaje" not in m7 or "12 V" not in m7 or "24 V" not in m7:raise SystemExit("BLOCKING: selección de relé por voltaje no cubierta en M7")
if ".m1-tools-module .m1-tool-figure" not in css:raise SystemExit("BLOCKING: CSS responsive M1 ausente")
print("MAN-M1-TOOLS-RELOCATION-002: M1 herramientas; M3 recepción/preinstalación; M5 seguridad.")
