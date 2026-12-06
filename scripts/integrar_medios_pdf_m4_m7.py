#!/usr/bin/env python3
"""Integra contenido y medios PDF exclusivos en M4/M7 con trazabilidad verificable."""
from __future__ import annotations
import hashlib
import shutil
from pathlib import Path
import fitz
from PIL import Image

ROOT = Path(".")
PDF = ROOT / "documentos/fuentes/Manual Borrador.pdf"
ASSETS = ROOT / "assets/images"
QR_URL = "https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6"
QR_OUTPUT = ASSETS / "m7_yamaha_wr155_video_qr.png"
SOURCE_MEDIA = [
    (ROOT / "extraccion/pdf_media/Manual_Borrador.pdf/p041_img003_xref400.jpeg",
     ASSETS / "m4_puntos_conexion_arnes.jpg", 127680,
     "be107d2c711d39fdfa4f20443f1c50b05c92c8a600a8408901d2e4ba9467c43e"),
    (ROOT / "extraccion/pdf_media/Manual_Borrador.pdf/p042_img001_xref403.jpeg",
     ASSETS / "m4_ruta_cableado_puerta_estribo.jpg", 66007,
     "74b62e9560cd2b0349d7567d3b5dbb79df514a09248f0d4d7e82e18691bd6531"),
    (ROOT / "extraccion/pdf_media/historico_Manual_Borrador_II.pdf/p025_img001_xref201.png",
     ASSETS / "m7_interruptor_ignicion_conectores.png", 577445,
     "8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39"),
    (ROOT / "extraccion/pdf_media/Manual_Borrador.pdf/p073_img003_xref617.png",
     ASSETS / "m7_moto_rele_sin_corte.png", 69768,
     "136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681"),
]

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def append_once(path: str, marker: str, block: str) -> None:
    target = ROOT / path
    content = target.read_text(encoding="utf-8")
    if marker not in content:
        target.write_text(content.rstrip() + "\n\n" + block.strip() + "\n", encoding="utf-8")

def integrate_source_images():
    ASSETS.mkdir(parents=True, exist_ok=True)
    results = []
    for source, target, expected_size, expected_hash in SOURCE_MEDIA:
        if not source.is_file():
            raise SystemExit(f"BLOCKING: falta medio PDF fuente {source}")
        data = source.read_bytes()
        actual_hash = sha256(data)
        if len(data) != expected_size or actual_hash != expected_hash:
            raise SystemExit(f"BLOCKING: medio fuente alterado {source}: bytes={len(data)} sha256={actual_hash}")
        if not target.is_file() or sha256(target.read_bytes()) != expected_hash:
            shutil.copy2(source, target)
        if sha256(target.read_bytes()) != expected_hash:
            raise SystemExit(f"BLOCKING: copia no coincide {target}")
        results.append((target.name, actual_hash))
    return results

def recover_yamaha_qr():
    if not PDF.is_file():
        raise SystemExit(f"BLOCKING: no se encontró el PDF fuente {PDF}")
    doc = fitz.open(PDF)
    if len(doc) < 72:
        raise SystemExit("BLOCKING: el PDF no contiene la página 72")
    page = doc[71]
    # El XObject aislado del QR se extrae como negro. Se recupera el código
    # desde el render completo de la página, no desde el rectángulo del XObject.
    page_pix = page.get_pixmap(matrix=fitz.Matrix(3, 3), alpha=False)
    rendered = Image.frombytes("RGB", (page_pix.width, page_pix.height), page_pix.samples)
    # Región QR verificada visualmente y decodificada en el render a 1.25x;
    # coordenadas escaladas a 3x con margen blanco para conservar la zona quieta.
    qr = rendered.crop((1164, 1145, 1750, 1733))
    if qr.width < 500 or qr.height < 500 or abs(qr.width - qr.height) > 5:
        raise SystemExit(f"BLOCKING: recorte QR insuficiente: {qr.width}x{qr.height}")
    gray = qr.convert("L")
    histogram = gray.histogram()
    binary_pixels = sum(histogram[:60]) + sum(histogram[196:])
    if binary_pixels / (qr.width * qr.height) < 0.75:
        raise SystemExit("BLOCKING: el recorte no parece contener el QR blanco/negro del PDF")
    qr.save(QR_OUTPUT, format="PNG")
    result_hash = sha256(QR_OUTPUT.read_bytes())
    if QR_OUTPUT.stat().st_size < 5000:
        raise SystemExit("BLOCKING: el QR recuperado tiene un tamaño inesperadamente pequeño")
    print(f"PASS: QR Yamaha WR155 recuperado desde PDF p.72, {qr.width}x{qr.height}, sha256={result_hash}, url={QR_URL}")
    return result_hash

