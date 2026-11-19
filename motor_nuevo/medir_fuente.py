"""Motor nuevo — paso 0: medir el texto traducible del código fuente de DoLPlus.
Lee los pasajes (<tw-passagedata>) del HTML original y separa, en cada línea, el texto narrativo
de la sintaxis (macros <<...>>, etiquetas HTML, variables $x / _x). Cuenta pasajes, líneas con texto,
palabras y cuántas líneas ya tienen traducción completa en el diccionario actual."""
import re, html, json, collections, sys
from pathlib import Path
ORIG = Path(r'D:\traduccion degress of lewdity\extraido\Proyecto\work\original.html')
s = ORIG.read_text(encoding='utf-8')
pas = re.findall(r'<tw-passagedata pid="\d+" name="([^"]*)" tags="([^"]*)"[^>]*>(.*?)</tw-passagedata>', s, re.S)
print('pasajes', len(pas))
MAC = re.compile(r'<<.*?>>|<[^>]+>|\[\[.*?\]\]|/\*.*?\*/|/%.*?%/|<!--.*?-->', re.S)
tot_lin = tot_pal = 0; por_tag = collections.Counter(); widgets = 0
for name, tags, body in pas:
    t = html.unescape(body)
    if 'widget' in tags.split(): widgets += 1
    for line in t.split('\n'):
        txt = MAC.sub(' ', line)
        pal = re.findall(r"[A-Za-z][A-Za-z']+", txt)
        if len(pal) >= 2:
            tot_lin += 1; tot_pal += len(pal); por_tag['widget' if 'widget' in tags.split() else 'pasaje'] += len(pal)
print('widgets', widgets, 'líneas con texto', tot_lin, 'palabras', tot_pal, dict(por_tag))
js = re.findall(r'<script role="script" id="twine-user-script"[^>]*>(.*?)</script>', s, re.S)
js_txt = html.unescape(js[0]) if js else ''
cad = re.findall(r'"([^"\\]*(?:\\.[^"\\]*)*)"|`([^`]*)`', js_txt)
pal_js = sum(len(re.findall(r"[A-Za-z][A-Za-z']+", a or b)) for a, b in cad if len(re.findall(r"[A-Za-z]{2,}", a or b)) >= 3)
print('JS: cadenas con >=3 palabras ->', pal_js, 'palabras')
