#!/usr/bin/env python3
"""Integra en M7 los medios WDP exclusivos y contextualmente pertinentes de las fuentes DOCX."""
from pathlib import Path
from zipfile import ZipFile
import hashlib, io, os, subprocess, tempfile

from PIL import Image

SOURCES = [
    {
        "docx": "documentos/fuentes/Manual Borrador_parte II.docx",
        "member": "word/media/hdphoto1.wdp",
        "sha256": "f0302b52392787a4753a42e271fb12f0ac1d4acbbe5d04197b9645a02e80cef2",
        "name": "m7_rele_carcasa_sellada.png",
        "alt": "Relé automotriz de carcasa sellada, mostrado en la sección fuente sobre relés de 12 V o 24 V.",
        "caption": "Ejemplo físico de relé incluido en la fuente. La tensión y la disposición de terminales deben confirmarse en el marcado del componente."
    },
    {
        "docx": "documentos/fuentes/Manual Borrador_parte III.docx",
        "member": "word/media/hdphoto1.wdp",
        "sha256": "f11933e526214e9a754d93f274213fd5349568db15741b1417992b8f214e78d7",
        "name": "m7_probador_linea_brillo_alto.png",
        "alt": "Probador de línea encendido durante una comprobación sobre el cableado del vehículo.",
        "caption": "Referencia visual de la comprobación del brillo del probador de línea descrita en la fuente."
    },
    {
        "docx": "documentos/fuentes/Manual Borrador_parte III.docx",
        "member": "word/media/hdphoto3.wdp",
        "sha256": "85b0301e96ba87b41a0fd565f05064039444136d7a1033e7ca84b2f0ad9b6753",
        "name": "m7_reles_prolink_12v_24v.png",
        "alt": "Dos relés ProLink con diagramas y valores nominales impresos en sus carcasas.",
        "caption": "La fuente muestra dos relés con marcados distintos, incluidos valores de 24 VDC y capacidades de contacto. Verifique siempre el marcado y diagrama del relé específico."
    }
]

def convert_media(item, temp_dir, images_dir):
    source = Path(item["docx"])
    if not source.is_file():
        raise SystemExit(f"BLOCKING: falta la fuente DOCX {source}")
    with ZipFile(source) as archive:
        data = archive.read(item["member"])
    digest = hashlib.sha256(data).hexdigest()
    if digest != item["sha256"]:
        raise SystemExit(f"BLOCKING: SHA-256 incorrecto para {source.name}:{item['member']} ({digest})")
    src = Path(temp_dir) / (item["name"] + ".wdp")
    out = images_dir / item["name"]
    src.write_bytes(data)
    subprocess.run(["magick", str(src), str(out)], check=True)
    with Image.open(out) as image:
        image.verify()
    if out.stat().st_size < 1000:
        raise SystemExit(f"BLOCKING: imagen convertida sospechosamente pequeña: {out}")
    return out

def figure(item):
    return (
        '<figure class="img-container m7-source-figure">'
        f'<img src="../assets/images/{item["name"]}" alt="{item["alt"]}" loading="lazy" decoding="async"/>'
        f'<figcaption>{item["caption"]}</figcaption>'
        '</figure>'
    )

def append_once(path, marker, content):
    old = path.read_text(encoding="utf-8")
    if marker not in old:
        path.write_text(old.rstrip() + "\n\n" + content.strip() + "\n", encoding="utf-8")