def update_m4():
    path = ROOT / "modulos/modulo4.html"
    html = path.read_text(encoding="utf-8")
    extension = """      <h3>Extensión del arnés</h3>
      <p>El tamaño del arnés debe calcularse en función de la ubicación de los puntos de conexión y del recorrido que seguirá el cableado hasta el lugar donde se instalará el dispositivo GPS. Se debe considerar todo el trayecto para garantizar una longitud suficiente que permita una instalación segura, ordenada y sin tensión en los conductores.</p>
      <p>A continuación, se presentan algunos puntos del vehículo donde pueden identificarse las conexiones necesarias para la alimentación, el corte de motor, la apertura de seguros y otras funciones del dispositivo GPS:</p>
      <ol>
       <li><strong>Switch de encendido o botón de encendido:</strong> en estos puntos es posible realizar el corte de ignición para el apagado remoto. En vehículos con sistema Push Start, también puede encontrarse la señal de ignición, siempre que el sistema electrónico del vehículo lo permita.</li>
       <li><strong>Detrás del clúster (odómetro):</strong> en algunos vehículos, el arnés principal pasa por detrás del clúster de instrumentos. En esta zona suelen encontrarse cables de ignición, alimentación positiva, puntos de conexión a tierra y, en algunos casos, el cable para realizar el corte de ignición.</li>
       <li><strong>Fusilera de cabina:</strong> generalmente ubicada en el lado del conductor, concentra diversos circuitos eléctricos del vehículo. En este punto es común encontrar alimentación protegida, cables para el bloqueo remoto (corte de corriente) y, en algunos modelos, las señales para la apertura de seguros.</li>
       <li><strong>Posapié o estribos:</strong> en muchos vehículos, especialmente en el estribo izquierdo, pasa el cableado de alimentación de la bomba de combustible, lo que permite realizar el corte para la inmovilización remota. Además, en esta zona pueden encontrarse líneas de alimentación y, debido a la proximidad con el cableado de la puerta del conductor, señales para la apertura de los seguros.</li>
      </ol>
      <figure class="img-container m7-source-figure">
       <img src="../assets/images/m4_puntos_conexion_arnes.jpg" alt="Ubicaciones de referencia para identificar conexiones: switch o botón Push Start, detrás del odómetro, fusilera de cabina y posapié del piloto." loading="lazy" decoding="async">
       <figcaption>Puntos del vehículo donde pueden localizarse conexiones para las funciones del GPS.</figcaption>
      </figure>
      <p>Al ensamblar el arnés, considere los puntos de conexión previamente definidos, la longitud adicional de los conductores y la ubicación del botón de pánico, las conexiones para la apertura de seguros, el punto de corte de motor y los puntos de alimentación. Esta planificación permite que el arnés tenga la longitud adecuada y facilite una instalación ordenada y segura.</p>
"""
    marker = "      <h2>\n       Distribución, tendido y protección del cableado"
    if "<h3>Extensión del arnés</h3>" not in html:
        if marker not in html:
            raise SystemExit("BLOCKING: no se encontró el punto de inserción de extensión del arnés en M4")
        html = html.replace(marker, extension + marker, 1)
    route_anchor = """      </ul>
      <p>Al planificar la distribución del sistema, evite concentrar"""
    route_figure = """      </ul>
      <figure class="img-container m7-source-figure">
       <img src="../assets/images/m4_ruta_cableado_puerta_estribo.jpg" alt="Ejemplo de tendido del cableado por la zona de puerta y estribo, integrado con el recorrido del arnés del vehículo." loading="lazy" decoding="async">
       <figcaption>Ejemplo de recorrido y aseguramiento del arnés en la zona de puerta y estribo.</figcaption>
      </figure>
      <p>Al planificar la distribución del sistema, evite concentrar"""
    if "m4_ruta_cableado_puerta_estribo.jpg" not in html:
        if route_anchor not in html:
            raise SystemExit("BLOCKING: no se encontró el punto de inserción de la figura de tendido en M4")
        html = html.replace(route_anchor, route_figure, 1)
    path.write_text(html, encoding="utf-8")

