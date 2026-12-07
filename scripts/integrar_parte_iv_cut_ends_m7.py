#!/usr/bin/env python3
"""Integra image35 original en M7 como referencia visual contextual."""
# MAN-PARTE-IV-CUT-ENDS-001: ejecución selectiva verificada tras completar extracción base.
from pathlib import Path
from zipfile import ZipFile
import hashlib, subprocess, os

SOURCE=Path("documentos/fuentes/Manual Borrador_parte IV.docx")
MODULE=Path("modulos/modulo7.html")
IMAGES=Path("assets/images")
EXPECTED_SOURCE="8cd3a2a4a845585b8d93b209df58bc72fbb9642e"
EXPECTED_MODULE="da8dc21d7e45ad5a91cf29ed6835beff04c04bb2"
EXPECTED_SIZE=1026898
EXPECTED_SHA="ebf07867cc7bbbdf62e6c3401a43676f944209d3c565cd81ed63413d65edd72f"
MEMBER="word/media/image35.png"
NAME="m7_identificacion_extremos_probador_linea_parte_iv.png"
ANCHOR='       <p><strong>Precaución:</strong> Cuando el procedimiento autorizado requiera interrumpir un conductor, mantenga separados y aislados ambos extremos para evitar el contacto con el chasis u otros circuitos. Si se confirma que el conductor no corresponde a la función buscada, suspenda la intervención y restablezca la continuidad mediante un conector o terminal aprobado, siguiendo el procedimiento de servicio del vehículo.</p>'

def append_once(path, marker, content):
    old=path.read_text(encoding="utf-8")
    if marker not in old:
        path.write_text(old.rstrip()+"\n\n"+content.strip()+"\n",encoding="utf-8")

