"""Líneas de pasajes del armado que todavía muestran inglés al jugador (fuera de comentarios, código y pasajes de depuración).
Salida: salida/ingles_visible.json [{p, en, es}] y resumen por zona. Uso: python buscar_ingles_visible.py"""
import re, html, sys, json, collections
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
from solo_codigo import visible, solo_codigo, es_js
M = Path(__file__).resolve().parent; B = M.parent / 'Degrees of Lewdity'
def P(f):
    t = (B / f).read_text(encoding='utf-8')
    return {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S)}
V, S = P('Degrees of Lewdity 0.5.13.8.html'), P('Degrees of Lewdity - Espanol.html')
EX = re.compile(r'Debug|Cheat|Changelog|Credits|Twine|Test|clothesTesting|Sky Testing', re.I)
EN = re.compile(r"\b(the|you|your|you're|with|and|his|her|their|is|are|to|of|it|at|on|in|for|this|that|from)\b", re.I)
ES = re.compile(r'[áéíóúñ¿¡]|\b(el|la|los|las|que|del|tus|sus|con|para|por|una|está|estás|tu|te|se|de|y)\b', re.I)
out, zonas, vistos = [], collections.Counter(), set()
for k, v in V.items():
    if EX.search(k) or k not in S: continue
    a, b = v.split('\n'), S[k].split('\n')
    if len(a) != len(b): continue
    en_com = False
    for x, y in zip(a, b):
        x, y = x.strip(), y.strip()
        # comentarios HTML y /* */ de varias líneas
        if en_com:
            if '-->' in y or '*/' in y: en_com = False
            continue
        if (y.startswith('<!--') and '-->' not in y) or (y.startswith('/*') and '*/' not in y): en_com = True; continue
        y2 = re.sub(r'<!--.*?-->|/\*.*?\*/', ' ', y)
        if not y2.strip() or solo_codigo(x) or es_js(x) or x in vistos: continue
        # condiciones de código partidas en varias líneas (or/and ... $var is "x"), no son texto
        if re.search(r'\$[\w.\[\]]+\s+(?:is|isnot|gte|lte|gt|lt|eq)\b|\b(?:is|isnot)\s+["\d]|_args\[|requiredValue|\.includes\(|\?\s*"[^"]*"\s*:', y2) and not re.search(r'[.!?]["”]?\s*$', visible(y2)): continue
        if re.match(r'^(?:or|and|\(|\)|&&|\|\|)', y2): continue
        t = visible(y2)
        # pedazos en inglés: palabras inglesas >= 2 y menos español que inglés
        n_en, n_es = len(EN.findall(t)), len(ES.findall(t))
        if n_en >= 2 and n_en > n_es:
            vistos.add(x); out.append({'p': k, 'en': x, 'es': y}); zonas[k.split(' ')[0]] += 1
json.dump(out, open(M / 'salida' / 'ingles_visible.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('líneas con inglés visible:', len(out), '| palabras:', sum(len(visible(o['es']).split()) for o in out))
print(zonas.most_common(15))