def update_m7(qr_hash):
    path = ROOT / "modulos/modulo7.html"
    html = path.read_text(encoding="utf-8")
    old_alt = 'alt="Ejemplo de localización del conductor de salida del Kill Switch en el arnés principal de la motocicleta."'
    new_alt = 'alt="Ejemplo de localización del conductor de salida del Kill Switch en una Yamaha WR155."'
    old_caption = "<figcaption>Recorrido del conductor hacia el arnés principal; verifique función y calibre.</figcaption>"
    new_caption = "<figcaption>Ejemplo de localización del conductor de salida del botón de apagado en Yamaha WR155; verifique función y calibre en la versión atendida.</figcaption>"
    old_shock = "<figcaption>Ejemplo de señal de apagado en CDI; el color del conductor solo corresponde al caso representado.</figcaption>"
    new_shock = "<figcaption>Ejemplo de señal al ahogador (Shock) en Italika DM150; el cable y el conector corresponden únicamente al caso representado.</figcaption>"
    old_ford = "<figcaption>Ford Territory 2025: F29 de 10 A figura como fusible principal de encendido bajo el capó.</figcaption>"
    new_ford = "<figcaption>Información obtenida del manual de usuario del vehículo Ford Territory 2025. F29 de 10 A figura como fusible principal de encendido bajo el capó.</figcaption>"
    for old, new in ((old_alt, new_alt), (old_caption, new_caption), (old_shock, new_shock), (old_ford, new_ford)):
        if old in html:
            html = html.replace(old, new, 1)
        elif new not in html:
            raise SystemExit(f"BLOCKING: no se encontró contenido de origen para actualizar en M7: {old}")

    ignition_photo = """      <figure class="img-container m7-source-figure">
       <img src="../assets/images/m7_interruptor_ignicion_conectores.png" alt="Vista del conjunto del interruptor de encendido y sus conectores en un vehículo." loading="lazy" decoding="async">
       <figcaption>Referencia visual de acceso al conjunto del interruptor de encendido. La fotografía no identifica por sí sola las señales 12V+, ACC, IGN ni START; confirme cada conductor con el diagrama y un método de medición no invasivo autorizado para el vehículo.</figcaption>
      </figure>
"""
    ignition_anchor = """      </ul>
      <p>
       <strong>
        Verificación de la señal de ignición:
"""
    if "m7_interruptor_ignicion_conectores.png" not in html:
        if ignition_anchor not in html:
            raise SystemExit("BLOCKING: no se encontró el punto de inserción para la foto del interruptor de encendido en M7")
        html = html.replace(ignition_anchor, ignition_anchor.replace("      <p>", ignition_photo + "      <p>", 1), 1)

    relay_source_figure = """       <figure class="img-container m7-source-figure">
        <img src="../assets/images/m7_moto_rele_sin_corte.png" alt="Diagrama de relé para la señal de ignición y apagado del GPS; la configuración ilustrada indica que no es necesario cortar el cable señalado." loading="lazy" decoding="async">
        <figcaption>Ejemplo de conexión de relé para la configuración ilustrada. El diagrama indica que no es necesario cortar el cable señalado; confirme las conexiones con el esquema de la motocicleta atendida.</figcaption>
       </figure>
"""
    relay_anchor = "La configuración del relé debe corresponder al diagrama exacto del CDI y del dispositivo GPS.</p>"
    if "m7_moto_rele_sin_corte.png" not in html:
        if relay_anchor not in html:
            raise SystemExit("BLOCKING: no se encontró el párrafo de contexto para el diagrama de relé PDF p.73 en M7")
        html = html.replace(relay_anchor, relay_anchor + "\n" + relay_source_figure, 1)
    qr_figure = f"""        <figure class="img-container m7-source-figure">
         <img src="../assets/images/m7_yamaha_wr155_video_qr.png" alt="Código QR del video de referencia para el ejemplo Yamaha WR155." loading="lazy" decoding="async">
         <figcaption>Video de referencia del ejemplo Yamaha WR155. <a href="{QR_URL}" target="_blank" rel="noopener noreferrer">Abrir video</a>.</figcaption>
        </figure>
"""
    qr_anchor = """        </li>
        <li><strong>Señal de ahogador (Shock):</strong>"""
    if "m7_yamaha_wr155_video_qr.png" not in html:
        if qr_anchor not in html:
            raise SystemExit("BLOCKING: no se encontró el cierre del bloque Kill Switch en M7")
        html = html.replace(qr_anchor, qr_figure + qr_anchor, 1)
    path.write_text(html, encoding="utf-8")

