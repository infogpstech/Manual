#!/usr/bin/env python3
"""Migra la configuración de relay para motocicletas y sus figuras desde parte IV."""
from pathlib import Path
from zipfile import ZipFile
from PIL import Image
import hashlib,io,re,subprocess,os

ROOT=Path('.'); DOC=ROOT/'documentos/fuentes/Manual Borrador_parte IV.docx'
M4=ROOT/'modulos/modulo4.html'; AS=ROOT/'assets/images'
OUTS={'image1.jpeg':'moto_kill_switch_referencia.webp','image2.jpeg':'moto_rele_pulso_negativo.webp'}
def sha(b): return hashlib.sha256(b).hexdigest()
def main():
 if not DOC.is_file() or not M4.is_file(): raise SystemExit('BLOCKING: falta DOCX parte IV o M4')
 original=M4.read_text(encoding='utf-8')
 backup=ROOT/'documentos/gestion/Respaldos/modulo4_pre_moto_20261203.html'
 backup.parent.mkdir(parents=True,exist_ok=True)
 if not backup.exists(): backup.write_text(original,encoding='utf-8')
 AS.mkdir(parents=True,exist_ok=True); hashes={}
 with ZipFile(DOC) as z:
  for src,dst in OUTS.items():
   data=z.read('word/media/'+src)
   with Image.open(io.BytesIO(data)) as im:
    if im.width<300 or im.height<180: raise SystemExit('BLOCKING: imagen fuente inesperadamente pequeña '+src)
    im.thumbnail((1600,1200),Image.Resampling.LANCZOS)
    out=AS/dst; im.convert('RGB').save(out,'WEBP',quality=94,method=6)
   hashes[dst]=sha(out.read_bytes())
 anchor='      <h2>\n       Unidades GV300\n      </h2>'
 if anchor not in original: raise SystemExit('BLOCKING: ancla Unidades GV300 no encontrada')
 if 'Configuración de relé para motocicletas' not in original:
  block='''      <h2 id="m4-relay-motocicletas">Configuración de relé para motocicletas con apagado por pulso negativo</h2>
      <p>En determinados modelos de motocicleta, el apagado del motor puede activarse mediante un pulso negativo aplicado al circuito del interruptor de apagado (kill switch) del mando derecho o a una entrada de control indicada por el fabricante. Esta configuración no es universal: confirme el tipo de señal y el diagrama eléctrico específico antes de intervenir.</p>
      <figure class="source-image-figure"><img loading="lazy" src="../assets/images/moto_kill_switch_referencia.webp" alt="Mando derecho de motocicleta con interruptor rojo de apagado del motor o kill switch."/><figcaption>Referencia del interruptor de apagado en el mando derecho</figcaption></figure>
      <p>La salida del GPS debe aislarse del circuito original mediante un relé adecuado. No conecte directamente ambas señales: el aislamiento evita retornos de corriente que pueden provocar apagados intempestivos o fallas en el sistema eléctrico.</p>
      <figure class="source-image-figure"><img loading="lazy" src="../assets/images/moto_rele_pulso_negativo.webp" alt="Diagrama de referencia del relé para activar el apagado de motocicleta mediante pulso negativo."/><figcaption>Diagrama de referencia del relé para pulso negativo</figcaption></figure>
      <ul>
       <li>En la configuración ilustrada para este tipo de circuito, el pin 87a no se utiliza; la conmutación entrega el pulso negativo al sistema de apagado.</li>
       <li>La señal negativa debe tomarse de un punto de masa confiable, siguiendo el esquema del fabricante y verificando continuidad y polaridad.</li>
       <li>Esta variante no requiere cortar el conductor original del interruptor cuando el circuito admite la activación por pulso negativo; no aplique esta condición a otros modelos sin validación.</li>
      </ul>
      <div class="warning-box"><div><strong>Advertencia técnica</strong><p>La configuración depende del modelo y del sistema de encendido. No intervenga CDI, ECU, bobina ni circuitos de seguridad sin el diagrama específico y autorización técnica. Si no puede confirmar la señal de apagado y la compatibilidad del relé, detenga el procedimiento.</p></div></div>
'''
  original=original.replace(anchor,block+anchor,1)
 M4.write_text(original,encoding='utf-8')
 print('M4 SHA after edit:',sha(M4.read_bytes()))
 audit=ROOT/'documentos/gestion/Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md'
 audit.write_text('# Auditoría de migración — parte IV, relé para motocicletas\n\nFuente: Manual Borrador_parte IV.docx\nSHA256 DOCX: '+sha(DOC.read_bytes())+'\n\nSe incorporó el apartado de activación por pulso negativo en motocicletas, con dos figuras originales extraídas del Word y convertidas a WebP. La redacción limita la configuración a modelos compatibles y exige diagrama y validación técnica; no universaliza el uso del kill switch.\n\n## Medios\n'+''.join('- assets/images/'+k+' | SHA256 '+v+'\n' for k,v in hashes.items())+'\n## Respaldo\n- documentos/gestion/Respaldos/modulo4_pre_moto_20261203.html\n',encoding='utf-8')
 cp=ROOT/'documentos/gestion/checkpoint.md'; s=cp.read_text(encoding='utf-8')
 if 'MAN-WORD-MIGRATION-002-PARTE-IV-MOTO' not in s: cp.write_text(s+'\n\n## MAN-WORD-MIGRATION-002-PARTE-IV-MOTO\n- M4 incorpora configuración de relé para motocicletas con pulso negativo, dos imágenes originales del DOCX y advertencias de aplicación por modelo.\n- Auditoría: documentos/gestion/Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md. Respaldo previo: documentos/gestion/Respaldos/modulo4_pre_moto_20261203.html.\n- QA responsive, navegación y axe pendientes.\n',encoding='utf-8')
 task=ROOT/'documentos/gestion/Tareas_activas_28.md'; s=task.read_text(encoding='utf-8')
 if 'MAN-WORD-MIGRATION-002-PARTE-IV-MOTO' not in s: task.write_text(s+'\n\n### MAN-WORD-MIGRATION-002 — parte IV, relé de motocicletas\n- Estado: integración aplicada por workflow; QA pendiente.\n- M4 incorpora el pulso negativo del kill switch, aislamiento mediante relé y dos figuras extraídas del DOCX.\n- Auditoría y respaldo: Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md y Respaldos/modulo4_pre_moto_20261203.html.\n',encoding='utf-8')
 ch=ROOT/'documentos/gestion/CHANGESLOGS.md'; s=ch.read_text(encoding='utf-8')
 if 'MAN-WORD-MIGRATION-002-PARTE-IV-MOTO' not in s: ch.write_text(s+'\n\n| 2026-12-03 | modulos/modulo4.html, assets/images/moto_*.webp, Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md, Respaldos/modulo4_pre_moto_20261203.html | MAN-WORD-MIGRATION-002-PARTE-IV-MOTO | Se incorpora la configuración de relé para motocicletas con pulso negativo y dos figuras originales; aplicación condicionada al modelo. QA pendiente. |\n',encoding='utf-8')
 subprocess.run(['git','config','user.name','github-actions[bot]'],check=True);subprocess.run(['git','config','user.email','41898282+github-actions[bot]@users.noreply.github.com'],check=True)
 subprocess.run(['git','update-index','--no-assume-unchanged','--no-skip-worktree','modulos/modulo4.html'],check=False)
 subprocess.run(['git','add','-f','modulos/modulo4.html','assets/images/moto_kill_switch_referencia.webp','assets/images/moto_rele_pulso_negativo.webp','documentos/gestion/Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md','documentos/gestion/Respaldos/modulo4_pre_moto_20261203.html','documentos/gestion/checkpoint.md','documentos/gestion/Tareas_activas_28.md','documentos/gestion/CHANGESLOGS.md'],check=True)
 subprocess.run(['git','status','--short'],check=True)
 if not subprocess.run(['git','diff','--cached','--quiet']).returncode:
  print('M4 motocicletas ya integrado.')
 else:
  subprocess.run(['git','commit','-m','docs(manual): integrar relay de motocicletas en M4'],check=True)
  subprocess.run(['git','push','origin','HEAD:refs/heads/'+os.environ['GITHUB_REF_NAME']],check=True)
 print('M4 content contains motorcycle section:', 'm4-relay-motocicletas' in M4.read_text(encoding='utf-8'))
 print('Parte IV motocicletas integrada; medios:',len(hashes))
if __name__=='__main__': main()
