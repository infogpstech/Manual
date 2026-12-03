#!/usr/bin/env python3
"""Sustituye los visores PDF ST-907 por figuras estáticas extraídas de las páginas fuente."""
from pathlib import Path
from PIL import Image
import re

EXTRACT = Path('extraccion/GPS Tracker ST.pdf_paginas')
ASSETS = Path('assets/images')
MODULE = Path('modulos/modulo11.html')
CSS = Path('assets/css/style.css')
ASSETS.mkdir(parents=True, exist_ok=True)

for page, name in [('001.png', 'st907_referencia_arnes.webp'), ('002.png', 'st907_orden_trabajo.webp')]:
    source = EXTRACT / page
    if not source.is_file():
        raise SystemExit('Falta la página fuente: ' + str(source))
    with Image.open(source) as image:
        image.convert('RGB').save(ASSETS / name, 'WEBP', quality=94, method=6)

html = MODULE.read_text(encoding='utf-8')
replacements = [
    (r'<iframe class="source-document-preview" title="Documento fuente ST-907: unidad y arnés, página 1"[^>]*>\s*</iframe>\s*<p><a href="[^"]*GPS%20Tracker%20ST\.pdf#page=1"[^>]*>.*?</a></p>',
     '<figure class="source-image-figure"><img src="../assets/images/st907_referencia_arnes.webp" alt="Página de referencia del ST-907: unidad de respaldo, arnés y asignación visual de conexiones" loading="lazy"><figcaption>Unidad ST-907 y referencia visual del arnés y sus conexiones</figcaption></figure>'),
    (r'<iframe class="source-document-preview" title="Documento fuente ST-907: orden de trabajo, página 2"[^>]*>\s*</iframe>\s*<p><a href="[^"]*GPS%20Tracker%20ST\.pdf#page=2"[^>]*>.*?</a></p>',
     '<figure class="source-image-figure"><img src="../assets/images/st907_orden_trabajo.webp" alt="Ejemplo visual de la orden de trabajo con los campos de registro de IMEI y SIM con prefijo R2" loading="lazy"><figcaption>Ejemplo de orden de trabajo y ubicación de los datos del ST-907</figcaption></figure>')
]
for index, (pattern, replacement) in enumerate(replacements):
    html, count = re.subn(pattern, replacement, html, count=1, flags=re.S)
    expected_image = 'st907_referencia_arnes.webp' if index == 0 else 'st907_orden_trabajo.webp'
    if count != 1 and expected_image not in html:
        if not re.search(r'<iframe[^>]+(?:\\.pdf|GPS%20Tracker)|GPS%20Tracker%20ST\\.pdf', html, re.I):
            continue
        raise SystemExit('No se encontró el bloque PDF ni la imagen estática esperada; M11 no se modificó.')
html = html.replace('El PDF se utiliza como vista de referencia para evitar duplicar los medios originales extraídos del DOCX.', 'Las imágenes estáticas se extrajeron de las páginas del documento fuente para conservar sus referencias visuales sin incrustar un visor PDF.')
if re.search(r'<iframe[^>]+(?:\.pdf|GPS%20Tracker)', html, re.I) or 'GPS%20Tracker%20ST.pdf#page=' in html:
    raise SystemExit('Queda un visor o enlace PDF en M11.')
MODULE.write_text(html, encoding='utf-8')

css = CSS.read_text(encoding='utf-8')
marker = '/* MAN-SOURCE-MIGRATION-NO-PDF-003 — imágenes ST-907 */'
if marker not in css:
    css += '\n\n' + marker + '\n.source-image-figure{margin:16px auto;max-width:100%;text-align:center}.source-image-figure img{display:block;width:100%;max-width:760px;height:auto;max-height:75vh;margin:0 auto;object-fit:contain}.source-image-figure figcaption{margin-top:8px;color:var(--muted);font-size:.85rem;line-height:1.4}\n'
    CSS.write_text(css, encoding='utf-8')

def append_once(relative_path, addition):
    path = Path('documentos/gestion') / relative_path
    current = path.read_text(encoding='utf-8')
    if addition.strip() not in current:
        path.write_text(current + addition, encoding='utf-8')

append_once('checkpoint.md', '''\n\n## MAN-SOURCE-MIGRATION-NO-PDF-003 — Fase 1 ST-907\n- Respaldo previo M11: blob 13566faa6e701cbfa9fecb7ab30ec70cc4df72c8. Respaldo CSS: blob 99788fea72e9067ce708c8088a628803e5f4d42d.\n- Los dos visores PDF de M11 §11.4 se sustituyen por imágenes WebP estáticas de las páginas fuente ST-907 (unidad/arnés y orden de trabajo); se eliminan enlaces de apertura PDF de la interfaz.\n- El PDF original permanece únicamente en documentos/fuentes. El texto operativo sigue siendo HTML accesible.\n- QA automatizado y revisión visual Beta pendientes.\n''')
append_once('CHANGESLOGS.md', '''\n\n| 2026-12-03 | modulos/modulo11.html, assets/images/st907_referencia_arnes.webp, assets/images/st907_orden_trabajo.webp, assets/css/style.css, checkpoint.md, CHANGESLOGS.md, Pruebas_Beta_Manual.md | MAN-SOURCE-MIGRATION-NO-PDF-003 | Se retiran los dos visores PDF de M11 y se sustituyen por imágenes estáticas extraídas de las páginas fuente ST-907. QA pendiente. |\n''')
append_once('Tareas_activas_28.md', '''\n\n### MAN-SOURCE-MIGRATION-NO-PDF-003 — Fase 1 ST-907\n- Estado: implementación aplicada; QA pendiente.\n- M11 §11.4 usa imágenes estáticas de unidad/arnés y orden de trabajo; se eliminan los enlaces PDF de la interfaz. El PDF fuente permanece en documentos/fuentes.\n- Respaldos previos: M11 13566faa6e701cbfa9fecb7ab30ec70cc4df72c8; CSS 99788fea72e9067ce708c8088a628803e5f4d42d.\n- Pendiente: Code Review, responsive, navegación, axe, carga de imágenes y Beta.\n''')
append_once('Pruebas_Beta_Manual.md', '''\n\n## M11 — referencias visuales ST-907 sin visor PDF\n- [ ] Confirmar que aparecen las dos imágenes estáticas (unidad/arnés y orden de trabajo) en móvil y escritorio.\n- [ ] Ampliar las imágenes y comprobar legibilidad, proporción y ausencia de recorte.\n- [ ] Confirmar que M11 no contiene visor PDF ni enlaces de apertura del PDF fuente.\n''')
print('ST-907 integrado sin visor PDF.')