def main():
    if not SOURCE.is_file() or not MODULE.is_file(): raise SystemExit("BLOCKING: falta DOCX Parte IV o M7")
    source_blob=subprocess.check_output(["git","hash-object",str(SOURCE)],text=True).strip()
    if source_blob!=EXPECTED_SOURCE: raise SystemExit(f"BLOCKING: DOCX cambió: {source_blob}")
    module_blob=subprocess.check_output(["git","hash-object",str(MODULE)],text=True).strip()
    if module_blob!=EXPECTED_MODULE: raise SystemExit(f"BLOCKING: M7 cambió desde backup: {module_blob}")
    with ZipFile(SOURCE) as z: data=z.read(MEMBER)
    digest=hashlib.sha256(data).hexdigest()
    if len(data)!=EXPECTED_SIZE or digest!=EXPECTED_SHA: raise SystemExit(f"BLOCKING: image35 no coincide: {len(data)} bytes {digest}")
    target=IMAGES/NAME; IMAGES.mkdir(parents=True,exist_ok=True)
    if target.exists() and target.read_bytes()!=data: raise SystemExit("BLOCKING: asset existente difiere del original")
    if not target.exists(): target.write_bytes(data)
    html=MODULE.read_text(encoding="utf-8")
    if NAME not in html:
        if html.count(ANCHOR)!=1: raise SystemExit("BLOCKING: ancla de precaución M7 no es única")
        figure='''\n       <figure class="img-container m7-source-figure">
        <img src="../assets/images/m7_identificacion_extremos_probador_linea_parte_iv.png" alt="Ejemplo visual de un probador de línea aplicado a un conductor del arnés para realizar una comprobación." loading="lazy" decoding="async">
        <figcaption>Referencia visual de comprobación con probador de línea. La imagen no identifica por sí sola la función ni el extremo del conductor; utilice el diagrama OEM y un instrumento compatible con el circuito y el procedimiento autorizado.</figcaption>
       </figure>'''
        MODULE.write_text(html.replace(ANCHOR,ANCHOR+figure,1),encoding="utf-8")
    html=MODULE.read_text(encoding="utf-8")
    if html.count(NAME)!=1 or not target.is_file(): raise SystemExit("BLOCKING: figura image35 no quedó referenciada una sola vez")
    append_once(Path("documentos/gestion/Auditoria_MAN-PARTE-IV-CUT-ENDS-001.md"),"## Inspección visual de image35","""## Inspección visual de image35 — 2026-12-07
- La imagen original es una fotografía horizontal (1280 × 572 px) de un probador de línea aplicado a un conductor dentro del arnés, con la punta iluminada.
- El contexto OOXML confirma su asociación con el paso posterior a separar y aislar los extremos (párrafo 263).
- Tamaño (1,026,898 bytes) y SHA-256 coinciden con el DOCX; se conserva el PNG original, sin recorte, conversión ni recomposición.
- No se considera que la fotografía determine por sí sola la función o el lado de cada extremo. Se excluye el mapeo genérico +12 V/terminales 30 y 87a del texto fuente; se mantiene la identificación condicionada al diagrama OEM y al instrumento/procedimiento autorizado.
- No se detecta una equivalencia visual directa en el bloque de corte de ignición M7.
- Backup exacto M7 antes de integrar: blob da8dc21d7e45ad5a91cf29ed6835beff04c04bb2.
""")
    append_once(Path("documentos/gestion/Plan_MAN-PARTE-IV-CUT-ENDS-001.md"),"## Resultado de implementación","""## Resultado de implementación — 2026-12-07
- Integrada la fotografía PNG original image35 en M7, inmediatamente después de la precaución de separación y aislamiento.
- Se conserva la composición completa de 1280 × 572 px y los bytes originales; SHA-256 verificado.
- El pie aclara que la imagen es ilustrativa y no determina por sí sola la función del conductor.
- No se migra el mapeo universal de +12 V/terminales 30/87a ni se incorporan pruebas con motor encendido.
- Revisión visual Beta en móvil/escritorio pendiente.
""")
    append_once(Path("documentos/gestion/Tareas_activas.md"),"### Cierre MAN-PARTE-IV-CUT-ENDS-001","""### Cierre MAN-PARTE-IV-CUT-ENDS-001 — figura e identificación contextual
- [x] Inspeccionar image35 y confirmar que muestra un probador de línea sobre un conductor del arnés.
- [x] Verificar tamaño y SHA-256 del PNG original contra el DOCX.
- [x] Integrar la figura completa en M7, después de la precaución de separación/aislamiento.
- [x] Añadir alt y pie que impiden interpretar la imagen como identificación universal del conductor.
- [x] Excluir la asignación genérica +12 V/30/87a y pruebas con motor encendido.
- [ ] Revisión visual Beta móvil/escritorio.
- Estado: figura original integrada; verificación de código pendiente y Beta visual pendiente.
""")
    append_once(Path("documentos/gestion/checkpoint.md"),"## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — implementación","""## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — implementación (2026-12-07)
- M7 backup exacto: blob da8dc21d7e45ad5a91cf29ed6835beff04c04bb2.
- image35 inspeccionada: fotografía de probador de línea sobre conductor de arnés, 1280 × 572 px.
- Tamaño 1,026,898 bytes y SHA-256 ebf07867cc7bbbdf62e6c3401a43676f944209d3c565cd81ed63413d65edd72f verificados contra DOCX.
- Figura original integrada en M7 después de la precaución de separación/aislamiento, con alt y pie contextualizados.
- No se migra asignación universal +12 V/30/87a ni prueba con motor encendido.
- Pendiente: Code Review/diff y Beta visual móvil/escritorio.
""")
    append_once(Path("documentos/gestion/CHANGESLOGS.md"),"MAN-PARTE-IV-CUT-ENDS-001 (integración)","""## 2026-12-07 — MAN-PARTE-IV-CUT-ENDS-001 (integración)
- M7 incorpora la fotografía original image35 de un probador de línea aplicado al arnés, con alt y pie que condicionan su interpretación al diagrama OEM y al procedimiento autorizado.
- PNG conservado sin transformación; tamaño y SHA-256 verificados.
- No se publica el mapeo genérico +12 V/30/87a de la fuente.
- Beta visual móvil/escritorio pendiente.
""")
    beta=Path("documentos/gestion/Pruebas_Beta_Manual.md")
    append_once(beta,"### MAN-PARTE-IV-CUT-ENDS-001","""### MAN-PARTE-IV-CUT-ENDS-001 — identificación de extremos
- [x] Confirmar que la fotografía original image35 está referenciada en M7, con alt y pie contextual.
- [x] Confirmar que el pie no asigna universalmente función, polaridad ni terminales al conductor.
- [ ] Revisar proporción, orden, legibilidad y carga en móvil y escritorio.
""")
    subprocess.run(["git","config","user.name","github-actions[bot]"],check=True)
    subprocess.run(["git","config","user.email","41898282+github-actions[bot]@users.noreply.github.com"],check=True)
    subprocess.run(["git","add","modulos/modulo7.html","assets/images/"+NAME,
      "documentos/gestion/Auditoria_MAN-PARTE-IV-CUT-ENDS-001.md",
      "documentos/gestion/Plan_MAN-PARTE-IV-CUT-ENDS-001.md",
      "documentos/gestion/Tareas_activas.md","documentos/gestion/checkpoint.md",
      "documentos/gestion/CHANGESLOGS.md","documentos/gestion/Pruebas_Beta_Manual.md"],check=True)
    diff=subprocess.check_output(["git","diff","--cached","--stat"],text=True)
    if not diff.strip(): print("PASS: image35 already integrated"); return
    print(diff)
    subprocess.run(["git","commit","-m","docs(manual): integrate original part IV conductor identification figure"],check=True)
    if subprocess.run(["git","push","origin","HEAD:refs/heads/"+os.environ["GITHUB_REF_NAME"]],check=False).returncode:
        raise SystemExit("BLOCKING: push fast-forward rechazado")
    print("PASS: image35 integrada con integridad verificada")
if __name__=="__main__": main()
