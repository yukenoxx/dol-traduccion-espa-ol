"""Después de armar: el código del juego debe quedar idéntico al original.
1) Macros de código abiertas en varias líneas (<<set x to {, <<run [...) — sintaxis.js no las revisa.
2) Líneas de JavaScript sin macros dentro de los pasajes ({name: "bantu knots", {"desc":"damp", if (...) {) — Qwen a veces
   traduce claves ("traits":["dolor"]) y rompe la lógica.
Uso: python revisar_armado.py   (código de salida 1 si algo cambió)"""
import re, html, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
from solo_codigo import es_js
import os
_M = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(os.path.dirname(_M), 'extraido', 'JUEGO', 'DoLPlus')
F_O, F_N = (sys.argv[1], sys.argv[2]) if len(sys.argv) == 3 else (B + r'\_original.html', B + r'\_motor_nuevo.html')
o = html.unescape(open(F_O, encoding='utf-8').read())
n = html.unescape(open(F_N, encoding='utf-8').read())
# los textos traducidos a propósito dentro de código (pasaje_literales.json) se aplican también al original para comparar
import json
PLIT = {k: v for k, v in json.load(open(os.path.join(_M, 'pasaje_literales.json'), encoding='utf-8')).items() if not k.startswith('_')}
# y también las cadenas visibles dentro de macros que tradujo Qwen (codigo_es.py, etapa 10), con el mismo vocabulario
sys.path.insert(0, _M)
import codigo_es as CE, latino as L, corregir_lineas as CL
_lin = json.load(open(os.path.join(_M, 'salida', 'lineas_es.json'), encoding='utf-8'))
_vet = json.load(open(os.path.join(_M, 'salida', 'vetadas.json'), encoding='utf-8'))
CODIGO = CE.cargar(_lin, _vet)
def _plit(m):
    cod = m.group(2)
    for en, es in PLIT.get(m.group(1), {}).items(): cod = cod.replace(en, es)
    cod = CE.aplicar(cod, CODIGO.get(html.unescape(m.group(1)), {}), lambda s: L.venirse(L.ustedes(CL.latam(s))))[0]
    # los reemplazos finales de armar_nuevo (finales_es.json) también se aplican aquí: son texto entre comillas revisado a mano
    _F = json.load(open(Path(__file__).parent / 'finales_es.json', encoding='utf-8')) if (Path(__file__).parent / 'finales_es.json').exists() else {}
    for en, es in list(_F.get(html.unescape(m.group(1)), {}).items()) + list(_F.get('*', {}).items()):
        if en in cod: cod = cod.replace(en, es)
        elif html.escape(en, quote=False) in cod: cod = cod.replace(html.escape(en, quote=False), html.escape(es, quote=False))
    return m.group(0)[:m.start(2) - m.start(0)] + cod + '</tw-passagedata>'
o = re.sub(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', _plit, o, flags=re.S)
ab = set(re.findall(r'<<(?:set|run|if|elseif|print|for|switch|script)[^>\n]*$', o, re.M))
falt = [x for x in ab if x not in n]
print(f'macros de código abiertas: {len(ab)} | cambiadas: {len(falt)}')
for x in falt[:20]: print('  ', x[:120])
def pas(s): return '\n'.join(re.findall(r'<tw-passagedata[^>]*>(.*?)</tw-passagedata>', s, re.S))
lineas_n = set(l.strip() for l in pas(n).split('\n'))
js = set(l.strip() for l in pas(o).split('\n') if l.strip() and es_js(l) and not l.strip().endswith('-->'))   # comentarios HTML: no son código
falt2 = [x for x in js if x not in lineas_n]
print(f'líneas JS en pasajes: {len(js)} | cambiadas: {len(falt2)}')
for x in falt2[:20]: print('  ', x[:120])
# 3) líneas dentro de macros de lógica partidas (<<if ... and\n ... >>): la parte de código igual al original
from solo_codigo import lineas_logica
po = dict(re.findall(r'<tw-passagedata pid="\d+" name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', o, re.S))
pn = dict(re.findall(r'<tw-passagedata pid="\d+" name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', n, re.S))
falt3 = []
for k, v in po.items():
    if k not in pn: continue
    le, lc = v.split('\n'), pn[k].split('\n')
    if len(le) != len(lc): continue
    idx = lineas_logica(le)
    for i in idx:
        a, b = le[i], lc[i]
        # elemento de una lista de diálogos (<<run x.pushUnique(\n"...",\n)>>): solo puede cambiar el texto entre comillas
        import html as _h
        from solo_codigo import esqueleto_js as _esq
        ua, ub = _h.unescape(a), _h.unescape(b)
        if re.match(r'''^\s*(?:"\w+":\s*)?(["`])(?:\\.|(?!\1).)*\1\s*,?\s*(?:\)\s*>>)?\s*$''', ua) and _esq(ua) == _esq(ub): continue
        # "clave": "texto" + variable + "texto" (mensajes armados): sin comparaciones y con el código fuera de las comillas idéntico
        if re.match(r'^\s*"\w+":', ua) and not re.search(r'\b(is|isnot|eq|neq)\b|[=!]==?', re.sub(r'"(?:[^"\\]|\\.)*"', '""', ua)) and _esq(ua) == _esq(ub): continue
        if (i + 1) not in idx and '>>' in a: a, b = a[:a.index('>>')], (b[:b.index('>>')] if '>>' in b else b)
        if a != b: falt3.append((k, le[i].strip()[:60], lc[i].strip()[:60]))
print(f'líneas de condiciones partidas cambiadas: {len(falt3)}')
for x in falt3[:10]: print('  ', x)
# 4) bloques <<script>> / <<twinescript>>: JavaScript, idénticos al original (salvo pasaje_literales, ya aplicado a o)
RS = r'<<(?:twine)?script>>.*?<</(?:twine)?script>>'
po4 = re.findall(r'<tw-passagedata[^>]*>(.*?)</tw-passagedata>', o, re.S)
pn4 = re.findall(r'<tw-passagedata[^>]*>(.*?)</tw-passagedata>', n, re.S)
bo = set(x for p in po4 for x in re.findall(RS, p, re.S)); falt4 = [x for p in pn4 for x in re.findall(RS, p, re.S) if x not in bo]
print(f'bloques script/twinescript: {len(bo)} | cambiados: {len(falt4)}')
for x in falt4[:5]: print('  ', x[:120].replace('\n', ' '))
sys.exit(1 if falt or falt2 or falt3 or falt4 else 0)
