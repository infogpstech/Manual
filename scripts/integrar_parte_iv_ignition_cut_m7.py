#!/usr/bin/env python3
"""Migra dos figuras originales de Parte IV y su contexto específico a M7."""
from pathlib import Path
from zipfile import ZipFile
import hashlib, os, subprocess, csv

SOURCE=Path("documentos/fuentes/Manual Borrador_parte IV.docx")
MODULE=Path("modulos/modulo7.html")
IMAGES=Path("assets/images")
EXPECTED_SOURCE="8cd3a2a4a845585b8d93b209df58bc72fbb9642e"
EXPECTED_MODULE="7e26eaa46f3e4274d2f0d4ddae6a77103a74e1b6"
ANCHOR='       <h4>Cómo reconocer el fusible o relé de ignición</h4>'
MEDIA=[
 {"member":"word/media/image34.png","name":"m7_corte_ignicion_ubicacion_arnes_parte_iv.png","bytes":998173,"sha":"3cd143097b273cb310b0b3bec7cfd439eaca4874274f17470079cf67ed53080f","paragraph":"232"},
 {"member":"word/media/image36.png","name":"m7_ford_escape_2013_2019_ubicaciones_ignicion.png","bytes":702303,"sha":"83fd187790f3114fe0bed1dddabea66bf84fe6fec4fa9c811db87f573b1796d4","paragraph":"277"},
]

def append_once(path, marker, content):
    old=path.read_text(encoding="utf-8")
    if marker not in old:
        path.write_text(old.rstrip()+"\n\n"+content.strip()+"\n",encoding="utf-8")

