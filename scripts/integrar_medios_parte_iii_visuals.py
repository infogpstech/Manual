#!/usr/bin/env python3
"""Integrate verified original visuals from Manual Borrador Parte III."""
from __future__ import annotations
import hashlib
import os
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DOCX = ROOT / "documentos/fuentes/Manual Borrador_parte III.docx"
EXPECTED_DOCX_GIT_BLOB = "3d1e74284d2afffedefe45fd91a540a8b7f69047"
MEDIA = {
    "image12.jpeg": ("m3_baterias_paralelo_fuente.jpeg", 36967, "277fc98e136e4ee5952d128782c371301da49298e0552675d0258573814c0295"),
    "image13.jpeg": ("m3_baterias_serie_fuente.jpeg", 35891, "a42a11bd718dd5fd1d18c66a816f1e64bec35ce8e533859fd1f7c9a081ad2850"),
    "image15.png": ("m3_indicador_voltaje_tablero_fuente.png", 1953886, "b84c6edce6c90c4cd941d5128cc09b1a9c464e2f11a0fc9e1892324a7f80340e"),
    "image16.jpeg": ("m3_toma_encendedor_fuente.jpeg", 39102, "95734c19869fc8d08a1757af94e91c0ffcf50b4eb415d9d16ec3fc13d60275eb"),
    "image17.png": ("m3_accesorio_toma_12_24v_fuente.png", 146089, "2c683e362a3da4d5c89940992af16a3e160762eb3f41b65a7042ec3e41946f4f"),
    "image35.jpeg": ("m2_arnes_gv58lau_conector_fuente.jpeg", 438829, "9f2ae8647c5b4491f3468b08df259c24d72312bb9dbe0ce195bc15ecc8f63edb"),
    "image36.png": ("m2_arnes_gv58lau_fusible_fuente.png", 415915, "1fc6cf84745dae27fd24ce7fa15c39079750791f13d6b94a75a70a547dd68f5c"),
    "image37.png": ("m2_arnes_gv300_conexiones_fuente.png", 426075, "ab26dc117c8765afcef61a84a93f0720c89e4ecb9165453109c45ef468d62ae5"),
    "image48.png": ("m7_rele_gv58lau_vista_inferior_fuente.png", 214498, "48eaf905bf5bc41973f0151fb5a45dec05d02cb5b03080f30aca73a963b9f58e"),
    "image49.png": ("m7_rele_gv58lau_vista_lateral_fuente.png", 394408, "ff390977d1418ae5c0ab10eeb11bda529355aee824376212eea4445733cfec6b"),
    "image50.png": ("m7_rele_gv58lau_conjunto_fuente.png", 715822, "6da03ebe0474f09de155bd71c32e5b7df1605e1337fca25526d74cd9ec1947e6"),
}
ASSETS = ROOT / "assets/images"

def fail(message: str) -> None:
    raise SystemExit(f"BLOCKING: {message}")

def verify_source() -> dict[str, bytes]:
    actual_blob = subprocess.check_output(
        ["git", "hash-object", str(DOCX)], cwd=ROOT, text=True
    ).strip()
    if actual_blob != EXPECTED_DOCX_GIT_BLOB:
        fail(f"Parte III DOCX changed: {actual_blob}")
    data_by_name: dict[str, bytes] = {}
    with ZipFile(DOCX) as archive:
        members = set(archive.namelist())
        for member, (target, expected_size, expected_sha) in MEDIA.items():
            source_member = f"word/media/{member}"
            if source_member not in members:
                fail(f"missing original DOCX media {source_member}")
            data = archive.read(source_member)
            digest = hashlib.sha256(data).hexdigest()
            if len(data) != expected_size or digest != expected_sha:
                fail(f"source media integrity mismatch: {member}")
            target_path = ASSETS / target
            if target_path.exists():
                if hashlib.sha256(target_path.read_bytes()).hexdigest() != expected_sha:
                    fail(f"target asset exists with different bytes: {target}")
            data_by_name[member] = data
    return data_by_name

def figure(filename: str, alt: str, caption: str) -> str:
    return (
        '<figure class="img-container">\n'
        f' <img src="../assets/images/{filename}" alt="{alt}" loading="lazy" decoding="async"/>\n'
        f" <figcaption>{caption}</figcaption>\n"
        "</figure>"
    )

