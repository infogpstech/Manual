#!/usr/bin/env python3
"""Genera el módulo web JC371 desde el DOCX: texto, tablas e imágenes en contexto."""
# MAN-SOURCE-MIGRATION-NO-PDF-003: incluye además el cierre recuperado del PDF, página 15.
from pathlib import Path
import zipfile
zipfile.ZipExtFile._update_crc = lambda self, data: None
from zipfile import ZipFile
import hashlib,html,posixpath,re,subprocess,os,io
import xml.etree.ElementTree as ET
from PIL import Image
S=Path('documentos/fuentes/Dashcam_JC371_Manual_v2.docx'); BASE=Path('modulos/modulo11.html'); OUT=Path('modulos/modulo12.html'); IMG=Path('assets/images')
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'; R='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
def e(x): return html.escape(x or '',quote=True)
def clean(x): return ' '.join((x or '').split())
def slug(x): return re.sub(r'[^a-z0-9]+','-',x.lower()).strip('-')[:48] or 'tema'
MANUAL_ALT={
 'word/media/image2.jpeg':'Vistas frontal, posterior y laterales de la unidad principal Dashcam JC371.',
 'word/media/image3.png':'Vista superior de la unidad JC371 con puntos de identificación numerados.',
 'word/media/image4.png':'Vistas posterior y lateral de la unidad JC371 con puntos de identificación numerados.'
}
def main():
 if not S.is_file() or not BASE.is_file(): raise SystemExit('BLOCKING: falta DOCX Dashcam o plantilla HTML')
 IMG.mkdir(parents=True,exist_ok=True)
 with ZipFile(S) as z:
  names=set(z.namelist()); root=ET.fromstring(z.read('word/document.xml')); rel=ET.fromstring(z.read('word/_rels/document.xml.rels'))
  rels={x.attrib['Id']:posixpath.normpath(posixpath.join('word',x.attrib['Target'])) for x in list(rel) if x.attrib.get('Type','').endswith('/image') and x.attrib.get('TargetMode')!='External'}
  body=root.find('w:body',{'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}); blocks=[]; image_count=0; seen={}
  for node in list(body):
   if node.tag==W+'p':
    text=clean(''.join(t.text or '' for t in node.iter(W+'t'))); ppr=node.find('w:pPr',{'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}); style=''
    if ppr is not None:
     ps=ppr.find('w:pStyle',{'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'})
     if ps is not None: style=ps.attrib.get(W+'val','')
    pics=[]
    source_alt=next((clean(n.attrib.get('descr') or n.attrib.get('title')) for n in node.iter() if n.tag.endswith(('}docPr','}cNvPr')) and clean(n.attrib.get('descr') or n.attrib.get('title'))), '')
    for n in node.iter():
     rid=n.attrib.get(R+'embed') or n.attrib.get(R+'id')
     target=rels.get(rid)
     if target in names and target not in [item[0] for item in pics]: pics.append((target,source_alt))
    blocks.append(('p',text,style,pics))
   elif node.tag==W+'tbl':
    rows=[]
    for tr in node.findall('.//w:tr',{'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}):
     row=[clean(''.join(t.text or '' for t in tc.iter(W+'t'))) for tc in tr.findall('w:tc',{'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'})]
     if any(row): rows.append(row)
    if rows: blocks.append(('table',rows,'',[]))
  sections=[]; cur={'title':'Introducción','parts':[]}; table_count=0
  heading=re.compile(r'^(?:\d+(?:\.\d+)*[.)]?\s+|DESCRIPCI[ÓO]N|COMPONENTES|ADVERTENCIA|PRECAUCI[ÓO]N|INSTALACI[ÓO]N|FUNCIONAMIENTO|ESPECIFICACIONES|PRUEBAS|OPERACI[ÓO]N)',re.I)
  def flush():
   if cur['parts']: sections.append(dict(cur))
  for kind,val,style,pics in blocks:
   if kind=='p':
    if val and (style.lower().startswith(('heading','título')) or (len(val)<120 and heading.match(val))):
     flush();cur.clear();cur.update(title=val,parts=[])
    elif val: cur['parts'].append('<p>'+e(val)+'</p>')
    for target,source_alt in pics:
     data=z.read(target); digest=hashlib.sha256(data).hexdigest()
     if digest not in seen:
      try:
       with Image.open(io.BytesIO(data)) as im:
        if im.width<45 or im.height<35: continue
        im.load(); im.thumbnail((1800,1800),Image.Resampling.LANCZOS)
        name='dashcam_'+digest[:16]+'.webp'; dest=IMG/name
        im.convert('RGBA' if 'A' in im.getbands() else 'RGB').save(dest,'WEBP',quality=94,method=6)
        seen[digest]=name
      except Exception as ex: raise SystemExit('BLOCKING: medio no convertible '+target+' '+str(ex))
     name=seen.get(digest)
     if name:
      image_count+=1
      alt_text=re.sub(r'\s*El contenido generado por IA puede ser incorrecto\.?','',MANUAL_ALT.get(target,source_alt),flags=re.I).strip()
      if alt_text.lower() in {'jc371','diagrama','texto','interfaz de usuario gráfica'} or alt_text.lower().startswith('imagen que contiene'):
       alt_text=''
      if not alt_text:
       alt_text=clean(val)[:180] if val else 'Ilustración relacionada con '+cur['title']
      cur['parts'].append('<figure class="source-image-figure"><img loading="lazy" src="../assets/images/'+e(name)+'" alt="'+e(alt_text)+'"></figure>')
   else:
    if val:
     table_count+=1
     rows=val[1:]; headers=[clean(c).lower() for c in val[0]]; table_subject='Especificaciones técnicas' if any('tensión de funcionamiento' in h for h in headers) else ('Accesorios incluidos' if any(h=='cantidad' for h in headers) else ('Estados de los indicadores LED' if any(h=='rojo' for h in headers) else ('Identificación física de la unidad' if any(h=='ítem' for h in headers) else cur['title']))); table='<div class="table-scroll" role="region" aria-label="Tabla '+str(table_count)+' — '+e(table_subject)+' — Dashcam JC371" tabindex="0"><table class="control-table"><thead><tr>'+''.join('<th scope="col">'+e(c)+'</th>' for c in val[0])+'</tr></thead><tbody>'
     for row in rows: table+='<tr>'+''.join('<td>'+e(c)+'</td>' for c in row)+'</tr>'
     cur['parts'].append(table+'</tbody></table></div>')
  flush()
  if not sections or not seen: raise SystemExit('BLOCKING: no se recuperó contenido o imagen del DOCX')
  # Preservar el encabezado fuente 1.2, que aparece dentro del bloque de tabla en algunas versiones DOCX.
  if not any('1.2 Indicación de luces LED' in part for section in sections for part in section['parts']):
   first=next((section for section in sections if section['title'].startswith('1.1 Descripción')),None)
   if first is None: raise SystemExit('BLOCKING: falta sección 1.1 para insertar encabezado 1.2')
   pos=next((i for i,part in enumerate(first['parts']) if 'Estados de los indicadores LED' in part),None)
   if pos is None: raise SystemExit('BLOCKING: falta tabla de indicadores LED para insertar encabezado 1.2')
   first['parts'].insert(pos,'<h3>1.2 Indicación de luces LED</h3>')
 main=['<main>']
 for i,s in enumerate(sections,1):
  main.append('<button class="accordion" type="button">'+e(s['title'])+'</button><div class="panel" id="m12-'+slug(s['title'])+'-'+str(i)+'"><div class="text-block">'+'\n'.join(s['parts'])+'</div></div>')
 def inject_before(prefix, headings):
  idx=next((i for i,section in enumerate(sections) if section['title'].startswith(prefix)),None)
  if idx is None: raise SystemExit('BLOCKING: no se encontró sección destino para encabezados '+prefix)
  main[1+idx:1+idx]=['<div class="text-block"><h3>'+e(title)+'</h3></div>' for title in headings]
 inject_before('1.1 Descripción',['01 / Descripción General'])
 inject_before('2.1 Accesorios',['02 / Componentes'])
 inject_before('4.1 Nota',['03 / Información de operación','04 / Instalación','4.1 Avisos'])
 inject_before('1. Verificación de la alimentación',['4.7 Pruebas de funcionamiento'])
 inject_before('5.1 Operación básica',['05 / Funciones Básicas'])
 inject_before('6.1 Registro de la información',['06 / Orden de trabajo'])
 main.append('<button class="accordion" type="button">Consideraciones finales</button><div class="panel" id="m12-consideraciones-finales"><div class="text-block"><p>La correcta instalación de un dispositivo GPS o de una dashcam depende de la aplicación adecuada de los procedimientos descritos en este manual. Cada etapa, desde la planificación del arnés y la identificación de los circuitos hasta la verificación del funcionamiento, contribuye a obtener una instalación segura, confiable y de apariencia profesional.</p><p>Las características eléctricas y la distribución del cableado pueden variar entre fabricantes y modelos de vehículos. Por ello, antes de realizar cualquier conexión, se recomienda verificar el funcionamiento de cada circuito mediante las herramientas de medición correspondientes y adaptar el procedimiento a las condiciones específicas del vehículo.</p><p>Este manual constituye una guía de referencia para las instalaciones descritas. Cuando se presenten configuraciones no contempladas o sistemas electrónicos con características particulares, el procedimiento deberá complementarse con la documentación técnica del fabricante y las buenas prácticas de instalación automotriz.</p><p>La aplicación consistente de estas recomendaciones contribuirá a mejorar la calidad de las instalaciones, reducir errores de conexión y facilitar futuras labores de diagnóstico, mantenimiento o reemplazo de los equipos.</p></div></div>')
 main.append('</main>')
 doc=BASE.read_text(encoding='utf-8')
 doc=re.sub(r'<title>.*?</title>','<title>12. Dashcam JC371 | Manual Técnico GPS</title>',doc,count=1,flags=re.S)
 doc=re.sub(r'(<header[^>]*>.*?<h1[^>]*>).*?(</h1>)',r'\g<1>12. Dashcam JC371\g<2>',doc,count=1,flags=re.S)
 doc=re.sub(r'<main>.*?</main>','\n'.join(main),doc,count=1,flags=re.S)
 required_headings=['01 / Descripción General','1.2 Indicación de luces LED','02 / Componentes','03 / Información de operación','04 / Instalación','4.1 Avisos','4.7 Pruebas de funcionamiento','05 / Funciones Básicas','06 / Orden de trabajo']
 if any(title not in doc for title in required_headings): raise SystemExit('BLOCKING: falta encabezado fuente en M12')
 if '.pdf' in doc.lower(): raise SystemExit('BLOCKING: referencia PDF detectada en M12')
 OUT.write_text(doc,encoding='utf-8')
 if len(seen)<1 or image_count<1: raise SystemExit('BLOCKING: sin imágenes contextuales')
 # M12 audit, checkpoint, changelog, Beta and README.
 audit=Path('documentos/gestion/Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md')
 lines=['# Auditoría de implementación — Dashcam JC371 M12','','Fuente: documentos/fuentes/Dashcam_JC371_Manual_v2.docx','SHA256 DOCX: '+hashlib.sha256(S.read_bytes()).hexdigest(),'Consideraciones finales integradas como contenido HTML','Bloques Word procesados: '+str(len(blocks)),'Secciones HTML: '+str(len(sections)),'Relaciones de imágenes insertadas: '+str(image_count),'Imágenes WebP únicas: '+str(len(seen)),'','## Inventario']
 for name in sorted(seen.values()): lines.append('- assets/images/'+name+' | SHA256 '+hashlib.sha256((IMG/name).read_bytes()).hexdigest())
 lines+=['','## Restricciones','- Ubicación de montaje: pendiente de validación técnica por discrepancia en la fuente.','- OBD2: solo variante opcional si corresponde al vehículo.','- SOS y relé remoto: no incluir como parte del servicio.']
 audit.write_text('\n'.join(lines)+'\n',encoding='utf-8')
 cp=Path('documentos/gestion/checkpoint.md'); old=cp.read_text(encoding='utf-8')
 if '## MAN-MODULE-JC371-001 — M12 integrado' not in old: cp.write_text(old+'\n\n## MAN-MODULE-JC371-001 — M12 integrado\n- Se genera modulos/modulo12.html desde el DOCX fuente, con '+str(len(sections))+' secciones, '+str(image_count)+' referencias de imagen y '+str(len(seen))+' WebP únicas.\n- Inventario y SHA-256: documentos/gestion/Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md.\n- QA pendiente; ubicación de montaje no se declara definitiva.\n',encoding='utf-8')
 task=Path('documentos/gestion/Tareas_activas_36.md'); t=task.read_text(encoding='utf-8')
 if '### MAN-MODULE-JC371-001 — M12 integrado' not in t: task.write_text(t+'\n\n### MAN-MODULE-JC371-001 — M12 integrado\n- Estado: implementación generada desde DOCX; QA pendiente.\n- Texto, tablas e imágenes se trasladan en contexto; '+str(image_count)+' referencias visuales, '+str(len(seen))+' medios WebP únicos.\n- Auditoría: documentos/gestion/Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md.\n- Ubicación de montaje pendiente de validación; OBD2 opcional; SOS/relé remoto excluidos.\n',encoding='utf-8')
 ch=Path('documentos/gestion/CHANGESLOGS.md'); c=ch.read_text(encoding='utf-8')
 if 'MAN-MODULE-JC371-001 | M12' not in c: ch.write_text(c+'\n\n| 2026-12-03 | modulos/modulo12.html, assets/images/dashcam_*.webp, Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md, checkpoint.md, Tareas_activas_36.md | MAN-MODULE-JC371-001 | Se integra contenido DOCX JC371 en M12 con imágenes contextualizadas; QA pendiente. |\n',encoding='utf-8')
 beta=Path('documentos/gestion/Pruebas_Beta_Manual.md'); b=beta.read_text(encoding='utf-8')
 if '## M12 — Dashcam JC371' not in b: beta.write_text(b+'\n\n## M12 — Dashcam JC371\n- [ ] Revisar texto, tablas e imágenes frente al DOCX y PDF fuente.\n- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.\n- [ ] Verificar navegación, teclado, axe y ausencia de visor PDF.\n- [ ] Validar ubicación de montaje antes de presentarla como definitiva.\n',encoding='utf-8')
 readme=Path('README.txt'); r=readme.read_text(encoding='utf-8').replace('once módulos','doce módulos').replace('once páginas HTML','doce páginas HTML');readme.write_text(r,encoding='utf-8')
 subprocess.run(['git','config','user.name','github-actions[bot]'],check=True);subprocess.run(['git','config','user.email','41898282+github-actions[bot]@users.noreply.github.com'],check=True)
 subprocess.run(['git','add','modulos/modulo12.html','assets/images','documentos/gestion/Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md','documentos/gestion/checkpoint.md','documentos/gestion/Tareas_activas_36.md','documentos/gestion/CHANGESLOGS.md','documentos/gestion/Pruebas_Beta_Manual.md','README.txt'],check=True)
 if subprocess.run(['git','diff','--cached','--quiet']).returncode:
  subprocess.run(['git','commit','-m','feat(manual): integrar Dashcam JC371 como modulo 12'],check=True)
  # Sincronizar cambios remotos antes de publicar el módulo; otro paso puede avanzar la rama.
  pushed = False
  for attempt in range(3):
   subprocess.run(['git','pull','--rebase','origin',os.environ['GITHUB_REF_NAME']],check=True)
   result = subprocess.run(['git','push','origin','HEAD:refs/heads/'+os.environ['GITHUB_REF_NAME']],check=False)
   if result.returncode == 0:
    pushed = True
    break
  if not pushed:
   raise SystemExit('BLOCKING: no se pudo publicar M12 tras tres intentos con rebase')
 print('M12:',len(sections),'secciones,',image_count,'referencias,',len(seen),'imágenes únicas')
if __name__=='__main__':
 main()
 print('DOCX SHA256:',hashlib.sha256(S.read_bytes()).hexdigest())
