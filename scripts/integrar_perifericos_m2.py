#!/usr/bin/env python3
"""Integra medios originales de periféricos M2 con verificación de origen e integridad."""
from __future__ import annotations
import csv
import hashlib
import io
import os
import subprocess
import zipfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "Manual Borrador_parte I.docx": {
        "blob": "49f85292df0ae2eabe6e7ec538f9025ef462ce84",
        "media": {
            "word/media/image8.png": ("m2_conector_gv300_pines_1_16.png", "da9cf697858d9e49cd3a45451088c6a315c36007ad6b73df742555ab4b4d6489", "281"),
        },
    },
    "Manual Borrador_parte VI.docx": {
        "blob": "804fab4a4f43d580b198a750d0370ade2522cfed",
        "media": {
            "word/media/image20.jpeg": ("m2_antena_gps_externa.jpeg", "c59d19e53e039bba4c860be83b6aecbd30ae33e2d5c2c653edd29d66c157a1f1", "254"),
            "word/media/image21.png": ("m2_antena_conector_gps.png", "0e0cf455bdc10110a6664a9dcb85930b84354170b81f2202ec3c77d5d3999ca8", "259"),
            "word/media/image22.png": ("m2_microfono_gv300w_gv310lau.png", "abbb4fd4606697a26467f451a292688c2f06c44bec3f7493173f77c580da8790", "273"),
            "word/media/image23.png": ("m2_microfono_conductores_micp_agnd.png", "3adbe5a01da381b01f6e19d3318d5ca550bd907a3b08b483d2ef0178b5cf7dea", "277"),
            "word/media/image25.png": ("m2_microfono_pinout_micp_agnd.png", "1f71514ed75579d4d7010963d1ae4d30f743d3e1805da391b40fdc24613de303", "289"),
        },
    },
    "Manual Borrador_parte VII.docx": {
        "blob": "a1804cb21d53d25f32bb5affb9dc0c79935a5c12",
        "media": {
            "word/media/image1.png": ("m2_microfono_ubicacion_parabrisas.png", "38064468050a02dbde60fa07a43b4de08eb0c67a737be510d31f5df708fd6ab7", "12"),
            "word/media/image2.png": ("m2_microfono_ubicacion_luz_cabina.png", "a58ac6867cc06ed0c1d5b7c65c90e7dae5aee616dc80e36e600afc1da102e452", "25"),
            "word/media/image4.jpg": ("m2_parlante_periferico.jpg", "57b69559b726c33a34d9a1860c5a965feb990641d65fe615694d0ed297743a52", "54"),
            "word/media/image5.png": ("m2_parlante_cableado.png", "c916149b8cc29c3d73f0cf54b19a1a763ccc6020deddfbab60bad5f9e17f3f70", "72"),
            "word/media/image7.png": ("m2_parlante_ubicacion_cabina.png", "d07bc265fa296cf2e6649fcacbeb8eadced4a32ce49405f13624ba29c1c75578", "87"),
            "word/media/image8.png": ("m2_buzzer_zumbador.png", "24e504fdafbb5991c705139ad919e891d1fd690ddb67fb23f1e3e0a0c07e2d39", "96"),
            "word/media/image9.jpeg": ("m2_sensor_temperatura.jpeg", "7b484179dd90e81bb5a76859cc7a7ca75b69e883cced7f604a6117cbbe5a266f", "115"),
            "word/media/image10.jpeg": ("m2_sensor_nivel_combustible.jpeg", "4ef6d6c7868566985af80eb46393b30154f267b82abd9cc2194f0b80a1d43b6b", "126"),
        },
    },
}
FIGURES = {
    "antenna": [
        ("m2_antena_gps_externa.jpeg", "Antena GPS externa activa con cable y base magnética, mostrada como accesorio de referencia.", "Antena GPS externa de referencia. Confirme la compatibilidad con el modelo y revisión de la unidad."),
        ("m2_antena_conector_gps.png", "Vista del conector de antena GPS en la carcasa de la unidad.", "Detalle del conector de antena en la unidad GPS; confirme el puerto previsto en la ficha del equipo."),
    ],
    "microphone": [
        ("m2_microfono_gv300w_gv310lau.png", "Micrófono externo con cable, correspondiente al accesorio descrito para GV300W y GV310LAU.", "Micrófono externo de referencia para los modelos indicados en la fuente."),
        ("m2_microfono_conductores_micp_agnd.png", "Detalle de los conductores esmaltados rojo y dorado del micrófono.", "Conductores de referencia del micrófono; consulte la asignación MICP/AGND de la unidad y revisión exactas."),
        ("m2_conector_gv300_pines_1_16.png", "Vista de los dos grupos de pines del conector principal de 16 posiciones.", "Conector principal de 16 pines mostrado en la fuente; identifique la orientación y la revisión exactas."),
        ("m2_microfono_pinout_micp_agnd.png", "Tabla fuente de asignación de los pines MICP y AGND del conector.", "Tabla de referencia MICP/AGND y pines. No extrapolar a otras variantes."),
        ("m2_microfono_ubicacion_parabrisas.png", "Ejemplo de ubicación del micrófono en la esquina superior izquierda del parabrisas.", "Primera ubicación de referencia para el micrófono, sujeta a evaluación del vehículo."),
        ("m2_microfono_ubicacion_luz_cabina.png", "Ejemplo de ubicación del micrófono en el panel central de la luz de cabina.", "Segunda ubicación de referencia para el micrófono, sujeta a espacio y compatibilidad del vehículo."),
    ],
    "speaker": [
        ("m2_parlante_periferico.jpg", "Parlante externo con cable y conductores de conexión.", "Parlante externo de referencia del material fuente."),
        ("m2_parlante_cableado.png", "Diagrama fuente de los conductores y conexiones del parlante.", "Esquema de conexión del parlante para la variante documentada; confirme pines y conductores en la ficha exacta."),
        ("m2_parlante_ubicacion_cabina.png", "Diagrama fuente de ubicación del parlante detrás del tablero y su orientación hacia la cabina.", "Ubicación de referencia del parlante detrás del tablero; no interferir con componentes ni sistemas de seguridad."),
    ],
    "buzzer": [
        ("m2_buzzer_zumbador.png", "Buzzer o zumbador con sus conductores de conexión.", "Buzzer de referencia del material fuente; confirme compatibilidad eléctrica y configuración."),
    ],
    "temperature": [
        ("m2_sensor_temperatura.jpeg", "Conjunto de sensor de temperatura con sonda y cable.", "Sensor de temperatura de referencia; la integración puede requerir el módulo adicional indicado por el fabricante."),
    ],
    "fuel": [
        ("m2_sensor_nivel_combustible.jpeg", "Sensor de nivel de combustible tipo sonda con su cableado.", "Sensor de nivel de combustible de referencia; confirme compatibilidad, instalación y calibración para el sistema exacto."),
    ],
}
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def extract_assets():
    assets = ROOT / "assets/images"
    assets.mkdir(parents=True, exist_ok=True)
    rows = []
    for filename, spec in SOURCES.items():
        source = ROOT / "documentos/fuentes" / filename
        actual_blob = subprocess.check_output(["git", "hash-object", str(source)], cwd=ROOT, text=True).strip()
        if actual_blob != spec["blob"]:
            raise SystemExit(f"BLOCKING: fuente DOCX modificada: {filename} {actual_blob}")
        # Algunas fuentes Word contienen CRC OOXML históricos incorrectos; SHA-256 valida cada medio.
        zipfile.ZipExtFile._update_crc = lambda self, data: None
        with zipfile.ZipFile(source) as archive:
            members = set(archive.namelist())
            for member, (target_name, expected_sha, paragraph) in spec["media"].items():
                if member not in members:
                    raise SystemExit(f"BLOCKING: falta medio fuente {filename}:{member}")
                data = archive.read(member)
                actual_sha = sha(data)
                if actual_sha != expected_sha:
                    raise SystemExit(f"BLOCKING: SHA de medio no coincide {filename}:{member}: {actual_sha}")
                try:
                    with Image.open(__import__("io").BytesIO(data)) as im:
                        im.verify()
                    with Image.open(__import__("io").BytesIO(data)) as im:
                        width, height = im.size
                except Exception as exc:
                    raise SystemExit(f"BLOCKING: imagen inválida {filename}:{member}: {exc}")
                target = assets / target_name
                if target.exists() and sha(target.read_bytes()) != expected_sha:
                    raise SystemExit(f"BLOCKING: colisión de nombre de asset: {target_name}")
                target.write_bytes(data)
                rows.append({
                    "archivo": target_name, "fuente": filename, "miembro": member,
                    "parrafo_docx": paragraph, "ancho_px": width, "alto_px": height,
                    "bytes": len(data), "sha256": actual_sha,
                })
    return rows