def main():
    module = Path("modulos/modulo7.html")
    images = Path("assets/images")
    images.mkdir(parents=True, exist_ok=True)
    if not module.is_file():
        raise SystemExit("BLOCKING: falta modulos/modulo7.html")
    html = module.read_text(encoding="utf-8")
    missing_refs = [item for item in SOURCES if item["name"] not in html]
    missing_assets = [item for item in SOURCES if not (images / item["name"]).is_file()]
    print("WDP M7 missing refs:", [item["name"] for item in missing_refs])
    print("WDP M7 missing assets:", [item["name"] for item in missing_assets])
    if missing_refs or missing_assets:
        with tempfile.TemporaryDirectory(prefix="manual-wdp-") as temp_dir:
            for item in missing_assets:
                convert_media(item, temp_dir, images)

        # Las fotografías físicas de relé complementan las vistas de componentes ya existentes.
        relay_items = [item for item in (SOURCES[0], SOURCES[2]) if item["name"] in [x["name"] for x in missing_refs]]
        if relay_items:
            anchor = '<div class="img-container">\n      <img src="../assets/images/m2_configuracion_del_relee_2.png"'
            if html.count(anchor) != 1:
                raise SystemExit("BLOCKING: no se encontró de forma única la vista inferior del relé para insertar referencias físicas")
            start = html.index(anchor)
            end = html.index("</div>", start) + len("</div>")
            relay_figures = "\n" + "\n".join(figure(item) for item in relay_items)
            html = html[:end] + relay_figures + html[end:]

        # La fotografía de mayor brillo completa la comparación visual de la fuente; la variante tenue ya está en M2.
        if any(item["name"] == SOURCES[1]["name"] for item in missing_refs):
            strategy = '<h2>\n       Estrategias de Inmovilización\n      </h2>'
            if html.count(strategy) != 1:
                raise SystemExit("BLOCKING: no se encontró de forma única el bloque de estrategias de inmovilización")
            html = html.replace(strategy, figure(SOURCES[1]) + "\n      " + strategy, 1)
        for item in SOURCES:
            if item["name"] not in html or not (images / item["name"]).is_file():
                raise SystemExit(f"BLOCKING: no se insertó o generó {item['name']}")
        module.write_text(html, encoding="utf-8")

    audit = Path("documentos/gestion/Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md")
    audit_text = """# Auditoría MAN-DOCX-NONSTANDARD-OOXML-003 — contexto e integración de medios

Fecha: 2026-12-06
Fuente de evidencia: artefactos `docx-nonstandard-reference-audit` y `docx-media-nonstandard`, run 47695747574.

## Contexto OOXML recuperado

- Parte II `rId13` (`hdphoto1.wdp`): párrafo OOXML 151, bajo el rótulo «Relay 12v o 24V» / «Otros materiales utilizados». Se integra como referencia física en M7.
- Parte II `rId16` (`hdphoto2.wdp`): párrafos 151, 189 y 302; SHA-256 idéntico al icono de advertencia de Parte I. Se excluye como duplicado.
- Parte II `rId19` (`hdphoto3.wdp`): párrafo OOXML 186, «1.2. Formulario de Tracklink». Es un formulario de marca ya representado por el formato limpio de M3; no se duplica.
- Parte II `rId25` WMF y `rId28` EMF: párrafos OOXML 253, 259, 261, 285 y 287, dentro del protocolo de inspección y encendido. Las figuras equivalentes están representadas en M3; no se duplica el medio vectorial.
- Parte III `rId23` (`hdphoto1.wdp`) y `rId25` (`hdphoto2.wdp`): párrafo OOXML 108, junto al texto «Brillo del Probador de Línea». La fotografía de brillo tenue ya está representada por `m2_prevencion_de_corto_circuito_3.png`; se integra la vista de brillo alto en M7 para conservar la comparación de la fuente.
- Parte III `rId27` (`hdphoto3.wdp`): párrafo OOXML 109, inmediatamente después del texto de selección de relé 12V/24V. Se integra la fotografía de los dos relés y sus marcados.

## Recursos integrados en M7

| Asset | Fuente | SHA-256 WDP |
|---|---|---|
| `m7_rele_carcasa_sellada.png` | Parte II `hdphoto1.wdp` | `f0302b52392787a4753a42e271fb12f0ac1d4acbbe5d04197b9645a02e80cef2` |
| `m7_probador_linea_brillo_alto.png` | Parte III `hdphoto1.wdp` | `f11933e526214e9a754d93f274213fd5349568db15741b1417992b8f214e78d7` |
| `m7_reles_prolink_12v_24v.png` | Parte III `hdphoto3.wdp` | `85b0301e96ba87b41a0fd565f05064039444136d7a1033e7ca84b2f0ad9b6753` |

## Exclusiones justificadas

- Dashcam JC371 WDP: logotipo de Tracklink, ya cubierto por la identidad visual común.
- GPS Tracker ST WDP: formulario de servicio diligenciado; se conserva el formato limpio de M11 y no se publica la copia con datos manuscritos.
- Parte I WDP y Parte II `hdphoto2`: mismo icono de advertencia (SHA-256 `8bc29505ea87bb8c6b759b513c9e41aa89b4a45598773f846fa717b026e3cebf`).
- Parte II `hdphoto3`: formulario Tracklink anotado, ya cubierto por el formato limpio de M3.
- Parte III `hdphoto2`: vista tenue del probador, visualmente equivalente a `m2_prevencion_de_corto_circuito_3.png`.
- WMF/EMF de Parte II: material de inspección/encendido con equivalencia visual ya representada en M3.

## Observación para la fase auditor/editor

La fuente relaciona el brillo de un probador de línea con la estimación de voltaje y la selección de relé. Se conserva la referencia visual para completar la migración, pero la afirmación técnica debe verificarse antes de la edición final; el brillo no debe presentarse como medición cuantitativa de voltaje sin validación.

## Verificación

- Los tres WDP integrados se verifican por SHA-256 antes de convertirlos.
- La conversión se realiza desde el archivo fuente WDP, sin modificar los originales.
- La inserción en M7 es idempotente y comprueba los anclajes HTML.
- Pendiente: ejecución de workflow, HTML5/Pages y revisión visual Beta.
"""
    audit.write_text(audit_text, encoding="utf-8")

    checkpoint = Path("documentos/gestion/checkpoint.md")
    append_once(checkpoint, "## MAN-CP-DOCX-WDP-M7-003", """## MAN-CP-DOCX-WDP-M7-003 — contexto e integración de WDP (2026-12-06)
- Se recuperó el contexto OOXML de las relaciones no estándar: Parte II rId13/rId16/rId19/rId25/rId28 y Parte III rId23/rId25/rId27.
- M7 incorpora tres recursos exclusivos: relé de carcasa sellada, vista de brillo alto del probador y dos relés ProLink con sus marcados. La vista de brillo tenue ya estaba representada en M2.
- Se excluyen logo, formulario diligenciado, advertencia duplicada, formulario anotado y medios vectoriales equivalentes de M3.
- Auditoría: documentos/gestion/Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md.
- La afirmación de la fuente sobre brillo del probador y estimación de voltaje queda señalada para validación técnica posterior; no iniciar aún auditoría visual/editorial global.""")
    tasks = Path("documentos/gestion/Tareas_activas_36.md")
    append_once(tasks, "## MAN-DOCX-WDP-M7-003", """## MAN-DOCX-WDP-M7-003 — integrar medios WDP con contexto recuperado
- [x] Recuperar los párrafos que usan las relaciones no estándar.
- [x] Identificar equivalencias de formularios, advertencias y figuras M3.
- [x] Integrar en M7 tres imágenes WDP únicas y pertinentes.
- [x] Validar SHA-256 de los WDP originales antes de convertir.
- [ ] Confirmar workflow, HTML5/Pages y revisión Beta.
- [ ] Validar editorialmente la afirmación de brillo del probador de línea antes de la fase final.""")
    beta = Path("documentos/gestion/Pruebas_Beta_Manual.md")
    append_once(beta, "### MAN-DOCX-WDP-M7-003", """### MAN-DOCX-WDP-M7-003 — figuras WDP en M7
- [ ] Confirmar tres assets y pies en 360/390/768/1366 px.
- [ ] Revisar legibilidad de los marcados de los relés.
- [ ] Verificar que la fotografía de brillo alto se entienda como referencia visual y no como medición cuantitativa.
- [ ] Confirmar navegación, HTML5, enlaces y ausencia de imágenes rotas.""")
    changelog = Path("documentos/gestion/CHANGESLOGS.md")
    append_once(changelog, "MAN-DOCX-WDP-M7-003", """## 2026-12-06 — integrar medios WDP con contexto OOXML en M7
- Se incorporan tres recursos originales de Parte II/III: relé de carcasa sellada, probador de línea con brillo alto y pareja de relés ProLink.
- Se conservan exclusiones justificadas de logotipos, formularios diligenciados, duplicados y figuras equivalentes de M3.
- Auditoría contextual y hashes: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.""")
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], check=True)
    subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], check=True)
    print("WDP M7 post-write refs:", [item["name"] for item in SOURCES if item["name"] in module.read_text(encoding="utf-8")])
    print("WDP M7 post-write assets:", [(item["name"], (images / item["name"]).exists(), (images / item["name"]).stat().st_size if (images / item["name"]).exists() else 0) for item in SOURCES])
    subprocess.run(["git", "add", "-f", "modulos/modulo7.html", "assets/images/m7_rele_carcasa_sellada.png", "assets/images/m7_probador_linea_brillo_alto.png", "assets/images/m7_reles_prolink_12v_24v.png", "documentos/gestion/Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md", "documentos/gestion/checkpoint.md", "documentos/gestion/Tareas_activas_36.md", "documentos/gestion/Pruebas_Beta_Manual.md", "documentos/gestion/CHANGESLOGS.md"], check=True)
    status = subprocess.check_output(["git", "status", "--short"], text=True)
    diff_stat = subprocess.check_output(["git", "diff", "--cached", "--stat"], text=True)
    print("WDP M7 git status:", status)
    print("WDP M7 staged diff:", diff_stat)
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
        if missing_refs or missing_assets:
            raise SystemExit("BLOCKING: se detectaron medios WDP ausentes, pero git no registró cambios tras la integración")
        print("WDP M7 already integrated; no changes.")
        return
    subprocess.run(["git", "commit", "-m", "feat(manual): integrar medios WDP de relés y prueba eléctrica en M7"], check=True)
    result = subprocess.run(["git", "push", "origin", "HEAD:refs/heads/" + os.environ["GITHUB_REF_NAME"]], check=False)
    if result.returncode:
        raise SystemExit("BLOCKING: push fast-forward WDP/M7 rechazado; repetir workflow desde el HEAD remoto actual")
    print("PASS: tres recursos WDP contextualizados integrados en M7.")

if __name__ == "__main__":
    main()