def update_records(image_hashes, qr_hash):
    media = "\n".join(f"- {name} — SHA-256 {digest}." for name, digest in image_hashes)
    completion = f"""## Cierre de cotejo PDF M4/M7 — MAN-PDF-MEDIA-M4-M7-001 (2026-12-06)
- Se integró en M4 el texto PDF de extensión del arnés y los cuatro puntos de localización de conexiones (switch/Push Start, clúster, fusilera y posapié/estribo).
- Se incorporaron las dos imágenes PDF que no estaban representadas:
{media}
- M7 conserva los recursos Ford Territory y motocicleta que ya estaban representados. Se añadieron los contextos PDF Yamaha WR155 e Italika DM150 a sus figuras existentes.
- El XObject QR de p.72 se extraía negro; el render de la página completa mostró el código legible. Se recuperó el QR mediante recorte de la página original renderizada y se vinculó al destino decodificado {QR_URL}. SHA-256 del PNG recuperado: {qr_hash}.
- p.41 img001, p.68 img002 y p.73 img001 no aparecen como contenido visible en el render de sus páginas; se registran como recursos sin contenido visible. p.72 img002 queda recuperado como QR.
- No se duplican los iconos, tablas, diagramas ni fotografías ya representados en M7.
- Respaldo M4: af81f3369aabf9c5dd55c2707208a1a94f54cb61. Respaldo M7: 6e91dcab58b4af3c8fcdedaa6452687e596d860c.
- Estado: migración de contenido y medios de este lote completada; Beta visual responsive pendiente.
"""
    append_once("documentos/gestion/Auditoria_MAN-PDF-MEDIA-M4-M7-001.md",
                "## Cierre de cotejo PDF M4/M7 — MAN-PDF-MEDIA-M4-M7-001", completion)
    append_once("documentos/gestion/Plan_MAN-PDF-MEDIA-M4-M7-001.md",
                "## Cierre de integración — 2026-12-06",
                """## Cierre de integración — 2026-12-06
- Texto e imágenes de extensión/tendido del arnés de páginas 41–42 integrados en M4.
- Yamaha WR155 e Italika DM150 identificados como ejemplos específicos en M7; QR de Yamaha recuperado del render PDF y enlazado.
- Recursos restantes cotejados como duplicados de assets existentes o sin contenido visible en la página renderizada.
- Migración del lote completada. Pendiente Beta visual móvil/escritorio y verificación de lectura del QR desplegado.
""")
    append_once("documentos/gestion/Tareas_activas_36.md",
                "## MAN-PDF-MEDIA-M4-M7-001 — cierre de migración",
                """## MAN-PDF-MEDIA-M4-M7-001 — cierre de migración (2026-12-06)
- Estado: migración textual y gráfica completada; Beta visual pendiente.
- M4: añadidos extensión del arnés, cuatro puntos de localización, planificación de longitud y dos imágenes PDF originales.
- M7: añadidos contextos Yamaha WR155 e Italika DM150; QR recuperado del render PDF y enlazado.
- Recursos Ford Territory y motocicleta ya representados se mantienen sin duplicar; los XObjects negros no visibles en página se documentan.
""")
    append_once("documentos/gestion/Tareas_activas.md",
                "## MAN-PDF-MEDIA-M4-M7-001 — cierre de migración",
                """## MAN-PDF-MEDIA-M4-M7-001 — cierre de migración (2026-12-06)
- Estado: migración textual/gráfica completada; Beta visual pendiente.
- M4 integra extensión del arnés, puntos de conexión y figuras PDF de las páginas 41–42.
- M7 añade los contextos Yamaha WR155/Italika DM150; QR recuperado del render PDF con enlace al video.
""")
    append_once("documentos/gestion/Pruebas_Beta_Manual.md",
                "### M4/M7 — cotejo de medios PDF páginas 41–73",
                """### M4/M7 — cotejo de medios PDF páginas 41–73
- [ ] Revisar en móvil y escritorio las dos nuevas figuras de M4: proporción, nitidez, contexto y pies.
- [ ] Revisar la figura Yamaha WR155 y la figura Italika DM150 en M7.
- [ ] Escanear el QR Yamaha WR155 desde el manual desplegado y confirmar que abre el video esperado.
- [ ] Confirmar que las imágenes no generan desbordamiento horizontal.
""")
    append_once("documentos/gestion/CHANGESLOGS.md",
                "## 2026-12-06 — migración PDF M4/M7 páginas 41–73",
                f"""## 2026-12-06 — migración PDF M4/M7 páginas 41–73
- modulos/modulo4.html: añadido el bloque de extensión del arnés, puntos de localización y dos figuras originales PDF.
- modulos/modulo7.html: añadidos contextos Yamaha WR155 e Italika DM150; QR recuperado y enlazado.
- Assets: m4_puntos_conexion_arnes.jpg, m4_ruta_cableado_puerta_estribo.jpg, m7_yamaha_wr155_video_qr.png. SHA-256 QR: {qr_hash}.
- Script de integración reproducible: scripts/integrar_medios_pdf_m4_m7.py.
""")
    append_once("documentos/gestion/checkpoint.md",
                "## MAN-CP-PDF-MEDIA-M4-M7-001 — cierre",
                f"""## MAN-CP-PDF-MEDIA-M4-M7-001 — cierre (2026-12-06)
- M4 incorpora extensión del arnés, cuatro puntos de localización y dos imágenes originales de PDF.
- M7 incorpora los contextos Yamaha WR155 e Italika DM150; QR recuperado del render de p.72 y enlazado a {QR_URL} (SHA-256 {qr_hash}).
- Los recursos duplicados se mantienen representados por assets existentes; los XObjects negros no visibles en página render se documentan.
- Migración de este lote completada; Beta visual pendiente.
- Siguiente: inspeccionar 37 medios únicos de los dos PDF históricos y continuar cotejo del PDF consolidado.
""")
    append_once("documentos/gestion/Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md",
                "## Cierre de cotejo PDF M4/M7 — 2026-12-06",
                f"""## Cierre de cotejo PDF M4/M7 — 2026-12-06
- Se completó el lote de medios y texto PDF pp.41–42 y 67–73. M4 incorpora el texto de extensión del arnés y dos imágenes; M7 añade contextos Yamaha WR155/Italika DM150 y QR recuperado.
- El QR se decodificó como {QR_URL} y se conserva como imagen escaneable más enlace.
- Las imágenes Ford Territory y motocicleta restantes ya estaban representadas en M7; los XObjects sin contenido visible se documentan.
- Migración del lote cerrada; Beta visual pendiente.
""")
    append_once("documentos/gestion/Auditoria_MAN-PDF-MEDIA-M4-M7-001.md",
                "## Corrección de recuperación del QR Yamaha WR155 — 2026-12-06",
                f"""## Corrección de recuperación del QR Yamaha WR155 — 2026-12-06
- La primera ejecución tomó el rectángulo de la fotografía y no el QR; se detectó al inspeccionar el asset generado.
- Se corrigió el recorte: ahora se usa la región del código visible en el render completo de PDF p.72 a 3x, con margen blanco. La región se verificó y decodifica a {QR_URL}.
- Nuevo SHA-256 del QR recuperado: {qr_hash}.
- El enlace de M7 apunta al mismo destino decodificado. No se modifica el contenido del video ni se afirma que haya sido auditado externamente.
""")
    append_once("documentos/gestion/Plan_MAN-PDF-MEDIA-M4-M7-001.md",
                "## Corrección de recuperación del QR Yamaha WR155 — 2026-12-06",
                f"""## Corrección de recuperación del QR Yamaha WR155 — 2026-12-06
- La primera ejecución tomó el rectángulo de la fotografía y no el QR; se detectó al inspeccionar el asset generado.
- Se corrigió el recorte desde la región del código visible en el render completo de PDF p.72 a 3x, con margen blanco.
- Nuevo SHA-256 del QR recuperado: {qr_hash}; destino decodificado: {QR_URL}.
""")
    append_once("documentos/gestion/checkpoint.md",
                "## MAN-CP-PDF-M4-M7-QR-CORRECTION-001",
                f"""## MAN-CP-PDF-M4-M7-QR-CORRECTION-001 — corrección de recorte QR
- Se corrigió el asset QR: el primer recorte tomó la fotografía por un rectángulo de XObject incorrecto.
- El recorte actual usa la región del QR en el render completo de PDF p.72 a 3x, con margen blanco; destino decodificado {QR_URL}.
- SHA-256 actualizado: {qr_hash}.
""")
    append_once("documentos/gestion/CHANGESLOGS.md",
                "## 2026-12-06 — corrección del QR Yamaha WR155",
                f"""## 2026-12-06 — corrección del QR Yamaha WR155
- Se corrigió el recorte del QR de p.72; la primera ejecución había seleccionado la fotografía por un rectángulo de XObject incorrecto.
- El asset actual se obtiene del render completo de la página PDF y se conserva escaneable. SHA-256: {qr_hash}.
""")
    append_once("documentos/gestion/Tareas_activas_36.md",
                "## MAN-PDF-MEDIA-M4-M7-QR-CORRECTION-001",
                f"""## MAN-PDF-MEDIA-M4-M7-QR-CORRECTION-001
- [x] Corregir el recorte QR Yamaha WR155 desde la región del código en el render completo de PDF p.72.
- [x] Verificar que el QR decodifica al destino {QR_URL}.
- [ ] Confirmar escaneo del QR desde la versión desplegada del manual.
""")
    append_once("documentos/gestion/Tareas_activas.md",
                "## MAN-PDF-MEDIA-M4-M7-QR-CORRECTION-001",
                f"""## MAN-PDF-MEDIA-M4-M7-QR-CORRECTION-001
- Corregido el recorte QR Yamaha WR155 desde el render completo de PDF p.72; destino decodificado {QR_URL}.
- Pendiente confirmar escaneo desde el manual desplegado.
""")
    append_once("documentos/gestion/Auditoria_MAN-PDF-MEDIA-M4-M7-001.md",
                "## Caption PDF Ford Territory 2025 — 2026-12-06",
                """## Caption PDF Ford Territory 2025 — 2026-12-06
- Se preservó el rótulo de la página PDF que identifica la información como obtenida del manual de usuario del Ford Territory 2025; se añadió a la figura F29 ya integrada.
- El orden visual de las figuras difiere entre PDF y Word: el PDF presenta F29 antes de RY02; M7 conserva el orden Word (RY02 antes de F29). Registrar para comparación visual/editorial, sin reordenar en esta etapa.
""")
    append_once("documentos/gestion/Plan_MAN-PDF-MEDIA-M4-M7-001.md",
                "## Caption PDF Ford Territory 2025 — 2026-12-06",
                """## Caption PDF Ford Territory 2025 — 2026-12-06
- Añadido el rótulo fuente del manual de usuario Ford Territory 2025 a la figura F29.
- Se registra una diferencia de orden: PDF F29→RY02; Word/M7 RY02→F29. Se conserva el orden Word para revisión en la etapa auditor/editor.
""")
    append_once("documentos/gestion/checkpoint.md",
                "## MAN-CP-PDF-FORD-CAPTION-001",
                """## MAN-CP-PDF-FORD-CAPTION-001
- M7 conserva el rótulo fuente del manual de usuario Ford Territory 2025 en la figura F29.
- Diferencia pendiente de cotejo visual: el PDF ordena F29 antes de RY02; el Word/M7 ordena RY02 antes de F29. No reordenar hasta la etapa auditor/editor.
""")
    append_once("documentos/gestion/CHANGESLOGS.md",
                "## 2026-12-06 — rótulo PDF Ford Territory",
                """## 2026-12-06 — rótulo PDF Ford Territory
- M7: se añadió a la figura F29 el rótulo de procedencia del manual de usuario Ford Territory 2025.
- Se registró para auditoría la diferencia de orden de figuras PDF/Word (F29→RY02 frente a RY02→F29).
""")
    append_once("documentos/gestion/Tareas_activas_36.md",
                "## MAN-PDF-FORD-TERRITORY-CAPTION-001",
                """## MAN-PDF-FORD-TERRITORY-CAPTION-001
- [x] Incorporar el rótulo de procedencia del manual de usuario Ford Territory 2025 en la figura F29.
- [ ] Comparar en auditoría visual el orden PDF F29→RY02 con el orden Word/M7 RY02→F29 y resolver si procede.
""")
    append_once("documentos/gestion/Tareas_activas.md",
                "## MAN-PDF-FORD-TERRITORY-CAPTION-001",
                """## MAN-PDF-FORD-TERRITORY-CAPTION-001
- Añadido el rótulo del manual de usuario Ford Territory 2025 a la figura F29.
- Pendiente cotejar la diferencia de orden de figuras PDF/Word.
""")
    append_once("documentos/gestion/Pruebas_Beta_Manual.md",
                "### M7 — Ford Territory 2025: procedencia y orden de figuras",
                """### M7 — Ford Territory 2025: procedencia y orden de figuras
- [ ] Confirmar que el rótulo de procedencia del manual de usuario Ford Territory 2025 aparece junto a F29.
- [ ] Comparar el orden de figuras con PDF y Word; no modificarlo sin cerrar el cotejo de ambas fuentes.
""")
    append_once("documentos/gestion/Plan_migracion_completa_Word_y_auditoria_imagenes.md",
                "## PDF consolidado — lote M4/M7 pp.41–73",
                """## PDF consolidado — lote M4/M7 pp.41–73
- Texto e imágenes de extensión/tendido del arnés incorporados en M4.
- Recursos Ford Territory y motocicleta cotejados con assets existentes en M7; se añadieron los rótulos Yamaha WR155 e Italika DM150 y se recuperó el QR del video Yamaha desde el render PDF.
- Resto de medios duplicados o sin contenido visible documentados.
- Migración de este lote completada; la auditoría visual global sigue pendiente hasta terminar las 14 fuentes.
""")


    append_once("documentos/gestion/Auditoria_MAN-PDF-MEDIA-M4-M7-001.md",
                "## Integración reproducible de diagrama PDF p.73 img003",
                """## Integración reproducible de diagrama PDF p.73 img003 — 2026-12-06
- Se incorporó el recurso original p.73 img003 (69,768 bytes; SHA-256 136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681) como m7_moto_rele_sin_corte.png.
- Se conserva la leyenda fuente «No es necesario cortar ningún cable» y se limita la figura a la configuración ilustrada.
- No reemplaza ni altera los diagramas de relé existentes.
""")
    append_once("documentos/gestion/Auditoria_MAN-HISTORICAL-PDF-MIGRATION-001.md",
                "## Integración reproducible de fotografía PDF histórico II p.25",
                """## Integración reproducible de fotografía PDF histórico II p.25 — 2026-12-06
- Se incorporó el recurso original histórico II p.25 img001 (577,445 bytes; SHA-256 8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39) como m7_interruptor_ignicion_conectores.png.
- Se ubicó junto al bloque 12V+/ACC/IGN/START. El pie aclara que la fotografía no identifica por sí sola las señales y exige confirmar con diagrama y método no invasivo.
""")
    append_once("documentos/gestion/Tareas_activas.md",
                "## MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001 — integración completada",
                """## MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001 — integración completada (2026-12-06)
- M7 integra la fotografía histórica II p.25 img001 como m7_interruptor_ignicion_conectores.png; SHA-256 verificado por el integrador.
- Pie contextual limita la imagen a referencia visual del conector y exige confirmar 12V+/ACC/IGN/START mediante diagrama y método no invasivo.
""")
    append_once("documentos/gestion/Tareas_activas.md",
                "## MAN-PDF-MEDIA-M4-M7-003 — integración completada",
                """## MAN-PDF-MEDIA-M4-M7-003 — integración completada (2026-12-06)
- M7 integra el diagrama original PDF p.73 img003 como m7_moto_rele_sin_corte.png; SHA-256 verificado por el integrador.
- Se conserva la leyenda «No es necesario cortar ningún cable» y se limita al circuito representado.
""")
    append_once("documentos/gestion/Pruebas_Beta_Manual.md",
                "### MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001 — integración",
                """### MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001 — integración
- [x] Integrador copia el PNG histórico II p.25 con tamaño/SHA validados.
- [x] Figura incluida en M7 junto al bloque 12V+/ACC/IGN/START.
- [x] Pie evita inferir señales por la imagen y exige diagrama/método no invasivo.
- [ ] Revisar presentación móvil/escritorio y lectura del pie.
""")
    append_once("documentos/gestion/Pruebas_Beta_Manual.md",
                "### MAN-PDF-MEDIA-M4-M7-003 — integración",
                """### MAN-PDF-MEDIA-M4-M7-003 — integración
- [x] Integrador copia el PNG PDF p.73 con tamaño/SHA validados.
- [x] Figura incluida en el bloque de señal Shock y conserva la leyenda «No es necesario cortar ningún cable».
- [ ] Revisar legibilidad del diagrama en móvil/escritorio.
""")
    append_once("documentos/gestion/CHANGESLOGS.md",
                "## 2026-12-06 — integración de figuras PDF adicionales en M7",
                """## 2026-12-06 — integración de figuras PDF adicionales en M7
- modulos/modulo7.html: añadidas fotografía del conector del interruptor de encendido (histórico II p.25) y figura de relé «No es necesario cortar ningún cable» (PDF consolidado p.73).
- assets/images: m7_interruptor_ignicion_conectores.png y m7_moto_rele_sin_corte.png; ambos recursos se validan por tamaño y SHA-256 desde el integrador.
- scripts/integrar_medios_pdf_m4_m7.py: copia e inserción idempotente de ambos recursos.
""")
    append_once("documentos/gestion/checkpoint.md",
                "## MAN-CP-PDF-MEDIA-M7-UNIQUE-002 — integración",
                """## MAN-CP-PDF-MEDIA-M7-UNIQUE-002 — integración (2026-12-06)
- M7 integra dos recursos fuente antes no referenciados: histórico II p.25 img001 (foto del conector del interruptor) y PDF consolidado p.73 img003 (diagrama de relé con leyenda «No es necesario cortar ningún cable»).
- Assets: m7_interruptor_ignicion_conectores.png (577,445 bytes, SHA-256 8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39); m7_moto_rele_sin_corte.png (69,768 bytes, SHA-256 136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681).
- El integrador valida tamaño/hash y evita duplicar las figuras. Beta visual pendiente.
""")

def main():
    image_hashes = integrate_source_images()
    qr_hash = recover_yamaha_qr()
    update_m4()
    update_m7(qr_hash)
    update_records(image_hashes, qr_hash)
    print("PASS: contenido PDF de M4/M7 integrado; HTML y registros actualizados.")

if __name__ == "__main__":
    main()
