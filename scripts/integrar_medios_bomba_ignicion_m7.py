from pathlib import Path
from PIL import Image
import hashlib, shutil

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

SOURCE_MEDIA = [
    ("image1.jpg", "m7_push_start_signal_unica.jpg", "3e42f84de354fd57d0c582bac62b89402aa45defd9053df7f32b6a4511e78031"),
    ("image2.jpeg", "m7_push_start_signal_doble.jpeg", "16027cbf16674b47f57aafc9c1f3cdfcecfe7d9e35df1890a9db7ee534b94901"),
    ("image3.jpeg", "m7_push_start_signal_positiva.jpeg", "80a24333f20de624a6002ae837539228b26829bc74cc34744fa46b87b7c6552b"),
    ("image4.png", "m7_rele_interfaz_senal_positiva.png", "963d323ff3543031f1d8010e8cf439f649231265956a5a94ad2e549f75f93525"),
    ("image5.png", "m7_bomba_fusible_diagrama_manual.png", "ef292ea7ef97b9e1fd08a4105905e16cb6bdbc2007fa20f0b071d173eaee554b"),
    ("image6.png", "m7_bomba_fusible_referencia_caja.png", "21ad0b661a98668812d5ebcf6c46530955c15b3d1bca29ee9beb62956f86b7c6"),
    ("image7.png", "m7_bomba_fusible_diagrama.png", "f2e350cab38fc65b554965a0ccc007d29ba2aab5aca1abf8249e1db938bbfd29"),
    ("image8.jpeg", "m7_bomba_fusible_parte_posterior.jpeg", "f6896c91b8224a4e9dad924b1c06cd9944c7d08ac5ff46747bdedf1c72f420f5"),
    ("image9.jpg", "m7_bomba_cableado_baic_x55.jpg", "e854fc713aba814a4adb69541dfdaa56f63603bcae19f1fc395db1472e2bf780"),
    ("image10.png", "m7_bomba_tradicional_video_qr.png", "12a4bfbdf13946ebc4a16c73f81d3701da10bf319928144db7ed58324048f8aa"),
    ("image11.png", "m7_bomba_ignicion_video_qr.png", "53c4ab90801f06268ea3135f47d48e747a2f8f1304951328561e9bdf69ed6599"),
    ("image12.png", "m7_bomba_temporizada_video_qr.png", "dd9d6f3e71a6e8eeae06652d1fb1ed0fc4b977d6468a1c25b2e7cc74b55fbd13"),
    ("image13.png", "m7_bloqueo_seguros_iconos.png", "b01100d5f330dd39faa5d6d8d5f0161bd9ca431b57fc84a08a67941ca664dbc0"),
    ("image18.png", "m7_rele_ignicion_bobina_diagrama.png", "638dc3f0bc29da9657ae0ad9d51b3ba876c717b53a232910653db0d2958ca0f5"),
    ("image19.png", "m7_ford_territory_hibrido_bobina_corte.png", "102e9c3e3dfdff8f4272a4ceb511c6e209b5060ede2738da475216e4d0e82a01"),
    ("image20.jpg", "m7_bcm_toyota_tacoma.jpg", "716748436f3c2b02d9b49a05486b695aaf1567cd9877bd5832dcba38a0cecf39"),
    ("image21.jpg", "m7_bcm_buick_envision.jpg", "06fc7b415e610d7a12e39e6208d4544cbabdd1de300135f7f8db318fd97ce37b"),
    ("image22.png", "m7_bloqueo_arranque_cable_mecanico.png", "394f7477aab0f0a3f5e145ed0f5fb0e8651d1bfae5566f6b7a7fdb444e02e1d5"),
    ("image23.png", "m7_bloqueo_arranque_rele_start.png", "378c318e908893b41aa7d0d67c1bcf9bfc765c2ca4ae39348f32f46df7c2fa72"),
    ("image24.png", "m7_advertencia_circuito.png", "8686e3e432836d3320ff03d77097b2701098623462498aa72378a1f4d0bd853f"),
    ("image25.png", "m7_moto_ignicion_fusilera.png", "1aadaaaa8be6384affb328a7997808741e2a3506e84829e07828bfbbf6c1691f"),
    ("image26.png", "m7_moto_kill_switch_mando.png", "ed65a358f82853ced1a1f07c3f3ae45d64b149251de52b1d0a61cd22a0ad2b8e"),
    ("image27.png", "m7_moto_kill_switch_cables.png", "60d7da1dec666a2031ceedeb4da916d4e4257c91901fee0481729e9a3770c3cd"),
    ("image28.png", "m7_moto_kill_switch_arnes.png", "7b4845b4cb94de29db418f375cda3a29e48f4889fd1bbab9b62b76cb1d6b059f"),
    ("image29.png", "m7_moto_kill_switch_video_qr.png", "2b255c6cd7fa59c2b314efb41be449b9f61d56c749b9bfaafacf654ab77f03a8"),
    ("image30.jpg", "m7_moto_cdi_senal_apagado.jpg", "c17583da391be8e99a2dca23f39fcf5bec8f4fba83a75635507614ec5a3b7bcd"),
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
    for source_name, target_name, expected_sha in SOURCE_MEDIA:
        source = SOURCE / source_name
        if not source.is_file():
            raise SystemExit(f"Falta medio original: {source}")
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        if digest != expected_sha:
            raise SystemExit(f"Hash fuente incorrecto para {source_name}: {digest}")
        target = ASSETS / target_name
        if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() != expected_sha:
            raise SystemExit(f"El asset existente difiere del original: {target_name}")
        if not target.exists():
            shutil.copy2(source, target)
        with Image.open(target) as im:
            im.verify()
        print(f"Original preservado: {target_name}; sha256={expected_sha}")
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
    for _, target_name, _ in SOURCE_MEDIA:
        if target_name not in html:
            raise SystemExit(f"Falta referencia HTML del medio fuente: {target_name}")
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
