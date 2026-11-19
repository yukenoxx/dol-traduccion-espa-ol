"""Etiquetas HTML que la traducción rompió: "</li>" convertido en "<</li>" (SugarCube lo trata como macro y lo imprime),
o etiquetas HTML que cambian de cantidad entre el inglés y el español en la misma línea. Uso: python revisar_etiquetas.py [--json]"""
import re, html, sys, json, collections
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
B = Path(__file__).resolve().parent.parent / 'Degrees of Lewdity'
def P(f):
    t = (B / f).read_text(encoding='utf-8')
    return {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S)}
O, E = P('Degrees of Lewdity 0.5.13.8.html'), P('Degrees of Lewdity - Espanol.html')
HTMLT = r'(?:li|ul|ol|span|div|b|i|p|a|strong|em|u|small|label|mouse|td|tr|th|table|br|h\d|sup|sub|center|font)'
MAL = re.compile(r'<</' + HTMLT + r'>')
TAG = re.compile(r'</?' + HTMLT + r'\b[^<>]*>')
sin = lambda s: re.sub(r'<<[^<>]*(?:<<[^<>]*>>[^<>]*)*>>', '', s)
malas = []; cnt = collections.Counter()
for k, v in O.items():
    if k not in E: continue
    a, b = v.split('\n'), E[k].split('\n')
    if len(a) != len(b): continue
    for x, y in zip(a, b):
        if x == y: continue
        r = None
        if len(MAL.findall(y)) > len(MAL.findall(x)): r = '<</etiqueta>'
        elif collections.Counter(t.split()[0].rstrip('>').lower() for t in TAG.findall(sin(x))) != \
             collections.Counter(t.split()[0].rstrip('>').lower() for t in TAG.findall(sin(y))): r = 'etiquetas distintas'
        if r: cnt[r] += 1; malas.append({'p': k, 'en': x.strip(), 'es': y.strip(), 'motivo': r})
print(dict(cnt))
for m in malas[:25]: print(m['motivo'], '|', m['p'], '|', m['en'][:90], '=>', m['es'][:90])
if '--json' in sys.argv:
    json.dump(malas, open(Path(__file__).parent / 'salida' / 'etiquetas_rotas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
