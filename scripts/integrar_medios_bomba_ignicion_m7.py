from pathlib import Path
from PIL import Image
import hashlib

SOURCE = Path("extraccion/Manual Borrador_parte V.docx_media")
ASSETS = Path("assets/images")
HTML = Path("modulos/modulo7.html")
ITEMS = [
    ("image15.png", "ford-territory-2025-rele-encendido-ry02.webp",
     "Tabla Ford Territory 2025: RY02 figura como relé de encendido n.º 1."),
    ("image16.png", "ford-territory-2025-fusible-encendido-f29.webp",
     "Ford Territory 2025: F29 de 10 A figura como fusible principal de encendido bajo el capó."),
    ("image31.png", "honda-africa-twin-2022-fusible-bomba-combustible.webp",
     "Honda Africa Twin 2022: la fusilera identifica FUEL PUMP de 10 A; referencia exclusiva de este modelo y año."),
    ("image17.png", "ford-territory-2025-fusilera-fisica.webp",
     "Ford Territory 2025: fotografía física de la caja de fusibles y relés, con señalamiento original."),
]
def figure(name, alt, caption):
    return ('\n       <figure class="img-container m7-source-figure">'
            f'<img src="../assets/images/{name}" alt="{alt}" loading="lazy" decoding="async">'
            f'<figcaption>{caption}</figcaption></figure>\n')
def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    if not SOURCE.is_dir():
        raise SystemExit(f"Extracción DOCX no encontrada: {SOURCE}")
    for source_name, target_name, _ in ITEMS:
        source = SOURCE / source_name
        if not source.is_file():
            raise SystemExit(f"Falta medio original: {source}")
        with Image.open(source) as im:
            im.verify()
        with Image.open(source) as im:
            im.convert("RGB").save(ASSETS / target_name, "WEBP", quality=90, method=6)
        if (ASSETS / target_name).stat().st_size < 1000:
            raise SystemExit(f"Conversión inválida: {target_name}")
    html = HTML.read_text(encoding="utf-8")
    if ITEMS[0][1] not in html:
        anchor = "Estas referencias pertenecen exclusivamente al ejemplo documentado y deben cotejarse con el manual OEM de la unidad exacta.</p>"
        if anchor not in html:
            raise SystemExit("No se encontró el párrafo documental Ford en M7.")
        html = html.replace(anchor, anchor + figure(ITEMS[0][1],
            "Tabla Ford Territory 2025 con RY02 señalado como relé de encendido n.º 1.", ITEMS[0][2]) +
            figure(ITEMS[1][1],
            "Tabla y esquema Ford Territory 2025 con F29 de 10 A señalado como fusible principal de encendido.", ITEMS[1][2]), 1)
        pending = "tienen procedencia y contexto identificados; su publicación queda pendiente de incorporar los binarios y validar su presentación."
        html = html.replace(pending, "tienen procedencia y contexto identificados y se integran en esta sección con sus pies y referencias específicas.")
        honda_anchor = "no debe trasladarse a otras motocicletas.</li>"
        if honda_anchor not in html:
            raise SystemExit("No se encontró el cierre del ejemplo Honda EFI.")
        html = html.replace(honda_anchor, "no debe trasladarse a otras motocicletas." +
            figure(ITEMS[2][1], "Caja de fusibles Honda Africa Twin 2022 con FUEL PUMP de 10 A señalado.", ITEMS[2][2]) + "</li>", 1)
        HTML.write_text(html, encoding="utf-8")
    if ITEMS[3][1] not in html:
        anchor = "<figure class=\"img-container m7-source-figure\"><img src=\"../assets/images/ford-territory-2025-fusible-encendido-f29.webp\" alt=\"Tabla y esquema Ford Territory 2025 con F29 de 10 A señalado como fusible principal de encendido.\" loading=\"lazy\" decoding=\"async\"><figcaption>Ford Territory 2025: F29 de 10 A figura como fusible principal de encendido bajo el capó.</figcaption></figure>" + chr(10) + '<div class="procedure-steps m7-lookup-walkthrough">'
        if anchor not in html:
            raise SystemExit("No se encontró la figura F29 seguida de la guía de lectura para insertar la fotografía física Ford.")
        replacement = anchor.replace(chr(10) + '<div class="procedure-steps m7-lookup-walkthrough">',
            figure(ITEMS[3][1],
                "Fotografía física de la caja de fusibles y relés del Ford Territory 2025, con señalamiento original.",
                ITEMS[3][2]) + chr(10) + '<div class="procedure-steps m7-lookup-walkthrough">')
        html = html.replace(anchor, replacement, 1)
        HTML.write_text(html, encoding="utf-8")
    css = Path("assets/css/style.css")
    styles = css.read_text(encoding="utf-8")
    rule = ".m7-source-figure{max-width:100%;padding:10px;border:1px solid var(--border);border-radius:8px;background:var(--surface)}.m7-source-figure img{display:block;width:100%;height:auto;max-height:75vh;object-fit:contain;margin:0 auto}.m7-source-figure figcaption{margin:8px 0 0;color:var(--text-secondary);font-size:.88rem;line-height:1.5;text-align:left}"
    if ".m7-source-figure{" not in styles:
        css.write_text(styles + "\n\n/* MAN-MEDIA-FUEL-IGNITION-001: figuras OEM M7 responsive. */\n" + rule + "\n", encoding="utf-8")
    tasks = Path("documentos/gestion/Tareas_activas.md")
    tasks.write_text(tasks.read_text(encoding="utf-8") + """
\n\n### MAN-MEDIA-FUEL-IGNITION-001 — binarios integrados
- **Estado:** medios integrados en M7; verificación visual Beta pendiente.
- Publicadas desde el DOCX original image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A), convertidas a WebP sin recrear su contenido.
- M7 incorpora contexto, texto alternativo, pies de figura, carga diferida y ajuste proporcional responsive. image17 permanece excluida.
- Próximo: revisión visual en móvil/escritorio y continuar cotejo de Partes IV–VI.
""", encoding="utf-8")
    beta = Path("documentos/gestion/Pruebas_Beta_Manual.md")
    b = beta.read_text(encoding="utf-8")
    b = b.replace("- [ ] Integrar image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A) desde los medios originales, sin recreación.",
                  "- [x] Integrar image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A) desde los medios originales, sin recreación.")
    beta.write_text(b, encoding="utf-8")
    cp = Path("documentos/gestion/checkpoint.md")
    cp.write_text(cp.read_text(encoding="utf-8") + """
\n\n## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.
""", encoding="utf-8")
    changelog = Path("documentos/gestion/CHANGESLOGS.md")
    if changelog.exists():
        changelog.write_text(changelog.read_text(encoding="utf-8") + """
\n\n## 2026-12-05 — M7: figuras originales de bomba e ignición
- Integradas tres figuras originales de Manual Borrador_parte V.docx (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP).
- Añadidos pies, texto alternativo y presentación responsive; image17 permanece pendiente de correspondencia.
""", encoding="utf-8")
    print("M7 source figures integrated.")
    for _, name, _ in ITEMS:
        p = ASSETS / name
        print(f"{p}: {p.stat().st_size} bytes; sha256={hashlib.sha256(p.read_bytes()).hexdigest()}")
if __name__ == "__main__":
    main()