def insert_once(text: str, anchor: str, block: str, marker: str, where: str) -> tuple[str, bool]:
    if marker in text:
        return text, False
    if text.count(anchor) != 1:
        fail(f"expected one {where} anchor, found {text.count(anchor)}: {marker}")
    if where == "before":
        return text.replace(anchor, block + "\n" + anchor, 1), True
    return text.replace(anchor, anchor + "\n" + block, 1), True

def append_once(path: Path, marker: str, content: str) -> None:
    current = path.read_text(encoding="utf-8")
    if marker not in current:
        path.write_text(current + "\n\n" + content + "\n", encoding="utf-8")

def main(mode: str) -> None:
    if mode not in {"--dry-run", "--apply"}:
        fail("use --dry-run or --apply")
    data = verify_source()
    for source_name, (target_name, _, _) in MEDIA.items():
        target = ASSETS / target_name
        if mode == "--apply" and not target.exists():
            target.write_bytes(data[source_name])

    m2_path = ROOT / "modulos/modulo2.html"
    m3_path = ROOT / "modulos/modulo3.html"
    m7_path = ROOT / "modulos/modulo7.html"
    m2 = m2_path.read_text(encoding="utf-8")
    m3 = m3_path.read_text(encoding="utf-8")
    m7 = m7_path.read_text(encoding="utf-8")

    gv300 = "\n".join([
        '<!-- MAN-PARTE-III-MEDIA-001: GV300 harness source figure -->',
        figure("m2_arnes_gv300_conexiones_fuente.png",
               "Esquema de referencia del arnés GPS con señales de bloqueo, apertura, pánico, ignición, negativo y alimentación positiva.",
               "Esquema de referencia de conexiones del arnés GV300 según la fuente. La leyenda +12 V corresponde al ejemplo ilustrado; confirme el rango de alimentación, pines y colores en la etiqueta y ficha técnica de la variante exacta."),
    ])
    m2, c1 = insert_once(m2, "<h3>Modelo GV58LAU</h3>", gv300,
                         "MAN-PARTE-III-MEDIA-001: GV300 harness source figure", "before")

    gv58_anchor = """     <div class="img-container">
      <img src="../assets/images/m1_modelos_de_gps_y_sus_funciones_8.png" alt="Unidad GV58LAU y tabla de colores del arnés: naranja, amarillo, verde, blanco, negro y rojo."/>
     </div>"""
    gv58 = "\n".join([
        '<!-- MAN-PARTE-III-MEDIA-001: GV58LAU harness source figures -->',
        figure("m2_arnes_gv58lau_conector_fuente.jpeg",
               "Arnés de referencia de la serie GV58LAU con conector y conductores de distintos colores.",
               "Vista del arnés GV58LAU documentado en la fuente. Verifique colores y funciones en la ficha técnica de la revisión instalada."),
        figure("m2_arnes_gv58lau_fusible_fuente.png",
               "Arnés de referencia GV58LAU con portafusible en línea y conector multipin.",
               "Vista complementaria del arnés y portafusible. Confirme el tipo y la protección especificados por el fabricante; la imagen no establece un valor universal."),
    ])
    m2, c2 = insert_once(m2, gv58_anchor, gv58,
                         "MAN-PARTE-III-MEDIA-001: GV58LAU harness source figures", "after")

    battery_anchor = """     <div class="img-container">
      <img src="../assets/images/m1_inspeccion_de_vehiculo_8.png" alt="Comparación de dos baterías conectadas en serie y dos baterías conectadas en paralelo."/>
     </div>"""
    battery = "\n".join([
        '<!-- MAN-PARTE-III-MEDIA-001: battery series and parallel source figures -->',
        figure("m3_baterias_paralelo_fuente.jpeg",
               "Diagrama de dos baterías de 12 V y 200 Ah conectadas en paralelo, con salida nominal de 12 V y 400 Ah.",
               "Conexión en paralelo: la tensión nominal se mantiene y la capacidad en Ah se suma. Compruebe siempre la configuración real y las especificaciones de las baterías."),
        figure("m3_baterias_serie_fuente.jpeg",
               "Diagrama de dos baterías de 12 V y 200 Ah conectadas en serie, con salida nominal de 24 V y 200 Ah.",
               "Conexión en serie: las tensiones se suman y la capacidad en Ah se mantiene. Verifique la disposición y compatibilidad del sistema antes de identificar su voltaje."),
    ])
    m3, c3 = insert_once(m3, battery_anchor, battery,
                         "MAN-PARTE-III-MEDIA-001: battery series and parallel source figures", "after")

    relay_anchor = """     <div class="img-container">
      <img src="../assets/images/m1_inspeccion_de_vehiculo_10.png" alt="Dos relés automotrices de 24 voltios con sus diagramas y numeración de terminales."/>
     </div>"""
    voltage = "\n".join([
        '<!-- MAN-PARTE-III-MEDIA-001: voltage indicator and 12/24V socket source figures -->',
        figure("m3_indicador_voltaje_tablero_fuente.png",
               "Panel de instrumentos con un indicador de voltaje independiente.",
               "Ejemplo de tablero con indicador de voltaje. Utilice la lectura solo como referencia y confírmela con un multímetro."),
        figure("m3_toma_encendedor_fuente.jpeg",
               "Toma de corriente de 12 V instalada en el interior de un vehículo.",
               "Ejemplo de toma de corriente del vehículo. Mida la tensión con multímetro; el circuito puede estar conmutado."),
        figure("m3_accesorio_toma_12_24v_fuente.png",
               "Accesorio de encendedor marcado para uso de 12 V y 24 V.",
               "Accesorio de referencia para una toma de 12/24 V. Su marcado no sustituye la medición ni confirma el voltaje nominal del vehículo."),
    ])
    m3, c4 = insert_once(m3, relay_anchor, voltage,
                         "MAN-PARTE-III-MEDIA-001: voltage indicator and 12/24V socket source figures", "before")

    relay_heading = "<h3>Diagnóstico de zumbido o vibración del relé</h3>"
    relay_photos = "\n".join([
        '<!-- MAN-PARTE-III-MEDIA-001: GV58LAU relay source photos -->',
        '<div class="text-block"><p><strong>Referencia visual específica del GV58LAU:</strong> las siguientes fotografías muestran vistas físicas de un arnés y relé de cinco pines documentados en la fuente. No sustituyen el diagrama oficial ni deben extrapolarse a otras variantes; confirme modelo, revisión y terminales antes de intervenir.</p></div>',
        figure("m7_rele_gv58lau_vista_inferior_fuente.png",
               "Vista inferior de un relé de cinco pines conectado al arnés de referencia GV58LAU.",
               "Vista inferior del conjunto de relé y arnés GV58LAU documentado en la fuente."),
        figure("m7_rele_gv58lau_vista_lateral_fuente.png",
               "Vista lateral de un relé conectado al arnés GV58LAU, desde el lado identificado como pin 86 en la fuente.",
               "Vista lateral de referencia del relé y el arnés GV58LAU. Confirme la numeración en el diagrama del relé específico."),
        figure("m7_rele_gv58lau_conjunto_fuente.png",
               "Vista general del conjunto de dispositivo GPS, arnés y relé de la referencia GV58LAU.",
               "Vista general del conjunto ilustrado para GV58LAU; no representa una conexión universal."),
    ])
    m7, c5 = insert_once(m7, relay_heading, relay_photos,
                         "MAN-PARTE-III-MEDIA-001: GV58LAU relay source photos", "before")

    if mode == "--dry-run":
        print("PASS: source DOCX and 11 original images verified; all five HTML insertion points valid.")
        print(f"Existing insertion groups: {5 - sum((c1,c2,c3,c4,c5))}/5.")
        return

    for source_name, (target_name, _, expected_sha) in MEDIA.items():
        target = ASSETS / target_name
        if hashlib.sha256(target.read_bytes()).hexdigest() != expected_sha:
            fail(f"copied asset verification failed: {target_name}")
    m2_path.write_text(m2, encoding="utf-8")
    m3_path.write_text(m3, encoding="utf-8")
    m7_path.write_text(m7, encoding="utf-8")

    run_id = os.environ.get("GITHUB_RUN_ID", "manual")
    audit = ROOT / "documentos/gestion/Auditoria_MAN-PARTE-III-MEDIA-001.md"
    plan = ROOT / "documentos/gestion/Plan_MAN-PARTE-III-MEDIA-001.md"
    tasks = ROOT / "documentos/gestion/Tareas_activas_37.md"
    checkpoint = ROOT / "documentos/gestion/checkpoint.md"
    changelog = ROOT / "documentos/gestion/CHANGESLOGS.md"
    beta = ROOT / "documentos/gestion/Pruebas_Beta_Manual.md"

    append_once(audit, "### Integración visual ejecutada por workflow",
        """### Integración visual ejecutada por workflow
- Se integraron 11 medios originales con bytes y SHA-256 verificados: 5 en M3, 3 en M2 y 3 en M7.
- Dos candidatos adicionales se clasificaron como equivalentes visuales ya representados: imagen 22 (diagrama coaxial/fibra óptica en M5) e imagen 26 (guantes de trabajo en M5/M6). No se duplican.
- Se conservaron las 11 imágenes como archivos originales en assets/images; no se recortaron, redibujaron ni recomprimieron.
- Artefacto selectivo y contexto: workflow run """ + run_id + """.
- M2/M3/M7 incorporan figuras con alt y pies contextualizados; los diagramas GV300/GV58LAU quedan condicionados a variante y ficha OEM.
- QA visual/Beta móvil y escritorio sigue pendiente.

**Estado:** 11 imágenes integradas; 2 equivalencias confirmadas; paridad visual de Parte III pendiente de Beta.""")
    append_once(plan, "### Ejecución de integración visual",
        """### Ejecución de integración visual
- [x] Verificar SHA-256 y tamaño de 11 imágenes fuente.
- [x] Integrar 5 figuras en M3, 3 en M2 y 3 en M7.
- [x] Clasificar imágenes 22 y 26 como equivalentes visuales ya representados.
- [x] Mantener bytes originales, proporciones y contexto; no recrear ni recortar.
- [ ] Ejecutar Beta visual móvil/escritorio.

**Estado:** integración implementada; Beta pendiente.""")
    append_once(tasks, "### Cierre MAN-PARTE-III-MEDIA-001",
        """### Cierre MAN-PARTE-III-MEDIA-001
- [x] Verificar integridad de los 11 medios originales seleccionados.
- [x] Integrar batería serie/paralelo, indicador de voltaje y toma 12/24 V en M3.
- [x] Integrar arnés GV300/GV58LAU en M2.
- [x] Integrar vistas del relé/arnés GV58LAU en M7 con advertencia de especificidad.
- [x] Clasificar imagen 22 (coaxial/fibra) e imagen 26 (guantes) como equivalentes visuales ya representados; no duplicar.
- [ ] Validar visualmente orden, proporción y legibilidad en móvil/escritorio.
- Workflow run: """ + run_id + """.
- **Estado:** integración visual realizada; Beta pendiente.""")
    append_once(checkpoint, "## MAN-CP-MAN-PARTE-III-MEDIA-001 — integración ejecutada",
        """## MAN-CP-MAN-PARTE-III-MEDIA-001 — integración ejecutada
- Workflow run: """ + run_id + """; fuente DOCX verificada por SHA Git """ + EXPECTED_DOCX_GIT_BLOB + """.
- Se copiaron 11 imágenes originales con SHA-256 verificado: 5 a M3, 3 a M2 y 3 a M7.
- Imagen 22 (coaxial/fibra) e imagen 26 (guantes) se reconocieron como equivalentes visuales existentes; no se duplican.
- Las figuras nuevas mantienen el archivo original y reciben alt/pie contextual; no se alteraron los binarios.
- QA visual móvil/escritorio pendiente. El hash del commit de integración se añadirá en el checkpoint de seguimiento.""")
    append_once(changelog, "## 2026-12-06 — integración visual Parte III",
        """## 2026-12-06 — integración visual Parte III
- Se integraron 11 imágenes originales en M2, M3 y M7 con SHA-256 verificado.
- Dos figuras se clasificaron como equivalentes visuales existentes y no se duplicaron.
- Se mantiene pendiente la validación Beta visual.""")
    append_once(beta, "### MAN-PARTE-III-MEDIA-001 — figuras integradas",
        """### MAN-PARTE-III-MEDIA-001 — figuras integradas
- [ ] Confirmar las dos figuras de baterías serie/paralelo en M3 y sus pies.
- [ ] Confirmar indicador de voltaje y toma de corriente 12/24 V en M3.
- [ ] Confirmar arnés GV300 y vistas de arnés GV58LAU en M2.
- [ ] Confirmar las tres vistas de relé/arnés GV58LAU en M7 y su advertencia de especificidad.
- [ ] Revisar que las figuras equivalentes de coaxial/fibra y guantes no se dupliquen.
- [ ] Revisar proporción, orden, carga y legibilidad en móvil y escritorio.""")

    print("PASS: integrated 11 original Part III images; 5 figure groups; records updated.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        fail("use --dry-run or --apply")
    main(sys.argv[1])