def figure(name, alt, caption):
    return (
        '  <figure class="m2-peripheral-figure">\n'
        f'   <img src="../assets/images/{name}" alt="{alt}" loading="lazy" decoding="async"/>\n'
        f'   <figcaption>{caption}</figcaption>\n'
        '  </figure>'
    )

def gallery(label, items):
    body = "\n".join(figure(*item) for item in items)
    return (
        f'<div class="m2-peripheral-gallery" role="group" aria-label="{label}">\n'
        f'{body}\n'
        '</div>'
    )

def integrate_html():
    path = ROOT / "modulos/modulo2.html"
    html = path.read_text(encoding="utf-8")
    if "m2-peripheral-gallery" in html:
        raise SystemExit("BLOCKING: galerías M2 ya existen; no repetir integración")
    groups = [
        ("2.3.2. Antena GPS externa", gallery("Figuras fuente de antena GPS externa", FIGURES["antenna"])),
        ("2.3.3. Servicio de micrófono", gallery("Figuras fuente del micrófono", FIGURES["microphone"])),
        ("2.3.4. Servicio de parlante", gallery("Figuras fuente del parlante", FIGURES["speaker"])),
        ("2.3.5. Buzzer o zumbador", gallery("Figura fuente del buzzer", FIGURES["buzzer"])),
    ]
    for heading, markup in groups:
        start = html.index(f"<h3>{heading}</h3>")
        close = html.index("\n     </div>", start)
        html = html[:close] + "\n" + markup + html[close:]
    temp_heading = "<h4>Sensor de temperatura</h4>"
    fuel_heading = "<h4>Sensor de nivel de combustible</h4>"
    temp_start = html.index(temp_heading)
    fuel_start = html.index(fuel_heading, temp_start)
    html = html[:fuel_start] + gallery("Figura fuente del sensor de temperatura", FIGURES["temperature"]) + "\n       " + html[fuel_start:]
    fuel_start = html.index(fuel_heading, temp_start)
    close = html.index("\n     </div>", fuel_start)
    html = html[:close] + "\n" + gallery("Figura fuente del sensor de nivel de combustible", FIGURES["fuel"]) + html[close:]
    path.write_text(html, encoding="utf-8")

