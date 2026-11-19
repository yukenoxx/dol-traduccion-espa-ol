"""Pasada de calidad de TODO el vanilla: lista de líneas de texto (inglés + español actual del armado) para que Qwen las
revise con las reglas de gramática española (corregir_lineas.py --rehacer, prompt REVISION). Primero las que los
detectores marcan como calco del inglés; después todas las demás. Salida: salida/revision_total.json
Uso: python hacer_revision_total.py"""
import re, html, json, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
from solo_codigo import visible, solo_codigo, es_js
import os
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'Degrees of Lewdity')
def P(f):
    t = open(f, encoding='utf-8').read()
    return {html.unescape(m.group(1)): html.unescape(m.group(2)) for m in re.finditer(r'<tw-passagedata[^>]*name="([^"]*)"[^>]*>(.*?)</tw-passagedata>', t, re.S)}
V, S = P(B + r'\Degrees of Lewdity 0.5.13.8.html'), P(B + r'\Degrees of Lewdity - Espanol.html')
MAN = json.load(open('lineas_manual.json', encoding='utf-8'))
EXCL = re.compile(r'Debug|Cheat|Changelog|Credits|Twine|Sky Testing|Test', re.I)

# detectores de calco del inglés (en el español del armado, fuera de macros)
DET = {
 'adjetivo fijo para ti': r'\b(estás|eres|te sientes|te ves|quedas|pareces|estabas|fuiste)\s+(?:muy |tan |demasiado |completamente )?[a-záéíóúñ]+(?:ado|ido|oso|ivo)\b(?!<<)',
 'sujeto repetido': r'\b(Él|Ella|Ellos)\b[^.!?]{0,60}[.!?]\s*(?:<<[^>]*>>\s*)?\1\b',
 'a ti calcado': r'\b(sonríe|mira|da|entrega|ofrece|dice|habla|grita|muestra|señala)\s+a ti\b',
 'inglés mezclado': r'\b(the|your|you|with|and|his|her|their|is|are)\b',
 'ustedes a una persona': r'\b(sean|ustedes|les pido|siéntense|vengan)\b',
 'posesivo + artículo': r'\b(su|sus|tu|tus)\s+(el|la|los|las)\b',
 'él/ella tras verbo': r'\b\w+(?:ar|er|ir)\s+(él|ella)\b',
 'de + persona antes del sustantivo': r'\b[Dd]e\s+[A-Z][a-z]+\s+(vagina|pene|boca|mano|cara|culo|pecho)',
}
DETC = {k: re.compile(v) for k, v in DET.items()}
items, vistos, cnt = [], set(), collections.Counter()
for k, v in V.items():
    if EXCL.search(k) or k not in S: continue
    a, b = v.split('\n'), S[k].split('\n')
    if len(a) != len(b): continue
    for x, y in zip(a, b):
        en, es = x.strip(), y.strip()
        if not en or en in vistos or en in MAN: continue
        if len(re.findall(r'[A-Za-z]{3,}', visible(en))) < 3 or solo_codigo(en) or es_js(en): continue
        if en == es: continue   # sin traducir: lo hace la pasada normal, no la de calidad
        vistos.add(en)
        txt = visible(es)
        hits = [n for n, r in DETC.items() if r.search(txt)]
        for n in hits: cnt[n] += 1
        items.append({'en': en, 'es': es, 'p': k, 'prioridad': 0 if hits else 1, 'det': hits})
items.sort(key=lambda x: x['prioridad'])
SAL = sys.argv[1] if len(sys.argv) > 1 else 'salida/revision_total.json'
if len(sys.argv) > 2 and sys.argv[2] == '--marcadas': items = [x for x in items if x['det']]   # segunda pasada
json.dump(items, open(SAL, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
pr = sum(1 for x in items if x['prioridad'] == 0)
print('líneas:', len(items), '| marcadas por detectores:', pr, '| horas aprox. a 1 lín/s:', round(len(items) / 3600, 1))
print(dict(cnt))
