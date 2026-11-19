"""De los textos en inglés dentro de código (buscar_ingles_codigo.py, ya sin ruido) deja solo los seguros de traducir:
con espacios (no identificadores) y que en ninguna parte del juego se usen como clave o en una comparación.
Salida: salida/codigo_qwen.json (formato de corregir_lineas.py)."""
import json, re, sys, html, collections
sys.stdout.reconfigure(encoding='utf-8')
import reensamblar as RE

h = json.load(open('salida/ingles_codigo_vanilla_visible.json', encoding='utf-8'))
t = html.unescape(open('../Degrees of Lewdity/Degrees of Lewdity 0.5.13.8.html', encoding='utf-8').read())
ANTES = re.compile(r'(?:===?|!==?|\bis|\bisnot|case|includes\(|indexOf\(|\[|\bin)\s*$')
DESPUES = re.compile(r'^\s*(?:===?|!==?|\bis\b|:(?!:)|\])')

def peligrosa(s):
    for q in '"\'`':
        lit = q + s + q; i = t.find(lit)
        while i >= 0:
            if ANTES.search(t[max(0, i - 25):i]) or DESPUES.match(t[i + len(lit):i + len(lit) + 10]): return True
            i = t.find(lit, i + 1)
    return False

uniq, mot = {}, collections.Counter()
for x in h:
    s = x['texto']
    if s in uniq: continue
    if ' ' not in s.strip(): mot['un token'] += 1; continue
    if peligrosa(s): mot['clave o comparación'] += 1; continue
    uniq[s] = x
d = RE.diccionario(); items = []
for s, x in uniq.items():
    est = {'pal': 0, 'ok': 0, 'falta': 0, 'faltan': collections.Counter(), 'mac_ok': 0, 'mac_falta': 0}
    items.append({'p': x['zona'], 'en': s, 'es': RE.pasaje_es(s, d, est), 'falta': est['falta']})
json.dump(items, open('salida/codigo_qwen.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(dict(mot), '| para Qwen:', len(items), '| palabras:', sum(len(re.findall(r'[A-Za-z]{2,}', s)) for s in uniq))