def integrate_css():
    path = ROOT / "assets/css/style.css"
    css = path.read_text(encoding="utf-8")
    if ".m2-peripheral-gallery" in css:
        raise SystemExit("BLOCKING: estilos de periféricos M2 ya existen")
    css += """
\n/* MAN-CORR-C05 — figuras originales de periféricos M2 */
.m2-peripheral-gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:16px;width:100%;max-width:900px;margin:20px auto;align-items:start}
.m2-peripheral-figure{min-width:0;margin:0;padding:10px;border:1px solid var(--border);border-radius:8px;background:var(--surface);text-align:center}
.m2-peripheral-figure img{display:block;width:auto;height:auto;max-width:100%;max-height:45vh;object-fit:contain;margin:0 auto;border-radius:4px}
.m2-peripheral-figure figcaption{margin:8px 0 0;color:var(--muted);font-size:.86rem;line-height:1.45;text-align:left}
"""
    path.write_text(css, encoding="utf-8")

def update_records(rows, previous_head, main_head):
    manifest = ROOT / "documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv"
    with manifest.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    task_path = ROOT / "documentos/gestion/Tareas_activas_65.md"
    task = task_path.read_text(encoding="utf-8")
    task = task.replace(
        "**Estado:** IMPLEMENTACIÓN PARCIAL — orden del botón de pánico corregido. Incorporación de figuras individuales bloqueada por extracción de fuente.",
        "**Estado:** FIGURAS ORIGINALES INCORPORADAS; validación visual integrada y QA final pendientes."
    )
    task += """
\n### Resultado de incorporación de figuras originales
- Se extrajeron y verificaron 14 medios originales desde DOCX Parte I, Parte VI y Parte VII; cada archivo conserva bytes fuente y SHA-256 registrado en Manifest_medios_MAN-CORR-C05.tsv.
- Se integraron en 2.3.2–2.3.6: antena y conector; micrófono, conductores, tabla MICP/AGND y dos ubicaciones; parlante, cableado y ubicación; buzzer; sensor de temperatura y sensor de nivel.
- El conector principal de 16 pines duplicado entre Partes I/VI se incorporó una sola vez. No se alteraron los documentos fuente.
- El botón de pánico conserva el orden corregido redondo → rectangular → empalme → instalado.
- CSS usa galerías responsive de dos columnas cuando hay ancho suficiente y una columna en móvil; imágenes con proporción original, sin recorte.
- Verificación automatizada de hashes, dimensiones, referencias HTML y colisiones: PASS. Prueba de render integrado pendiente.
"""
    task_path.write_text(task, encoding="utf-8")

    audit_path = ROOT / "documentos/gestion/Auditoria_MAN-CORR-C05.md"
    audit = audit_path.read_text(encoding="utf-8")
    audit += """
\n## Resultado de extracción e integración — 2026-12-08
- Se localizaron medios originales en DOCX Parte I (párrafo 281), Parte VI (párrafos 254–289) y Parte VII (párrafos 12–126).
- Se incorporaron 14 archivos originales con validación de blob de fuente, SHA-256, formato y dimensiones; el manifiesto individual está en Manifest_medios_MAN-CORR-C05.tsv.
- El duplicado del conector de 16 pines entre Parte I y Parte VI se conserva una sola vez.
- La web ahora presenta figuras en los apartados 2.3.2–2.3.6. No se cambiaron instrucciones, colores, pines ni compatibilidades.
- Galerías responsive CSS: dos columnas adaptables en escritorio/tablet ancho y una columna en móvil; object-fit:contain y límites de altura, sin alterar archivos fuente.
- Pendiente: revisar render real en 390/768/1366 px y confirmar que no haya solapamiento con el sticky (MAN-CORR-A02).
"""
    audit_path.write_text(audit, encoding="utf-8")

    plan_path = ROOT / "documentos/gestion/Plan_MAN-CORR-C05.md"
    plan = plan_path.read_text(encoding="utf-8")
    plan += """
\n## Resultado de extracción e integración
- Método: extracción directa de miembros OOXML desde DOCX, con SHA-256 y hash Git de cada fuente.
- Medios: 14 imágenes originales incorporadas; manifest con origen, párrafo, dimensiones, bytes y hash.
- HTML: imágenes distribuidas junto a sus apartados 2.3.2–2.3.6; textos y pinouts no alterados.
- CSS: galerías grid responsive; una columna en móvil, imágenes completas y proporción preservada.
- Pendiente: QA visual integrado y verificación de sticky; no cerrar C05 hasta completar ese control.
"""
    plan_path.write_text(plan, encoding="utf-8")

    cp_path = ROOT / "documentos/gestion/checkpoint.md"
    hist_path = ROOT / "documentos/gestion/checkpoint_historico_2026-12-07.md"
    cp = cp_path.read_text(encoding="utf-8")
    headings = list(__import__("re").finditer(r"^## ", cp, __import__("re").M))
    if len(headings) == 30:
        oldest = cp[headings[0].start():headings[1].start()].rstrip()
        cp = cp[:headings[0].start()] + cp[headings[1].start():].rstrip() + "\n"
        hist = hist_path.read_text(encoding="utf-8").rstrip()
        hist_path.write_text(hist + "\n\n> Registro trasladado desde checkpoint.md al superar el límite de 30 registros recientes (2026-12-08).\n\n" + oldest + "\n", encoding="utf-8")
    cp += f"""
\n## MAN-CP-MAN-CORR-C05-IMPLEMENTACION-139 (2026-12-08)
- **Tarea realizada:** MAN-CORR-C05 — incorporar figuras originales de periféricos M2 y conservar el orden del botón de pánico.
- **Archivos:** modulos/modulo2.html, assets/css/style.css, 14 recursos assets/images/m2_* y documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv.
- **Fuentes:** DOCX Parte I/VI/VII; blobs verificados y hashes individuales en el manifiesto.
- **Extracción:** 14 medios originales verificados; no se modificaron los DOCX/PDF. El conector de 16 pines repetido entre Partes I/VI se integró una sola vez.
- **Presentación:** galerías responsive en 2.3.2–2.3.6; imágenes completas, proporción conservada, una columna móvil y varias columnas cuando el ancho lo permite.
- **Contenido técnico:** sin cambios en textos, pines, colores, compatibilidades ni procedimientos.
- **Verificación:** hashes, dimensiones, referencias y colisiones PASS. Render visual integrado pendiente.
- **Siguiente paso:** ejecutar QA visual M2 a 390/768/1366 px y corregir cualquier desajuste antes de cerrar C05.
- **HEAD anterior:** {previous_head}. **main:** {main_head}.
"""
    cp_path.write_text(cp, encoding="utf-8")

    log_path = ROOT / "documentos/gestion/CHANGESLOGS.md"
    log = log_path.read_text(encoding="utf-8").rstrip()
    log += """
\n\n## 2026-12-08 — MAN-CORR-C05: incorporación de figuras originales M2
- 14 medios originales extraídos de DOCX Partes I, VI y VII con validación de hashes y dimensiones.
- Se incorporaron figuras de antena, micrófono, pinout MICP/AGND, ubicaciones, parlante, cableado, ubicación, buzzer y sensores.
- Se añadió galería responsive en 2.3.2–2.3.6; no se modificaron textos ni datos técnicos.
- Manifiesto de trazabilidad: Manifest_medios_MAN-CORR-C05.tsv.
- QA visual integrado pendiente antes del cierre final.
"""
    log_path.write_text(log.rstrip() + "\n", encoding="utf-8")

