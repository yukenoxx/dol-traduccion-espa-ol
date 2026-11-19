"""Última tanda para Qwen antes de publicar (etapa 13), a partir del juego armado:
 1) cadenas en inglés dentro de código que siguen sin traducir (ni en el armado ni en el respaldo en pantalla):
    las de buscar_ingles_codigo.py y las que hay en líneas del armado con inglés visible (objetos text:/hint:/preText:...)
 2) líneas de texto de pasajes que quedaron en inglés o a medias
 3) las rechazadas en la segunda pasada (salida/revision_2.json.rechazadas)
Salidas: salida/codigo_qwen2.json (formato de codigo_qwen.json, para --entrada) y salida/ultima_tanda.json (para --rehacer).
Uso: python preparar_ultima_tanda.py"""
import json, re, html, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
from solo_codigo import visible, solo_codigo, es_js
import reensamblar as RE
M = Path(__file__).resolve().parent; S = M / 'salida'; B = M.parent / 'Degrees of Lewdity'
ORIG = (B / 'Degrees of Lewdity 0.5.13.8.html').read_text(encoding='utf-8')
ARM = (B / 'Degrees of Lewdity - Espanol.html').read_text(encoding='utf-8')
TORIG = html.unescape(ORIG)

def pasajes(t):
    return {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S)}
V, A = pasajes(ORIG), pasajes(ARM)
m = re.search(r'const D = new Map\(Object\.entries\((\{.*?\})\)\);', ARM, re.S)
RESP = json.loads(m.group(1)) if m else {}
EXCL = re.compile(r'Debug|Cheat|Changelog|Credits|Twine|Test', re.I)
EN = re.compile(r"\b(the|you|your|you're|you've|with|and|his|her|their|is|are|to|of|it|at|on|in|for)\b", re.I)
ESP = re.compile(r'[áéíóúñ¿¡]|\b(el|la|los|las|que|del|tus|sus|con|para|por|una|está|estás)\b')
lin = json.load(open(S / 'lineas_es.json', encoding='utf-8'))
vet = json.load(open(S / 'vetadas.json', encoding='utf-8'))

def frase_inglesa(s):
    v = re.sub(r'<<[^>]*>>|<[^>]+>|\$\{[^}]*\}|\$[\w.]+|_\w+', ' ', s)
    if '/' in s and ' ' not in s.strip(): return False
    if len(re.findall(r"[A-Za-z']{2,}", v)) < 3 or ESP.search(v): return False
    return len(EN.findall(v)) >= 1 and ' ' in v.strip()

# --- 1) cadenas de código
ANTES = re.compile(r'(?:===?|!==?|\bis|\bisnot|case|includes\(|indexOf\(|\[|\bin|<<widget|<<icon|Errors\.report\(|console\.\w+\(|Error\(|alert\()\s*$')
DESPUES = re.compile(r'^\s*(?:===?|!==?|\bis\b|:(?!:)|\])')
def peligrosa(s):
    for q in '"\'`':
        lit = q + s + q; i = TORIG.find(lit)
        while i >= 0:
            if ANTES.search(TORIG[max(0, i - 25):i]) or DESPUES.match(TORIG[i + len(lit):i + len(lit) + 10]): return True
            i = TORIG.find(lit, i + 1)
    return False
CAD = re.compile(r"""(?P<q>['"`])(?P<t>(?:\\.|(?!(?P=q))[^\\\n])*)(?P=q)""")
cand = {}   # texto -> zona
for x in json.load(open(S / 'ingles_codigo_v2.json', encoding='utf-8')):
    cand.setdefault(x['texto'], x['zona'])
for k, v in V.items():
    if EXCL.search(k) or k not in A: continue
    for y in A[k].split('\n'):
        if len(EN.findall(visible(y))) < 2: continue
        for mm in CAD.finditer(y): cand.setdefault(mm.group('t'), k)
ya = {x['en'] for x in json.load(open(S / 'codigo_qwen.json', encoding='utf-8'))}
d = RE.diccionario(); cod, mot = [], collections.Counter()
for s, z in cand.items():
    if s.strip() in RESP: mot['respaldo en pantalla'] += 1; continue
    if not frase_inglesa(s): mot['no es frase'] += 1; continue
    if '<<widget' in s or s.endswith('.png'): mot['ruido'] += 1; continue
    if s in ya and lin.get(s) and vet.get(s) != lin.get(s): mot['ya traducida'] += 1; continue
    if peligrosa(s): mot['clave o comparación'] += 1; continue
    est = {'pal': 0, 'ok': 0, 'falta': 0, 'faltan': collections.Counter(), 'mac_ok': 0, 'mac_falta': 0}
    cod.append({'p': z, 'en': s, 'es': RE.pasaje_es(s, d, est), 'falta': est['falta']})
json.dump(cod, open(S / 'codigo_qwen2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

# --- 2) líneas de pasaje con inglés visible + 3) rechazadas
reh, vistos = [], set()
for k, v in V.items():
    if EXCL.search(k) or k not in A: continue
    a, b = v.split('\n'), A[k].split('\n')
    if len(a) != len(b): continue
    for x, y in zip(a, b):
        en, es = x.strip(), y.strip()
        if not en or en in vistos or solo_codigo(en) or es_js(en): continue
        t = visible(es)
        if len(EN.findall(t)) >= 2 and len(re.findall(r'[A-Za-z]{3,}', t)) >= 4:
            vistos.add(en); reh.append({'en': en, 'es': lin.get(en, es), 'p': k})
# cadenas de código que ya tienen traducción (vetada o mala): --entrada se las saltaría, van a revisión
for x in cod:
    if x['en'] in lin and x['en'] not in vistos:
        vistos.add(x['en']); reh.append({'en': x['en'], 'es': lin[x['en']], 'p': x['p']})
nrech = 0
rp =S / 'revision_2.json.rechazadas'
if rp.exists():
    for l in open(rp, encoding='utf-8'):
        x = json.loads(l)
        if x['en'] not in vistos:
            vistos.add(x['en']); reh.append({'en': x['en'], 'es': lin.get(x['en'], x['es']), 'p': ''}); nrech += 1
json.dump(reh, open(S / 'ultima_tanda.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('código para Qwen:', len(cod), dict(mot))
print('líneas de pasaje con inglés:', len(reh) - nrech, '| rechazadas 2ª pasada:', nrech)