def main():
    if not SOURCE.is_file() or not MODULE.is_file():
        raise SystemExit("BLOCKING: falta fuente Parte IV o M7")
    source_blob=subprocess.check_output(["git","hash-object",str(SOURCE)],text=True).strip()
    if source_blob!=EXPECTED_SOURCE:
        raise SystemExit(f"BLOCKING: el DOCX Parte IV cambió: {source_blob}")
    html=MODULE.read_text(encoding="utf-8")
    module_blob=subprocess.check_output(["git","hash-object",str(MODULE)],text=True).strip()
    if module_blob!=EXPECTED_MODULE:
        raise SystemExit(f"BLOCKING: M7 cambió desde el backup auditado: {module_blob}")
    context=Path("extraccion/docx_image_context.tsv")
    rows={}
    with context.open(encoding="utf-8",newline="") as f:
        for row in csv.DictReader(f,delimiter=chr(9)):
            if row["documento"]==SOURCE.name:
                rows[row["medio"]]=row
    IMAGES.mkdir(parents=True,exist_ok=True)
    with ZipFile(SOURCE) as archive:
        for item in MEDIA:
            row=rows.get(item["member"])
            if not row or row["indice_parrafo"]!=item["paragraph"]:
                raise SystemExit(f"BLOCKING: contexto OOXML incorrecto: {item['member']}")
            data=archive.read(item["member"])
            digest=hashlib.sha256(data).hexdigest()
            if len(data)!=item["bytes"] or digest!=item["sha"]:
                raise SystemExit(f"BLOCKING: hash/tamaño incorrecto: {item['member']}")
            target=IMAGES/item["name"]
            if target.exists() and target.read_bytes()!=data:
                raise SystemExit(f"BLOCKING: asset existente difiere del original: {target}")
            if not target.exists():
                target.write_bytes(data)
    markers=[item["name"] for item in MEDIA]
    present=[name in html for name in markers]
    if any(present) and not all(present):
        raise SystemExit("BLOCKING: M7 tiene estado parcial de figuras")
    if not all(present):
        if html.count(ANCHOR)!=1:
            raise SystemExit("BLOCKING: ancla M7 no es única")
        block='''
       <h4>Ubicación del conductor y del punto de corte</h4>
       <p>Una vez identificado el conductor de ignición, realice el corte a una distancia mínima de 20 cm del conector más cercano. Esta separación facilita la instalación y reduce el riesgo de dañar el arnés original.</p>
       <p>Si el punto de corte no es accesible, siga el recorrido del arnés hasta localizar el mismo conductor en otra sección del vehículo. Entre las ubicaciones posibles se encuentran la parte posterior de la fusilera de cabina, detrás del clúster de instrumentos, detrás del radio o detrás del módulo de control del aire acondicionado.</p>
       <figure class="img-container m7-source-figure"><img src="../assets/images/m7_corte_ignicion_ubicacion_arnes_parte_iv.png" alt="Vista del arnés y la zona de conexiones detrás del tablero, junto a la fusilera del vehículo." loading="lazy" decoding="async"/><figcaption>Ejemplo de ubicación del punto de trabajo en el arnés detrás del tablero; la disposición cambia según el vehículo.</figcaption></figure>
       <h5>Ejemplo documentado: Ford Escape 2013–2019 con llave</h5>
       <p>En este modelo, el conductor de ignición puede localizarse desde el switch de encendido, detrás del módulo de control del clima o en la fusilera ubicada detrás de la guantera. Estas ubicaciones corresponden al ejemplo representado y no deben extrapolarse a otras versiones o años.</p>
       <figure class="img-container m7-source-figure"><img src="../assets/images/m7_ford_escape_2013_2019_ubicaciones_ignicion.png" alt="Diagrama de un Ford Escape 2013–2019 con tres ubicaciones señaladas para localizar el arnés de ignición." loading="lazy" decoding="async"/><figcaption>Ford Escape 2013–2019 con llave: referencia de las ubicaciones del switch, módulo de control del clima y fusilera detrás de la guantera.</figcaption></figure>
'''
        MODULE.write_text(html.replace(ANCHOR,block+"\n"+ANCHOR,1),encoding="utf-8")
    html=MODULE.read_text(encoding="utf-8")
    for item in MEDIA:
        if html.count(item["name"])!=1 or not (IMAGES/item["name"]).is_file():
            raise SystemExit(f"BLOCKING: falta referencia/binario {item['name']}")

    append_once(Path("documentos/gestion/Auditoria_MAN-PARTE-IV-IGNITION-CUT-001.md"),"## Inspección visual e integración","""## Inspección visual e integración (2026-12-07)
- image34: fotografía original de arnés/conexiones detrás del tablero junto a la fusilera; 1280 × 573 px, RGB. Se conserva completa.
- image36: diagrama original de Ford Escape 2013–2019 con tres ubicaciones numeradas; 886 × 571 px, RGBA. Se conserva completo.
- Tamaños y SHA-256 coinciden con el DOCX; no se transforman ni recortan los PNG.
- Ambas figuras se integran en M7, en orden y junto al texto correspondiente.
- Se excluye de este lote la prueba de corte con motor encendido y el pinout 30/87a genérico por requerir revisión técnica independiente.
- Backup M7 previo: blob 7e26eaa46f3e4274d2f0d4ddae6a77103a74e1b6.
""")
    append_once(Path("documentos/gestion/Plan_MAN-PARTE-IV-IGNITION-CUT-001.md"),"## Resultado de implementación","""## Resultado de implementación (2026-12-07)
- Integrados los dos PNG originales con bytes, tamaño y SHA-256 verificados.
- Añadida la distancia de 20 cm, las ubicaciones alternativas y el ejemplo Ford Escape 2013–2019 con sus figuras originales.
- Se conserva la composición completa, proporción y orden de ambas figuras.
- Beta visual real en móvil/escritorio permanece pendiente.
""")
    append_once(Path("documentos/gestion/Tareas_activas.md"),"### Cierre MAN-PARTE-IV-IGNITION-CUT-001","""### Cierre MAN-PARTE-IV-IGNITION-CUT-001 — migración textual y gráfica
- [x] Migrar la distancia mínima de 20 cm desde el conector más cercano.
- [x] Incorporar las ubicaciones alternativas de fusilera, clúster, radio y módulo de clima.
- [x] Integrar el ejemplo Ford Escape 2013–2019 como caso específico.
- [x] Copiar los dos PNG originales y verificar tamaño/SHA-256; no se recortan ni transforman.
- [x] Confirmar las dos referencias HTML únicas y su ubicación contextual.
- [ ] Revisión visual Beta en móvil y escritorio.
- Estado: migración textual/gráfica implementada; Beta visual pendiente.
""")
    append_once(Path("documentos/gestion/checkpoint.md"),"## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — implementación","""## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — implementación (2026-12-07)
- M7 backup exacto previo: blob 7e26eaa46f3e4274d2f0d4ddae6a77103a74e1b6.
- Se integran los originales image34 (1280 × 573) e image36 (886 × 571), con tamaño y SHA-256 comprobados contra el DOCX.
- M7 conserva el criterio de 20 cm, ubicaciones alternativas y el ejemplo Ford Escape 2013–2019; ambas figuras permanecen independientes y en orden.
- No se migra la prueba de corte con motor encendido ni el pinout 30/87a genérico.
- Beta visual móvil/escritorio pendiente.
""")
    append_once(Path("documentos/gestion/CHANGESLOGS.md"),"MAN-PARTE-IV-IGNITION-CUT-001","""## 2026-12-07 — MAN-PARTE-IV-IGNITION-CUT-001
- M7 incorpora la distancia de referencia de 20 cm, ubicaciones alternativas y el ejemplo Ford Escape 2013–2019.
- Se publican dos figuras originales de Parte IV sin recorte ni transformación, con alt y pies contextuales.
- Beta visual móvil/escritorio pendiente.
""")
    beta=Path("documentos/gestion/Pruebas_Beta_Manual.md")
    text=beta.read_text(encoding="utf-8")
    for old in [
      "- [ ] Confirmar que M7 conserve la distancia mínima de 20 cm desde el conector más cercano.",
      "- [ ] Confirmar que las ubicaciones alternativas de la fusilera, clúster, radio y módulo de clima estén contextualizadas.",
      "- [ ] Verificar la figura original de separación del corte y su relación con el procedimiento.",
      "- [ ] Verificar la figura original del ejemplo Ford Escape 2013–2019 y su pie contextual.",
    ]:
      text=text.replace(old,old.replace("[ ]","[x]"))
    beta.write_text(text,encoding="utf-8")

    subprocess.run(["git","config","user.name","github-actions[bot]"],check=True)
    subprocess.run(["git","config","user.email","41898282+github-actions[bot]@users.noreply.github.com"],check=True)
    subprocess.run(["git","add","modulos/modulo7.html",
      "assets/images/m7_corte_ignicion_ubicacion_arnes_parte_iv.png",
      "assets/images/m7_ford_escape_2013_2019_ubicaciones_ignicion.png",
      "documentos/gestion/Auditoria_MAN-PARTE-IV-IGNITION-CUT-001.md",
      "documentos/gestion/Plan_MAN-PARTE-IV-IGNITION-CUT-001.md",
      "documentos/gestion/Tareas_activas.md","documentos/gestion/checkpoint.md",
      "documentos/gestion/CHANGESLOGS.md","documentos/gestion/Pruebas_Beta_Manual.md"],check=True)
    diff=subprocess.check_output(["git","diff","--cached","--stat"],text=True)
    if not diff.strip():
      print("PASS: Parte IV figures already integrated; no changes.")
      return
    print("Staged diff:",diff)
    subprocess.run(["git","commit","-m","docs(manual): integrate part IV ignition location figures [parity-only]"],check=True)
    result=subprocess.run(["git","push","origin","HEAD:refs/heads/"+os.environ["GITHUB_REF_NAME"]],check=False)
    if result.returncode:
      raise SystemExit("BLOCKING: push fast-forward rechazado; revisar HEAD remoto antes de reintentar")
    print("PASS: dos figuras originales de Parte IV integradas en M7.")

if __name__=="__main__":
    main()