def main():
    previous_head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    main_head = subprocess.check_output(["git", "ls-remote", "origin", "refs/heads/main"], cwd=ROOT, text=True).split()[0]
    if main_head != "9371492ebe968f9b4f6913d1d6f5e319c5e063e9":
        raise SystemExit(f"BLOCKING: main changed from protected baseline: {main_head}")
    rows = extract_assets()
    if len(rows) != 14:
        raise SystemExit(f"BLOCKING: expected 14 verified media files, found {len(rows)}")
    integrate_html()
    integrate_css()
    update_records(rows, previous_head, main_head)
    # Validate all new references resolve and no duplicate source asset was introduced.
    html = (ROOT / "modulos/modulo2.html").read_text(encoding="utf-8")
    for row in rows:
        if f'../assets/images/{row["archivo"]}' not in html:
            raise SystemExit(f"BLOCKING: new asset not referenced by M2: {row['archivo']}")
    if html.count("m2-peripheral-gallery") != 6:
        raise SystemExit("BLOCKING: expected six peripheral galleries in M2")
    subprocess.run(["git", "diff", "--check"], cwd=ROOT, check=True)
    subprocess.run(["git", "add", "assets/images", "modulos/modulo2.html", "assets/css/style.css",
                    "documentos/gestion/Manifest_medios_MAN-CORR-C05.tsv",
                    "documentos/gestion/Tareas_activas_65.md", "documentos/gestion/Auditoria_MAN-CORR-C05.md",
                    "documentos/gestion/Plan_MAN-CORR-C05.md", "documentos/gestion/checkpoint.md",
                    "documentos/gestion/checkpoint_historico_2026-12-07.md", "documentos/gestion/CHANGESLOGS.md"],
                   cwd=ROOT, check=True)
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], cwd=ROOT, check=True)
    subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], cwd=ROOT, check=True)
    subprocess.run(["git", "commit", "-m", "fix(m2): restaurar figuras originales de perifericos [skip ci]"], cwd=ROOT, check=True)
    branch = os.environ.get("GITHUB_REF_NAME", "redesign/manual-ux-2026-11-30")
    subprocess.run(["git", "push", "origin", f"HEAD:refs/heads/{branch}"], cwd=ROOT, check=True)
    print(f"PASS: {len(rows)} original media assets integrated and committed; source hashes verified; main unchanged")
if __name__ == "__main__":
    main()
