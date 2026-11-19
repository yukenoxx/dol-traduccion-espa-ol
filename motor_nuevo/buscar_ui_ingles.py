"""Textos de la interfaz (menús, creación de personaje, opciones, partidas, barra lateral...) que siguen en inglés en el
armado: pedazos de texto visibles (entre etiquetas/macros) de líneas sin traducir, que tampoco están en el respaldo en
pantalla (es_runtime + pantalla_manual.json). Salida: salida/ui_pendiente.json {texto: zona}
Uso: python buscar_ui_ingles.py"""
import re, sys, html, json, collections
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
M = Path(__file__).resolve().parent; B = M.parent / 'Degrees of Lewdity'
ORIG = (B / 'Degrees of Lewdity 0.5.13.8.html').read_text(encoding='utf-8')
ARM = (B / 'Degrees of Lewdity - Espanol.html').read_text(encoding='utf-8')
def P(t):
    return {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S)}
O, E = P(ORIG), P(ARM)
m = re.search(r'const D = new Map\(Object\.entries\((\{.*?\})\)\);', ARM, re.S)
RESP = json.loads(m.group(1)) if m else {}
UI = re.compile(r'Settings|Overlay|Options|^Start|Saves|Characteristics|Traits|Journal|Statistics|Stats|Social|Mirror|Sidebar|'
                r'Caption|Feats|Wardrobe|Clothing Shop|Hairdressers|Tips|Menu|Tattoo|Map|Attitudes|Help', re.I)
EXCL = re.compile(r'Debug|Cheat|Changelog|Credits|Twine|Test|clothesTesting', re.I)
ES = re.compile(r'[áéíóúñ¿¡]|\b(el|la|los|las|que|del|tu|tus|con|para|por|una|es|se|y)\b', re.I)
def piezas(linea):
    if re.match(r'\s*(?:\$\(|Wikifier|V\.|if \(|case |default:|return|switch|\}|const |let |onInputChange|value:)', linea): return []
    s = re.sub(r'<<(?:link|button)\s+"([^"]*)"', lambda mm: '\x01' + mm.group(1) + '\x01', linea)   # texto de enlaces
    s = re.sub(r'<<[^<>]*(?:<<[^<>]*>>[^<>]*)*>>|<[^<>]+>|\[\[[^\]]*\]\]|\$[\w.\[\]"]+|_\w+', '\x01', s)
    return [p.strip(' |:\t') for p in s.split('\x01') if re.search(r'[A-Za-z]{2,}', p)]
falta = {}; zonas = collections.Counter()
for k, v in O.items():
    if not UI.search(k) or EXCL.search(k) or k not in E: continue
    a, b = v.split('\n'), E[k].split('\n')
    if len(a) != len(b): continue
    for x, y in zip(a, b):
        y = re.sub(r'/\*.*?\*/|<!--.*?-->', ' ', y)
        if re.search(r'/\*|<!--|-->|\*/', y): continue
        for p in piezas(y):
            q = p.strip()
            if q not in x: continue                      # ya traducido en el armado
            q = re.sub(r"""^[\s'",{}()\[\]]+|[\s'",{}()\[\]]+$""", '', re.sub(r"^.*\blabel:\s*'", '', q))
            if re.search(r"[=;{}]|=>|\(\)|\bid:|^\.|\.\w+\(", q) or not q: continue   # código
            cand = {q, q + ':', q.rstrip(':'), q.rstrip('.'), p}
            if any(c in RESP for c in cand) or ES.search(q): continue
            if not re.search(r'[A-Za-z]{3,}', q) or re.fullmatch(r'[\w.]+\(.*\)|[A-Z_]+|\w+\.\w+.*', q): continue
            if q not in falta: falta[q] = k; zonas[k] += 1
json.dump(falta, open(M / 'salida' / 'ui_pendiente.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('textos de interfaz en inglés:', len(falta))
for z, n in zonas.most_common(25): print(f'  {n:4}  {z}')
